<script setup lang="ts">
import { computed, nextTick, onMounted, ref, type ComponentPublicInstance } from 'vue'
import { useRouter } from 'vue-router'

type DictationWord = { id: string; word: string; meaning?: string; phoneticUk?: string; phoneticUs?: string }
type DictationSession = { mode: 'today' | 'review'; words: DictationWord[] }
type LetterSlot = { index: number; letter: string }
type StoredMemory = {
  count?: number
  reviewCount?: number
  dictationAttempts?: number
  dictationCorrect?: number
  dictationHistory?: boolean[]
  dictationRequired?: boolean
  mastered?: boolean
  forgotten?: boolean
  nextReview?: string
  reviewFailed?: boolean
  lastReviewFailed?: boolean
  [key: string]: unknown
}

const reviewIntervals = [1, 2, 4, 7, 15, 30]
const masteryRequirements = { reviewStages: reviewIntervals.length, recentAttempts: 3, recentCorrect: 2 }

const router = useRouter()
const storedSession = localStorage.getItem('wordkiller-dictation-session')
const session = ref<DictationSession | null>(storedSession ? JSON.parse(storedSession) : null)
const currentIndex = ref(0)
const answerLetters = ref<string[]>([])
const errorIndexes = ref<number[]>([])
const letterInputs = ref<HTMLElement[]>([])
const hasQueuedRetry = ref(false)
const hintLevel = ref(0)

const currentWord = computed(() => session.value?.words[currentIndex.value] ?? null)
const isLastWord = computed(() => !session.value || currentIndex.value === session.value.words.length - 1)
const letterSlots = computed<LetterSlot[]>(() => Array.from(currentWord.value?.word ?? '').flatMap((letter, index) => (
  /[a-z]/i.test(letter) ? [{ index, letter: letter.toLowerCase() }] : []
)))
const wordParts = computed(() => Array.from(currentWord.value?.word ?? ''))
const dictationPrompt = computed(() => {
  if (hintLevel.value === 1) return currentWord.value?.phoneticUk || currentWord.value?.phoneticUs || '暂无音标'
  if (hintLevel.value === 2) return currentWord.value?.word ?? ''
  return '根据中文释义拼写英文单词'
})

function resetAnswer() {
  answerLetters.value = letterSlots.value.map(() => '')
  errorIndexes.value = []
  letterInputs.value = []
  hasQueuedRetry.value = false
  hintLevel.value = 0
}

function setLetterInput(element: Element | ComponentPublicInstance | null, index: number) {
  if (element instanceof HTMLElement) letterInputs.value[index] = element
}

function placeCaretAtEnd(element: HTMLElement) {
  const selection = window.getSelection()
  if (!selection) return
  const range = document.createRange()
  range.selectNodeContents(element)
  range.collapse(false)
  selection.removeAllRanges()
  selection.addRange(range)
}

function restartAnswer() {
  if (!errorIndexes.value.length) return
  answerLetters.value = letterSlots.value.map(() => '')
  errorIndexes.value = []
  nextTick(() => letterInputs.value[0]?.focus())
}

function showHint() {
  const revealsSpelling = hintLevel.value === 1
  hintLevel.value = Math.min(hintLevel.value + 1, 2)
  if (revealsSpelling) {
    recordDictationAttempt(false)
    queueCurrentWordForRetry()
  }
}

function updateLetter(index: number, event: Event) {
  const letterBox = event.currentTarget as HTMLElement
  const letter = (letterBox.textContent ?? '').replace(/[^a-z]/gi, '').slice(-1).toLowerCase()
  letterBox.textContent = letter
  answerLetters.value[index] = letter
  errorIndexes.value = errorIndexes.value.filter((item) => item !== index)
  if (letter && index < letterSlots.value.length - 1) {
    nextTick(() => letterInputs.value[index + 1]?.focus())
  } else {
    nextTick(() => placeCaretAtEnd(letterBox))
  }
}

function handleBackspace(index: number, event: KeyboardEvent) {
  event.preventDefault()
  const updated = [...answerLetters.value]
  updated[index] = ''
  answerLetters.value = updated
  errorIndexes.value = errorIndexes.value.filter((item) => item !== index)

  const previousIndex = Math.max(0, index - 1)
  nextTick(() => {
    const previousLetter = letterInputs.value[previousIndex]
    previousLetter?.focus()
    if (previousLetter) placeCaretAtEnd(previousLetter)
  })
}

function fillPastedLetters(index: number, event: ClipboardEvent) {
  const letters = event.clipboardData?.getData('text').replace(/[^a-z]/gi, '').toLowerCase()
  if (!letters) return
  event.preventDefault()
  const updated = [...answerLetters.value]
  Array.from(letters).slice(0, letterSlots.value.length - index).forEach((letter, offset) => { updated[index + offset] = letter })
  answerLetters.value = updated
  errorIndexes.value = []
  const nextIndex = Math.min(index + letters.length, letterSlots.value.length - 1)
  nextTick(() => letterInputs.value[nextIndex]?.focus())
}

function playFailureTone() {
  const AudioContextClass = window.AudioContext ?? (window as typeof window & { webkitAudioContext?: typeof AudioContext }).webkitAudioContext
  if (!AudioContextClass) return

  const context = new AudioContextClass()
  const play = () => {
    const oscillator = context.createOscillator()
    const gain = context.createGain()
    const startAt = context.currentTime
    oscillator.type = 'square'
    oscillator.frequency.setValueAtTime(210, startAt)
    oscillator.frequency.exponentialRampToValueAtTime(130, startAt + 0.18)
    gain.gain.setValueAtTime(0.09, startAt)
    gain.gain.exponentialRampToValueAtTime(0.001, startAt + 0.2)
    oscillator.connect(gain)
    gain.connect(context.destination)
    oscillator.start(startAt)
    oscillator.stop(startAt + 0.2)
    oscillator.addEventListener('ended', () => context.close())
  }
  void context.resume().then(play).catch(() => context.close())
}

function playSuccessTone() {
  const AudioContextClass = window.AudioContext ?? (window as typeof window & { webkitAudioContext?: typeof AudioContext }).webkitAudioContext
  if (!AudioContextClass) return

  const context = new AudioContextClass()
  const play = () => {
    const startAt = context.currentTime
    const firstTone = context.createOscillator()
    const secondTone = context.createOscillator()
    const gain = context.createGain()
    firstTone.type = 'triangle'
    secondTone.type = 'triangle'
    firstTone.frequency.setValueAtTime(523.25, startAt)
    secondTone.frequency.setValueAtTime(659.25, startAt + 0.12)
    gain.gain.setValueAtTime(0.2, startAt)
    gain.gain.exponentialRampToValueAtTime(0.001, startAt + 0.32)
    firstTone.connect(gain)
    secondTone.connect(gain)
    gain.connect(context.destination)
    firstTone.start(startAt)
    firstTone.stop(startAt + 0.14)
    secondTone.start(startAt + 0.12)
    secondTone.stop(startAt + 0.32)
    secondTone.addEventListener('ended', () => context.close())
  }
  if (context.state === 'running') {
    play()
  } else {
    void context.resume().then(play).catch(() => context.close())
  }
}

function queueCurrentWordForRetry() {
  if (!session.value || !currentWord.value || hasQueuedRetry.value) return
  session.value = {
    ...session.value,
    words: [...session.value.words, { ...currentWord.value }],
  }
  hasQueuedRetry.value = true
  localStorage.setItem('wordkiller-dictation-session', JSON.stringify(session.value))
}

function loadStoredMemory() {
  try {
    const storedMemory = localStorage.getItem('wordkiller-memory')
    return storedMemory ? JSON.parse(storedMemory) as Record<string, StoredMemory> : {}
  } catch {
    return {}
  }
}

function recordStudyDay() {
  const today = new Date()
  const date = `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}-${String(today.getDate()).padStart(2, '0')}`
  try {
    const stored = localStorage.getItem('wordkiller-study-days')
    const dates = stored ? JSON.parse(stored) : []
    const studyDates = Array.isArray(dates) ? dates.filter((item): item is string => typeof item === 'string') : []
    if (studyDates.includes(date)) return
    localStorage.setItem('wordkiller-study-days', JSON.stringify([...studyDates, date].sort()))
  } catch {
    localStorage.setItem('wordkiller-study-days', JSON.stringify([date]))
  }
}

function hasMasteredWord(memory: StoredMemory) {
  const history = Array.isArray(memory.dictationHistory) ? memory.dictationHistory : []
  const recentHistory = history.slice(-masteryRequirements.recentAttempts)
  return memory.reviewFailed !== true
    && (Number(memory.reviewCount) || 0) >= masteryRequirements.reviewStages
    && recentHistory.length === masteryRequirements.recentAttempts
    && recentHistory.at(-1) === true
    && recentHistory.filter(Boolean).length >= masteryRequirements.recentCorrect
}

function recordDictationAttempt(isCorrect: boolean) {
  if (!currentWord.value) return
  recordStudyDay()
  const memory = loadStoredMemory()
  const current = memory[currentWord.value.id] ?? {}
  const dictationAttempts = (Number(current.dictationAttempts) || 0) + 1
  const dictationCorrect = (Number(current.dictationCorrect) || 0) + Number(isCorrect)
  const dictationHistory = [
    ...(Array.isArray(current.dictationHistory) ? current.dictationHistory : []),
    isCorrect,
  ].slice(-masteryRequirements.recentAttempts)
  const completedReviewStage = isCorrect
    && session.value?.mode === 'review'
    && current.reviewFailed !== true
  const reviewCount = (Number(current.reviewCount) || 0) + Number(completedReviewStage)
  const updated = {
    ...current,
    reviewCount,
    dictationAttempts,
    dictationCorrect,
    dictationHistory,
    reviewFailed: current.reviewFailed === true || !isCorrect,
  }
  const mastered = hasMasteredWord(updated)
  memory[currentWord.value.id] = { ...updated, mastered, forgotten: mastered ? false : current.forgotten }
  localStorage.setItem('wordkiller-memory', JSON.stringify(memory))
}

function scheduleSessionWordsForReview() {
  if (session.value?.mode !== 'today' && session.value?.mode !== 'review') return

  const memory = loadStoredMemory()

  const scheduledWords = new Set<string>()
  for (const word of session.value.words) {
    if (scheduledWords.has(word.id)) continue
    scheduledWords.add(word.id)

    const current = memory[word.id] ?? {}
    if (hasMasteredWord(current)) {
      memory[word.id] = { ...current, nextReview: undefined, lastReviewFailed: false, reviewFailed: undefined }
      continue
    }
    const reviewCount = Math.max(0, Number(current.reviewCount) || 0)
    const nextReview = new Date()
    const interval = current.reviewFailed
      ? (reviewIntervals[0] ?? 1)
      : (reviewIntervals[Math.min(reviewCount, reviewIntervals.length - 1)] ?? 30)
    nextReview.setDate(nextReview.getDate() + interval)
    memory[word.id] = {
      ...current,
      mastered: false,
      nextReview: nextReview.toISOString(),
      lastReviewFailed: current.reviewFailed === true,
      reviewFailed: undefined,
    }
  }
  localStorage.setItem('wordkiller-memory', JSON.stringify(memory))
}

function finishDictation() {
  scheduleSessionWordsForReview()
  localStorage.removeItem('wordkiller-dictation-session')
  router.push({ name: 'home' })
}

function nextQuestion() {
  const incorrect = letterSlots.value.flatMap((slot, index) => answerLetters.value[index] === slot.letter ? [] : [index])
  if (incorrect.length) {
    errorIndexes.value = incorrect
    recordDictationAttempt(false)
    queueCurrentWordForRetry()
    playFailureTone()
    return
  }

  recordDictationAttempt(true)
  playSuccessTone()
  if (isLastWord.value) {
    finishDictation()
    return
  }
  currentIndex.value += 1
  resetAnswer()
  nextTick(() => letterInputs.value[0]?.focus())
}

resetAnswer()

onMounted(() => nextTick(() => letterInputs.value[0]?.focus()))
</script>

<template>
  <main class="dictation-page">
    <header class="dictation-header"><button @click="router.push({ name: 'home' })">← 返回学习</button><p v-if="session">{{ session.mode === 'review' ? '复习听写' : '今日听写' }}</p></header>
    <section v-if="currentWord" class="dictation-card">
      <p class="eyebrow">DICTATION</p>
      <div class="dictation-progress"><span>第 {{ currentIndex + 1 }} 题</span><b>{{ currentIndex + 1 }} / {{ session?.words.length }}</b></div>
      <p class="meaning">{{ currentWord.meaning || '中文释义暂不可用' }}</p>
      <p class="dictation-prompt" :class="{ 'phonetic-hint': hintLevel === 1, 'spelling-hint': hintLevel === 2 }">{{ dictationPrompt }}</p>
      <button class="hint-button" type="button" @click="showHint">提示</button>
      <div class="letter-answer" :aria-label="`拼写 ${currentWord.word}`">
        <template v-for="(part, wordIndex) in wordParts" :key="`${wordIndex}-${part}`">
          <span
            v-if="/[a-z]/i.test(part)"
            class="letter-box"
            :ref="(element) => setLetterInput(element, letterSlots.findIndex((slot) => slot.index === wordIndex))"
            :class="{ error: errorIndexes.includes(letterSlots.findIndex((slot) => slot.index === wordIndex)) }"
            :aria-invalid="errorIndexes.includes(letterSlots.findIndex((slot) => slot.index === wordIndex))"
            contenteditable="true"
            autocapitalize="none"
            inputmode="text"
            spellcheck="false"
            role="textbox"
            aria-label="输入一个字母"
            @click="restartAnswer"
            @focus="placeCaretAtEnd($event.currentTarget as HTMLElement)"
            @input="updateLetter(letterSlots.findIndex((slot) => slot.index === wordIndex), $event)"
            @keydown.backspace="handleBackspace(letterSlots.findIndex((slot) => slot.index === wordIndex), $event)"
            @keydown.enter.prevent="nextQuestion"
            @paste="fillPastedLetters(letterSlots.findIndex((slot) => slot.index === wordIndex), $event)"
          >{{ answerLetters[letterSlots.findIndex((slot) => slot.index === wordIndex)] }}</span>
          <span v-else class="word-separator" aria-hidden="true">{{ part }}</span>
        </template>
      </div>
      <p v-if="errorIndexes.length" class="feedback">本词会在本轮末位再次出现，点击任意字母格从头重新拼写。</p>
      <div class="dictation-actions"><button @click="nextQuestion">{{ isLastWord ? '完成听写' : '下一题 →' }}</button></div>
    </section>
    <section v-else class="empty-session"><h1>没有可听写的词条</h1><button @click="router.push({ name: 'home' })">返回学习</button></section>
  </main>
</template>

<style scoped>
.dictation-page { min-height: 100vh; padding: 28px 24px 60px; background: #f5f6f0; color: #213429; }
.dictation-header { width: min(700px, 100%); display: flex; justify-content: space-between; align-items: center; margin: 0 auto; }.dictation-header button { padding: 7px 0; border: 0; color: #436247; background: transparent; font-size: 12px; font-weight: 700; }.dictation-header p { margin: 0; color: #7a887b; font: 11px 'Noto Sans SC', sans-serif; }
.dictation-card, .empty-session { width: min(540px, 100%); margin: 42px auto 0; padding: 30px clamp(22px, 5vw, 44px); border: 1px solid #d8ddd2; border-radius: 7px; background: #fff; text-align: center; }.eyebrow { margin: 0; color: #879188; font: 500 10px 'Noto Sans SC', sans-serif; letter-spacing: .8px; }.dictation-progress { display: flex; justify-content: space-between; margin-top: 14px; color: #68766a; font-size: 12px; }.dictation-progress b { color: #31563c; font-weight: 700; }.meaning { margin: 44px 0 8px; color: #263d2b; font: 600 26px 'Noto Sans SC', sans-serif; line-height: 1.45; }.dictation-prompt { margin: 0; color: #657568; font-size: 13px; }.dictation-prompt.phonetic-hint { color: #52705a; font: 500 14px 'DM Mono', monospace; }.dictation-prompt.spelling-hint { color: #9a6a28; font: 600 18px 'DM Mono', monospace; letter-spacing: 0; }.hint-button { margin-top: 14px; padding: 5px 12px; border: 1px solid #b8c7b5; border-radius: 4px; color: #426e4a; background: #f5f8f2; font-size: 12px; cursor: pointer; }.hint-button:hover { border-color: #739274; background: #edf3e9; }.letter-answer { display: flex; flex-wrap: wrap; justify-content: center; align-items: flex-end; gap: 7px; margin-top: 24px; }.letter-box { box-sizing: border-box; display: inline-block; width: 34px; height: 42px; padding: 0; border: 0; border-bottom: 2px solid #9daf9c; border-radius: 0; outline: none; color: #203528; background: transparent; font-size: 20px; font-weight: 600; line-height: 40px; text-align: center; text-transform: lowercase; white-space: nowrap; }.letter-box:focus { border-bottom-color: #527c56; box-shadow: 0 2px 0 #527c56; }.letter-box.error { border-bottom-color: #c9554c; color: #b54038; background: #fff1ef; box-shadow: 0 2px 0 #c9554c; }.word-separator { width: 10px; color: #718173; font-size: 18px; line-height: 42px; }.feedback { margin: 14px 0 0; color: #a34840; font-size: 12px; }.dictation-actions { margin-top: 26px; }.dictation-actions button, .empty-session button { padding: 9px 16px; border: 1px solid #426e4a; border-radius: 4px; color: #fff; background: #426e4a; font-size: 12px; font-weight: 700; }.empty-session h1 { margin: 0; font: 600 22px 'Noto Sans SC', sans-serif; }.empty-session button { margin-top: 20px; }
@media (max-width: 620px) { .dictation-page { padding: 18px 16px 40px; }.dictation-card { margin-top: 28px; }.meaning { margin-top: 34px; font-size: 23px; }.letter-answer { gap: 5px; }.letter-box { width: 30px; height: 38px; font-size: 18px; }.word-separator { line-height: 38px; } }
</style>

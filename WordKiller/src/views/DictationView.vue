<script setup lang="ts">
import { computed, nextTick, onMounted, onUnmounted, ref } from 'vue'
import { useRouter } from 'vue-router'

type DictationWord = { id: string; word: string; meaning?: string; partOfSpeech?: string; phoneticUk?: string; phoneticUs?: string }
type DictationSession = { mode: 'today' | 'review' | 'custom'; words: DictationWord[] }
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
const answerText = ref('')
const answerInput = ref<HTMLTextAreaElement | null>(null)
const hasAnswerError = ref(false)
const hasQueuedRetry = ref(false)
const hintLevel = ref(0)
const isCompleted = ref(false)
const completedQuestionCount = ref(0)
let pronunciationTimer: number | undefined

const currentWord = computed(() => session.value?.words[currentIndex.value] ?? null)
const isLastWord = computed(() => !session.value || currentIndex.value === session.value.words.length - 1)
const dictationPrompt = computed(() => {
  if (hintLevel.value === 1) return currentWord.value?.phoneticUk || currentWord.value?.phoneticUs || '暂无音标'
  if (hintLevel.value === 2) return currentWord.value?.word ?? ''
  return '根据中文释义拼写英文单词'
})

function resetAnswer() {
  answerText.value = ''
  hasAnswerError.value = false
  hasQueuedRetry.value = false
  hintLevel.value = 0
}

function focusAnswer() {
  nextTick(() => answerInput.value?.focus({ preventScroll: true }))
}

function playPronunciation(word?: string) {
  if (!word || !('speechSynthesis' in window)) return
  window.speechSynthesis.cancel()
  const utterance = new SpeechSynthesisUtterance(word)
  utterance.lang = 'en-GB'
  utterance.rate = 0.78
  const voice = window.speechSynthesis.getVoices().find((item) => item.lang.toLowerCase().startsWith('en-gb'))
    ?? window.speechSynthesis.getVoices().find((item) => item.lang.toLowerCase().startsWith('en'))
  if (voice) utterance.voice = voice
  window.speechSynthesis.speak(utterance)
}

function scheduleCurrentPronunciation(delay = 0) {
  if (pronunciationTimer) window.clearTimeout(pronunciationTimer)
  pronunciationTimer = window.setTimeout(() => {
    pronunciationTimer = undefined
    playPronunciation(currentWord.value?.word)
  }, delay)
}

function restartAnswer() {
  if (!hasAnswerError.value) return
  answerText.value = ''
  hasAnswerError.value = false
}

function showHint() {
  const revealsSpelling = hintLevel.value === 1
  hintLevel.value = Math.min(hintLevel.value + 1, 2)
  if (revealsSpelling) {
    recordDictationAttempt(false)
    queueCurrentWordForRetry()
  }
}

function handleAnswerInput(event: Event) {
  const input = event.currentTarget as HTMLTextAreaElement
  if (hasAnswerError.value) {
    answerText.value = input.value.slice(-1)
    input.value = answerText.value
    hasAnswerError.value = false
  }
}

function handleAnswerBeforeInput(event: InputEvent) {
  if (!hasAnswerError.value || event.inputType !== 'deleteContentBackward') return
  event.preventDefault()
  answerText.value = ''
  hasAnswerError.value = false
}

function handleAnswerBackspace(event: KeyboardEvent) {
  if (!hasAnswerError.value) return
  event.preventDefault()
  answerText.value = ''
  hasAnswerError.value = false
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
  completedQuestionCount.value = session.value?.words.length ?? 0
  localStorage.removeItem('wordkiller-dictation-session')
  isCompleted.value = true
}

function nextQuestion() {
  if (answerText.value !== currentWord.value?.word) {
    hasAnswerError.value = true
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
  nextTick(() => {
    focusAnswer()
    scheduleCurrentPronunciation(420)
  })
}

resetAnswer()

onMounted(() => nextTick(() => {
  focusAnswer()
  scheduleCurrentPronunciation(250)
}))

onUnmounted(() => {
  if (pronunciationTimer) window.clearTimeout(pronunciationTimer)
  if ('speechSynthesis' in window) window.speechSynthesis.cancel()
})
</script>

<template>
  <main class="dictation-page">
    <header class="dictation-header"><button @click="router.push({ name: 'home' })">← 返回学习</button>
      <p v-if="session">{{ session.mode === 'review' ? '复习听写' : session.mode === 'custom' ? '专项听写' : '今日听写' }}</p>
    </header>
    <section v-if="isCompleted" class="completion-card" role="status" aria-live="polite">
      <div class="completion-check" aria-hidden="true">✓</div>
      <p class="eyebrow">COMPLETED</p>
      <h1>听写成功完成</h1>
      <p>本轮已完成 {{ completedQuestionCount }} 道听写题，听写结果已计入单词掌握情况。</p>
      <button type="button" @click="router.push({ name: 'home' })">下一步：返回学习首页 →</button>
    </section>
    <section v-else-if="currentWord" class="dictation-card">
      <p class="eyebrow">DICTATION</p>
      <div class="dictation-progress"><span>第 {{ currentIndex + 1 }} 题</span><b>{{ currentIndex + 1 }} / {{
        session?.words.length }}</b></div>
      <p class="meaning">{{ currentWord.meaning || '中文释义暂不可用' }}<span v-if="currentWord.partOfSpeech" class="meaning-part-of-speech">（{{ currentWord.partOfSpeech }}）</span></p>
      <p class="dictation-prompt" :class="{ 'phonetic-hint': hintLevel === 1, 'spelling-hint': hintLevel === 2 }">{{
        dictationPrompt }}</p>
      <button class="hint-button" type="button" @click="showHint">提示</button>
      <textarea ref="answerInput" v-model="answerText" class="word-answer-input" rows="1" lang="en"
        name="dictation-answer" autocapitalize="none" autocorrect="off" autocomplete="off" inputmode="text"
        enterkeyhint="next" spellcheck="false" :aria-invalid="hasAnswerError" aria-label="输入完整英文单词"
        :class="{ error: hasAnswerError }" @click="restartAnswer" @beforeinput="handleAnswerBeforeInput"
        @input="handleAnswerInput" @keydown.backspace="handleAnswerBackspace"
        @keydown.enter.prevent="nextQuestion"></textarea>
      <p v-if="hasAnswerError" class="feedback">拼写不正确，请点击输入框后重新拼写完整单词。</p>
      <div class="dictation-actions"><button @click="nextQuestion">{{ isLastWord ? '完成听写' : '下一题 →' }}</button></div>
    </section>
    <section v-else class="empty-session">
      <h1>没有可听写的词条</h1><button @click="router.push({ name: 'home' })">返回学习</button>
    </section>
  </main>
</template>

<style scoped>
.dictation-page {
  min-height: 100vh;
  padding: 28px 24px 60px;
  background: #f5f6f0;
  color: #213429;
}

.dictation-header {
  width: min(700px, 100%);
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin: 0 auto;
}

.dictation-header button {
  padding: 7px 0;
  border: 0;
  color: #436247;
  background: transparent;
  font-size: 12px;
  font-weight: 700;
}

.dictation-header p {
  margin: 0;
  color: #7a887b;
  font: 11px 'Noto Sans SC', sans-serif;
}

.dictation-card,
.completion-card,
.empty-session {
  width: min(540px, 100%);
  margin: 42px auto 0;
  padding: 30px clamp(22px, 5vw, 44px);
  border: 1px solid #d8ddd2;
  border-radius: 7px;
  background: #fff;
  text-align: center;
}

.completion-card {
  width: min(480px, 100%);
  padding-top: 42px;
  padding-bottom: 42px;
}

.completion-check {
  display: grid;
  place-items: center;
  width: 66px;
  height: 66px;
  margin: 0 auto 20px;
  border-radius: 50%;
  color: #fff;
  background: #4f7d57;
  box-shadow: 0 8px 20px rgba(58, 100, 67, .2);
  font: 700 34px/1 'Noto Sans SC', sans-serif;
}

.completion-card h1 {
  margin: 10px 0 0;
  color: #263d2b;
  font: 700 27px/1.35 'Noto Sans SC', sans-serif;
}

.completion-card>p:not(.eyebrow) {
  max-width: 340px;
  margin: 16px auto 0;
  color: #68766a;
  font-size: 13px;
  line-height: 1.7;
}

.completion-card button {
  margin-top: 28px;
  padding: 10px 20px;
  border: 1px solid #426e4a;
  border-radius: 5px;
  color: #fff;
  background: #426e4a;
  font-size: 13px;
  font-weight: 700;
}

.eyebrow {
  margin: 0;
  color: #879188;
  font: 500 10px 'Noto Sans SC', sans-serif;
  letter-spacing: .8px;
}

.dictation-progress {
  display: flex;
  justify-content: space-between;
  margin-top: 14px;
  color: #68766a;
  font-size: 12px;
}

.dictation-progress b {
  color: #31563c;
  font-weight: 700;
}

.meaning {
  margin: 44px 0 8px;
  color: #263d2b;
  font: 600 26px 'Noto Sans SC', sans-serif;
  line-height: 1.45;
}

.meaning-part-of-speech {
  margin-left: 8px;
  color: #68766a;
  font-size: .58em;
  font-weight: 600;
  white-space: nowrap;
}

.dictation-prompt {
  margin: 0;
  color: #657568;
  font-size: 13px;
}

.dictation-prompt.phonetic-hint {
  color: #52705a;
  font: 500 14px 'DM Mono', monospace;
}

.dictation-prompt.spelling-hint {
  color: #9a6a28;
  font: 600 18px 'DM Mono', monospace;
  letter-spacing: 0;
}

.hint-button {
  margin-top: 14px;
  padding: 5px 12px;
  border: 1px solid #b8c7b5;
  border-radius: 4px;
  color: #426e4a;
  background: #f5f8f2;
  font-size: 12px;
  cursor: pointer;
}

.hint-button:hover {
  border-color: #739274;
  background: #edf3e9;
}

.word-answer-input {
  display: block;
  width: 100%;
  min-height: 58px;
  margin: 24px auto 0;
  padding: 10px 14px;
  box-sizing: border-box;
  border: 0;
  border-bottom: 2px solid #9daf9c;
  border-radius: 0;
  outline: 0;
  color: #203528;
  background: transparent;
  font: 600 26px/1.4 'DM Mono', 'SFMono-Regular', monospace;
  letter-spacing: .04em;
  text-align: center;
  resize: none;
  overflow: hidden;
  -webkit-appearance: none;
}

.word-answer-input:focus {
  border-bottom-color: #527c56;
  box-shadow: 0 2px 0 #527c56;
}

.word-answer-input.error {
  border-bottom-color: #c9554c;
  color: #b54038;
  background: #fff1ef;
  box-shadow: 0 2px 0 #c9554c;
}

.feedback {
  margin: 14px 0 0;
  color: #a34840;
  font-size: 12px;
}

.dictation-actions {
  margin-top: 26px;
}

.dictation-actions button,
.empty-session button {
  padding: 9px 16px;
  border: 1px solid #426e4a;
  border-radius: 4px;
  color: #fff;
  background: #426e4a;
  font-size: 12px;
  font-weight: 700;
}

.empty-session h1 {
  margin: 0;
  font: 600 22px 'Noto Sans SC', sans-serif;
}

.empty-session button {
  margin-top: 20px;
}

@media (max-width: 620px) {
  .dictation-page {
    padding: 18px 16px 40px;
  }

  .dictation-card {
    margin-top: 28px;
  }

  .meaning {
    margin-top: 34px;
    font-size: 23px;
  }

}
</style>

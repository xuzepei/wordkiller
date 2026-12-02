<script setup lang="ts">
import { computed, nextTick, onMounted, onUnmounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import {
  distributePastedTextToBlanks,
  normalizeDictationText,
  parseDictationSpec,
  sanitizeTypingValue,
} from '@/utils/dictation'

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
const blankAnswers = ref<string[]>([])
const blankErrors = ref<boolean[]>([])
const blankInputs = ref<Array<HTMLInputElement | null>>([])
const hasAnswerError = ref(false)
const hasQueuedRetry = ref(false)
const hintLevel = ref(0)
const isCompleted = ref(false)
const completedQuestionCount = ref(0)
const skippedQuestionCount = ref(0)
let pronunciationTimer: number | undefined

const currentWord = computed(() => session.value?.words[currentIndex.value] ?? null)
const dictationSpec = computed(() => (currentWord.value ? parseDictationSpec(currentWord.value.word) : null))
const isLastWord = computed(() => !session.value || currentIndex.value === session.value.words.length - 1)
const dictationPrompt = computed(() => {
  if (hintLevel.value === 1) return currentWord.value?.phoneticUk || currentWord.value?.phoneticUs || '暂无音标'
  if (hintLevel.value === 2) return currentWord.value?.word ?? ''
  if (dictationSpec.value?.mode === 'cloze') return '请补全短语中的关键单词（占位词无需填写）'
  return '根据中文释义拼写英文单词'
})

function setBlankInputRef(el: unknown, index: number) {
  blankInputs.value[index] = el instanceof HTMLInputElement ? el : null
}

function resetAnswer() {
  answerText.value = ''
  const blankCount = dictationSpec.value?.mode === 'cloze' ? dictationSpec.value.blanks.length : 0
  blankAnswers.value = Array.from({ length: blankCount }, () => '')
  blankErrors.value = Array.from({ length: blankCount }, () => false)
  blankInputs.value = []
  hasAnswerError.value = false
  hasQueuedRetry.value = false
  hintLevel.value = 0
}

function focusBlank(index: number) {
  nextTick(() => blankInputs.value[index]?.focus({ preventScroll: true }))
}

function focusAnswer() {
  nextTick(() => {
    if (dictationSpec.value?.mode === 'cloze') {
      blankInputs.value[0]?.focus({ preventScroll: true })
    } else {
      answerInput.value?.focus({ preventScroll: true })
    }
  })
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
    playPronunciation(dictationSpec.value?.speechText ?? currentWord.value?.word)
  }, delay)
}

function restartAnswer() {
  if (!hasAnswerError.value) return
  answerText.value = ''
  hasAnswerError.value = false
}

function restartBlankAnswer(index: number) {
  if (!blankErrors.value[index]) return
  blankAnswers.value[index] = ''
  blankErrors.value[index] = false
  hasAnswerError.value = blankErrors.value.some(Boolean)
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
  const inputEvent = event as InputEvent
  if (hasAnswerError.value) {
    const nextValue = inputEvent.isComposing ? input.value.slice(-1) : sanitizeTypingValue(input.value.slice(-1))
    answerText.value = nextValue
    input.value = nextValue
    hasAnswerError.value = false
    return
  }
  if (inputEvent.isComposing) return
  const sanitized = sanitizeTypingValue(input.value)
  if (sanitized !== input.value) {
    answerText.value = sanitized
    input.value = sanitized
  }
}

function handleAnswerCompositionEnd(event: CompositionEvent) {
  const input = event.currentTarget as HTMLTextAreaElement
  const sanitized = sanitizeTypingValue(input.value)
  if (sanitized !== input.value) {
    answerText.value = sanitized
    input.value = sanitized
  }
}

function applyBlankValue(index: number, rawValue: string) {
  const spec = dictationSpec.value
  if (spec?.mode !== 'cloze') return

  const distributed = index === 0 ? distributePastedTextToBlanks(rawValue, spec.blanks) : null
  if (distributed) {
    blankAnswers.value = distributed
    blankErrors.value = distributed.map(() => false)
    hasAnswerError.value = false
    const nextEmpty = distributed.findIndex((val) => !val)
    focusBlank(nextEmpty >= 0 ? nextEmpty : spec.blanks.length - 1)
    return
  }

  const hadTrailingSpace = /\s$/.test(rawValue)
  const normalized = normalizeDictationText(rawValue)
  blankAnswers.value[index] = normalized
  const input = blankInputs.value[index]
  if (input && input.value !== normalized) input.value = normalized
  blankErrors.value[index] = false
  hasAnswerError.value = blankErrors.value.some(Boolean)

  if (hadTrailingSpace && normalized && index < spec.blanks.length - 1) {
    focusBlank(index + 1)
  }
}

function handleBlankInput(index: number, event: Event) {
  const input = event.currentTarget as HTMLInputElement
  const inputEvent = event as InputEvent
  if (blankErrors.value[index]) {
    const nextChar = inputEvent.isComposing ? input.value.slice(-1) : normalizeDictationText(input.value.slice(-1))
    blankAnswers.value[index] = nextChar
    input.value = nextChar
    blankErrors.value[index] = false
    hasAnswerError.value = blankErrors.value.some(Boolean)
    return
  }
  if (inputEvent.isComposing) return
  applyBlankValue(index, input.value)
}

function handleBlankCompositionEnd(index: number, event: CompositionEvent) {
  const input = event.currentTarget as HTMLInputElement
  applyBlankValue(index, input.value)
}

function handleBlankSpace(index: number) {
  const spec = dictationSpec.value
  if (spec?.mode !== 'cloze') return
  if ((blankAnswers.value[index] ?? '').trim() && index < spec.blanks.length - 1) {
    focusBlank(index + 1)
  }
}

function handleBlankEnter(index: number) {
  const spec = dictationSpec.value
  if (spec?.mode !== 'cloze') {
    nextQuestion()
    return
  }
  const allFilled = blankAnswers.value.every((val) => normalizeDictationText(val).length > 0)
  if (!allFilled && index < spec.blanks.length - 1 && normalizeDictationText(blankAnswers.value[index] ?? '').length > 0) {
    focusBlank(index + 1)
    return
  }
  nextQuestion()
}

function handleBlankBackspace(index: number, event: KeyboardEvent) {
  if (blankErrors.value[index]) {
    event.preventDefault()
    restartBlankAnswer(index)
    return
  }
  if (!(blankAnswers.value[index] ?? '') && index > 0) {
    event.preventDefault()
    focusBlank(index - 1)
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
  if (pronunciationTimer) {
    window.clearTimeout(pronunciationTimer)
    pronunciationTimer = undefined
  }
  if ('speechSynthesis' in window) window.speechSynthesis.cancel()
  scheduleSessionWordsForReview()
  completedQuestionCount.value = session.value?.words.length ?? 0
  localStorage.removeItem('wordkiller-dictation-session')
  isCompleted.value = true
}

function advanceToNextQuestion() {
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

function skipQuestion() {
  if (!currentWord.value) return
  skippedQuestionCount.value += 1
  advanceToNextQuestion()
}

function nextQuestion() {
  const spec = dictationSpec.value
  if (!spec || !currentWord.value) return

  if (spec.mode === 'cloze') {
    const normalizedBlanks = spec.blanks.map((_, i) => normalizeDictationText(blankAnswers.value[i] ?? ''))
    blankAnswers.value = normalizedBlanks
    const errors = spec.blanks.map((blank, i) => !blank.answers.includes(normalizedBlanks[i] ?? ''))
    if (errors.some(Boolean)) {
      blankErrors.value = errors
      hasAnswerError.value = true
      recordDictationAttempt(false)
      queueCurrentWordForRetry()
      playFailureTone()
      const firstError = errors.findIndex(Boolean)
      if (firstError >= 0) focusBlank(firstError)
      return
    }
    recordDictationAttempt(true)
    playSuccessTone()
    advanceToNextQuestion()
    return
  }

  const normalizedAnswer = normalizeDictationText(answerText.value)
  answerText.value = normalizedAnswer
  if (answerInput.value && answerInput.value.value !== normalizedAnswer) {
    answerInput.value.value = normalizedAnswer
  }
  if (!spec.acceptedAnswers.includes(normalizedAnswer)) {
    hasAnswerError.value = true
    recordDictationAttempt(false)
    queueCurrentWordForRetry()
    playFailureTone()
    return
  }

  recordDictationAttempt(true)
  playSuccessTone()
  advanceToNextQuestion()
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
      <p>本轮已完成 {{ completedQuestionCount - skippedQuestionCount }} 道听写题<template
          v-if="skippedQuestionCount > 0">（已跳过 {{ skippedQuestionCount }} 题）</template>，听写结果已计入单词掌握情况。</p>
      <button type="button" @click="router.push({ name: 'home' })">下一步：返回学习首页 →</button>
    </section>
    <section v-else-if="currentWord" class="dictation-card">
      <div class="dictation-card-top">
        <p class="eyebrow">DICTATION</p>
        <button class="skip-button" type="button" @click="skipQuestion">跳过</button>
      </div>
      <div class="dictation-progress"><span>第 {{ currentIndex + 1 }} 题</span><b>{{ currentIndex + 1 }} / {{
        session?.words.length }}</b></div>
      <p class="meaning">{{ currentWord.meaning || '中文释义暂不可用' }}<span v-if="currentWord.partOfSpeech" class="meaning-part-of-speech">（{{ currentWord.partOfSpeech }}）</span></p>
      <p class="dictation-prompt" :class="{ 'phonetic-hint': hintLevel === 1, 'spelling-hint': hintLevel === 2 }">{{
        dictationPrompt }}</p>
      <button class="hint-button" type="button" @click="showHint">提示</button>
      <div v-if="dictationSpec?.mode === 'cloze'" class="cloze-answer-row" role="group" aria-label="补全短语中的关键单词">
        <template v-for="(segment, segIndex) in dictationSpec.segments" :key="segIndex">
          <span v-if="segment.type === 'text'" class="cloze-placeholder">{{ segment.label }}</span>
          <span v-else class="cloze-blank-wrap">
            <span v-if="segment.prefix" class="cloze-affix">{{ segment.prefix }}</span>
            <input :ref="(el) => setBlankInputRef(el, segment.index)" v-model="blankAnswers[segment.index]" type="text"
              class="cloze-blank-input" :class="{ error: blankErrors[segment.index] }"
              :style="{ width: `${Math.max(5, Math.max(...segment.answers.map((a) => a.length)) + 2)}ch` }"
              lang="en" autocapitalize="none" autocorrect="off" autocomplete="off" inputmode="text"
              :enterkeyhint="segment.index === dictationSpec.blanks.length - 1 ? 'done' : 'next'"
              spellcheck="false" :aria-invalid="blankErrors[segment.index]" :aria-label="`第 ${segment.index + 1} 个空`"
              @click="restartBlankAnswer(segment.index)" @input="handleBlankInput(segment.index, $event)"
              @compositionend="handleBlankCompositionEnd(segment.index, $event)"
              @keydown.space.prevent="handleBlankSpace(segment.index)"
              @keydown.backspace="handleBlankBackspace(segment.index, $event)"
              @keydown.enter.prevent="handleBlankEnter(segment.index)" />
            <span v-if="segment.suffix" class="cloze-affix">{{ segment.suffix }}</span>
          </span>
        </template>
      </div>
      <textarea v-else ref="answerInput" v-model="answerText" class="word-answer-input" rows="1" lang="en"
        name="dictation-answer" autocapitalize="none" autocorrect="off" autocomplete="off" inputmode="text"
        enterkeyhint="next" spellcheck="false" :aria-invalid="hasAnswerError" aria-label="输入完整英文单词"
        :class="{ error: hasAnswerError }" @click="restartAnswer" @beforeinput="handleAnswerBeforeInput"
        @input="handleAnswerInput" @compositionend="handleAnswerCompositionEnd"
        @keydown.backspace="handleAnswerBackspace" @keydown.enter.prevent="nextQuestion"></textarea>
      <p v-if="hasAnswerError" class="feedback">{{ dictationSpec?.mode === 'cloze' ?
        '拼写不正确，请点击标红空格后重新填写。' : '拼写不正确，请点击输入框后重新拼写完整单词。' }}</p>
      <div class="dictation-actions"><button type="button" @click="nextQuestion">{{ isLastWord ? '完成听写' : '下一题 →' }}</button></div>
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

.dictation-card-top {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
}

.dictation-card-top .eyebrow {
  grid-column: 2;
}

.skip-button {
  grid-column: 3;
  justify-self: end;
  padding: 5px 8px;
  border: 1px solid #c8d4c7;
  border-radius: 4px;
  color: #4d624f;
  background: #fff;
  font-size: 11px;
}

.skip-button:hover {
  border-color: #8eb691;
  color: #245f33;
  background: #edf6eb;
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

.cloze-answer-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  align-items: baseline;
  gap: 10px 8px;
  margin: 26px auto 0;
  padding: 6px 4px;
}

.cloze-placeholder,
.cloze-affix {
  color: #7c8a7e;
  font: 500 20px/1.4 'DM Mono', 'SFMono-Regular', monospace;
  user-select: none;
}

.cloze-blank-wrap {
  display: inline-flex;
  align-items: baseline;
  gap: 2px;
}

.cloze-blank-input {
  min-width: 68px;
  max-width: 100%;
  padding: 6px 6px;
  box-sizing: border-box;
  border: 0;
  border-bottom: 2px solid #9daf9c;
  border-radius: 0;
  outline: 0;
  color: #203528;
  background: transparent;
  font: 600 22px/1.35 'DM Mono', 'SFMono-Regular', monospace;
  text-align: center;
  -webkit-appearance: none;
}

.cloze-blank-input:focus {
  border-bottom-color: #527c56;
  box-shadow: 0 2px 0 #527c56;
}

.cloze-blank-input.error {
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

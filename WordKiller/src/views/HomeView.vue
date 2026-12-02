<script setup lang="ts">
import { computed, nextTick, onMounted, onUnmounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'

type Word = {
  id: string
  bookId?: string
  bookTitle?: string
  unitKey?: string
  unit: string
  word: string
  phoneticUk?: string
  phoneticUs?: string
  partOfSpeech?: string
  meaning: string
  difficulty?: number
  mustMaster?: boolean
  reviewSources?: string[]
  partsOfSpeech: PartOfSpeech[]
  phrases?: Phrase[]
  keySentences?: KeySentence[]
  examForms?: ExamForm[]
  wordFamily?: string
  recommended?: string
  mnemonic?: string
  usageNotes?: string[]
}

type Phrase = { phrase: string; meaning: string; mustMaster?: boolean; example?: { en: string; zh: string } }
type KeySentence = { en: string; zh: string; section?: string; mustMaster?: boolean }
type ExamFormExample = { word?: string; en: string; zh: string }
type ExamForm = { form: string; label: string; mustMaster?: boolean; examples?: ExamFormExample[] }
type Example = { en: string; zh: string }
type PartOfSpeech = {
  label: string
  type?: string
  senses: Sense[]
  countability?: string
  grammar?: string
  forms?: string
  comparative?: string
  superlative?: string
  antonyms?: string[]
  notes?: string[]
}
type Sense = { en: string; zh: string; example?: Example }
type VocabularyEntry = {
  term: string
  ipa_uk?: string
  ipa_us?: string
  priority?: number
  must_master?: boolean
  review_sources?: string[]
  parts_of_speech?: Array<{
    label?: string
    type?: string
    senses?: Sense[]
    countability?: string
    verb_type?: string
    forms?: { text?: string; base?: string; past?: string; past_participle?: string; note?: string }
    comparative?: string
    superlative?: string
    antonyms?: string[]
    notes?: string[]
  }>
  phrases?: Array<{ text?: string; zh?: string; must_master?: boolean; example?: Example }>
  key_sentences?: Array<{ en?: string; zh?: string; section?: string; must_master?: boolean }>
  exam_forms?: Array<{ form?: string; label?: string; must_master?: boolean; examples?: ExamFormExample[] }>
  confusions?: string[]
  usage_notes?: string[]
  word_family?: { stem?: string; related?: string[]; memory_tip?: string; recommended?: string }
}
type VocabularyDocument = {
  edition?: string
  grade?: number | string
  semester?: string
  units?: Array<{ id?: string | number; title?: string; entries?: VocabularyEntry[] }>
}
type VocabularySource = { id: string; file: string; title?: string }
type CatalogUnit = { key: string; title: string; count: number }
type CatalogBook = { id: string; title: string; units: CatalogUnit[] }

type Memory = {
  count: number
  studyCount?: number
  reviewCount?: number
  dictationAttempts?: number
  dictationCorrect?: number
  dictationHistory?: boolean[]
  dictationRequired?: boolean
  mastered: boolean
  forgotten: boolean
  favorite: boolean
  nextReview?: string
  lastStudyDate?: string
  lastReviewDate?: string
  reviewFailed?: boolean
  lastReviewFailed?: boolean
}

type StudyMode = 'today' | 'review' | 'library' | 'favorites'
type ReviewPlanDay = { date: string; words: Word[] }

const irregularComparisonWords = [
  'better',
  'best',
  'worse',
  'worst',
  'farther',
  'farthest',
  'further',
  'furthest',
  'less',
  'least',
  'more',
  'most',
]

const fallbackWords: Word[] = [
  { id: 'sample-ability', unit: '示例', word: 'ability', phoneticUk: '/əˈbɪləti/', meaning: '能力；才能', partsOfSpeech: [{ label: '名词 noun', senses: [{ en: 'the power or skill needed to do something', zh: '能力；才能', example: { en: 'Practice improves your ability to communicate.', zh: '练习能提升你的沟通能力。' } }] }] },
]

const intervals = [1, 2, 4, 7, 15, 30]
const dailyReviewLimit = 20
const dailyGoalOptions = [3, 5, 10, 15, 20, 30] as const
const defaultDailyGoal = import.meta.env.DEV ? 3 : 10
const isDebug = import.meta.env.DEV
const vocabularySources: VocabularySource[] = [
  { id: 'pep8-up', file: 'data/vocabulary.json' },
]
const words = ref<Word[]>(fallbackWords)
const query = ref('')
const selectedUnit = ref('全部')
const studyMode = ref<StudyMode>('today')
const currentIndex = ref(0)
const dailyGoal = ref(defaultDailyGoal)
const memory = ref<Record<string, Memory>>({})
const studyDates = ref<string[]>([])
const todayQueueDate = ref('')
const todayQueueIds = ref<string[]>([])
const todayQueueComplete = ref(false)
const continuedReviewIds = ref<string[]>([])
const vocabularyStatus = ref('正在读取词表…')
const isSidebarOpen = ref(false)
const dictationPickerOpen = ref(false)
const selectedDictationUnit = ref('全部')
const onlyMustMasterDictation = ref(false)
const onlyMustMasterBrowse = ref(false)
const expandedBooks = ref<Record<string, boolean>>({})
const reviewPlanDay = ref(toReviewDateKey(new Date()))
const router = useRouter()
let reviewPlanTimer: number | undefined
let isResettingLocalData = false

function formatGrade(grade?: number | string) {
  const labels: Record<string, string> = { '1': '一', '2': '二', '3': '三', '4': '四', '5': '五', '6': '六', '7': '七', '8': '八', '9': '九' }
  return labels[String(grade)] ?? String(grade ?? '')
}

function getBookTitle(vocabulary: VocabularyDocument, source: VocabularySource) {
  if (source.title) return source.title
  const grade = vocabulary.grade ? `${formatGrade(vocabulary.grade)}年级` : ''
  return [vocabulary.edition, grade, vocabulary.semester].filter(Boolean).join('') || source.id
}

function formatVerbForms(forms?: NonNullable<VocabularyEntry['parts_of_speech']>[number]['forms']) {
  if (!forms) return undefined
  if (forms.text) return forms.text
  const main = [forms.base, forms.past, forms.past_participle].filter(Boolean).join(' — ')
  const formatted = main + (forms.note ? `，${forms.note}` : '')
  return formatted || undefined
}

function stripInlineCodeTicks(text: string) {
  return text.replace(/`([^`]+)`/g, '$1')
}

function mapVocabularyDocument(vocabulary: VocabularyDocument, source: VocabularySource): Word[] {
  const bookTitle = getBookTitle(vocabulary, source)
  return (vocabulary.units ?? []).flatMap((unit) => (unit.entries ?? []).map((entry, index) => {
    const partsOfSpeech = (entry.parts_of_speech ?? []).map((part): PartOfSpeech => ({
      label: part.label || '词义释义',
      type: part.type,
      senses: part.senses ?? [],
      countability: part.countability,
      grammar: part.verb_type,
      forms: formatVerbForms(part.forms),
      comparative: part.comparative,
      superlative: part.superlative,
      antonyms: part.antonyms,
      notes: part.notes,
    }))
    const wordFamily = [entry.word_family?.stem, ...(entry.word_family?.related ?? [])].filter(Boolean).join('；')
    const legacyId = `${unit.id ?? unit.title ?? 'unit'}-${index}-${entry.term}`
    const usageNotes = [
      ...partsOfSpeech.flatMap((part) => part.notes ?? []),
      ...(entry.confusions ?? []).map(stripInlineCodeTicks),
      ...(entry.usage_notes ?? []).map(stripInlineCodeTicks),
    ]
    return {
      id: source.id === 'pep8-up' ? legacyId : `${source.id}-${legacyId}`,
      bookId: source.id,
      bookTitle,
      unitKey: `${source.id}::${unit.title || `Unit ${unit.id ?? ''}`.trim()}`,
      unit: unit.title || `Unit ${unit.id ?? ''}`.trim(),
      word: entry.term,
      phoneticUk: entry.ipa_uk,
      phoneticUs: entry.ipa_us,
      difficulty: entry.priority,
      mustMaster: entry.must_master === true,
      reviewSources: entry.review_sources,
      partOfSpeech: formatPartOfSpeech(partsOfSpeech),
      meaning: partsOfSpeech.flatMap((part) => part.senses.map((sense) => sense.zh)).filter(Boolean).join('；'),
      partsOfSpeech,
      phrases: (entry.phrases ?? [])
        .filter((phrase) => phrase.text && phrase.zh)
        .map((phrase) => ({
          phrase: phrase.text!,
          meaning: phrase.zh!,
          mustMaster: phrase.must_master === true,
          example: phrase.example,
        })),
      keySentences: (entry.key_sentences ?? [])
        .filter((sentence): sentence is { en: string; zh: string; section?: string; must_master?: boolean } => Boolean(sentence.en && sentence.zh))
        .map((sentence) => ({
          en: sentence.en,
          zh: sentence.zh,
          section: sentence.section,
          mustMaster: sentence.must_master === true,
        })),
      examForms: (entry.exam_forms ?? [])
        .filter((item): item is { form: string; label?: string; must_master?: boolean; examples?: ExamFormExample[] } => Boolean(item.form))
        .map((item) => ({
          form: item.form,
          label: item.label || '常考变形',
          mustMaster: item.must_master === true,
          examples: (item.examples ?? []).filter((ex) => Boolean(ex.en && ex.zh)),
        })),
      wordFamily,
      recommended: entry.word_family?.recommended,
      mnemonic: entry.word_family?.memory_tip,
      usageNotes,
    }
  })).filter((word) => word.word && word.partsOfSpeech.length)
}

function partOfSpeechAbbreviation(part: PartOfSpeech) {
  const type = (part.type ?? '').toLowerCase().trim()
  const abbreviations: Record<string, string> = {
    noun: 'n.',
    'proper noun': 'n.',
    verb: 'v.',
    'phrasal verb': 'phr. v.',
    adjective: 'adj.',
    adverb: 'adv.',
    preposition: 'prep.',
    pronoun: 'pron.',
    conjunction: 'conj.',
    determiner: 'det.',
    interjection: 'interj.',
    'modal verb': 'modal v.',
    phrase: 'phr.',
  }
  if (abbreviations[type]) return abbreviations[type]
  const label = (part.label ?? '').toLowerCase()
  if (label.includes('noun')) return 'n.'
  if (label.includes('verb')) return 'v.'
  if (label.includes('adjective')) return 'adj.'
  if (label.includes('adverb')) return 'adv.'
  if (label.includes('preposition')) return 'prep.'
  if (label.includes('pronoun')) return 'pron.'
  if (label.includes('phrase')) return 'phr.'
  return ''
}

function formatPartOfSpeech(parts: PartOfSpeech[]) {
  return Array.from(new Set(parts.map(partOfSpeechAbbreviation).filter(Boolean))).join(' / ')
}

function isUncountableNoun(part: PartOfSpeech) {
  return part.type === 'noun' && part.countability?.includes('不可数')
}

function isSpecialComparison(part: PartOfSpeech) {
  if (part.type !== 'adjective') return false

  const value = `${part.comparative ?? ''} ${part.superlative ?? ''}`.toLowerCase()
  if (!value.trim()) return false

  return /\b(more|most)\b/.test(value)
    || value.includes('/')
    || /(不适用|无常用|不用于|特殊|不规则)/.test(value)
    || irregularComparisonWords.some((word) => new RegExp(`\\b${word}\\b`).test(value))
}

function isMasteredMemory(memory: Partial<Memory>) {
  if (memory.dictationRequired === false) {
    return memory.forgotten !== true
      && memory.reviewFailed !== true
      && memory.lastReviewFailed !== true
      && (Number(memory.reviewCount) || 0) >= intervals.length
  }

  const history = Array.isArray(memory.dictationHistory) ? memory.dictationHistory : []
  const recentHistory = history.slice(-3)
  return memory.forgotten !== true
    && memory.reviewFailed !== true
    && memory.lastReviewFailed !== true
    && (Number(memory.reviewCount) || 0) >= intervals.length
    && recentHistory.length === 3
    && recentHistory.at(-1) === true
    && recentHistory.filter(Boolean).length >= 2
}

function getMasteryStatus(memory: Partial<Memory>) {
  if (isMasteredMemory(memory)) return '已掌握'

  const history = Array.isArray(memory.dictationHistory) ? memory.dictationHistory : []
  const recentHistory = history.slice(-3)
  if (memory.dictationRequired === false) {
    if (memory.forgotten !== true
      && memory.reviewFailed !== true
      && memory.lastReviewFailed !== true
      && (Number(memory.reviewCount) || 0) >= 3) return '熟悉'
    return '学习中'
  }
  if (memory.forgotten !== true
    && memory.reviewFailed !== true
    && memory.lastReviewFailed !== true
    && (Number(memory.reviewCount) || 0) >= 3
    && recentHistory.length >= 3
    && recentHistory.filter(Boolean).length >= 2) return '熟悉'

  return '学习中'
}

function getMasteryClass(memory: Partial<Memory>) {
  const status = getMasteryStatus(memory)
  if (status === '已掌握') return 'mastery-mastered'
  if (status === '熟悉') return 'mastery-familiar'
  return 'mastery-learning'
}

function hasLearningProgress(memory: Partial<Memory>) {
  return (Number(memory.count) || 0) > 0
    || (Number(memory.dictationAttempts) || 0) > 0
    || (Number(memory.reviewCount) || 0) > 0
}

function getMemory(id: string): Memory {
  const stored = memory.value[id] ?? { count: 0, mastered: false, forgotten: false, favorite: false }
  return { ...stored, mastered: isMasteredMemory(stored) }
}

function saveMemory() {
  localStorage.setItem('wordkiller-memory', JSON.stringify(memory.value))
}

function saveStudyDay() {
  const today = toReviewDateKey(new Date())
  if (studyDates.value.includes(today)) return
  studyDates.value = [...studyDates.value, today].sort()
  localStorage.setItem('wordkiller-study-days', JSON.stringify(studyDates.value))
}

function saveTodayQueue() {
  localStorage.setItem('wordkiller-today-queue', JSON.stringify({
    date: todayQueueDate.value,
    ids: todayQueueIds.value,
    complete: todayQueueComplete.value,
  }))
}

function isNewWord(word: Word) {
  const wordMemory = getMemory(word.id)
  return !wordMemory.mastered
    && !wordMemory.count
    && !wordMemory.studyCount
    && !wordMemory.reviewCount
    && !wordMemory.dictationAttempts
    && !wordMemory.nextReview
}

function isDictationEligible(word: Word) {
  return word.difficulty !== 1
}

function isCustomDictationEligible(word: Word) {
  return isDictationEligible(word) && (!onlyMustMasterDictation.value || word.mustMaster === true)
}

function getDictationUnitCount(unitKey: string) {
  return words.value.filter((word) => word.unitKey === unitKey && isCustomDictationEligible(word)).length
}

function initializeTodayQueue() {
  const today = toReviewDateKey(new Date())
  const storedQueue = localStorage.getItem('wordkiller-today-queue')
  if (storedQueue) {
    try {
      const parsed = JSON.parse(storedQueue) as { date?: string; ids?: string[]; complete?: boolean }
      if (Array.isArray(parsed.ids) && parsed.ids.length && parsed.date) {
        if (parsed.date === today) {
          const wordsById = new Map(words.value.map((word) => [word.id, word]))
          const hasRemainingNewWord = parsed.ids.some((id) => {
            const word = wordsById.get(id)
            return word !== undefined && isNewWord(word)
          })
          todayQueueDate.value = today
          todayQueueIds.value = parsed.ids
          todayQueueComplete.value = parsed.complete === true || !hasRemainingNewWord
          saveTodayQueue()
          return
        }

        if (parsed.complete === false) {
          const wordsById = new Map(words.value.map((word) => [word.id, word]))
          const remainingIds = parsed.ids.filter((id) => {
            const word = wordsById.get(id)
            return word !== undefined && isNewWord(word)
          })
          const remainingIdSet = new Set(remainingIds)
          const supplementIds = words.value
            .filter((word) => isNewWord(word) && !remainingIdSet.has(word.id))
            .slice(0, Math.max(0, dailyGoal.value - remainingIds.length))
            .map((word) => word.id)
          todayQueueDate.value = today
          todayQueueIds.value = [...remainingIds, ...supplementIds]
          todayQueueComplete.value = false
          saveTodayQueue()
          return
        }
      }
    } catch {
      localStorage.removeItem('wordkiller-today-queue')
    }
  }

  todayQueueDate.value = today
  todayQueueIds.value = words.value.filter(isNewWord).slice(0, dailyGoal.value).map((word) => word.id)
  todayQueueComplete.value = todayQueueIds.value.length === 0
  saveTodayQueue()
}

function updateMemory(id: string, patch: Partial<Memory>) {
  memory.value = { ...memory.value, [id]: { ...getMemory(id), ...patch } }
  saveMemory()
}

function remember(word: Word) {
  saveStudyDay()
  const isFinalWord = currentIndex.value >= activeWords.value.length - 1
  const currentBatch = studyMode.value === 'today' && !query.value
    ? todayBatchWords.value
    : [...activeWords.value]
  const current = getMemory(word.id)
  const count = current.count + 1
  const memoryPatch: Partial<Memory> = {
    count,
    forgotten: false,
    dictationRequired: word.difficulty !== 1,
  }
  if (studyMode.value === 'review') memoryPatch.lastReviewDate = toReviewDateKey(new Date())
  if (studyMode.value === 'today') {
    memoryPatch.studyCount = (current.studyCount ?? 0) + 1
    memoryPatch.lastStudyDate = toReviewDateKey(new Date())
    memoryPatch.nextReview = undefined
  } else if (studyMode.value === 'review' && word.difficulty === 1) {
    memoryPatch.reviewCount = (current.reviewCount ?? 0) + 1
  } else if (studyMode.value !== 'review') {
    const date = new Date()
    date.setDate(date.getDate() + (intervals[Math.min(count - 1, intervals.length - 1)] ?? 30))
    memoryPatch.nextReview = date.toISOString()
  }
  updateMemory(word.id, memoryPatch)
  if (isFinalWord && !query.value && (studyMode.value === 'today' || studyMode.value === 'review')) {
    const noDictationWords = currentBatch.filter((item) => !isDictationEligible(item))
    const dictationWords = currentBatch.filter(isDictationEligible)
    scheduleNoDictationWords(noDictationWords)
    if (studyMode.value === 'review') continuedReviewIds.value = []
    if (studyMode.value === 'today') {
      todayQueueComplete.value = true
      saveTodayQueue()
    }
    if (!dictationWords.length) return
    localStorage.setItem('wordkiller-dictation-session', JSON.stringify({
      mode: studyMode.value,
      words: dictationWords.map((item) => ({
        id: item.id,
        word: item.word,
        meaning: item.meaning,
        partOfSpeech: item.partOfSpeech,
        phoneticUk: item.phoneticUk,
        phoneticUs: item.phoneticUs,
      })),
    }))
    router.push({ name: 'dictation' })
    return
  }
  nextWord()
}

function toggleMastered(id: string) {
  updateMemory(id, { mastered: !getMemory(id).mastered, forgotten: false })
}

function scheduleNoDictationWords(wordsToSchedule: Word[]) {
  for (const word of wordsToSchedule) {
    const current = getMemory(word.id)
    if (current.mastered) {
      updateMemory(word.id, {
        mastered: true,
        nextReview: undefined,
        reviewFailed: undefined,
        lastReviewFailed: false,
      })
      continue
    }
    const reviewCount = Number(current.reviewCount) || 0
    const nextReview = new Date()
    nextReview.setDate(nextReview.getDate() + (intervals[Math.min(reviewCount, intervals.length - 1)] ?? 30))
    updateMemory(word.id, {
      mastered: false,
      nextReview: nextReview.toISOString(),
      reviewFailed: undefined,
      lastReviewFailed: false,
    })
  }
}

function markForgotten(id: string) {
  updateMemory(id, { forgotten: true, mastered: false, nextReview: new Date().toISOString() })
}

function toggleFavorite(id: string) {
  const wasFavorite = getMemory(id).favorite
  updateMemory(id, { favorite: !wasFavorite })
  if (studyMode.value === 'favorites' && wasFavorite && currentIndex.value >= activeWords.value.length) {
    currentIndex.value = Math.max(0, activeWords.value.length - 1)
  }
}

function playPronunciation(word: string, accent: 'uk' | 'us') {
  if (!('speechSynthesis' in window)) return
  window.speechSynthesis.cancel()
  const utterance = new SpeechSynthesisUtterance(word)
  utterance.lang = accent === 'uk' ? 'en-GB' : 'en-US'
  utterance.rate = 0.78
  const voice = window.speechSynthesis.getVoices().find((item) => item.lang.toLowerCase().startsWith(utterance.lang.toLowerCase()))
  if (voice) utterance.voice = voice
  window.speechSynthesis.speak(utterance)
}

function formatPhonetic(phonetic: string) {
  return `[${phonetic.trim().replace(/^[/\[]|[/\]]$/g, '')}]`
}

async function loadVocabulary() {
  try {
    const parsed = (await Promise.all(vocabularySources.map(async (source) => {
      const response = await fetch(`${import.meta.env.BASE_URL}${source.file}`)
      if (!response.ok) throw new Error(`missing vocabulary: ${source.file}`)
      return mapVocabularyDocument(await response.json() as VocabularyDocument, source)
    }))).flat()
    if (!parsed.length) throw new Error('invalid vocabulary')
    words.value = parsed
    for (const source of vocabularySources) {
      if (expandedBooks.value[source.id] === undefined) expandedBooks.value[source.id] = false
    }
    vocabularyStatus.value = `已加载 ${parsed.length} 个词条`
  } catch {
    vocabularyStatus.value = '正在使用示例词表'
  }
}

const catalogBooks = computed<CatalogBook[]>(() => {
  const books = new Map<string, CatalogBook>()
  for (const word of words.value) {
    if (!word.bookId || !word.bookTitle || !word.unitKey) continue
    const book = books.get(word.bookId) ?? { id: word.bookId, title: word.bookTitle, units: [] }
    if (!book.units.some((unit) => unit.key === word.unitKey)) {
      book.units.push({ key: word.unitKey, title: word.unit, count: 0 })
    }
    const unit = book.units.find((item) => item.key === word.unitKey)
    if (unit) unit.count += 1
    books.set(word.bookId, book)
  }
  return Array.from(books.values())
})
const dictationUnitOptions = computed(() => catalogBooks.value.flatMap((book) => book.units))
const filteredWords = computed(() => words.value.filter((word) => {
  const matchesUnit = selectedUnit.value === '全部' || word.unitKey === selectedUnit.value
  const matchesMustMaster = !onlyMustMasterBrowse.value || word.mustMaster === true
  const needle = query.value.trim().toLowerCase()
  const matchesSearch = !needle || [word.word, word.meaning, word.unit].join(' ').toLowerCase().includes(needle)
  return matchesUnit && matchesMustMaster && matchesSearch
}))
const favoriteWords = computed(() => words.value.filter((word) => getMemory(word.id).favorite))
const filteredFavoriteWords = computed(() => favoriteWords.value.filter((word) => {
  const matchesMustMaster = !onlyMustMasterBrowse.value || word.mustMaster === true
  const needle = query.value.trim().toLowerCase()
  return matchesMustMaster && (!needle || [word.word, word.meaning, word.unit].join(' ').toLowerCase().includes(needle))
}))
const newWords = computed(() => words.value.filter(isNewWord))
const todayBatchWords = computed(() => {
  const wordsById = new Map(words.value.map((word) => [word.id, word]))
  return todayQueueIds.value
    .map((id) => wordsById.get(id))
    .filter((word): word is Word => word !== undefined)
})
const todayWords = computed(() => {
  if (todayQueueComplete.value) return []
  const today = toReviewDateKey(new Date())
  return todayBatchWords.value
    .filter((word) => isNewWord(word) || getMemory(word.id).lastStudyDate === today)
})
const masteredCount = computed(() => words.value.filter((word) => getMemory(word.id).mastered).length)
const scheduledWords = computed(() => words.value
  .filter((word) => getMemory(word.id).nextReview && !getMemory(word.id).mastered)
  .sort((first, second) => new Date(getMemory(first.id).nextReview!).getTime() - new Date(getMemory(second.id).nextReview!).getTime()))
const dueWords = computed(() => {
  reviewPlanDay.value
  return scheduledWords.value.filter((word) => isReviewDue(word.id)).slice(0, dailyReviewLimit)
})
const continuedReviewWords = computed(() => {
  const wordsById = new Map(words.value.map((word) => [word.id, word]))
  return continuedReviewIds.value
    .map((id) => wordsById.get(id))
    .filter((word): word is Word => word !== undefined && !getMemory(word.id).mastered)
})
const reviewPlan = computed<ReviewPlanDay[]>(() => {
  reviewPlanDay.value
  return dueWords.value.length
    ? [{ date: reviewPlanDay.value, words: dueWords.value }]
    : []
})
const activeWords = computed(() => {
  if (studyMode.value === 'favorites') return filteredFavoriteWords.value
  if (query.value.trim()) return filteredWords.value
  if (studyMode.value === 'today') return todayWords.value
  if (studyMode.value === 'review') return continuedReviewWords.value.length ? continuedReviewWords.value : dueWords.value
  return filteredWords.value
})
const currentWord = computed(() => activeWords.value[currentIndex.value] ?? null)
const progress = computed(() => words.value.length ? Math.round((masteredCount.value / words.value.length) * 100) : 0)
const todayDone = computed(() => {
  const today = toReviewDateKey(new Date())
  return words.value.filter((word) => getMemory(word.id).lastStudyDate === today).length
})
const todayReviewDone = computed(() => {
  const today = toReviewDateKey(new Date())
  return words.value.filter((word) => getMemory(word.id).lastReviewDate === today).length
})
const todayLearningFinished = computed(() => studyMode.value === 'today'
  && !query.value
  && (todayQueueComplete.value || (todayQueueIds.value.length === 0 && newWords.value.length === 0)))
const canContinueLearning = computed(() => todayLearningFinished.value && newWords.value.length > 0)
const canContinueReview = computed(() => studyMode.value === 'review'
  && !query.value
  && !activeWords.value.length
  && scheduledWords.value.length > 0)
const studyStreak = computed(() => {
  const dates = new Set(studyDates.value)
  const cursor = new Date()
  if (!dates.has(toReviewDateKey(cursor))) cursor.setDate(cursor.getDate() - 1)

  let streak = 0
  while (dates.has(toReviewDateKey(cursor))) {
    streak += 1
    cursor.setDate(cursor.getDate() - 1)
  }
  return streak
})
const modeTitle = computed(() => {
  if (query.value.trim()) return '搜索结果'
  if (studyMode.value === 'today') return '今日学习'
  if (studyMode.value === 'review') return '复习队列'
  if (studyMode.value === 'favorites') return '已收藏'
  if (selectedUnit.value === '全部') return '全部词汇'
  return catalogBooks.value.flatMap((book) => book.units).find((unit) => unit.key === selectedUnit.value)?.title ?? '全部词汇'
})

function resetCard() { currentIndex.value = 0 }
function nextWord() { if (currentIndex.value < activeWords.value.length - 1) currentIndex.value += 1 }
function previousWord() { if (currentIndex.value > 0) currentIndex.value -= 1 }
function isReviewDue(id: string) {
  const nextReview = getMemory(id).nextReview
  return Boolean(nextReview && new Date(nextReview) <= new Date())
}
function toReviewDateKey(date: Date) {
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')
  return `${year}-${month}-${day}`
}
function formatReviewPlanDay(date: string) {
  if (date < reviewPlanDay.value) return '待复习'
  if (date === reviewPlanDay.value) return '今日复习'
  const tomorrow = new Date()
  tomorrow.setDate(tomorrow.getDate() + 1)
  if (date === toReviewDateKey(tomorrow)) return '明日复习'
  return new Intl.DateTimeFormat('zh-CN', { month: 'long', day: 'numeric' }).format(new Date(`${date}T00:00:00`))
}
function formatReviewDate(date?: string) {
  if (!date) return ''
  return new Intl.DateTimeFormat('zh-CN', { month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' }).format(new Date(date))
}
function closeSidebar() { isSidebarOpen.value = false }
function startToday() { studyMode.value = 'today'; selectedUnit.value = '全部'; query.value = ''; resetCard(); closeSidebar() }
function openReview() { studyMode.value = 'review'; selectedUnit.value = '全部'; query.value = ''; continuedReviewIds.value = []; resetCard(); closeSidebar() }
function openFavorites() { studyMode.value = 'favorites'; selectedUnit.value = '全部'; query.value = ''; resetCard(); closeSidebar() }
function openLibrary() { studyMode.value = 'library'; selectedUnit.value = '全部'; query.value = ''; resetCard(); closeSidebar() }
function openDictationPicker() {
  selectedDictationUnit.value = dictationUnitOptions.value[0]?.key ?? '全部'
  dictationPickerOpen.value = true
  closeSidebar()
}
function closeDictationPicker() { dictationPickerOpen.value = false }
function startCustomDictation(wordsToDictate: Word[]) {
  const eligibleWords = wordsToDictate.filter(isCustomDictationEligible)
  if (!eligibleWords.length) return
  localStorage.setItem('wordkiller-dictation-session', JSON.stringify({
    mode: 'custom',
    words: eligibleWords.map((word) => ({
      id: word.id,
      word: word.word,
      meaning: word.meaning,
      partOfSpeech: word.partOfSpeech,
      phoneticUk: word.phoneticUk,
      phoneticUs: word.phoneticUs,
    })),
  }))
  closeDictationPicker()
  router.push({ name: 'dictation' })
}
function startUnitDictation() {
  const unitWords = words.value.filter((word) => word.unitKey === selectedDictationUnit.value && isCustomDictationEligible(word))
  startCustomDictation(unitWords)
}
function startRandomDictation() {
  const shuffled = words.value.filter(isCustomDictationEligible)
  for (let index = shuffled.length - 1; index > 0; index -= 1) {
    const swapIndex = Math.floor(Math.random() * (index + 1))
    const currentWord = shuffled[index]!
    shuffled[index] = shuffled[swapIndex]!
    shuffled[swapIndex] = currentWord
  }
  startCustomDictation(shuffled.slice(0, 30))
}
function continueLearning() {
  todayQueueDate.value = toReviewDateKey(new Date())
  todayQueueIds.value = newWords.value.slice(0, dailyGoal.value).map((word) => word.id)
  todayQueueComplete.value = todayQueueIds.value.length === 0
  saveTodayQueue()
  resetCard()
}
function continueReview() {
  continuedReviewIds.value = scheduledWords.value.slice(0, dailyReviewLimit).map((word) => word.id)
  resetCard()
}
function toggleBook(bookId: string) {
  expandedBooks.value[bookId] = !expandedBooks.value[bookId]
}
function selectUnit(unitKey: string) { studyMode.value = 'library'; selectedUnit.value = unitKey; query.value = ''; resetCard(); closeSidebar() }

function clearLocalRecords() {
  if (!isDebug || !window.confirm('确定要清空所有本地学习记录吗？此操作无法撤销。')) return

  isResettingLocalData = true
  const keys = Array.from({ length: localStorage.length }, (_, index) => localStorage.key(index))
    .filter((key): key is string => Boolean(key?.startsWith('wordkiller-')))
  for (const key of keys) localStorage.removeItem(key)

  memory.value = {}
  studyDates.value = []
  todayQueueDate.value = ''
  todayQueueIds.value = []
  todayQueueComplete.value = false
  continuedReviewIds.value = []
  dailyGoal.value = defaultDailyGoal
  studyMode.value = 'today'
  selectedUnit.value = '全部'
  query.value = ''
  resetCard()
  initializeTodayQueue()
  void nextTick(() => { isResettingLocalData = false })
}

watch([query, selectedUnit, studyMode, dailyGoal, onlyMustMasterBrowse], () => {
  if (currentIndex.value >= activeWords.value.length) resetCard()
})
watch(dailyGoal, (value) => {
  if (!isResettingLocalData) localStorage.setItem('wordkiller-daily-goal', String(value))
})

onMounted(() => {
  const stored = localStorage.getItem('wordkiller-memory')
  const storedStudyDates = localStorage.getItem('wordkiller-study-days')
  const storedGoal = Number(localStorage.getItem('wordkiller-daily-goal'))
  if (stored) memory.value = JSON.parse(stored)
  if (storedStudyDates) {
    try {
      const parsedDates = JSON.parse(storedStudyDates)
      if (Array.isArray(parsedDates)) studyDates.value = parsedDates.filter((date): date is string => typeof date === 'string')
    } catch {
      studyDates.value = []
    }
  }
  const storedQueue = localStorage.getItem('wordkiller-today-queue')
  if (storedQueue) {
    try {
      const parsed = JSON.parse(storedQueue) as { date?: string; ids?: string[]; complete?: boolean }
      if (Array.isArray(parsed.ids) && parsed.date) {
        todayQueueDate.value = parsed.date
        todayQueueIds.value = parsed.ids
        todayQueueComplete.value = parsed.complete === true
      }
    } catch {
      localStorage.removeItem('wordkiller-today-queue')
    }
  }
  if (dailyGoalOptions.includes(storedGoal as typeof dailyGoalOptions[number])) dailyGoal.value = storedGoal
  reviewPlanTimer = window.setInterval(() => { reviewPlanDay.value = toReviewDateKey(new Date()) }, 60_000)
  loadVocabulary().then(initializeTodayQueue)
})

onUnmounted(() => {
  if (reviewPlanTimer) window.clearInterval(reviewPlanTimer)
})
</script>

<template>
  <main class="app-shell" :class="{ 'sidebar-open': isSidebarOpen }">
    <button class="mobile-menu" :aria-expanded="isSidebarOpen" aria-label="打开学习导航"
      @click="isSidebarOpen = true">≡</button>
    <button class="sidebar-backdrop" aria-label="关闭学习导航" @click="closeSidebar"></button>
    <aside class="sidebar">
      <div class="brand-row">
        <div class="brand"><span class="brand-mark">W</span><span>WordKiller</span></div><button class="sidebar-close"
          aria-label="关闭学习导航" @click="closeSidebar">×</button>
      </div>
      <nav class="main-nav" aria-label="学习导航">
        <button :class="{ active: studyMode === 'today' && !query }" @click="startToday"><span>▣</span> 今日学习</button>
        <button :class="{ active: studyMode === 'review' && !query }" @click="openReview"><span>◔</span> 复习计划 <b
            v-if="dueWords.length">{{ dueWords.length }}</b></button>
        <button :class="{ active: dictationPickerOpen }" @click="openDictationPicker"><span>✎</span> 听写</button>
        <button :class="{ active: studyMode === 'favorites' && !query }" @click="openFavorites"><span>★</span>
          已收藏</button>
        <button :class="{ active: studyMode === 'library' && selectedUnit === '全部' && !query }"
          @click="openLibrary"><span>⌕</span> 我的词库</button>
      </nav>
      <label class="search"><span>⌕</span><input v-model="query" type="search" placeholder="搜索单词或释义" /></label>
      <!-- <label class="daily-goal-control">每日学习目标<select v-model.number="dailyGoal">
          <option v-for="count in dailyGoalOptions" :key="count" :value="count">{{ count }} 词</option>
        </select></label> -->
      <div class="unit-menu">
        <p>词表目录</p>
        <div v-for="book in catalogBooks" :key="book.id" class="book-group">
          <button class="book-button" :aria-expanded="expandedBooks[book.id]" @click="toggleBook(book.id)">
            <span><i>{{ expandedBooks[book.id] ? '-' : '+' }}</i>{{ book.title }}</span>
          </button>
          <div v-if="expandedBooks[book.id]" class="book-units">
            <button v-for="unit in book.units" :key="unit.key"
              :class="{ selected: studyMode === 'library' && selectedUnit === unit.key }"
              @click="selectUnit(unit.key)">{{ unit.title }}<small>{{ unit.count }}</small></button>
          </div>
        </div>
      </div>
      <section class="sidebar-overview" aria-label="学习概览">
        <p class="overview-label">学习概览</p>
        <div class="sidebar-stat today-stat"><span>今日学习</span><b>{{ todayDone }} <i>/ {{ dailyGoal }}</i></b></div>
        <div class="sidebar-stat review-stat"><span>今日复习</span><b>{{ todayReviewDone }} <i>/ {{ dailyReviewLimit }}</i></b></div>
        <div class="sidebar-stat streak-stat"><span>连续学习天数</span><b>{{ studyStreak }} <i>天</i></b></div>
        <div class="sidebar-stat mastery-stat"><span>整体掌握度</span><b>{{ progress }}%</b>
          <div class="mini-progress"><span :style="{ width: `${progress}%` }"></span></div>
        </div>
      </section>
      <section v-if="isDebug" class="debug-tools" aria-label="调试工具">
        <span>DEBUG TOOLS</span>
        <button type="button" @click="clearLocalRecords">清空本地记录</button>
      </section>
      <!-- <div class="sidebar-foot"><span class="pulse"></span>{{ yamlStatus }}</div> -->
    </aside>

    <div v-if="dictationPickerOpen" class="dictation-picker-backdrop" @click.self="closeDictationPicker">
      <section class="dictation-picker" role="dialog" aria-modal="true" aria-labelledby="dictation-picker-title">
        <div class="dictation-picker-heading">
          <div><p class="eyebrow">DICTATION</p><h2 id="dictation-picker-title">选择听写内容</h2></div>
          <button type="button" aria-label="关闭听写选择" @click="closeDictationPicker">×</button>
        </div>
        <p class="dictation-picker-description">按单元练习，或从全部词汇中随机抽取 30 个单词。</p>
        <label class="dictation-unit-select">选择单元
          <select v-model="selectedDictationUnit">
            <option v-for="unit in dictationUnitOptions" :key="unit.key" :value="unit.key">{{ unit.title }}（{{ getDictationUnitCount(unit.key) }} 词）</option>
          </select>
        </label>
        <label class="dictation-filter-toggle">
          <input v-model="onlyMustMasterDictation" type="checkbox" />
          <span>仅听写过关必掌握词</span>
        </label>
        <div class="dictation-picker-actions">
          <button type="button" :disabled="getDictationUnitCount(selectedDictationUnit) === 0" @click="startUnitDictation">开始本单元</button>
          <button type="button" class="secondary" :disabled="!words.some(isCustomDictationEligible)" @click="startRandomDictation">随机 30 个单词</button>
        </div>
      </section>
    </div>

    <section class="content">
      <section class="study-area">
        <div class="section-heading">
          <div>
            <p class="eyebrow">{{ studyMode === 'review' ? 'REVIEW QUEUE' : 'VOCABULARY' }}</p>
            <h2>{{ modeTitle }}</h2>
          </div>
          <div class="section-heading-meta">
            <button v-if="studyMode === 'library' || studyMode === 'favorites' || query.trim()"
              type="button" class="must-master-filter" :class="{ active: onlyMustMasterBrowse }"
              @click="onlyMustMasterBrowse = !onlyMustMasterBrowse">仅看必掌握</button>
            <p v-if="activeWords.length" class="position">{{ currentIndex + 1 }} <span>/ {{ activeWords.length }}</span>
            </p>
          </div>
        </div>
        <article v-if="currentWord" class="study-card" :class="{ mastered: getMemory(currentWord.id).mastered }">
          <div class="card-meta"><span>{{ currentWord.unit }}</span>
            <small v-if="getMemory(currentWord.id).count"
              class="card-memory-count">已记忆 {{ getMemory(currentWord.id).count }} 次</small>
            <small v-if="hasLearningProgress(getMemory(currentWord.id))" class="card-memory-count"
              :class="getMasteryClass(getMemory(currentWord.id))">{{
                getMasteryStatus(getMemory(currentWord.id)) }}</small>
            <button :class="{ chosen: getMemory(currentWord.id).favorite }" class="favorite-button"
              :aria-label="getMemory(currentWord.id).favorite ? '取消收藏' : '收藏'"
              @click="toggleFavorite(currentWord.id)">{{ getMemory(currentWord.id).favorite ? '已收藏' : '收藏' }}</button>
          </div>
          <div class="word-title">
            <h3>{{ currentWord.word }}</h3><span v-if="currentWord.difficulty" class="stars">{{
              '★'.repeat(currentWord.difficulty) }}</span><small v-if="currentWord.mustMaster"
              class="card-memory-count mastery-must-master">必掌握</small>
          </div>
          <div v-if="currentWord.phoneticUk || currentWord.phoneticUs" class="pronunciations">
            <div v-if="currentWord.phoneticUk" class="pronunciation"><span>英</span><b>{{
              formatPhonetic(currentWord.phoneticUk) }}</b><button :aria-label="`播放 ${currentWord.word} 的英式发音`"
                @click="playPronunciation(currentWord.word, 'uk')">▶</button></div>
            <div v-if="currentWord.phoneticUs" class="pronunciation"><span>美</span><b>{{
              formatPhonetic(currentWord.phoneticUs) }}</b><button :aria-label="`播放 ${currentWord.word} 的美式发音`"
                @click="playPronunciation(currentWord.word, 'us')">▶</button></div>
          </div>
          <section v-for="(part, partIndex) in currentWord.partsOfSpeech" :key="part.label" class="sense-block">
            <h4><span class="part-number">{{ partIndex + 1 }}.</span>{{ part.label }}</h4>
            <div v-for="(sense, index) in part.senses" :key="`${part.label}-${index}`" class="sense">
              <p class="definition-line"><b>释义{{ index + 1 }}：</b>{{ sense.en }}<span>{{ sense.zh }}</span></p>
              <div v-if="sense.example" class="example">
                <p>{{ sense.example.en }} <i></i> {{ sense.example.zh }}</p>
              </div>
            </div>
            <p v-if="part.countability" class="detail-line" :class="{ 'grammar-warning': isUncountableNoun(part) }">
              <b>可数性</b>{{ part.countability }}
            </p>
            <p v-if="part.grammar" class="detail-line"><b>类型</b>{{ part.grammar }}</p>
            <p v-if="part.forms" class="detail-line"><b>变化</b>{{ part.forms }}</p>
            <p v-if="part.comparative || part.superlative" class="detail-line"
              :class="{ 'grammar-warning': isSpecialComparison(part) }"><b>比较级</b>{{ part.comparative || '通常不适用'
              }}<span class="inline-detail-separator">；</span><b>最高级</b>{{ part.superlative || '通常不适用' }}</p>
            <p v-if="part.antonyms?.length" class="detail-line"><b>反义词</b>{{ part.antonyms.join('；') }}</p>
            <p v-for="note in part.notes" :key="note" class="detail-line note-line"><b>备注</b>{{ note }}</p>
          </section>
          <section v-if="currentWord.phrases?.length" class="note-section">
            <h4>常用短语与考试搭配</h4>
            <ol class="phrases">
              <li v-for="phrase in currentWord.phrases" :key="phrase.phrase">
                <div><code>{{ phrase.phrase }}</code><span>{{ phrase.meaning }}</span><em v-if="phrase.mustMaster"
                    class="must-master-tag">必掌握</em></div>
                <p v-if="phrase.example">{{ phrase.example.en }} <i></i> {{ phrase.example.zh }}</p>
              </li>
            </ol>
          </section>
          <section v-if="currentWord.keySentences?.length" class="note-section">
            <h4>过关必背句型</h4>
            <ul class="key-sentences">
              <li v-for="sentence in currentWord.keySentences" :key="sentence.en">
                <p>{{ sentence.en }} <i></i> {{ sentence.zh }}<em v-if="sentence.section"
                    class="section-source-tag">{{ sentence.section }}</em></p>
              </li>
            </ul>
          </section>
          <section v-if="currentWord.examForms?.length" class="note-section">
            <h4>常考变形</h4>
            <ul class="exam-forms">
              <li v-for="item in currentWord.examForms" :key="`${item.form}-${item.label}`">
                <div><code>{{ item.form }}</code><span>{{ item.label }}</span><em v-if="item.mustMaster"
                    class="must-master-tag">必掌握</em></div>
                <p v-for="ex in item.examples" :key="`${ex.word ?? ''}-${ex.en}`"><b v-if="ex.word">{{ ex.word }}</b>{{
                  ex.en }} <i></i> {{ ex.zh }}</p>
              </li>
            </ul>
          </section>
          <section v-if="currentWord.wordFamily || currentWord.recommended || currentWord.mnemonic"
            class="note-section family-section">
            <h4>词族与词根</h4>
            <p v-if="currentWord.wordFamily"><b>相关词</b>{{ currentWord.wordFamily }}</p>
            <!-- <p v-if="currentWord.recommended"><b>推荐背诵</b><code>{{ currentWord.recommended }}</code></p> -->
            <p v-if="currentWord.mnemonic"><b>记忆方法</b>{{ currentWord.mnemonic }}</p>
          </section>
          <section v-if="currentWord.usageNotes?.length" class="pitfall">
            <h4>易错点与用法提示</h4>
            <p v-for="note in currentWord.usageNotes" :key="note">{{ note }}</p>
          </section>
          <div class="actions"><button :disabled="currentIndex === 0" @click="previousWord">← 上一个</button><button
              class="forgotten-action" :class="{ chosen: getMemory(currentWord.id).forgotten }"
              @click="markForgotten(currentWord.id)">↻
              忘记了</button><button class="remember-action" @click="remember(currentWord)">记住了 <span>+1</span></button>
          </div>
        </article>
        <div v-else class="empty-state">
          <h3>{{ studyMode === 'review' ? (canContinueReview ? '今日复习计划已完成' : '今天没有待复习的单词') : studyMode === 'favorites' ? (query ? '收藏中没有匹配的单词' : '还没有收藏单词') :
            todayLearningFinished ? '今日学习已完成' : '没有找到匹配的单词' }}</h3>
          <p>{{ studyMode === 'review' ? (canContinueReview ? '可以提前开始后续复习计划，每次最多继续 20 个词。' : reviewPlan.length ? '本轮已完成排程，下一次复习时间见下方计划。' : '完成新词学习后，复习会按艾宾浩斯节奏自动出现。') :
            studyMode === 'favorites' ? (query ? '试试更换搜索关键词。' : '在单词卡片右上角点击“收藏”，之后可以在这里集中查看。') :
            todayLearningFinished ? '今天的固定新词批次已经完成，可以继续学习下一批。' : '试试切换 Unit 或更换关键词。' }}</p>
          <button v-if="canContinueLearning" @click="continueLearning">继续学习下一批</button>
          <button v-if="canContinueReview" @click="continueReview">继续复习下一批</button>
          <button v-if="studyMode === 'review' && !canContinueReview" @click="startToday">开始今日学习</button>
        </div>
        <section v-if="studyMode === 'review' && reviewPlan.length" class="review-plan" aria-label="复习计划清单">
          <div class="review-plan-heading">
            <h3>复习计划</h3><span>每日最多 {{ dailyReviewLimit }} 个词</span>
          </div>
          <section v-for="day in reviewPlan" :key="day.date" class="review-plan-day">
            <h4>{{ formatReviewPlanDay(day.date) }} <span>{{ day.words.length }} / {{ dailyReviewLimit }}</span></h4>
            <ul>
              <li v-for="word in day.words" :key="word.id">
                <div><code>{{ word.word }}</code><span>{{ word.meaning }}</span></div>
                <time :class="{ due: isReviewDue(word.id) }">{{ isReviewDue(word.id) ? '今日待复习' :
                  `下次复习：${formatReviewDate(getMemory(word.id).nextReview)}` }}</time>
              </li>
            </ul>
          </section>
        </section>
      </section>
    </section>
  </main>
</template>

<style scoped>
.app-shell {
  min-height: 100vh;
  display: grid;
  grid-template-columns: 244px minmax(0, 1fr);
  background: #f5f6f0;
}

.sidebar {
  min-height: 100vh;
  padding: 34px 20px 22px;
  border-right: 1px solid #dce0d4;
  background: #ebeee4;
  display: flex;
  flex-direction: column;
}

.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #203a2a;
  font: 600 23px/1 'Fraunces', 'Noto Sans SC', serif;
}

.brand-mark {
  display: grid;
  place-items: center;
  width: 31px;
  height: 31px;
  border-radius: 7px;
  color: #f8f6ef;
  background: #294d3a;
  font: 600 17px/1 'Fraunces', serif;
}

.main-nav {
  display: grid;
  gap: 5px;
  margin-top: 52px;
}

.main-nav button {
  width: 100%;
  padding: 10px 11px;
  border: 0;
  border-radius: 6px;
  color: #637067;
  background: transparent;
  text-align: left;
  font-size: 14px;
}

.main-nav button span {
  display: inline-block;
  width: 26px;
  color: #809086;
}

.main-nav button.active {
  color: #254737;
  background: #dbe7d7;
  font-weight: 700;
}

.main-nav b {
  float: right;
  min-width: 20px;
  padding: 1px 6px;
  border-radius: 9px;
  text-align: center;
  font: 500 11px/17px 'DM Mono', monospace;
  color: #f8f8ef;
  background: #5b8062;
}

.unit-menu {
  margin-top: 22px;
}

.unit-menu p,
.eyebrow {
  margin: 0;
  color: #879188;
  font: 500 10px/1.4 'DM Mono', monospace;
  letter-spacing: .7px;
}

.unit-menu button {
  display: flex;
  justify-content: space-between;
  width: 100%;
  margin-top: 4px;
  padding: 8px 11px;
  border: 0;
  border-radius: 5px;
  color: #526159;
  background: transparent;
  text-align: left;
  font-size: 13px;
}

.unit-menu button:hover,
.unit-menu button.selected {
  color: #234634;
  background: #f5f6f0;
}

.book-group {
  margin-top: 9px;
}

.unit-menu .book-button {
  box-sizing: border-box;
  align-items: center;
  min-height: 42px;
  margin-top: 0;
  padding: 8px 10px 8px 11px;
  border: 1px solid #d8e1d5;
  border-radius: 8px;
  color: #2f4b38;
  background: linear-gradient(135deg, #f4f8f1 0%, #edf3ea 100%);
  box-shadow: 0 3px 10px rgba(47, 75, 56, .06);
  font-size: 12px;
  font-weight: 700;
  transition: border-color .18s ease, background .18s ease, box-shadow .18s ease, transform .18s ease;
}

.unit-menu .book-button:hover,
.unit-menu .book-button[aria-expanded='true'] {
  border-color: #b9cdb8;
  color: #234634;
  background: linear-gradient(135deg, #edf5ea 0%, #e4eee2 100%);
  box-shadow: 0 5px 14px rgba(47, 75, 56, .1);
  transform: translateY(-1px);
}

.book-button>span {
  display: flex;
  min-width: 0;
  align-items: center;
  gap: 7px;
}

.book-button i {
  display: inline-grid;
  flex: 0 0 18px;
  place-items: center;
  width: 18px;
  height: 18px;
  border-radius: 5px;
  color: #628064;
  background: #dfeade;
  font-size: 16px;
  font-style: normal;
  line-height: 1;
}

.unit-menu .book-button small {
  flex: 0 0 auto;
  padding: 3px 7px;
  border: 1px solid #d5dfd2;
  border-radius: 999px;
  color: #708176;
  background: rgba(255, 255, 255, .58);
  font: 500 10px/1.2 'DM Mono', monospace;
  letter-spacing: .1px;
}

.book-units {
  margin: 5px 0 0 9px;
  padding: 3px 0 3px 12px;
  border-left: 1px solid #d8e2d6;
}

.unit-menu .book-units button {
  min-height: 32px;
  margin-top: 2px;
  padding: 6px 9px;
  border-radius: 5px;
  color: #657368;
  font-size: 12px;
  font-weight: 500;
}

.unit-menu .book-units button:hover,
.unit-menu .book-units button.selected {
  color: #234634;
  background: #edf3ea;
}

.unit-menu small {
  color: #929c92;
  font: 11px 'DM Mono', monospace;
}

.sidebar-overview {
  margin-top: 26px;
  padding: 13px 12px 11px;
  border: 1px solid #d6ddd1;
  border-radius: 6px;
  background: #f5f6f0;
}

.debug-tools {
  display: grid;
  gap: 7px;
  margin-top: 16px;
  padding-top: 12px;
  border-top: 1px dashed #c9d3c7;
}

.debug-tools span {
  color: #9a7550;
  font: 500 9px/1.3 'DM Mono', monospace;
  letter-spacing: .7px;
}

.debug-tools button {
  width: 100%;
  padding: 6px 8px;
  border: 1px solid #d6b99a;
  border-radius: 4px;
  color: #8a5c36;
  background: #faf4ec;
  font-size: 10px;
  font-weight: 700;
}

.debug-tools button:hover {
  border-color: #be956e;
  background: #f6eadc;
}

.daily-goal-control {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: 14px;
  color: #879188;
  font-size: 10px;
}

.daily-goal-control select {
  min-width: 58px;
  padding: 3px 4px;
  border: 1px solid #d0d9cc;
  border-radius: 3px;
  outline: 0;
  color: #31553d;
  background: #f8faf6;
  font-size: 10px;
  font-weight: 700;
}

.overview-label {
  margin: 0 0 7px;
  color: #879188;
  font: 500 9px 'DM Mono', monospace;
  letter-spacing: .7px;
}

.sidebar-stat {
  display: grid;
  grid-template-columns: 1fr auto;
  align-items: center;
  min-height: 28px;
  padding: 6px 0;
  border-top: 1px solid #e0e5dc;
  color: #718075;
  font-size: 11px;
}

.sidebar-stat:first-of-type {
  border-top: 0;
}

.sidebar-stat b {
  color: #31553d;
  font: 600 17px/1 'Fraunces', serif;
}

.sidebar-stat b i {
  color: #89948b;
  font: 10px 'DM Mono', monospace;
  font-style: normal;
}

.mini-progress {
  grid-column: 1 / -1;
  height: 3px;
  margin-top: 6px;
  overflow: hidden;
  border-radius: 4px;
  background: #e1e5dc;
}

.mini-progress span {
  display: block;
  height: 100%;
  border-radius: inherit;
  background: #6f9a69;
}

.sidebar-foot {
  margin-top: auto;
  color: #7d897e;
  font-size: 11px;
}

.pulse {
  display: inline-block;
  width: 7px;
  height: 7px;
  margin-right: 6px;
  border-radius: 50%;
  background: #76a66d;
}

.dictation-picker-backdrop {
  position: fixed;
  z-index: 40;
  inset: 0;
  display: grid;
  place-items: center;
  padding: 24px;
  background: rgba(31, 47, 35, .28);
}

.dictation-picker {
  width: min(430px, 100%);
  padding: 26px 28px 28px;
  border: 1px solid #d2ddd0;
  border-radius: 10px;
  background: #fbfcf8;
  box-shadow: 0 18px 48px rgba(31, 49, 34, .2);
}

.dictation-picker-heading {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
}

.dictation-picker-heading h2 {
  margin: 6px 0 0;
  color: #25362c;
  font: 700 21px/1.25 'Noto Sans SC', sans-serif;
}

.dictation-picker-heading button {
  width: 30px;
  height: 30px;
  padding: 0;
  border: 0;
  border-radius: 5px;
  color: #647468;
  background: #edf2ea;
  font-size: 21px;
  line-height: 1;
}

.dictation-picker-description {
  margin: 18px 0 20px;
  color: #68766b;
  font-size: 13px;
  line-height: 1.6;
}

.dictation-unit-select {
  position: relative;
  display: grid;
  gap: 8px;
  color: #526159;
  font-size: 12px;
  font-weight: 700;
}

.dictation-unit-select select {
  width: 100%;
  min-height: 40px;
  padding: 0 36px 0 12px;
  border: 1px solid #cbd8c9;
  border-radius: 5px;
  color: #294735;
  background: #fff;
  font-size: 14px;
  appearance: none;
  -webkit-appearance: none;
}

.dictation-unit-select::after {
  content: '';
  position: absolute;
  right: 15px;
  bottom: 17px;
  width: 5px;
  height: 5px;
  border-right: 1.5px solid #5d7462;
  border-bottom: 1.5px solid #5d7462;
  transform: rotate(45deg);
  pointer-events: none;
}

.dictation-filter-toggle {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 14px;
  color: #46574c;
  font-size: 13px;
  cursor: pointer;
}

.dictation-filter-toggle input {
  width: 15px;
  height: 15px;
  margin: 0;
  accent-color: #426e4a;
}

.dictation-picker-actions {
  display: grid;
  gap: 9px;
  margin-top: 22px;
}

.dictation-picker-actions button {
  min-height: 42px;
  padding: 9px 14px;
  border: 1px solid #426e4a;
  border-radius: 5px;
  color: #fff;
  background: #426e4a;
  font-size: 13px;
  font-weight: 700;
}

.dictation-picker-actions button.secondary {
  color: #426e4a;
  background: #f1f6ee;
}

.dictation-picker-actions button:disabled {
  cursor: not-allowed;
  opacity: .48;
}

.content {
  width: min(1120px, 100%);
  padding: 0px clamp(26px, 5vw, 72px) 64px;
}

.search {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 7px;
  margin-top: 15px;
  padding: 8px 10px;
  border: 1px solid #d2dad0;
  border-radius: 5px;
  background: #f7f8f3;
  color: #78847a;
}

.search input {
  width: 100%;
  border: 0;
  outline: 0;
  color: #26352b;
  background: transparent;
  font-size: 13px;
}

.search input::placeholder {
  color: #9da69d;
}

.study-area {
  width: min(760px, 100%);
  margin: 32px auto 0;
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: end;
  padding-bottom: 12px;
  border-bottom: 1px solid #d5dbd1;
}

.section-heading h2 {
  margin: 5px 0 0;
  color: #25362c;
  font: 700 19px/1.2 'Noto Sans SC', sans-serif;
}

.section-heading-meta {
  display: flex;
  align-items: center;
  gap: 12px;
}

.must-master-filter {
  padding: 4px 10px;
  border: 1px solid #c8d4c7;
  border-radius: 4px;
  color: #4d624f;
  background: #fff;
  font-size: 12px;
}

.must-master-filter.active {
  border-color: #426e4a;
  color: #fff;
  background: #426e4a;
}

.position {
  margin: 0;
  color: black;
  font-size: 13px;
}

.position span {
  color: black;
  font-size: 13px;
}

.study-card {
  margin-top: 17px;
  padding: 18px clamp(20px, 4vw, 34px) 26px;
  border: 1px solid #d8ddd2;
  border-radius: 7px;
  color: #111;
  background: white;
  box-shadow: 0 10px 24px rgba(48, 67, 49, .035);
}

.card-meta {
  display: flex;
  gap: 8px;
  align-items: center;
  color: gray;
  font-size: 13px;
}

.card-memory-count {
  box-sizing: border-box;
  display: inline-flex;
  min-height: 22px;
  align-items: center;
  padding: 3px 7px;
  border-radius: 3px;
  color: #56705a;
  background: #e9f0e6;
  font: 500 10px/1.4 'Noto Sans SC', sans-serif;
  white-space: nowrap;
}

.favorite-button {
  margin-left: auto;
  padding: 5px 8px;
  border: 1px solid #c8d4c7;
  border-radius: 4px;
  color: #4d624f;
  background: #fff;
  font-size: 11px;
}

.favorite-button.chosen {
  border-color: #8eb691;
  color: #245f33;
  background: #edf6eb;
}

.word-title {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-top: 8px;
  padding-bottom: 10px;
  border-bottom: 1px solid #cbd3c8;
}

.word-title h3 {
  margin: 0;
  color: #13271b;
  font: 700 clamp(25px, 4.3vw, 32px)/1.2 'Noto Sans SC', sans-serif;
}

.stars {
  color: #dfa127;
  font-size: 23px;
  letter-spacing: -1px;
  line-height: 1;
}

.pronunciations {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 18px;
  padding: 11px 0 1px;
}

.pronunciation {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: #506254;
  font-size: 12px;
}

.pronunciation>span {
  color: #778579;
  font-size: 11px;
}

.pronunciation b {
  color: #26382d;
  font: 500 12px 'DM Mono', monospace;
}

.pronunciation button {
  display: grid;
  place-items: center;
  width: 22px;
  height: 22px;
  padding: 0 0 0 1px;
  border: 1px solid #c6d1c4;
  border-radius: 50%;
  color: #426e4a;
  background: #fff;
  font-size: 9px;
  line-height: 1;
}

.pronunciation button:hover {
  border-color: #6f9a69;
  color: #fff;
  background: #6f9a69;
}

.sense-block,
.note-section {
  padding: 21px 0 0;
  border: 0;
}

.sense-block {
  margin-top: 0;
}

.sense-block+.sense-block {
  margin-top: 15px;
}

.sense-block h4,
.note-section h4,
.pitfall h4 {
  margin: 0 0 20px;
  color: #234634;
  font: 700 16px 'Noto Sans SC', sans-serif;
}

.sense {
  margin-top: 15px;
}

.sense:first-of-type {
  margin-top: 0;
}

.definition-line,
.detail-line,
.family-section p {
  margin: 0;
  color: black;
  font-size: 15px;
  font-weight: 600;
  line-height: 1.65;
}

.definition-line>b,
.detail-line>b,
.family-section b {
  display: inline;
  min-width: 0;
  margin-right: 7px;
  color: #254737;
  font-size: 15px;

}

.definition-line>b {
  color: black;
  padding: 1px 6px;
  border: 1px solid #d9e0d6;
  border-radius: 3px;
  background: #9495952b;
}

.definition-line span {
  display: inline;
  margin: 0;
}

.definition-line span::before {
  content: '　';
}

.example {
  margin-top: 11px;
  padding: 0 0 0 14px;
  border: 0;
  background: transparent;
}

.example p {
  position: relative;
  margin: 0;
  color: black;
  font-size: 15px;
  font-weight: 500;
  line-height: 1.7;
}

.example p::before {
  content: '•';
  position: absolute;
  left: -16px;
  color: black;
  font-weight: 700;
}

.example p b {
  margin-right: 7px;
  font-weight: 500;
}

.example i,
.phrases i {
  padding: 0 4px;
  color: #8d978d;
  font-style: normal;
}

.detail-line {
  margin-top: 8px;
  color: #46564a;
  font-weight: 400;
}

.detail-line.grammar-warning,
.detail-line.grammar-warning>b {
  color: #b42318;
}

.note-line {
  padding-left: 14px;
}

.note-section {
  padding-top: 27px;
}

.note-section h4 {
  margin-bottom: 19px;
}

.phrases {
  display: grid;
  gap: 19px;
  margin: 0;
  padding: 0 0 0 20px;
}

.phrases li {
  padding-left: 0;
  color: black;
}

.phrases li::marker {
  color: black;
  font-size: 13px;
  font-weight: 700;
}

.phrases li>div {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 9px;
  color: #1d2d23;
  font-weight: 700;
}

.phrases code,
.exam-forms code,
.family-section code {
  padding: 1px 6px;
  border: 1px solid rgba(251, 251, 116, 0.513);
  border-radius: 3px;
  color: black;
  background: rgba(251, 251, 116, 0.513);
  font-size: 16px;
}

.must-master-tag,
.section-source-tag {
  display: inline-flex;
  align-items: center;
  padding: 1px 6px;
  border-radius: 3px;
  font-size: 11px;
  font-style: normal;
  font-weight: 600;
  line-height: 1.5;
}

.must-master-tag {
  color: #245f33;
  background: #dfeedd;
}

.section-source-tag {
  margin-left: 8px;
  color: #5c6e5f;
  background: #edf2ea;
  font-weight: 500;
}

.key-sentences,
.exam-forms {
  display: grid;
  gap: 12px;
  margin: 0;
  padding: 0 0 0 18px;
}

.key-sentences li,
.exam-forms li {
  color: #1d2d23;
  font-size: 14px;
  line-height: 1.65;
}

.key-sentences p {
  margin: 0;
  color: black;
  font-size: 15px;
  font-weight: 500;
}

.key-sentences i {
  padding: 0 4px;
  color: #8d978d;
  font-style: normal;
}

.exam-forms li>div {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.exam-forms code {
  font-size: 14px;
}

.exam-forms span {
  color: #46564a;
  font-size: 13px;
}

.exam-forms p {
  position: relative;
  margin: 8px 0 0;
  padding-left: 10px;
  color: black;
  font-size: 14px;
  font-weight: 500;
}

.exam-forms p::before {
  content: '•';
  position: absolute;
  left: -8px;
  color: black;
  font-weight: 700;
}

.exam-forms p b {
  margin-right: 6px;
  padding: 0 5px;
  border-radius: 3px;
  color: #254737;
  background: #edf2ea;
  font: 600 12px/1.5 'DM Mono', monospace;
}

.exam-forms i {
  padding: 0 4px;
  color: #8d978d;
  font-style: normal;
}

.phrases span {
  color: #2b3b30;
  font-size: 14px;
}

.phrases p {
  position: relative;
  margin: 11px 0 0;
  padding-left: 10px;
  color: black;
  font-size: 15px;
  font-weight: 500;
}

.phrases p::before {
  content: '•';
  position: absolute;
  left: -10px;
  color: black;
  font-weight: 700;
}

.family-section {
  margin: 0;
  padding: 27px 0 0;
  background: transparent;
}

.family-section p+p {
  margin-top: 10px;
}

.family-section p {
  font-weight: 400;
}

.pitfall {
  margin-top: 27px;
  padding: 13px 15px;
  border: 1px solid #eadfc7;
  border-radius: 4px;
  color: #4d4639;
  background: #fcf8ed;
}

.pitfall h4 {
  margin-bottom: 11px;
  color: #9b6f2d;
}

.pitfall p {
  position: relative;
  margin: 7px 0 0;
  padding-left: 14px;
  color: #665d4d;
  font-size: 13px;
  line-height: 1.7;
}

.pitfall p::before {
  content: '•';
  position: absolute;
  left: 0;
}

.memory-status {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-top: 22px;
}

.memory-status small {
  padding: 3px 7px;
  border-radius: 3px;
  color: #56705a;
  background: #e9f0e6;
  font-size: 10px;
}

.mastery-must-master {
  color: #245f33;
  background: #dfeedd;
  font-weight: 700;
}

.mastery-mastered {
  color: #245f33;
  background: #dfeedd;
}

.mastery-familiar {
  color: #85611e;
  background: #f8efd8;
}

.mastery-learning {
  color: #56705a;
  background: #e9f0e6;
}

.actions {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  align-items: center;
  gap: 7px;
  margin-top: 17px;
  padding-top: 17px;
  border-top: 1px solid #dce3d9;
}

.actions button {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #bdcabc;
  border-radius: 4px;
  color: #36503b;
  background: #fff;
  font-size: 12px;
}

.actions .remember {
  border-color: #426e4a;
  color: #fff;
  background: #426e4a;
  font-weight: 700;
}

.actions .remember span {
  color: #dcebd8;
}

.actions button.chosen {
  border-color: #e5cf94;
  color: #d3991f;
  background: #fcf3dc;
}

.card-navigation {
  display: flex;
  justify-content: space-between;
  margin-top: 14px;
}

.card-navigation button {
  padding: 7px 0;
  border: 0;
  color: #436247;
  background: transparent;
  font-size: 12px;
  font-weight: 700;
}

.card-navigation button:disabled {
  color: #b0b9af;
  cursor: not-allowed;
}

.card-navigation span {
  margin: 0 5px;
  font-size: 16px;
}

.actions .remember-action {
  grid-column: auto;
  margin-left: 0;
  padding: 8px 12px;
  border: 1px solid #426e4a;
  border-radius: 4px;
  color: #fff;
  background: #426e4a;
}

.actions .remember-action span {
  margin: 0 0 0 4px;
  color: #dcebd8;
  font-size: 11px;
}

.actions .forgotten-action {
  grid-column: auto;
}

.empty-state {
  margin-top: 17px;
  padding: 54px 20px;
  border: 1px dashed #c1cec0;
  border-radius: 7px;
  color: #667668;
  background: #fbfcf8;
  text-align: center;
}

.empty-state h3 {
  margin: 0;
  color: #253c2c;
  font: 700 20px 'Noto Sans SC', sans-serif;
}

.empty-state p {
  margin: 9px 0 0;
  font-size: 12px;
}

.empty-state button {
  margin-top: 18px;
  padding: 8px 12px;
  border: 0;
  border-radius: 4px;
  color: #fff;
  background: #426e4a;
  font-size: 12px;
}

.review-plan {
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #d5dbd1;
}

.review-plan-heading {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}

.review-plan-heading h3 {
  margin: 0;
  color: #25362c;
  font: 600 16px 'Noto Sans SC', sans-serif;
}

.review-plan-heading span {
  color: #748175;
  font-size: 12px;
}

.review-plan-day {
  margin-top: 18px;
}

.review-plan-day h4 {
  display: flex;
  justify-content: space-between;
  margin: 0;
  color: #5c6e5f;
  font: 600 13px 'Noto Sans SC', sans-serif;
}

.review-plan-day h4 span {
  color: #869287;
  font: 500 11px 'DM Mono', monospace;
}

.review-plan ul {
  margin: 12px 0 0;
  padding: 0;
  list-style: none;
  border-top: 1px solid #e0e5dc;
}

.review-plan li {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 16px;
  align-items: center;
  padding: 12px 2px;
  border-bottom: 1px solid #e0e5dc;
}

.review-plan li>div {
  display: flex;
  min-width: 0;
  gap: 10px;
  align-items: baseline;
}

.review-plan code {
  flex: 0 0 auto;
  color: #263d2b;
  font: 600 14px 'DM Mono', monospace;
}

.review-plan li span {
  overflow: hidden;
  color: #718073;
  font-size: 12px;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.review-plan time {
  color: #7b887c;
  font-size: 11px;
  white-space: nowrap;
}

.review-plan time.due {
  color: #a05b2d;
  font-weight: 700;
}

/* Keep IPA easy to scan on every device. */
.pronunciation {
  gap: 8px;
  font-size: 13px;
}

.pronunciation>span {
  color: #66766a;
  font-size: 12px;
  font-weight: 600;
}

.pronunciation b {
  color: #1d2d23;
  font: 600 16px/1.35 'Noto Sans SC', sans-serif;
  letter-spacing: .2px;
}

.pronunciation button {
  width: 24px;
  height: 24px;
  font-size: 10px;
}

.part-number {
  margin-right: 7px;
  color: #315b3c;
}

.brand-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.mobile-menu,
.sidebar-close,
.sidebar-backdrop {
  display: none;
}

@media (max-width: 1024px) and (pointer: coarse) {
  .app-shell {
    display: block;
    min-height: 100dvh;
  }

  .mobile-menu {
    display: grid;
    place-items: center;
    position: fixed;
    top: 15px;
    left: 16px;
    z-index: 20;
    width: 38px;
    height: 38px;
    padding: 0 0 3px;
    border: 1px solid #cbd6c8;
    border-radius: 6px;
    color: #31563c;
    background: #fbfcf8;
    box-shadow: 0 3px 10px rgba(48, 67, 49, .08);
    font-size: 24px;
    line-height: 1;
  }

  .sidebar {
    position: fixed;
    z-index: 30;
    top: 0;
    bottom: 0;
    left: 0;
    width: min(310px, 84vw);
    min-height: 100dvh;
    padding: 22px 20px;
    overflow-y: auto;
    border-right: 1px solid #d5ded2;
    border-bottom: 0;
    box-shadow: 10px 0 28px rgba(31, 49, 34, .14);
    transform: translateX(-105%);
    transition: transform .24s ease;
  }

  .sidebar-open .sidebar {
    transform: translateX(0);
  }

  .sidebar-backdrop {
    display: block;
    position: fixed;
    z-index: 25;
    inset: 0;
    padding: 0;
    border: 0;
    opacity: 0;
    pointer-events: none;
    background: rgba(24, 37, 27, .3);
    transition: opacity .24s ease;
  }

  .sidebar-open .sidebar-backdrop {
    opacity: 1;
    pointer-events: auto;
  }

  .sidebar-close {
    display: grid;
    place-items: center;
    width: 30px;
    height: 30px;
    padding: 0 0 2px;
    border: 1px solid #d1dad0;
    border-radius: 5px;
    color: #4a5d4d;
    background: #f8faf6;
    font-size: 22px;
    line-height: 1;
  }

  .brand {
    font-size: 21px;
  }

  .main-nav {
    display: grid;
    margin-top: 32px;
    overflow: visible;
  }

  .main-nav button {
    width: 100%;
    white-space: normal;
  }

  .search {
    margin-top: 16px;
  }

  .unit-menu {
    display: block;
    margin-top: 22px;
    overflow: visible;
  }

  .unit-menu button {
    width: 100%;
    margin-top: 4px;
    white-space: normal;
  }

  .sidebar-overview {
    display: block;
    margin-top: 24px;
    padding: 13px 12px 11px;
    overflow: visible;
  }

  .overview-label {
    display: block;
  }

  .sidebar-stat {
    display: grid;
    min-height: 28px;
    padding: 6px 0;
    border-top: 1px solid #e0e5dc;
    border-left: 0;
    white-space: normal;
  }

  .sidebar-stat:first-of-type {
    border-top: 0;
  }

  .mini-progress {
    grid-column: 1 / -1;
  }

  .sidebar-foot {
    display: block;
  }

  .content {
    padding: 62px 24px 48px;
  }

  .study-area {
    margin-top: 12px;
  }
}

@media (max-width: 620px) and (pointer: coarse) {
  .content {
    padding: 58px 12px 40px;
  }

  .mobile-menu {
    top: 13px;
    left: 14px;
  }

  .study-card {
    padding: 20px 16px 22px;
  }

  .actions {
    gap: 6px;
  }

  .actions button {
    padding: 8px 7px;
  }
}
</style>

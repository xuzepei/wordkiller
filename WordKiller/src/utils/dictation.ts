const CJK_AND_FULLWIDTH_RE = /[\u3001-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef]/g
const PLACEHOLDER_TOKENS = new Set([
  'sb',
  'sth',
  "sb's",
  'sb’s',
  "one's",
  'one’s',
  'sb/sth',
  '...',
  '…',
])

export type DictationSegment =
  | { type: 'text'; label: string }
  | { type: 'blank'; index: number; answers: string[]; prefix?: string; suffix?: string }

export type DictationSpec =
  | {
      mode: 'single'
      acceptedAnswers: string[]
      speechText: string
    }
  | {
      mode: 'cloze'
      segments: DictationSegment[]
      blanks: Array<{ index: number; answers: string[] }>
      speechText: string
    }

/** Strip CJK/fullwidth chars and collapse inner whitespace while keeping a single trailing space during typing. */
export function sanitizeTypingValue(value: string): string {
  return value
    .replace(CJK_AND_FULLWIDTH_RE, '')
    .replace(/\s+/g, ' ')
    .replace(/^\s+/, '')
}

/** Fully normalize a dictation input or expected word for exact comparison. */
export function normalizeDictationText(value: string): string {
  return sanitizeTypingValue(value).trim()
}

function stripTrailingNoise(raw: string): string {
  return raw
    .replace(/（[^）]*）/g, '')
    .replace(/\s+/g, ' ')
    .trim()
}

function isPlaceholderCore(core: string): boolean {
  const lower = core.toLowerCase()
  return PLACEHOLDER_TOKENS.has(lower) || /^\.{2,}$/.test(lower)
}

/** Build natural spoken text for Web Speech API from dictionary notation. */
export function buildDictationSpeechText(rawWord: string): string {
  const cleaned = stripTrailingNoise(rawWord)
  const eqMatch = cleaned.match(/^(.+?)\s*\(=\s*([^)]+)\)$/)
  const base = eqMatch ? eqMatch[1]!.trim() : cleaned

  return base
    .replace(/\(\s*\.\.\.\s*\)/g, ', ')
    .replace(/\.\.\.|…/g, ', ')
    .replace(/\s*\/\s*/g, ' / ')
    .replace(/\bsb\/sth\b/gi, 'somebody or something')
    .replace(/\bsb['’]s\b/gi, "somebody's")
    .replace(/\bsb\b/gi, 'somebody')
    .replace(/\bsth\b/gi, 'something')
    .replace(/\s+\/\s+/g, ' or ')
    .replace(/[()]/g, ' ')
    .replace(/\s*,\s*/g, ', ')
    .replace(/(?:,\s*)+/g, ', ')
    .replace(/^,\s*|,\s*$/g, '')
    .replace(/\s+/g, ' ')
    .trim()
}

/** Parse a word or phrase template into either single-box or cloze-blank dictation mode. */
export function parseDictationSpec(rawWord: string): DictationSpec {
  const cleaned = stripTrailingNoise(rawWord)
  const eqMatch = cleaned.match(/^(.+?)\s*\(=\s*([^)]+)\)$/)
  if (eqMatch) {
    const left = normalizeDictationText(eqMatch[1]!)
    const right = normalizeDictationText(eqMatch[2]!)
    const accepted = Array.from(new Set([left, right].filter(Boolean)))
    return {
      mode: 'single',
      acceptedAnswers: accepted,
      speechText: buildDictationSpeechText(cleaned),
    }
  }

  // Collapse spaced slashes like "in / into" into a single branch token "in/into".
  const normalizedSlashes = cleaned.replace(/\s*\/\s*/g, '/')
  const rawTokens = normalizedSlashes.split(/\s+/).filter(Boolean)

  const hasTemplateSyntax = rawTokens.some((token) => {
    const core = token.replace(/^[()]+|[()]+$/g, '')
    if (isPlaceholderCore(core)) return true
    if (core.includes('/') && !isPlaceholderCore(core)) return true
    return false
  })

  if (!hasTemplateSyntax) {
    return {
      mode: 'single',
      acceptedAnswers: [normalizeDictationText(cleaned)],
      speechText: buildDictationSpeechText(cleaned),
    }
  }

  const segments: DictationSegment[] = []
  const blanks: Array<{ index: number; answers: string[] }> = []

  for (const token of rawTokens) {
    const prefixMatch = token.match(/^(\(+)(.*)$/)
    const prefix = prefixMatch ? prefixMatch[1]! : ''
    const rest = prefixMatch ? prefixMatch[2]! : token
    const suffixMatch = rest.match(/^(.*?)(\)+)$/)
    const core = suffixMatch ? suffixMatch[1]! : rest
    const suffix = suffixMatch ? suffixMatch[2]! : ''

    if (!core || isPlaceholderCore(core)) {
      segments.push({ type: 'text', label: token })
      continue
    }

    const answers = Array.from(
      new Set(
        core
          .split('/')
          .map((item) => normalizeDictationText(item))
          .filter(Boolean),
      ),
    )

    if (!answers.length) {
      segments.push({ type: 'text', label: token })
      continue
    }

    const index = blanks.length
    blanks.push({ index, answers })
    segments.push({
      type: 'blank',
      index,
      answers,
      prefix: prefix || undefined,
      suffix: suffix || undefined,
    })
  }

  if (!blanks.length) {
    return {
      mode: 'single',
      acceptedAnswers: [normalizeDictationText(cleaned)],
      speechText: buildDictationSpeechText(cleaned),
    }
  }

  return {
    mode: 'cloze',
    segments,
    blanks,
    speechText: buildDictationSpeechText(cleaned),
  }
}

/** Map a pasted full-phrase string (e.g. "cut sth into sth" or "cut into") onto cloze blanks when possible. */
export function distributePastedTextToBlanks(
  pasted: string,
  blanks: Array<{ index: number; answers: string[] }>,
): string[] | null {
  const words = normalizeDictationText(pasted)
    .replace(/[()]/g, ' ')
    .split(/\s+/)
    .filter((token) => token && !isPlaceholderCore(token))

  if (words.length <= 1) return null

  const filled = Array.from({ length: blanks.length }, () => '')
  for (let i = 0; i < Math.min(words.length, blanks.length); i += 1) {
    filled[i] = words[i]!
  }
  return filled
}

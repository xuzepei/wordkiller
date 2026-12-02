---
name: word-study
description: Analyze an English word list for Chinese-speaking learners, especially middle-school students, and format the result as a clean print-friendly study document. Use when the user provides vocabulary and asks for British IPA, parts of speech, English and Chinese meanings, noun countability and plurals, verb transitivity/linking behavior and irregular forms, adjective comparison and antonyms, school-level phrases and collocations with examples, word roots/families, or exam-ready usage for every sense.
---

# Word Study

## Goal

Turn a supplied English word list into accurate, learner-friendly vocabulary notes. Explain each word's pronunciation, meanings, grammar behavior, word-family relationships, and usage without inventing forms or forcing a false one-to-one translation.

## Workflow

1. Identify the learner profile: school year, target (`日常 / 中考 / 高考`) and detail level (`基础 / 标准 / 进阶`). If unspecified, use `初中 + 中考 + 标准`; state this once in the document scope, not in every entry.
2. Parse the input as words separated by lines, commas, semicolons, bullets, spreadsheet cells, or other obvious delimiters. Preserve the user's order unless the user requests alphabetical or another explicit ordering; remove accidental duplicates unless the user asks to retain them. Do not add a separate “词目” index section unless the user requests one.
3. Normalize capitalization only for analysis. Keep the original spelling visible. Flag likely typos or ambiguous items briefly; if the intended word is clear, state the correction and continue.
4. Determine the common parts of speech and senses appropriate to the learner profile. Do not omit a common school-level noun/verb/adjective use, but do not add rare, archaic, specialist, or beyond-level senses merely for completeness.
5. Fill the required fields below. If a word has multiple parts of speech, create an independent subsection for each part of speech and put that part of speech's definitions, grammar, and examples only inside its own subsection. Never stack several parts of speech in one summary line and then mix their meanings.
6. Estimate both the everyday usage frequency and the middle/high-school entrance-exam frequency for every supplied word or phrase. Use 高 / 中 / 低 internally as learner-oriented estimates rather than exact corpus statistics. Derive an importance rating from the two estimates and display only the British IPA and 1–5 `⭐` symbols beside the word heading; do not print separate frequency lines.
7. Select common phrases, fixed expressions, collocations, phrasal verbs, and exam-relevant sentence patterns appropriate for the learner profile. Give a Chinese meaning and one bilingual example for every selected phrase.
8. Write one short, natural example for every listed word sense. Put the English example and its Chinese translation on the same line using the format `- 例句：English sentence  /  中文翻译`, with exactly two spaces on each side of `/`.
9. Apply the print layout rules below. Unless the user requests a screen-only answer, structure the result as a clean A4-friendly study document.
10. Self-check pronunciation, frequency labels, part of speech, inflection, transitivity, phrase meaning, layout consistency, and whether each example actually demonstrates the stated sense or phrase. Prefer a reliable dictionary or other available reference for unfamiliar, rare, irregular, or ambiguous words. Run `scripts/validate_word_study.py` for generated Markdown when the script is available.

## Learner Scope And Defaults

- `基础`：保留教材核心义项、1–2 个高价值搭配和必要的易错点；适合初一、初二或首次学习。
- `标准`：保留常见义项、2–4 个高价值搭配、必要的词族和易错点；这是默认档，适合初三中考复习。
- `进阶`：可扩展到 4–6 个搭配、较常见的书面义和高考相关词族；不要为凑数量加入低价值内容。
- 高中或高考请求可保留更书面的高频义项；初中请求优先课本、生活和中考阅读中真正会遇到的用法。
- 专有名词、课文文化词和菜名默认只给最必要的释义、一个例句和 1–2 个相关表达，除非用户明确要求扩展。

## Required Entry Format

Use one heading per word. For words with multiple parts of speech, number the independent headings, such as `#### 1. 名词 noun`, `#### 2. 动词 verb`, and `#### 3. 形容词 adjective`. Put the corresponding English definition, Chinese definition, grammar information, and examples directly under the matching heading. When there is only one part of speech, numbering that heading is optional.

```markdown
### word  /…/     ⭐⭐⭐⭐⭐

（音标和星级直接显示在词目标题中；同形异音时在标题中分别列出音标。）

#### 1. 名词 noun（可数名词 / 不可数名词 / 可数或不可数名词 / 单复数同形，如适用）
- 释义：英文释义	中文释义
- 例句：英文例句  /  中文翻译
- 单数与复数：… → …；不规则变化、通常无复数或单复数同形时说明

#### 2. 动词 verb（如适用）
- 释义：英文释义	中文释义
- 例句：英文例句  /  中文翻译
- 类型：及物 / 不及物 / 既可及物也可不及物；系动词、助动词、情态动词或短语动词也要标明
- 变化：原形 — 过去式 — 过去分词；不规则时明确标注
- 常见句型与介词：例如 `verb + object`、`verb + to`、`verb + with`；只列常用搭配，并说明含义

#### 3. 形容词 adjective（如适用）
- 释义：英文释义	中文释义
- 例句：英文例句  /  中文翻译
- 比较级与最高级：…；说明 `-er/-est`、`more/most` 或不规则变化
- 反义词：…；没有固定反义词时说明

#### 常用短语与考试搭配

每个短语必须独占一个短语块，不得把多个短语用分号堆在同一行。每个短语块必须包含中文释义和一个双语例句；仅当结构本身涉及介词、动词形式、动名词/不定式、词序或易混搭配时，才补充简短的结构/用法说明。

#### 1. `phrase / pattern`     中文释义

- 例句：英文例句  /  中文翻译

如有必要，再添加：

- 结构/用法：仅说明该短语特有且会影响正确使用的语法或搭配限制。

优先列出中学和中高考常见搭配；每个短语都必须有独立例句和独立翻译。普通名词、形容词等搭配不添加泛化的“按短语整体使用”说明。
- 需要区分易混结构时，补充简短提示，例如 `be interested in doing` 而不是 `be interested to doing`。

#### 5. 词族与词根
- 基本词根/词干：…
- 相关形式：动词 …、名词 …、形容词 …、副词 …（标注词性和中文义）
- 联系：用一两句话说明各形式如何由核心意义联系起来。若只是拼写相近而非可靠的同源词，明确说明。
- 记忆方法：用构词拆分、词形变化、常见搭配或易混词对比给出一条简短、可靠、适合中学生的记忆提示；不要编造牵强的谐音或词源。

#### 易错点（仅在有必要时）
- `易错点：` …；用最短的对比说明正确结构或含义。

#### 英美差异（仅在有必要时）
- `英美差异：` …；只说明会影响中学阅读、听力、写作或考试选择的差异。

#### 其他词性（如适用）
- 每种其他词性都单独设置小节，并按“英文释义与中文释义（Tab 分隔）→ 例句（英文/中文）→ 语法信息”的顺序呈现。
```

The exact headings may be shortened for a very long list, but every applicable requirement must remain present. A compact table may summarize pronunciation and parts of speech, followed by complete per-word entries.

## Print Layout

- Use an A4 portrait-friendly, black-and-white-safe layout by default: black text, white background, and restrained use of bold. The requested `⭐` importance rating may appear beside each word heading as a text marker and must not be the only place where essential definitions or grammar information is provided.
- Prefer stacked headings and bullets over wide tables. Use tables only for a compact summary with no more than four short columns; never use a table to place an English example and its translation side by side.
- Begin with a clear title such as `中学英语单词学习笔记`, followed by the word-list scope and (when known) learner level. Do not add decorative cover pages unless requested.
- When alphabetical order is requested, sort complete word/phrase entries by their English heading, case-insensitively, and place each full entry block under the sorted heading. Omit the separate “词目” index section unless explicitly requested.
- Use a consistent hierarchy: document title, word heading, independent part-of-speech heading, labelled fields, and phrase blocks. Put each English example and its Chinese translation together on one line, prefixed with `例句：`, and separate them with `  /  `.
- Keep word headings with the first lines of their entry. Avoid orphan headings, split phrase blocks, or an English example separated from its translation across pages. Keep each phrase, its example, and its translation together.
- For long lists, insert real page breaks at sensible boundaries, normally before a new word or after roughly 3–5 complete word entries. Do not split a single phrase and its example merely to balance pages. For Markdown or plain text, use a horizontal rule and a clear word heading as the page boundary marker.
- Use readable print sizing: approximately 10.5–11 pt body text, 14–16 pt word headings, 1.15–1.3 line spacing, and moderate margins. Preserve enough white space for handwritten notes without leaving large empty areas.
- Add page numbers in the footer when generating a document file. Repeat a short header such as `中学英语单词学习笔记` on subsequent pages when the output format supports headers.
- If the user explicitly asks for a printable file, create a DOCX or PDF when the available document tooling supports it; otherwise provide print-ready Markdown/HTML and state the format limitation briefly. Keep the content itself complete in either format.

## Analysis Rules

- Use British English pronunciation. Give `/.../` phonemic notation with primary stress where appropriate; list a second pronunciation only when it represents a real common distinction.
- Give both a plain English definition and a natural Chinese equivalent. Keep senses separate when their grammar, translation, or usage differs. Avoid translating every sense with the same Chinese word when that hides the distinction.
- When a word has multiple parts of speech, label each part of speech separately and place its corresponding definitions directly under that label. For example, create a noun section and a verb section for `guide`; do not mix “导游；指南；指导” in one block.
- For frequency labels, use 高 when the word or phrase is common in daily English, school textbooks, or standard exam tasks; use 中 when it is common in particular topics, reading passages, or written English; use 低 when it is uncommon, highly specialized, proper-name-related, or limited to a specific cultural context. These are learner-oriented estimates, not exact corpus counts.
- Distinguish everyday usage frequency from exam frequency. A word can have medium everyday frequency but high exam frequency because its grammar, phrase, or topic is frequently tested. If only a particular sense or phrase is frequent in exams, state that in the note.
- Derive importance from the two internal frequency estimates and show only the stars beside every word heading, using the exact layout `word  /IPA/     ⭐⭐⭐⭐⭐`. Use `⭐⭐⭐⭐⭐` for 高/高; `⭐⭐⭐⭐` for 高/中 or 中/高; `⭐⭐⭐` for 中/中, 高/低, or 低/高; `⭐⭐` for 中/低 or 低/中; and `⭐` for 低/低. Do not print the labels “重要性：”, “英式音标：”, “日常使用频率：” or “中高考出现频率：” in each entry.
- For nouns, put the countability directly in the noun heading: `名词 noun（可数名词）`, `名词 noun（不可数名词）`, `名词 noun（可数/不可数名词）`, or `名词 noun（单复数同形）`, as appropriate. Distinguish countability by sense when necessary, and retain a short explanation and plural information below the heading. Include irregular plurals such as `child → children`, and say when a noun is normally plural or has no ordinary plural.
- For verbs, classify transitivity by sense. Distinguish linking verbs (`be`, `become`, `seem`, etc.), auxiliaries, modals, and phrasal verbs from ordinary transitive/intransitive verbs. Give past and past participle for every irregular verb; for regular verbs, show the forms when useful. List only common following prepositions or patterns, such as `depend on`, `listen to`, or `provide somebody with something`.
- For adjectives, give the actual comparative and superlative. For forms that do not normally take direct `-er/-est`, explicitly write `more/most` or the irregular forms. Include a common antonym when one exists; do not present an unrelated opposite as a fixed antonym.
- For phrases, prioritize expressions that occur frequently in the learner's textbooks, reading passages, writing tasks, and target examinations. Use about 1–2 high-value phrases in `基础`, 2–4 in `标准`, and 4–6 in `进阶`; add more only when the word has several important senses or the user requests completeness.
- For each phrase, show the exact pattern and its meaning. Include common prepositions, infinitive/gerund patterns, object placement in phrasal verbs, and whether a structure is formal, informal, or restricted to a particular sense when that affects correctness.
- Include useful exam-oriented patterns such as `be used to doing`, `used to do`, `used to be`, `as soon as`, `not only ... but also ...`, `spend time doing`, `prevent somebody from doing`, and `the more ..., the more ...` when they genuinely belong to the supplied word. Do not force unrelated grammar patterns into an entry.
- Make phrase examples natural and moderately challenging: use common school vocabulary and contexts such as school, family, health, environment, technology, travel, reading, and daily life. Avoid obscure idioms, slang, and sentences that are too simple to show the construction.
- For word families, prioritize vocabulary commonly found in middle-school and high-school textbooks, entrance-exam reading, and writing tasks. Prefer high-value forms such as `comfort → comfortable → comfortably`, `victory → victorious`, or `guide → guidance`; exclude rare, archaic, specialist, or low-value forms merely to fill the section. If there is no direct exam-level derivative, give a useful common related word, compound, inflection, or contrast instead. Explain the base/stem and semantic relationship without claiming that similar-looking words share an etymological root.
- Keep a word family focused: normally give 2–4 useful forms and identify the most important form to remember. Do not list a derivative solely because it is morphologically possible. If there is no useful derivative, use a common compound, inflection, or contrast and say what the learner should actually remember.
- Add one concise, reliable memory method to every word-family section. Prefer morphology, compound-word splitting, spelling rules, collocation-based memory, or contrast with an easily confused word; do not invent forced homophones or unsupported etymologies.
- Add `易错点` only when it prevents a likely student error. Prefer high-value contrasts such as `borrow ... from` vs `lend ... to`, `forget to do` vs `forget doing`, `sick` vs `ill`, `surprised` vs `surprising`, or `breath` vs `breathe`; do not add a generic warning to every entry.
- For British English output, add a brief `英美差异` note only when it is useful for a Chinese-speaking learner's reading, listening, writing, or exam choice, such as `holiday` vs American `vacation`, `underground` vs American `subway`, or spelling differences. Do not turn routine entries into regional-language essays.
- Treat the star rating as a learning priority, not a precise statistical score. In addition to frequency, consider textbook centrality and exam value: a core school word or highly testable grammar pattern should not receive fewer than four stars merely because it is topic-specific; a proper name normally receives one or two stars unless it is required by the supplied text. Keep the internal 高/中/低 estimates, but do not print their labels.
- Treat proper nouns, abbreviations, regional variants, archaic senses, and rare technical senses as such. Include them only when the user asks or when they are necessary to disambiguate the supplied word.
- Keep examples short and realistic. Use the target word exactly as the analyzed form, show the relevant construction, and avoid examples whose meaning depends on advanced idioms. One example is required per listed sense, not merely one per spelling.
- Put every English example and Chinese translation on the same line. Use `例句：English sentence  /  中文翻译`, with exactly two spaces before and after `/`; do not use semicolons, parentheses, or a table cell as the separator.
- Keep phrase examples separate from sense examples. A phrase example must visibly contain the full phrase or pattern and should demonstrate the stated grammar; do not count a bare-word example as a phrase example.
- Put every common phrase in its own block and do not put multiple phrases in one semicolon-separated paragraph. Number the phrase blocks directly as `#### 1. `phrase`     中文释义`, `#### 2. `phrase`     中文释义`; do not write labels such as “短语 1” or “短语 2”. In the phrase and pattern titles within “常用短语与考试搭配”, abbreviate `somebody` as `sb` and `something` as `sth` (for example, `remind sb to do sth`). Keep full forms in natural example sentences and in the main word title when that is the supplied item. Each block must show the phrase and Chinese meaning on the same line with a visible gap, followed by one same-line example in the format `例句：English sentence  /  中文翻译`. Add a concise structure/use note only when a preposition, verb form, word order, or easily confused pattern needs explicit guidance; never add a generic filler note.
- Put the English and Chinese definitions on the same line with a real tab between them. For numbered meanings, use `##### 1. 释义：the air that you take into and send out of your lungs	呼吸的空气`. Put the example immediately below the definition, then place grammar information such as countability, verb type, inflection, comparison forms, or usage notes after the example. Do not put the Chinese definition on a separate line.
- If a word has many dictionary senses, prioritize common meanings suitable for the learner and say “常见义项” rather than producing an exhaustive dictionary entry. If the user requests exhaustive coverage, expand the list while preserving the same structure.
- Write document content for paper review: avoid long unbroken paragraphs, excessively dense tables, tiny text, coloured highlights, and links that are necessary to understand a definition. Put optional notes after the core definition and example so the main study material remains easy to scan.

## Output Quality Checks

- Check that every input word appears exactly once in the final ordered result.
- Check that every meaning has both English and Chinese definitions and its own bilingual example.
- Check that every definition uses one line with the English and Chinese meanings separated by a real tab; numbered meanings use `##### 1. 释义：English definition	中文释义`. Check that each example immediately follows its matching definition, before grammar information.
- Check that multi-part-of-speech words have independent labelled sections and that each meaning appears under the correct part of speech.
- Check the internal everyday and exam frequency estimates using only 高 / 中 / 低, but do not print separate frequency lines in the document.
- Check that every word heading displays the IPA and an importance rating of 1–5 `⭐` symbols in the exact requested layout, and that the stars match the internal frequency estimates.
- Check that every noun heading directly states its countability, such as 可数名词、不可数名词、可数/不可数名词 or 单复数同形.
- Check that every word has a focused list of common school-level phrases or explicitly says that no fixed phrase is common. Check that every listed phrase has its own English example and Chinese translation.
- Check that `somebody` and `something` are written as `sb` and `sth` in phrase titles and pattern labels under “常用短语与考试搭配”.
- Check that every example uses exactly one `/` separator with two spaces on both sides between the English sentence and its Chinese translation, and that no phrase block contains multiple phrases on one line.
- Check that the grammar labels agree with the example: a transitive verb should have an object, an intransitive verb should not be forced to take one, and a linking verb should connect to a complement.
- Check irregular forms and comparison forms separately; do not infer them from spelling alone.
- Check that prepositions and phrase patterns are idiomatic, that phrase examples contain the complete pattern, and that word-family entries are common enough for a middle-school learner.
- Check that every word-family entry prioritizes middle/high-school vocabulary; remove rare or specialist derivatives unless they are necessary for the supplied word's meaning. When no direct exam-level derivative exists, provide a common related word, compound, inflection, or contrast instead of writing “无常用中高考派生词” or “无常用派生词”.
- Check that every phrase block puts its Chinese meaning on the phrase heading line after a visible gap and does not retain a separate `- 中文释义：` line.
- Check that every word-family section contains one useful `记忆方法：` line and that the method is based on a real word form, spelling pattern, collocation, or clear contrast.
- Check that the output matches the requested learner profile and does not exceed the phrase/detail limits for that profile without a clear reason.
- Check that `易错点` and `英美差异` appear only when they provide concrete learning value, and that each warning gives the correct contrasting form or usage.
- Check that the star rating reflects frequency together with textbook and exam priority, especially for core school words and proper names.
- Check that the result remains readable in A4 portrait, that no required information depends on colour, that headings are consistent, and that page boundaries do not separate a phrase from its example and translation.
- If confidence remains low after checking available references, label the uncertainty rather than presenting a guess as fact.

When the user supplies no words, ask them to provide a list and optionally specify level, output language, and whether to include only common senses. Default to Chinese explanations, British English, common school-level senses, and the format above.

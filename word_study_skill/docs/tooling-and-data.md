# 工具链、数据流与工程差异分析

本文档分析仓库中的自动化脚本（`word-study/scripts/validate_word_study.py`、`scripts/build_vocabulary_yaml.py`）和现有产物（`word-study-a4.md`、`data/people-education-grade-8-semester-1.yaml`），并记录实测发现的规范与工具链实现差异。

## 1. 数据流总览

```text
词汇表输入
   │
   ▼  (遵循 word-study/SKILL.md 规范)
Markdown 学习笔记 (如 word-study-a4.md)
   ├──▶ word-study/scripts/validate_word_study.py   ──▶ 格式合规校验 (OK / FAIL)
   └──▶ scripts/build_vocabulary_yaml.py           ──▶ 结构化 YAML (data/*.yaml)
```

## 2. Markdown 校验器：`word-study/scripts/validate_word_study.py`

### 2.1 校验规则与正则

脚本（86 行）通过 `split_entries()` 按行首 `^## ` 将整篇文档切分为多个词条块，然后逐一检验以下规则：

| 检查项 | 校验逻辑 / 正则 | 说明 |
| --- | --- | --- |
| 词条切分 | `re.split(r"(?=^##\s+)", text, flags=re.MULTILINE)` | 仅识别二级标题 `## ` 开头的词条 |
| 字母序与去重 | `normalized == sorted(normalized)`（`casefold()`）及 `Counter` | 要求所有 `## ` 标题按不区分大小写的字母序排列且无重复 |
| 词条标题格式 | `^##\s+(.+?)\s{2,}/.+?/\s+⭐{1,5}\s*$` | 词目与音标间至少 2 个空格，结尾为 1–5 颗星 |
| 必备章节 | `"#### 常用短语与考试搭配"`、`"#### 词族与词根"`、`"记忆方法："` | 缺少任一标记即报错 |
| 释义行格式 | `(?:^- 释义：\|^#####\s+\d+\.\s+释义：).+\t\S+` | 强制要求英文释义与中文释义间存在真实 `\t` |
| 例句分隔格式 | `^- 例句：.*  /  .+$` | 强制 `/` 左右各两个空格 |
| 短语标题格式 | `^####\s+\d+\.\s+\`[^\`]+\`\s+\S` | 当编号四级标题内含反引号 `` ` `` 时，必须符合短语+空格+中文释义格式 |
| `sb`/`sth` 约束 | `"somebody" in line or "something" in line` | 逐行全文匹配（含释义、例句等所有行） |

## 3. YAML 转换器：`scripts/build_vocabulary_yaml.py`

### 3.1 解析逻辑与输出结构

脚本（300 行）面向按单元组织的词表 Markdown，将内容解析为层次化的字典并由内置 `dump_yaml()` 输出（使用 `json.dumps(..., ensure_ascii=False)` 序列化标量以保证 YAML 安全性，不依赖第三方 PyYAML）。

脚本当前在 `build_document()` 中**硬编码**了教材元信息：

```python
document = {
    "edition": "人教版",
    "grade": 8,
    "semester": "上册",
    "level": "初二",
    "mode": "基础版",
    "source_markdown": source.name,
    "units": [],
}
```

其支持识别的章节与字段映射如下：

- **单元划分**：`^## Unit\s+(\d+)\s*$` 触发新单元创建；词条必须出现在 `Unit` 标题之后，否则抛出 `ValueError`。
- **词条标题**：`^## (?!Unit\b)(.+?)  /(.+)/\s+(⭐+)\s*$` 提取 `term`、`ipa_uk` 与 `priority`（星数长度）。
- **词性小节**：`^#### (?!\d+\. \`)(.+)$` 提取 `label`，正则匹配英文词性词（`noun`、`verb`、`adjective` 等）及 `（...名词）` 中的可数性，随后解析 `- 释义：` / `##### N. 释义：`、`- 例句：`、`- 可数性：`、`- 类型：`、`- 变化：`（按 `—` 拆为 `base` / `past` / `past_participle` + 可选 `note`）、`- 比较级与最高级：`、`- 反义词：`。
- **扩展小节**：识别 `#### 常用短语与考试搭配`、`#### 词族与词根`、`#### 易错点`、`#### 易混结构`、`#### 英美用法提示`、`#### 常考变形`。
- **兜底处理**：`finish_entry()` 会为缺少 `word_family` 或部分子字段的词条补全默认 `stem`、`related`、`recommended` 与 `memory_tip`。

### 3.2 示例数据集统计

对仓库现有产物执行实测统计：

- `word-study-a4.md`：共 15,790 行，包含 8 个单元（`Unit 1`—`Unit 8`）与 545 个词条。
- `data/people-education-grade-8-semester-1.yaml`：共 19,703 行，完整映射上述 8 个单元及 545 个词条的结构化数据。

## 4. 规范、脚本与示例产物间的已知差异

对比 `word-study/SKILL.md`、两个 Python 脚本及 `word-study-a4.md`，存在以下需要留意的不一致点（后续演进或自动化集成时建议优先对齐）：

1. **词条标题层级不一致（`###` vs `##`）**
   - `word-study/SKILL.md` 模板示例中使用三级标题 `### word  /…/     ⭐⭐⭐⭐⭐`。
   - `validate_word_study.py`、`build_vocabulary_yaml.py` 与 `word-study-a4.md` 均使用二级标题 `## word  /…/     ⭐⭐⭐⭐⭐`。直接按 `SKILL.md` 模板输出 `###` 将导致校验器提取不到任何词条（返回 0 entries）。
2. **词族标题编号不一致（`#### 5. 词族与词根` vs `#### 词族与词根`）**
   - `word-study/SKILL.md` 示例写为 `#### 5. 词族与词根`。
   - `validate_word_study.py` 严格检查子串 `"#### 词族与词根"`，`build_vocabulary_yaml.py` 也精确匹配 `"#### 词族与词根"`。若带上 `5.` 会导致校验失败且无法解析词族。
3. **单元标题与字母排序校验冲突**
   - 实际运行 `python3 word-study/scripts/validate_word_study.py word-study-a4.md` 会报错失败：因为校验器将 `## Unit 1`..`## Unit 8` 误判为词条并报告缺少短语/词族/记忆方法，同时教材按单元分组的词汇顺序也触发 `word headings are not alphabetically sorted`。
   - `SKILL.md` 第 2 步也规定“默认保留用户提供顺序”，仅在明确要求时按字母排序，这与校验器强制全局字母序存在设计冲突。
4. **`somebody`/`something` 检查范围过宽**
   - `SKILL.md` 明确要求仅在“常用短语与考试搭配”的短语和句型**标题**中使用 `sb`/`sth`，而在自然例句和主标题中保留完整词形。
   - `validate_word_study.py` 第 66 行对词条的**每一行**执行 `"somebody" in line or "something" in line`，导致 `word-study-a4.md` 中部分英文释义（如 `ready to do sth` 下的 `prepared or willing to do something soon`）或例句触发误报 `use sb/sth in phrase labels`。
5. **扩展小节与语法字段命名差异**
   - `SKILL.md` 使用 `- 单数与复数：`、`#### 易错点`、`#### 英美差异`；
   - `word-study-a4.md` 与 `build_vocabulary_yaml.py` 额外或替代使用了 `- 可数性：`、`#### 常考变形`、`#### 易混结构`、`#### 英美用法提示`。
6. **YAML 转换器元信息硬编码**
   - `scripts/build_vocabulary_yaml.py` 将年级、版本、学期等元数据直接写死在代码中，复用至其他教材或年级时需改为 CLI 参数或从文档头部解析。

# `word-study` Skill 技术文档

本文档基于仓库现有文件梳理 `word-study` Skill 的设计定位、指令规范、输出格式、校验工具与数据转换流水线。

## 1. 核心定位与目标

`word-study` 是一个面向中文英语学习者（默认聚焦中国中学生与中/高考备考）的词汇学习笔记生成 Skill。它接收用户提供的英文词汇列表，自动输出**黑白打印友好、A4 纵向排版**的结构化 Markdown 学习文档，涵盖：

- 英式音标（IPA）与基于使用/考试频率的 1–5 星优先级评定
- 分词性独立编排的英汉双语释义与一一对应双语例句
- 词法与句法信息（名词可数性与复数、动词及物性/系动词类型与变化、形容词比较级/最高级与反义词等）
- 分级高频短语/考试搭配（含独立双语例句与必要的结构限制说明）
- 词族、词根与可靠记忆方法
- 必要时的易错点对比与英美差异提示

## 2. 仓库文件索引

| 路径 | 角色 | 说明 |
| --- | --- | --- |
| `word-study/SKILL.md` | Skill 核心规范 | 定义工作流、学习者档位、词条 Markdown 模板、排版规则、分析规范与质检项 |
| `word-study/agents/openai.yaml` | Agent UI 配置 | 定义展示名称 `Word Study`、简述与默认提示词（`$word-study`） |
| `word-study/scripts/validate_word_study.py` | Markdown 格式校验器 | 检查标题格式、星级、Tab 释义分隔、例句 `/` 分隔、短语标题、`sb`/`sth` 约束与字母排序 |
| `scripts/build_vocabulary_yaml.py` | 结构化转换脚本 | 将按单元组织的 `word-study` Markdown 文档解析并导出为项目 YAML 数据 |
| `word-study-a4.md` | 示例生成产物 | 人教版八年级上册（Unit 1—Unit 8，共 545 个词条）A4 学习笔记 |
| `data/people-education-grade-8-semester-1.yaml` | 示例结构化数据 | 由 `word-study-a4.md` 转换生成的 YAML 词库文件 |

## 3. 文档导航

- [规范与格式详解](specification.md)：拆解 `word-study/SKILL.md` 的 10 步工作流、三档学习者深度、词条结构、分析细则与质检清单。
- [工具链、数据流与工程差异](tooling-and-data.md)：分析校验脚本与 YAML 转换脚本的实现细节、字段映射关系，以及当前规范文本与脚本/示例产物之间的已知差异。

## 4. 快速使用

### 作为 Skill 触发

在支持该 Skill 的 Agent 中提供词汇列表即可触发（`word-study/agents/openai.yaml` 中的默认提示词如下）：

```text
Use $word-study to create a print-friendly study document with British pronunciation, school-level phrases, and exam-ready bilingual examples.
```

用户未指定具体学段与目标时，默认采用 **`初中 + 中考 + 标准`**。若未提供词汇，Skill 会引导用户补充词表及可选的学段/详略要求。

### 校验与数据导出命令

```bash
# 校验生成的 Markdown 文档格式
python3 word-study/scripts/validate_word_study.py <path/to/document.md>

# 将按 Unit 组织的 Markdown 转换为 YAML 数据
python3 scripts/build_vocabulary_yaml.py word-study-a4.md data/people-education-grade-8-semester-1.yaml
```

> 使用前请先阅读 [工具链、数据流与工程差异](tooling-and-data.md) 中关于 `##` / `###` 标题层级与 `Unit` 分组对校验器影响的说明。

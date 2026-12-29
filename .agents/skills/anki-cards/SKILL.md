---
name: anki-cards
description: Create or modify Anki cards in ankinotes/*.org. Use when the user asks to make or add Anki cards, distill cards from org-roam notes, or edit existing Anki notes. These files are Anki notes and do not follow the org-roam index/TOC conventions.
---

# Anki 卡片

创建或修改 `ankinotes/*.org` 时使用；这些文件默认是 Anki 笔记，不套用 org-roam 主索引和 TOC 结构。

- Deck 按来源笔记所在的 `roamnotes/` 大类目录决定：`RoamCards::<大类目录名>`，写入 `ankinotes/<目录名小写>.org`，例如 `Trading/` 的笔记 → `RoamCards::Trading` → `ankinotes/trading.org`，`C++/` → `RoamCards::C++` → `ankinotes/cpp.org`（文件名中的 `+` 写作 `p`）。一个大类一个文件、一个 Deck。文件不存在时直接新建，以 `#+title: <大类目录名>` 开头、`* Deck` 为唯一一级标题，在其 property drawer 中填写 `:ANKI_DECK:`。不来自 `roamnotes/` 笔记的卡片，先请用户指定 Deck。
- 每张卡片是 Deck 下的二级标题，主题根据内容确定；字段使用三级标题，名称由 Note Type 决定。
- 新卡片的 property drawer 只填 `:ANKI_NOTE_TYPE: <支持的类型名称>`，名称按下表原样填写。牌组继承自 Deck，不在卡片中重复填写 `:ANKI_DECK:`。
- 不预填 `:ANKI_NOTE_ID:` 或 `:ANKI_NOTE_HASH:`，由同步流程生成；编辑已有卡片时保留已有同步字段。
- 完成标准：结构和所选类型的必填字段完整，检查通过，并已推送到 Anki（见「推送到 Anki」；Anki 没打开时说明未推送）。

## 支持的 Note Type

| `ANKI_NOTE_TYPE` | 字段（三级标题） | 填写要求 |
|---|---|---|
| `CC Basic` | `Front` / `Back` / `Source` | `Front`、`Back` 必填；`Source` 可选 |
| `CC Basic (R)` | `Front` / `Back` / `Source` | 同上 |
| `CC Cloze` | `Text` / `Back` / `Source` | `Text` 必填；`Back` 仅用于补充说明，`Source` 可选 |

- 字段按上表顺序写；可选字段没有内容时省略整个三级标题，推送时为空。这依赖 Doom 配置中的 advice（`~/.config/doom/modules/cc/notes/+integrations.el` 的 `cc/anki-optional-fields`）；anki-editor 默认会把缺的那个字段填成卡片标题，新增可选字段时要同步改这个列表。
- 笔记类型的模板和样式（Rosé Pine 主题，跟随 Anki 夜间模式切换浅色 / 深色）保存在 `ankinotes/note-types/`。改动后在 Anki 打开时运行 `python3 scripts/anki_note_types.py` 应用（先 `--dry-run`；`--preview <html>` 不需要 Anki，渲染浅色和深色示例）。增删字段是 Anki 的结构变更，下次同步 AnkiWeb 需要单向全量同步，先告诉用户。

Cloze 在 `Text` 中直接使用 Anki 标准挖空语法，例如 `This is a {{c1::apple::hint}}.`。其中 `c1` 是挖空编号，`apple` 是答案，`hint` 是提示；不需要提示时写作 `{{c1::apple}}`。

## Basic 模板

`CC Basic (R)` 使用相同的字段结构，只需将类型值改为 `CC Basic (R)`。

```org
* Deck
:PROPERTIES:
:ANKI_DECK: <deck name>
:END:

** <topic>
:PROPERTIES:
:ANKI_NOTE_TYPE: CC Basic
:END:

*** Front
<question or prompt>

*** Back
<answer>

*** Source
<source note title>
```

## Cloze 示例

以下二级标题放在所属文件的 `* Deck` 下；示例没有补充说明，因此省略 `Back`。

```org
** Apple
:PROPERTIES:
:ANKI_NOTE_TYPE: CC Cloze
:END:

*** Text
This is a {{c1::apple::hint}}.
```

需要补充说明时，在同一卡片的 `*** Text` 后添加 `*** Back` 并填写说明。

## 从笔记提炼卡片

- 先筛选值得主动回忆的知识：常用操作、关键概念、容易混淆的边界和能迁移到新场景的判断。索引导航、单纯的资料链接、随手可查且低频的命令表默认不制卡。
- 一张卡只考一个明确的判断或动作。题面应给出足够上下文，让答案唯一；不要把整段笔记、长列表或完整函数塞进一张卡。
- 优先用场景、短代码的结果或关键步骤发问，而非只考术语定义。比较相近概念时，指出具体差别及适用条件；必要时拆成多张卡。
- 优先让学习者生成答案：问“如何做”“应写出什么关键形式”或“何时使用”，而不是把答案嵌在显而易见的二选一里。仅当两个选项都合理、两者的适用边界正是学习目标时才用比较题。例如，不问“定义 `:name` 关键字参数应选 `defun` 还是 `cl-defun`？”，而问“如何定义一个接受 `:name` 关键字参数的 Emacs Lisp 函数？写出关键形式。”答案应给出 `(cl-defun ... (&key name) ...)`。
- 区分通用 Emacs Lisp 知识、Doom 行为和个人配置。快捷键卡写明适用环境或 keymap；版本敏感、个人绑定或来源存疑的内容先核对，再制卡。
- `CC Basic` 用于场景题、比较题、代码求值；`CC Cloze` 用于上下文完整且只有一个关键缺口的简短事实。不要挖空整段代码或在一张卡里测试多个互不相关的答案。
- 答案先给直接结论，再给必要的理由或简短例子；避免含糊表述和多余背景。代码卡应能通过阅读推导，不依赖未写出的变量或配置。
- 卡片语言跟随来源笔记：笔记以英语撰写就用英语制卡，中文笔记用中文；同一来源笔记内保持语言一致，不按习惯默认使用中文。
- 从 org-roam 笔记提炼时，在 `Source` 字段写来源笔记的标题（`#+title`），不加 `Source:` 前缀，例如 `Gradient Descent`；多个来源用 `; ` 分隔写在一行。不要使用 org-roam 链接，以免同步到 Anki 后产生失效链接。不来自笔记的卡片省略 `Source`；纯个人经验在答案中标明其适用范围。
- 卡片中的图片可直接使用相对路径链接，例如 `[[file:../roamnotes/Python/images/example.webp]]`；上传 Anki 时作为媒体记录。
- 数学公式使用 Org 的 `$...$`（行内）或 `$$...$$`（块级）LaTeX 语法；同步器会将其转为 Anki 的 MathJax，而不是需要外部 LaTeX 程序生成的图片。不要把公式伪装成图片链接，也不要在公式前后遗留空的图片占位。
- 行内代码一律用 `~code~`，不用 `=verbatim=`：代码中常含 `=`（如 `on="key"`、`literal=True`），后面紧跟 `"`、`[` 等字符时，Org 会把它当作 verbatim 的结束标记，导致代码被截断。两段代码之间不要只用 `/` 连接（如 `~a~/~b~` 会被解析成一段），改用 `and` 或 `、` 连接。
- 中文内容中的 Org 行内标记按 AGENTS.md「Org 排版」书写：标记贴住内容，外侧与中文文字或中文标点各留一个半角空格，例如 `用 ~close()~ 关闭。`。需要标记的代码照常标记，不为省事去掉。
- **生成后必检：** 对每个新增或修改的 Anki Org 文件运行 `python3 scripts/check_notes.py <文件>`（对 `ankinotes/` 只做行内标记检查），推送前修复本次改动卡片里的真实问题；误报（见 AGENTS.md「按改动验证」）和既有问题说明即可。
- 制卡前核对来源事实和示例；发现错误或歧义时先修正或跳过，不把未经核实的内容固化为记忆。完成后检查题目是否能独立作答、答案是否准确、字段和同步属性是否符合上述格式。

## 推送到 Anki

卡片通过检查后，用 anki-editor 的 `anki-editor-push-notes` 推送本次改动的文件。用户在 Emacs 里用 `C-c n k p` 推送的也是这个命令。

1. 确认 Anki 已打开、AnkiConnect 可用：`curl -s -m 2 localhost:8765 -d '{"action":"version","version":6}'` 有返回才推送。没有返回时，告诉用户打开 Anki 后再推，或自己在 Emacs 里推。
2. 用 AGENTS.md 中同步数据库时用的命名 daemon（`cc-sync`）推送；它会加载用户的 Doom 配置，包括 anki-editor 的设置。每个文件执行一次，路径用绝对路径：

   ```sh
   emacsclient -s cc-sync -e '(with-current-buffer (find-file-noselect "/abs/path/ankinotes/x.org") (anki-editor-push-notes) (save-buffer) (kill-buffer) "ok")'
   ```

   内容没变的卡片按 `:ANKI_NOTE_HASH:` 跳过，所以对整个文件推送是安全的。
3. 推送后，新卡会写入 `:ANKI_NOTE_ID:` 和 `:ANKI_NOTE_HASH:`。用 `rg -n ANKI_FAILURE_REASON <文件>` 查失败项：本次改动的卡片推送失败，修复后重推；既有的失败项只需说明。
4. 推送会改写卡片文件，提交时把这些同步字段一并提交。用户的 Emacs 里开着该文件时，提醒用户 revert buffer。

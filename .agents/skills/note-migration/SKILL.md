---
name: note-migration
description: Migrate old notes into roamnotes-v2/ from the legacy org-roam library (roamnotes/) or the earliest notes repo (~/repos/notes). Use when the user asks to migrate, port, or move old notes or a whole category (e.g. "迁移 C++ 笔记", "迁移下一个笔记", "迁移 DataScience"), or to clean up already-migrated source notes, images, or shared assets.
---

# 旧笔记迁移

将旧笔记迁往 `roamnotes-v2/` 时使用。来源有两个：`roamnotes/`（旧 org-roam 库，下文默认指它）和 `~/repos/notes`（最早的非 org-roam 笔记仓库，差异见文末「来源：~/repos/notes」）。笔记的一般组织规则遵循根目录 [AGENTS.md](../../../AGENTS.md)（索引树、ID、资源、验证约定），内容取舍遵循 [cc-note-writing](../cc-note-writing/SKILL.md)；本 skill 只覆盖迁移特有的步骤。`roamnotes/` 不在 org-roam 数据库中，迁移期间新旧库同时存在同一 ID 不会冲突。

## 目标归属

- 源目录只是起点，逐篇按内容决定归属：`C++/`、`Trading/` 等默认迁入同名大类，但内容属于别的领域时，放进合适的现有大类（如网络笔记进 `Network/`），或在形成稳定、独立的知识领域时新建大类（标准见 AGENTS.md「主索引树」）。
- `Default/` 是旧库的默认收集箱，不整体映射到 `Unsorted/`：按内容分到各大类，确实无处归属的才放 `Unsorted/`。
- 已有 `Elisp/` 覆盖旧备忘录中的 `EmacsLisp/`，不另建重复大类。
- 迁移涉及新建大类或把较多笔记迁出源目录对应的大类时，先在任务文件中列出归属方案给用户确认。
- 分类图片迁入目标分类的 `images/`，共享 `assets/` 迁入目标库根目录的 `assets/`。源、目标的实际内容以文件系统为准；2026-07-28 备忘录中的文件数和目录清单是历史快照。

## 改造

迁移不是原样搬运，而是按新规则重写：

- 按 AGENTS.md「入库原则」和 cc-note-writing 重组内容：可查询的 API、语法细节删去或压缩，保留核心模型、判断依据和用户的卡点；碎片笔记可合并，过大的笔记可拆分；按新的主索引树重建分组，不沿用旧索引结构。
- 合并时保留主笔记的 ID（有外部入链的旧笔记优先作主笔记）。被并入笔记的 ID 只在有本次迁移范围之外的入链（未迁移的旧笔记或 `roamnotes-v2/`）时保留：放到承接其内容的标题上（标题级节点）；否则随合并废弃，迁移范围内的链接改指新节点，并在任务文件中记下旧笔记到新笔记的映射。
- 指向尚未迁移笔记的 ID 链接原样保留（对方迁移时保留原 ID 即可恢复），在任务文件中列出；指向已废弃 ID 的链接改为指向吸收其内容的节点或改成纯文本。
- 被删减的内容无需逐条确认：源笔记保留在 `roamnotes/`，用户可对照。

## 迁移与清理

1. 在 `.agents/tasks/` 建任务文件，写明归属方案、新索引树和合并/删减计划；检查目标文件是否已存在，避免覆盖已有笔记或资源。
2. 按方案写入目标笔记和依赖资源，接入主索引，按新位置更新资源路径。
3. 用 `anki-cards` skill 为本次迁入的笔记制卡，写入目标大类对应的 Deck 文件。分批迁移时每批只为本批的笔记制卡，在同一批内完成，卡片做完才算该批完成。深度按 `.agents/learning-goals.md` 中该领域的档位：优先「能判断」的模型、对比、坑和面试高频题，能力地图中只「知道」的工具和命令不制卡。卡片所依据的事实以改写、核对后的笔记为准。
4. 迁移完成后 *保留* 源笔记、`images/`、`assets/`，由用户比对后决定何时删除；只有用户要求清理时才删除，删除前检查剩余引用（含 `Default/puml/SystemDesign/` 的 PlantUML 资源）。
5. 按根规则完成受影响范围的验证，并执行一次 `org-roam-db-sync`；无法同步时说明原因。

## 相对路径示例

当笔记位于 `roamnotes-v2/C++/example.org` 时：

- 本类图片：`[[file:images/Overview/example.png]]` → `roamnotes-v2/C++/images/Overview/example.png`。保留原资源子目录时通常无需改路径。
- 共享资源：旧 `[[../assets/CPP/example.svg]]` 统一为 `[[file:../assets/CPP/example.svg]]` → `roamnotes-v2/assets/CPP/example.svg`。
- 此处不能写成 `file:assets/...`，否则会指向 `C++/assets/`。笔记迁往其他大类时，重新计算所有受影响的相对路径。

缓存和忽略配置以目标库实际配置为准，不迁移生成的 org-roam 数据库作为笔记内容。不迁移 `pages/`、`logseq/`（Logseq 已弃用）。

## 来源：~/repos/notes

最早的笔记仓库，按批次迁移；批次划分、跳过清单和用户决定见 `.agents/tasks/2026-12-12-legacy-notes-repo-migration.md`，每次从其中下一个未勾选的批次开始。上文流程照用，以下是与 `roamnotes/` 不同之处：

- 只迁 `org/` 下的笔记。`docs/` 的 HTML 导出、`notebooks/`、`codes/`、`sitemap.org`、`index.org` 不迁；`ankidecks/` 随统计批次处理。
- 源笔记没有 `:ID:`：每篇新笔记用新 UUID，无旧 ID 可保留。源中的 `[[file:xxx.org]]` 互链改为指向承接其内容的 v2 节点的 ID 链接；对方尚未迁移时写成纯文本，在任务文件中列出，等对方所在批次迁完后补链接。
- 源笔记多为整本书 / 整门课的大文件，与 v2 已有大类大量重叠，迁移主要是改写，写每篇目标笔记前加载 `cc-note-writing` skill，按它的流程做：先找落点（能并入就不新建）、按类型读模板、逐条做准入测试、核对。一个源文件通常拆成若干篇主题笔记，不按源文件一对一建笔记。
- 源内容按 cc-note-writing「资料适配」中的书籍 / 课程资料处理，不当作必须保全信息的用户草稿：书中摘抄过准入测试才留。源里明显是用户自己的判断、经历或环境的段落才算用户内容，归纳后放 `My Take :mine:`，不确定时列入任务文件问用户。并入现有笔记时不动其 `:mine:` 内容。
- 源笔记写于多年前，API、默认值和版本行为按 cc-note-writing「核对」重新验证，不照搬；库 / 工具 / 语言笔记写 `:VERIFIED_WITH:`。
- 统一用英语写（并入现有中文笔记时，新增部分也用英语）。
- 图片：`org/resources` 是指向 `docs/resources` 的符号链接；源中的 `../resources/...`、`../../resources/...`（有的不带 `file:`）相对源文件解析到 `docs/resources/` 下。只迁保留内容引用的图片，放目标大类 `images/`，改成 `[[file:images/...]]`。
- 导出用的头部（`#+AUTHOR`、`#+EMAIL`、`#+OPTIONS`、`#+KEYWORDS`、`#+SELECT_TAGS`、`#+ATTR_HTML` 等）丢弃。`#+BEGIN_VERSE` 在源中当作强调框用，改成普通段落或列表；LaTeX 公式保留。
- 档位：进入 `.agents/learning-goals.md` 中还没有的领域时，在该批开始时问用户，答后写入该文件。
- 盘点：每批开始时运行 `python3 .agents/skills/note-migration/scripts/inventory.py <源文件...>`，得到各文件的标题大纲、图片引用、互链和与 v2 笔记的标题重叠，作为归属方案的底稿。

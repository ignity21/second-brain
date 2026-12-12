# Anki 卡片加 Source 字段与 Rosé Pine 样式

Status: In progress — 笔记类型已应用；卡片由用户按牌组分批推送（用户决定 2026-12-12：不一次全量推）

- [x] 模板与样式放进 `ankinotes/note-types/`（`style.css` + 六个 HTML），Rosé Pine 浅 / 深两套色值取自 `~/repos/ankinote-ai` 的 `src/ankinote/themes/palettes.json`，夜间模式选择器同 ankinote-ai
- [x] `scripts/anki_note_types.py`：备份现有模型到 `ankinotes/note-types/backup/`（首次）、加 `Source` 字段、替换模板和样式；`--dry-run`、`--preview`
- [x] Doom 配置 `+integrations.el` 加 advice `cc/anki-editor-empty-optional-fields-a`：可选字段省略时推送为空（anki-editor 默认把唯一缺失字段填成卡片标题）
- [x] 492 张卡的 `Source:` / `来源：` 行移到 `*** Source`（4 个 ID 链接改为标题，elisp 的句号去掉；只含来源的 9 张挖空卡去掉空 `Back`）；Radon 卡补来源；7 张卡无来源笔记（elisp 5 张快捷键卡、cpp 两张指针卡），省略 `Source`
- [x] anki-cards skill、README 更新
- [x] 应用笔记类型（2026-12-12，用户同意；已核对三个模型的字段、模板、样式；原状态备份在 `ankinotes/note-types/backup/`）。下次同步 AnkiWeb 需单向全量上传
- [ ] 按牌组分批推送 `ankinotes/*.org`（用户复习到哪块推哪块），每次查 `ANKI_FAILURE_REASON` 并提交同步字段。未推送的旧卡在 Anki 中来源仍在 Back 末尾、`Source` 为空，模板不显示来源行，可正常复习
- 2026-12-12：迁移批次 4 推送新卡时对整个 `ankinotes/network.org` 执行了 `anki-editor-push-notes`，顺带把 Network 牌组的 61 张旧卡按新 `Source` 字段推送了（非用户主动选择，已告知用户），无 `ANKI_FAILURE_REASON`。Network 牌组视为已推送
- 2026-12-12：用户同意推送 C++、Linux 两个牌组（随迁移新卡一起），无 `ANKI_FAILURE_REASON`。已推送牌组：Network、C++、Linux
- [ ] 在桌面和手机上看一眼浅色 / 深色效果

注意：推送后，原先没有 `Back` 的挖空卡在 Anki 中的 Back 由「卡片标题」变为空（advice 的效果，符合 skill 原意）。

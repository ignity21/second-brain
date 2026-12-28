---
name: notes-site
description: Work on the published org-roam-ui notes site. Use when changing the frontend fork ignity21/org-roam-ui (~/repos/org-roam-ui), the publish/ export and build scripts, or .github/workflows/publish-roam-ui.yml, and when confirming that a push deployed.
---

# 笔记站（org-roam-ui 发布）

## 发布方式

站点由 `.github/workflows/publish-roam-ui.yml` 构建。推送到 `master` 并改动了 `roamnotes/**`、`publish/**` 或工作流文件时触发，也可以手动触发。工作流按 `ORG_ROAM_UI_REF` 固定的 fork `ignity21/org-roam-ui` 提交构建前端，再用 `publish/export.el` 导出 `roamnotes/` 下的全部笔记。

推送后确认部署，按改动决定是否等待：

- **只改笔记内容**（`roamnotes/**`）：不等部署。推送成功就回复用户，说明部署在后台检查；用工具的后台任务运行下面的命令，成功时不必专门汇报，失败时查原因并告诉用户。工具不支持后台任务时，说明部署未确认即可。
- **改了 `publish/**`、工作流或 `ORG_ROAM_UI_REF`**：等部署结束，成功才算完成。

```sh
# 推送后运行记录要过几秒才出现，先等到它再 watch
sha=$(git rev-parse HEAD); id=
for _ in $(seq 12); do
  id=$(gh run list --workflow publish-roam-ui.yml --commit "$sha" --limit 1 --json databaseId -q '.[0].databaseId')
  [ -n "$id" ] && break; sleep 5
done
[ -n "$id" ] && gh run watch "$id" --exit-status >/dev/null
```

命令以非零状态退出时，用 `gh run view <id> --log-failed` 查原因并修复；一直没有 `id` 时，先确认这次推送是否改动了会触发工作流的路径。后来的推送取消了这次运行时，以最新一次为准。

`gh` 没有登录时（匿名 GitHub API 很快会被限流，不要轮询），改为检查站点数据：`curl -sL 'https://roam.ignity.xyz/data/graphdata.json'` 中出现了新增或改名节点的标题，就说明部署已生效；失败原因要由用户登录 `gh` 或到 Actions 页面查看。

## fork 分支约定

本地仓库在 `~/repos/org-roam-ui`。

- `main` 跟随上游 `org-roam/org-roam-ui`，不放自有改动。
- `enhanced` 是自用开发分支，Doom 从它安装并使用其中的 `out/`。Emacs 和静态站都需要的功能（搜索、主题、侧栏等）在这里开发，提交时一并重建 `out/`。
- `static` = `enhanced` + 仅用于静态化的提交（`NEXT_PUBLIC_STATIC` 模式、快照数据、静态默认值）。`enhanced` 更新后：
  1. 把 `static` rebase 到 `enhanced`，用 `--force-with-lease` 推送，不反向合并。
  2. 把 `ORG_ROAM_UI_REF` 改为新的 `static` 提交。
- 上游已停止维护（最后一次合并 PR 在 2022 年）。通用功能只在 `enhanced` 开发，不另开 `pr/*` 分支。现有 `pr/*` 分支及其上游 PR 只作记录保留，不再 rebase 或催审；上游恢复合并 PR 后，再从 `enhanced` 挑提交提 PR。

## 构建与完成标准

- 本机 Node 26 构建需设 `NODE_OPTIONS=--openssl-legacy-provider`。
- 受影响分支的 `tsc --noEmit` 通过，且 `next build && next export` 成功。
- 推送了新的 `ORG_ROAM_UI_REF` 时，按上文等 Publish 工作流部署成功。

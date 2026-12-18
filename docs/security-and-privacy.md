# Security and Privacy / 安全与隐私

## Repository review / 仓库检查

The current tracked tree contains source code, documentation, schemas, a short attributed demo video and a preview GIF derived from that same demo. It contains no personal recordings, private voice-reference WAVs, account tokens or model weights.

当前跟踪目录包含源码、文档、数据 Schema、一条有来源记录的短演示视频及其预览动图。没有个人实拍、私人音色参考 WAV、账户令牌或模型权重。

**Git history caveat:** earlier commits recorded a local absolute path and the author's personal email in commit metadata. The current README removes the path and unrelated project references, and future commits should use a GitHub noreply address. These older metadata remain visible in history unless the branch history is rewritten. History rewriting requires explicit approval because it force-updates the public branch.

**Git 历史说明：**早期提交曾记录本机绝对路径和作者个人邮箱。当前 README 会移除本机路径及无关项目引用，后续提交应改用 GitHub noreply 邮箱。旧提交元数据仍可在历史中查看。要删除它们需要重写历史并强制更新公开分支，须先获得明确授权。

## Rules / 规则

- Bind the web service to `127.0.0.1` by default. Do not expose it on a LAN without an explicit setup step.
- Resolve symlinks and verify every imported file remains inside a user-selected project or asset directory.
- Never execute scripts found during legacy-project scanning.
- Render model output as plain text. Do not interpret model output as shell commands, paths, HTML or configuration.
- Keep voice prompts, API tokens, billing information and private source media outside the repository and delivery archive.
- Ask before any cloud upload, external model call, public release or automatic platform posting.
- Maintain `.gitignore`, run secret/path scans, inspect staged file names and sizes, and review commit metadata before every push.
- Mark every generated demo clearly. A preview is not evidence that media rights are cleared.

- 网页服务默认只监听 `127.0.0.1`。未经明确配置，不对局域网开放。
- 解析软链接并验证导入文件仍位于用户选定的项目或素材目录。
- 扫描旧项目时绝不执行其中的脚本。
- 模型输出只按纯文本呈现，不能当作 Shell 命令、路径、HTML 或配置执行。
- 音色参考、API 令牌、账单信息和私人源素材不得进入仓库或交付压缩包。
- 云上传、外部模型调用、公开 Release 和自动平台发布都须先取得确认。
- 每次推送前维护 `.gitignore`，检查密钥/路径，审查暂存文件名、大小和提交元数据。
- 清楚标记 AI 生成演示。能预览不代表素材版权已清理。

## Pre-push review / 推送前检查

1. `git status --short` and `git diff --cached --name-status`.
2. Scan staged text and current tracked files for credentials, personal paths, emails and private media.
3. Run tests and `git diff --check`.
4. Review `git log --format='%h %an <%ae> %s'` for author metadata.
5. Inspect binary files by type and size. Keep source footage and large masters out of regular Git history.

1. 检查 `git status --short` 和 `git diff --cached --name-status`。
2. 扫描暂存文本与当前跟踪文件中的凭据、个人路径、邮箱和私人媒体。
3. 运行测试和 `git diff --check`。
4. 用 `git log --format='%h %an <%ae> %s'` 检查提交者元数据。
5. 检查二进制文件类型与大小。源素材和大体积母版不得进入普通 Git 历史。

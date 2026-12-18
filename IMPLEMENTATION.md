# 开发记录

## Current stage / 当前阶段：M0–M2 offline core complete / 离线核心完成

### 已实现

- 独立 Python 工程骨架和 `creator-studio` 命令行入口。
- `doctor` 检查 Python、FFmpeg、ffprobe。
- `demo` 创建安全的空白练习工程，拒绝覆盖非空目录。
- `validate` 检查必要目录、配置字段、台词 JSONL、ID 唯一、角色、字幕拼接和情绪权重。
- `plan` 对有效体验工程给出当前能力范围说明。
- 无模型、无网络、无第三方运行依赖的基础测试。
- 项目 README 和阶段状态说明。
- 素材清单扫描、SHA-256 变化检测、工程内路径限制与授权状态提示。
- 素材导入登记命令，复制文件进项目并记录 SHA-256、来源和权利状态。
- 旧项目只读迁移预览，默认不跟随符号链接、不执行旧项目脚本。
- 体验工程附带孙悟空、猪八戒 Minecraft 跑酷样片及背景授权来源记录。
- 逐句标准 WAV 导入、采样点级拼接、句间/尾部静音、SRT 与帧时间轴生成。
- 双语 README 与工作流程、系统架构、Schema、背景素材、隐私安全和路线图文档。
- JSON Schema 文件、双语横屏/竖屏预设、可复制的单期项目模板。
- README 改用本仓库流程图，并移除无关仓库和工作区外文件路径引用。
- 九分钟成片制作的 M3–M6 验收路线，含短样片、全片渲染、质检发布包和干净目录复现。
- README 预览动图改由有来源记录的悟空、八戒 Minecraft 样片生成。旧版九分钟游戏背景 GIF 已从当前目录移除。

### 验收

- 本机 Python 3.11.15：原有 7 个自动化测试通过，`compileall` 通过。文档与 Schema 新增后需重跑检查。
- 可创建体验工程、复制孙悟空猪八戒样片并由 validate、plan 成功扫描。
- 测试路径越界会被阻止，未知授权不会被判断为可发布。
- Python 3.9.6 系统默认环境也能运行标准库测试，但不符合项目最低版本。
- 本机未检测到系统 FFmpeg 与 ffprobe，媒体导出尚未实现，doctor 会如实提示。

### Security review / 安全检查

- Current tracked text has no credential-like values or absolute local user paths.
- Current binaries are the 8.2 MB attributed short demo MP4 and its small animated preview. No personal recordings, model weights, voice-reference WAVs or account data are included in the current tree.
- Existing published commits expose the author's personal email in Git metadata and a local path plus an unrelated repository reference in an older README. Current files are being cleaned. Removing old commit data needs an approved history rewrite and force push, which has not been performed.
- Future local commits use a GitHub noreply address.

当前工作树文本未发现凭据类字段或本机用户绝对路径。当前二进制只有 8.2 MB 有署名演示短片及其预览图，不含私人实拍、模型权重、音色参考 WAV 或账户资料。已发布旧提交元数据含作者个人邮箱，旧 README 曾含本机路径和无关仓库引用。当前文件正在清理。彻底移除旧提交数据需要获准后重写历史并强推，目前没有执行。后续本地提交使用 GitHub noreply 邮箱。

### Current limitations / 当前限制

网页界面、真实媒体预检、音频与时间轴、IndexTTS2、渲染器、封面和发布包均未实现。体验工程附孙悟空猪八戒演示混剪，不能将这一条 MP4 逆向还原为逐句可编辑项目。

### Next / 下一步

下一步实施 M2 的 IndexTTS2 适配器、处理音频缓存及断点续跑，再进入 M3 视频合成。当前音频拼接仅接受 22050 Hz 单声道 PCM16 WAV，不负责重采样、变速或音色生成。

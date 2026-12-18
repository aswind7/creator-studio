<div align="center">

# Creator Studio｜自媒体制作工作台

**本地优先，以创作者判断为中心的视频制作工具。**

选题 → 剧本 → 配音 → 画面 → 审片 → 发布

[English](README.md) · [简体中文](README.zh-CN.md)

![阶段](https://img.shields.io/badge/阶段-M0–M2%20基础已完成-327b69?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776ab?style=flat-square&logo=python&logoColor=white)
![运行方式](https://img.shields.io/badge/运行方式-本地优先-64748b?style=flat-square)

</div>

---

Creator Studio 帮助个人创作者把一个经过查证的选题，变成可审看、可修改、可复用的视频项目。每期作品的剧本、逐句配音、素材、时间轴、修改记录和交付文件集中管理。

目前产品设计覆盖两类内容：**角色对话**和**实拍结合图解的竖屏科普**。AI 可以协助起草和制作，创作者负责观点、事实核查、素材授权和最终发布。

> **开发状态**——M0–M2 已实现项目校验、素材登记和离线 WAV/时间轴生成。网页界面、配音模型适配器、视频渲染仍未完成。M3–M6 的目标是复现一条约九分钟的悟空、八戒对话成片。

## 一眼看懂制作流程

```mermaid
flowchart LR
    A[选题与资料] --> B[逐句剧本]
    B --> C[人物、音色与情绪]
    B --> D[背景、案例与图解]
    C --> E[按真实音长生成时间轴]
    D --> E
    E --> F[短样片审看]
    F --> G[完整渲染与质检]
    G --> H[视频、字幕、封面与文案]
```

## M3–M6：从短样片到九分钟成片

```mermaid
flowchart TB
    M3[M3 · 短样片] --> A[对话与人物姿势]
    A --> B[配音、音乐、背景]
    B --> C[烧录字幕 + MP4 + SRT]
    C --> R[人工审片]
    R -->|通过| M4[M4 · 完整长片]
    M4 --> D[45 句逐句配音]
    D --> E[真实时长时间轴 + 字幕]
    E --> F[人物切换 + 多段背景]
    F --> G[约九分钟 H.264/AAC 成片]
    G --> M5[M5 · 发布包]
    M5 --> H[解码检查 + 内容审阅]
    H --> I[封面、章节、平台文案]
    I --> M6[M6 · 干净目录复现]
    M6 --> J[从本期源文件重建成片和交付文件夹]
```

| 阶段 | 交付物 | 验收条件 |
|---|---|---|
| M3 · 短样片 | 10–30 秒悟空、八戒 MP4，包含对白、人物姿势、背景、音乐、烧录字幕和 SRT | 手机外放能听清；字幕完整且不出画；音视频可解码；改一句不重做其他句子的音频 |
| M4 · 完整成片 | 约 9 分钟，1280×720、30 fps、H.264/AAC，含逐句配音、时间轴、字幕、人物和背景 | 45 句与审核版剧本一致；时间来自实际配音；无静默截句；任务中断可恢复 |
| M5 · 发布包 | 已审片 MP4、SRT、封面、章节、平台文案、素材署名和质检报告 | 自动检查通过并完成人工抽查；私人音色参考不进入发布包 |
| M6 · 可复现交付 | 在新的空目录重建正片，并导出可搬运项目文件夹 | 源稿、素材和配置可追溯；成片可打开播放；无需原电脑里的隐藏路径 |

实际目标参考片为《工作累，不工作又慌》，时长约 9:09，45 句对白、241 段字幕，含人物、背景画面和两段音乐。它定义 M4–M6 的验收目标，当前工作台尚不能重做该片。

### 演示预览

下方动图来自本仓库内悟空、八戒 Minecraft 跑酷短片。视频片源与署名见[来源记录](examples/media/SOURCES.md)。

![悟空、八戒短片预览](assets/wukong-bajie-preview.gif)

九分钟母版约 **213 MB**。GitHub 普通 Git 对象超过 100 MiB 会被拒绝，因此不应直接放入代码历史。可用 GitHub Release 附件保存整片，README 展示轻量预览并链接下载。单个 Release 附件最大为 2 GiB。整片尚未上传，等待确定公开方式。[GitHub 文件限制](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) · [GitHub Release 附件](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)。

## 当前能力

| 阶段 | 能力 | 状态 |
|---|---|---|
| M0 | 命令行框架、项目字段校验、体验工程 | 已完成 |
| M1 | 素材登记、SHA-256 盘点、授权状态、旧工程只读扫描 | 已完成 |
| M2 | 标准 WAV 拼接、精确采样点时间、SRT 生成 | 离线核心已完成 |
| M3–M6 | 渲染、审片界面、发布包、九分钟复现 | 规划中 |
| M7 | 竖屏实拍与图解模板 | 后续扩展 |

## 快速开始

需要 Python 3.11 或更新版本。M0–M2 不依赖外部 Python 包。视频编码与 TTS 尚未接入。

```bash
python3.11 -m venv .venv
.venv/bin/python -m app.cli doctor
.venv/bin/python -m app.cli demo --out ./体验工程
.venv/bin/python -m app.cli validate --episode ./体验工程
.venv/bin/python -m app.cli plan --episode ./体验工程
.venv/bin/python -m app.cli import-preview --source "/path/to/旧工程"
.venv/bin/python -m app.cli add-asset --episode ./体验工程 --id bg01 --file "/path/to/background.mp4" --type video --rights unknown --origin "本地导入"
```

每句台词关联一个已登记的 WAV 后，可生成总音轨、字幕和统一时间轴。当前 WAV 格式要求为 22050 Hz、单声道、16-bit PCM。

```bash
.venv/bin/python -m app.cli audio-build --episode ./体验工程
python3.11 -m unittest discover -s tests -v
```

## 项目目录

```text
app/                    Python 命令行与媒体核心
schemas/                机器可读的 JSON Schema
docs/                   中英双语流程、架构与素材规范
presets/                对话与实拍预设
templates/              可复用的项目与分镜文件
examples/               有来源说明的演示视频与样例工程
tests/                  离线确定性测试
IMPLEMENTATION.md       已验收开发阶段记录
```

## 设计原则

- **创作者主导**：AI 输出是建议，观点和事实由创作者审核。
- **声音决定时间**：字幕、镜头、章节按真实配音时长计算。
- **逐句修改**：改一句不让其他配音缓存失效。
- **授权透明**：未知授权仍显示未知，不能从文件名推断许可。
- **默认本地运行**：当前核心不需要账号、云上传或 AI API。
- **技术成功不等于内容审核通过**：发布前保留人工审查环节。

## 文档

- [制作流程](docs/workflow.md)
- [架构和数据流](docs/architecture.md)
- [项目数据格式](docs/content-schema.md)
- [背景素材和署名规范](docs/media-and-backgrounds.md)
- [安全与隐私](docs/security-and-privacy.md)
- [开发路线和验收](docs/roadmap.md)
- [English README](README.md)

## 隐私与版权

当前目录包含源码、文档、一条有来源记录的短演示视频和预览图。没有纳入个人实拍、私人音色参考、模型权重、凭据或账号资料。早期提交的作者元数据中包含个人邮箱，旧版 README 曾含有本机路径。在获得授权重写 Git 历史前，这些仍可在旧提交中看到。后续提交使用 GitHub noreply 邮箱。演示视频来源记录见 [SOURCES.md](examples/media/SOURCES.md)。

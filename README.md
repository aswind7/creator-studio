<div align="center">

# ✦ Creator Studio

### 把一个选题，变成一条经过你审过的作品。

**本地优先 · 人来把关 · 从脚本到成片**

![阶段](https://img.shields.io/badge/阶段-M0–M2%20音频核心-3a806e?style=flat-square)
![平台](https://img.shields.io/badge/面向-抖音%20%7C%20B站%20%7C%20小红书-c43e63?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776ab?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/默认数据位置-你的电脑-3a806e?style=flat-square)

</div>

---

Creator Studio 是一款面向独立创作者的本地视频制作工作台。它把选题、查证、逐句脚本、角色配音、素材编排、字幕、封面与发布准备串成一条可回看、可修改、可续做的流程。

它从真实制作经验出发，支持两类节目：**人物对谈**，以及**实拍与图解科普**。AI 帮忙起草、配音和整理素材，人负责观点、事实核对、审美判断和发布。

> 当前版本已完成 M0–M2 离线基础。本地命令行可以创建体验工程、登记素材、拼接标准格式逐句 WAV 并生成时间轴和字幕。网页编辑、IndexTTS2 接入、视频渲染、成片包装仍在开发中。

## 一眼看懂

```text
选题与资料 → 逐句脚本 → 人物、声音、素材 → 试听与样片 → 审片 → 成片与发布包
     你定方向       AI起草/你审核      逐句复用/可替换      先小后大       你把关       可追溯
```

每一集独立保存，修改一句只重做受影响的部分。配音时长决定对谈版时间轴，实拍科普版按镜头帧数编排。素材来源、稿件版本和制作结果都能回查。

## 能力路线

| 阶段 | 能力 | 状态 |
|---|---|---|
| M0 | 环境检查、项目数据模型、体验工程、逐句稿校验 | **当前** |
| M1 | 素材登记、只读旧项目扫描、授权与哈希检查、制作计划 | **已完成** |
| M2 | 标准 WAV 导入、精确音轨拼接、字幕时间轴 | **离线核心已完成** |
| M3 | 人物与背景合成、音乐混音、样片与成片 | 规划中 |
| M4 | 网页工作台、任务进度、审片与导出 | 规划中 |
| M5 | 封面、平台文案、交付包与制作复盘 | 规划中 |
| M6 | 实拍、图解动画和竖屏模板 | 规划中 |

## 快速体验

需要 Python 3.11 或更新版本。M0 使用 Python 标准库，不必安装 AI 模型或连接外部 API。

```bash
cd /Users/jesseshao/projects/creator-studio
python3.11 -m venv .venv
.venv/bin/python -m app.cli doctor
.venv/bin/python -m app.cli demo --out ./体验工程
.venv/bin/python -m app.cli validate --episode ./体验工程
.venv/bin/python -m app.cli plan --episode ./体验工程
.venv/bin/python -m app.cli import-preview --source "/path/to/旧项目"
.venv/bin/python -m app.cli add-asset --episode ./体验工程 --id bg01 --file "/path/to/background.mp4" --type video --rights unknown --origin "本地文件"
.venv/bin/python -m app.cli audio-build --episode ./体验工程
```

体验工程会写入你指定的空目录，带有孙悟空与猪八戒的演示视频副本。视频仅用于预览，背景片源和署名说明见 [示例素材来源](examples/media/SOURCES.md)。素材登记会复制文件到当前项目、记录哈希和授权状态。`audio-build` 读取稿件中每句的 `audio_asset`，生成 WAV、逐句 manifest、估算字幕 SRT 和统一时间轴。当前要求 22050 Hz、单声道、16-bit PCM WAV。若目标目录已有文件，程序会停止，避免误覆盖。

## 项目结构

```text
app/                  命令行入口、数据校验、素材扫描与示例工程
tests/                不依赖真实音频和模型的自动测试
presets/              横屏对谈、竖屏实拍预设（逐步加入）
examples/             孙悟空、猪八戒演示视频与来源记录
IMPLEMENTATION.md     分阶段开发记录
```

创作者每期项目包括剧本、素材来源、逐句配音、时间轴、样片、成片、封面和复盘。数据采用人可读的 JSON、JSONL、Markdown 与常见媒体格式，不把作品锁进云端服务。

## 设计原则

- **先试听，再渲染。** 先确认人物音色和两句情绪，再做开场样片，最后批量制作。
- **句子是可复用单元。** 记录角色、情绪、姿势和字幕分段，按文本、音色、模型及处理设置判断缓存是否有效。
- **时间来自真实媒体。** 先读取配音时长，再计算字幕、镜头和章节，不用剧本预估时间猜成片长度。
- **来源可核对。** 案例、事实、观点分开标记。未核实的资料、未确认授权的素材不会自动变成“可发布”。
- **失败可以续做。** 每个任务保留状态和日志。中断后检查文件，再继续缺失的步骤。
- **本地优先。** 内容与素材留在创作者指定的目录。联网生成、付费 API 和自动发布都需明确启用。

## 技术路线

M0–M1 使用 Python 标准库建立轻量核心。后续采用独立媒体工作进程、FFmpeg/Pillow 与可选 IndexTTS2，网页界面复用同一核心服务。配音模型单独安装，不把大型权重或个人音色参考打包进项目。

参考 [自媒体制作工作台流程与开发实施指南](../Desktop/复刻讲解自媒体/自媒体制作工作台-流程与开发实施指南.md) 的真实案例、数据格式、算法、测试和阶段验收。工作台的方向参考 [cloud-manager](https://github.com/JenkinWoo/cloud-manager) 清楚的功能说明、项目结构和快速上手组织方式，产品内容与实现独立设计。

## 开发与测试

```bash
python3 -m unittest discover -s tests -v
```

实施记录在 [IMPLEMENTATION.md](IMPLEMENTATION.md)。开始新功能前先检查当前阶段和测试结果。未实现功能必须明确提示，不得返回假成功。

## 隐私与版权

M0 不联网、不调用模型、不收集数据。后续版本默认在本机处理。音色参考、人物图片、音乐、背景视频和引用资料的使用范围由创作者确认；私人参考录音不进入成片或发布包。AI 生成内容与平台声明在发布前由使用者检查。

---

<div align="center">

**让内容的每一步都可修改、可检查、可复用。**

</div>

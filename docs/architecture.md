# Architecture and Data Flow / 架构与数据流

## Product boundary / 产品边界

Creator Studio is a local application that coordinates files and deterministic media jobs. The UI must call the same service layer as the CLI. AI providers are adapters, not core dependencies. A project remains editable if no provider is configured.

Creator Studio 是本地文件项目与确定性媒体任务的编排工具。网页界面和命令行共用服务层。AI 提供方是可替换适配器，不是核心依赖。没有配置任何 AI 服务时，项目仍可编辑。

## System view / 系统视图

```mermaid
flowchart LR
    U[Creator / 创作者] --> UI[Local UI]
    U --> CLI[CLI]
    UI --> S[Application services]
    CLI --> S
    S --> FS[Episode files]
    S --> JOB[Job runner]
    JOB --> VOICE[Voice adapter]
    JOB --> MEDIA[FFmpeg + Pillow]
    JOB --> QC[Media probes + report]
    VOICE --> CACHE[Line cache]
    MEDIA --> OUT[Versioned exports]
```

## Layers / 分层

| Layer | Responsibility | Boundary |
|---|---|---|
| Interface | Local web UI and CLI | No duplicated media logic |
| Application services | Validate, plan, register assets, create immutable jobs | Enforce revision and path rules |
| Domain | Episode, line, asset, shot, timeline, QC result | Plain Python data; deterministic behavior |
| Adapters | IndexTTS2, imported WAV, FFmpeg, image generation | Optional, replaceable and explicit |
| Storage | UTF-8 JSON/JSONL/Markdown plus media files | Human-readable; no database required initially |

| 层 | 职责 | 边界 |
|---|---|---|
| 界面 | 本地网页与命令行 | 不复制媒体处理逻辑 |
| 应用服务 | 校验、计划、登记素材、冻结任务快照 | 执行版本和路径规则 |
| 领域层 | 项目、台词、素材、镜头、时间轴、质检结果 | 普通 Python 数据，行为可预测 |
| 适配器 | IndexTTS2、导入 WAV、FFmpeg、图像生成 | 可选、可替换、显式调用 |
| 存储 | UTF-8 JSON/JSONL/Markdown 和媒体文件 | 可读，初期无需数据库 |

## Job lifecycle / 任务生命周期

```text
queued → preflight → running → validating → succeeded
                     ↘ failed / cancelled / interrupted
```

Each job records its episode revision, input hashes, tool versions, progress events and output paths. Jobs never mutate a newer revision. Restart recovery inventories partial files, validates completed cache entries and resumes only missing work.

每个任务记录项目修订号、输入哈希、工具版本、进度事件和输出路径。旧任务不能修改新修订。重启恢复时先盘点临时文件并验证缓存，只继续缺失工作。

## Media path / 媒体路径

```mermaid
flowchart LR
    L[Approved line JSONL] --> V[Voice takes]
    V --> N[Normalized selected WAV]
    N --> T[Sample-based timeline]
    T --> C[Caption events + SRT]
    T --> S[Shot frames]
    S --> R[Video render]
    C --> R
    R --> Q[QC report]
    Q --> P[Review package]
```

The selected processed WAV is the timing authority. Captions, scene changes and chapters must derive from one timeline object. Track original recordings, processed takes and final mix separately. Do not infer an asset path from untrusted text returned by a model.

选用的处理版 WAV 是时间基准。字幕、镜头切换和章节统一从时间轴派生。原始录音、处理版本与最终混音分开保存。不要从模型返回的文本推断文件路径。

# Production Workflow / 制作流程

This is the human-facing production procedure. The implementation status of each automated step is tracked in [roadmap.md](roadmap.md).

本文说明创作者实际操作顺序。自动化实现进度见[路线图](roadmap.md)。

## End-to-end / 全流程

```mermaid
flowchart TD
    T[Topic and audience / 选题与受众] --> R[Research and source notes / 调研与资料卡]
    R --> S[Script and beat sheet / 剧本与节奏表]
    S --> A[Asset selection / 选择素材]
    A --> V[Voice audition / 配音试听]
    V --> P[Proof cut / 样片]
    P -->|revise / 修改| S
    P -->|approve / 审核| F[Full render / 完整渲染]
    F --> Q[QC and human review / 质检与人工审片]
    Q -->|revise / 修改| S
    Q -->|approve / 通过| D[Delivery package / 交付包]
```

## 1. Topic and evidence / 选题与依据

Start from one observed moment, a tension and the question the viewer should leave with. Separate first-hand experience, fictional illustration, opinion and verifiable fact. Give each factual claim a source ID, locator, supported wording and limitations. A model-generated citation is only a research lead until a person opens and checks the source.

从一个具体瞬间、一组矛盾和观众看完后要思考的问题开始。区分个人经历、虚构案例、观点和可核实事实。事实句绑定资料 ID、原文位置、可支持的表述与局限。模型生成的引用只能作为线索，必须人工打开核对。

## 2. Script and beat sheet / 剧本与节奏

For a four-minute dialogue draft, use these as starting proportions, then adjust to the actual story:

四分钟双人对话初稿可用以下节奏起步，再按故事实际调整：

| Time / 时间 | Purpose / 目的 |
|---|---|
| 00:00–00:12 | Conflict hook / 冲突钩子 |
| 00:12–01:12 | Lived detail and counter-question / 生活细节与追问 |
| 01:12–01:36 | Case, evidence or visual demonstration / 案例、证据或画面演示 |
| 01:36–03:48 | Explain, challenge, qualify and deepen / 解释、反驳、限定和深入 |
| 03:48–04:00 | Callback and open question / 回扣与开放问题 |

Write one utterance per line. Captions divide the same spoken text by meaning. Character directions belong in structured fields and must never be read aloud. Require at least one genuine counter-question. Avoid padding a long episode by repeating the same explanation.

每句口播单独一行。字幕是同一句口播的语义切分。人物动作和镜头要求写在结构字段，不得混入口播。至少安排一次真正的反问。长片通过新案例、新证据和观点变化展开，不靠重复解释撑时长。

## 3. Voice and assets / 配音与素材

Audition both roles before batch generation. Voice identity and emotional performance are separate inputs. Keep a clean, authorized voice reference. Describe emotion by intent, listener, emphasis and pause. Select assets with source, rights status, attribution, hash and episode use recorded. Unknown rights block a publish-ready status.

批量生成前先试听两位角色。音色身份与情绪表演是不同输入。音色参考须清晰且已获准使用。情绪描述应说明说话目的、交流对象、重音与停顿。素材登记来源、授权状态、署名、哈希和本期用途。授权未知不能标为可发布。

## 4. Proof cut / 样片

Create a short opening with two to four complete utterances and at least one visual transition. Review dialogue, poses, framing, subtitle width and music on a phone. Change one thing at a time. A subtitle-only edit should not regenerate voice.

用两到四句完整对白制作开场短样片，至少包含一次画面切换。用手机检查对白、姿势、构图、字幕宽度和配乐。每次只改一个因素。只改字幕不应重新配音。

## 5. Full render and delivery / 完整成片与交付

Generate the complete timed manifest from selected line audio. Render video to that duration, then build subtitles, chapters and review markers from the same timeline. QC codec, dimensions, frame rate, decode errors, audio peak, caption bounds and scene boundaries. Listen to the opening, every voice change, music changes, long captions and ending. Export MP4, SRT, cover, chapter list, platform copy, source attributions and a report. Never include private voice prompts in the publish package.

根据选定的逐句音频生成完整时间轴。视频按时间轴渲染，字幕、章节与审片标记也由同一时间轴产生。检查编码、分辨率、帧率、解码错误、音频峰值、字幕边界和镜头切点。试听开头、说话人切换、音乐切换、长字幕和结尾。交付 MP4、SRT、封面、章节、平台文案、素材署名和质检报告。发布包不得包含私人音色参考。

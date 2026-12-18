# Roadmap and Acceptance / 路线图与验收

Each milestone ends with a real artifact, deterministic checks and a human-readable implementation log. “Implemented” requires tests plus an output that can be opened, not a stub screen.

每个阶段都要交付真实产物、确定性测试和可读实施记录。只有测试通过且产物可打开，才能标为已实现，不能用空页面或占位函数冒充完成。

| Milestone | Scope | Gate |
|---|---|---|
| M0 | CLI, episode validation, safe demo | Fresh environment runs doctor/demo/validate |
| M1 | Asset registration, hashes, rights, legacy import preview | Path traversal blocked; scanner never executes imports |
| M2 | PCM WAV assembly, sample-based timeline, captions/SRT | Exact known sample counts, frame count and caption order |
| M3 | Short dialogue render | 10–30 s Wukong/Zhu Bajie sample includes real line voice, poses, background, music and captions |
| M4 | Full dialogue renderer and resumable voice generation | Reproduce the approximately 9:09, 45-line episode, without truncation, using actual audio durations |
| M5 | Review UI, QC, cover and publishing package | MP4, SRT, cover, chapters, copy, attributions and report agree with the same episode revision |
| M6 | Clean-folder end-to-end reproduction | New output folder contains a playable full video and portable project assets; no hidden machine paths |
| M7 | Portrait documentary and graphics template | Separate acceptance suite for fixed-duration video and timed live-action audio |

## Nine-minute reference acceptance / 九分钟样片验收标准

- 1280×720, 30 fps, H.264 video, AAC audio.
- Approximately 9 minutes 9 seconds from selected processed audio plus declared tail padding.
- 45 approved dialogue rows in exact order, using selected per-line voice tracks.
- 241 semantic caption segments for the current reference script. Revisions may change this count, so compare against the frozen script revision rather than hardcoding it as a universal rule.
- Subtitle timing is generated from actual line duration and source text. Manual corrections are stored as editable timeline overrides.
- Character positions are stable; speaking and listener poses switch on semantic cues.
- Background starts at source 00:00:10 unless a shot explicitly overrides it. Music changes at the configured intro boundary and remains below dialogue.
- Full decode succeeds. Human review checks voice changes, transitions, long captions, opening and ending.
- Delivery includes MP4, SRT, cover, chapter list, platform copy, asset attribution report and reproducibility manifest.

- 1280×720、30 fps、H.264 视频、AAC 音频。
- 根据选用的处理版音频和声明的尾静音得到约 9 分 9 秒成片。
- 45 条审核通过的对白顺序与逐句音频一致。
- 当前参考稿有 241 段语义字幕。后续版本字幕数量可变化，应与冻结的脚本修订比较，不能把数量写死为通用规则。
- 字幕时间来自真实台词时长与原文。人工微调保存在可编辑时间轴覆盖项中。
- 人物锚点固定，根据语义切换说话和倾听姿势。
- 背景默认从原片 00:00:10 开始，镜头可显式覆盖。音乐按配置切换并低于对白。
- 全片解码成功。人工抽查说话人切换、转场、长字幕、开头和结尾。
- 交付 MP4、SRT、封面、章节、平台文案、素材署名报告和复现清单。

## Commit protocol / 提交约定

Finish and test one milestone at a time. Commit the source and safe, small fixtures. Keep full masters, private voice prompts, user footage and generated caches out of normal Git. Attach a public master to a Release only after the creator approves its licensing and visibility.

一次完成一个阶段并通过验收后再提交。提交源码和安全的小型夹具。完整母版、私人音色参考、用户实拍和生成缓存不进普通 Git。整片须经创作者确认授权和公开范围后，才可作为 Release 附件。

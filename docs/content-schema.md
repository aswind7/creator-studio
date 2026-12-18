# Content Schema / 内容数据约定

English keys and filenames are canonical so project data can move across operating systems. Human-facing labels may be localized. JSON Schema files live in [`schemas/`](../schemas/).

为方便跨系统迁移，字段名和文件名以英文为准，界面标签可按语言显示。机器校验 Schema 位于 [`schemas/`](../schemas/)。

## Episode layout / 单期目录

```text
YYYY-MM-DD-topic/
  episode.json
  script/idea.md
  script/sources.jsonl
  script/dialogue.jsonl
  script/shots.jsonl
  assets/manifest.jsonl
  assets/characters/    # per-pose PNGs
  assets/backgrounds/   # links or local copies with source notes
  audio/raw/            # never overwritten
  audio/processed/      # selected takes, keyed by input/config hashes
  audio/timeline/       # mix.wav, manifest.jsonl, timeline.json, subtitles.srt
  exports/v001/         # frozen MP4, SRT, cover and QC report
  records/jobs/
```

Each export points to an immutable `revision`. Source files and generated files are distinct. Large shared backgrounds may be stored in the shared asset library and referenced by stable asset ID.

每次导出都关联不可变 `revision`。源文件和生成文件分开。较大的共享背景可放入公共素材库，并用稳定素材 ID 引用。

## Dialogue line / 单句台词

```json
{
  "id": "L001",
  "section": "hook",
  "speaker": "猪八戒",
  "text": "猴哥，手机没响，我怎么还在等？",
  "emo_text": "自嘲，最后带一点困惑",
  "emo_weight": 0.7,
  "pose": "talk",
  "listener_pose": "think",
  "caption_segments": ["猴哥，手机没响，", "我怎么还在等？"],
  "kind": "example",
  "source_ids": [],
  "audio_asset": "voice-L001"
}
```

`text` is spoken text only. Captions concatenate exactly to `text` unless a reviewed caption override is explicitly recorded. Stable IDs survive reordering. Split/merge creates new IDs and retains parent IDs for audit.

`text` 只包含实际口播。字幕分段拼起来应与 `text` 完全相同，除非另有审核记录的字幕覆盖项。排序不改变 ID。拆句或合句时创建新 ID 并保存来源 ID。

## Timeline arithmetic / 时间轴计算

Use integer sample offsets for audio and integer frame offsets for video. At 22050 Hz, 300 ms between utterances equals 6615 samples. At 30 fps, video frame count is `ceil(total_samples * fps / sample_rate)`. SRT is rounded to milliseconds only at export. Captions split within the corresponding utterance interval and never extend through the silence gap.

音频以整数采样点计数，视频以整数帧计数。22050 Hz 下 300 ms 句间隔为 6615 个采样点。30 fps 视频总帧数为 `ceil(total_samples * fps / sample_rate)`。只在导出 SRT 时舍入到毫秒。字幕只能位于对应台词区间内，不能覆盖句间静音。

## Rights state / 授权状态

Allowed values: `owned`, `licensed`, `unknown`, `restricted`. Only `owned` and `licensed` can be considered for public delivery, and the actual permitted use and attribution must still be reviewed by a person.

授权枚举值为 `owned`、`licensed`、`unknown`、`restricted`。只有前两项可进入公开交付检查，但仍须人工确认具体范围和署名要求。

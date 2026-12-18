# Background Library / 背景素材库

Store shared, reusable background footage here only when its source and allowed uses are documented. Large files are referenced from episode manifests by asset ID and SHA-256. Do not duplicate a shared master into every episode folder.

共享背景只有在记录来源和使用范围后才能进入素材库。大文件由单期素材清单通过素材 ID 和 SHA-256 引用，不要在每一期重复复制母版。

## Required metadata / 必需信息

| Field | Description / 说明 |
|---|---|
| `asset_id` | Stable identifier / 稳定编号 |
| `title` | Human-readable name / 可读名称 |
| `creator` | Creator or publisher / 作者或发布者 |
| `source_url` | Original source / 原始来源 |
| `license` | Exact license or terms / 明确许可或条款 |
| `attribution` | Required credit / 必需署名 |
| `allowed_uses` | Personal, editorial, commercial, etc. / 个人、编辑、商用等范围 |
| `sha256` | File integrity / 文件完整性哈希 |
| `notes` | Crop points, original captions, loopability / 入点、原字幕、可循环性 |

## Current demo / 当前演示素材

The short Wukong/Bajie demo uses the Minecraft-parkour source documented in [`examples/media/SOURCES.md`](../../examples/media/SOURCES.md). Treat this as a preview asset. Recheck the source terms before publication or commercial use.

悟空、八戒短演示使用的 Minecraft 跑酷素材记录在 [`examples/media/SOURCES.md`](../../examples/media/SOURCES.md)。它当前仅作预览素材。公开发布或商用前请再次核对来源条款。

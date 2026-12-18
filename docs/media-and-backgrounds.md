# Media, Backgrounds and Attribution / 媒体、背景与署名

## Background policy / 背景规范

- Use creator-owned, commissioned, explicitly licensed or platform-cleared footage.
- Record the original source URL, creator, license, attribution text, acquisition date, hash and allowed use.
- Do not infer commercial permission from “free to use” in a title or filename.
- Default trim in the existing creator workflow starts at source time **00:00:10**. A shot-level `in_s` overrides it explicitly.
- For dialogue gameplay beds, preserve useful action while avoiding repetitive loops. Mark a source as loopable only after review.
- Avoid publishing unlicensed game capture as a standalone asset. Add meaningful original commentary, graphics and editing, and verify the game publisher's current policy where commercial use matters.

- 使用自有、委托创作、明确许可或平台允许的画面。
- 记录原始来源、作者、授权、署名文本、获取日期、哈希和可用范围。
- 标题或文件名中的“免费使用”不能证明可商用。
- 现有制作约定默认从原片 **00:00:10** 开始裁切。镜头级 `in_s` 可显式覆盖。
- 游戏跑酷底片须检查动作连贯，避免机械循环。只有审看后确认可循环的片段才标记 loopable。
- 不要把未授权游戏录像当独立素材发布。商业使用需核实游戏厂商当前政策，并增加实质原创讲解、图解和剪辑。

## Repository demo / 仓库演示素材

The included short composite is for previewing the workflow. Its background source and attribution are listed in [`examples/media/SOURCES.md`](../examples/media/SOURCES.md). The license of the background does not automatically license every voice, character illustration, music cue or edit in the composite. Check each component before redistribution or publication.

仓库内的短混剪仅用于预览工作流。背景来源与署名见 [`examples/media/SOURCES.md`](../examples/media/SOURCES.md)。背景许可不自动覆盖混剪中的配音、角色图、音乐和剪辑。再分发或发布前要逐项确认。

## Long-form sample distribution / 长片分发

The existing nine-minute master is approximately 213 MB. Keep large binaries out of regular Git history. A GitHub Release asset is a practical option for a downloadable master, while README embeds a small GIF preview. The user must approve the public release and verify all included game footage, music, character art and generated voice rights first. Until then, publish only the low-risk demo sample and leave the full master local.

现有九分钟母版约 213 MB，不要放入普通 Git 历史。可用 GitHub Release 提供下载，并在 README 内嵌小型 GIF。公开发布前由用户确认发布，并核实游戏画面、音乐、角色图和合成配音的权利。在此之前完整母版留在本地，只展示低风险演示样片。

## Asset record / 素材记录字段

Every imported asset should include `id`, `type`, `path`, `origin`, `source_url`, `rights`, `license_url`, `attribution`, `sha256`, `acquired_at`, `allowed_uses` and optional notes. Use `unknown` until a person confirms rights. Never store account credentials in an asset record.

每个导入素材应记录 `id`、`type`、`path`、`origin`、`source_url`、`rights`、`license_url`、`attribution`、`sha256`、`acquired_at`、`allowed_uses` 与备注。人工确认前使用 `unknown`。素材记录不得保存账号凭据。

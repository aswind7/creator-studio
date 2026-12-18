<div align="center">

# Creator Studio

**A local-first production workspace for creator-led video.**

Pitch → script → voice → visuals → review → publish

[English](README.md) · [简体中文](README.zh-CN.md)

![Stage](https://img.shields.io/badge/stage-M0%E2%80%93M2%20core-327b69?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776ab?style=flat-square&logo=python&logoColor=white)
![Execution](https://img.shields.io/badge/execution-local--first-64748b?style=flat-square)

</div>

---

Creator Studio helps independent creators turn a researched idea into a reviewed, reusable video project. Scripts, line-level voice tracks, assets, timings, edits and delivery files stay organized by episode.

The product is built around two formats: **character-led dialogue** and **portrait documentary with explanatory graphics**. AI can assist with drafts and production tasks. The creator remains responsible for the point of view, factual review, asset rights and final release.

> **Development status** — M0–M2 provide project validation, asset registration and offline WAV/timeline generation. The renderer, voice-model adapter and creator UI are not implemented yet. M3–M6 are explicitly scoped to deliver a reproducible, approximately nine-minute Sun Wukong and Zhu Bajie episode.

## Production at a glance

```mermaid
flowchart LR
    A[Research a tension] --> B[Write line by line]
    B --> C[Cast, voice and emotion]
    B --> D[Footage, cards and graphics]
    C --> E[Audio-led timeline]
    D --> E
    E --> F[Short review cut]
    F --> G[Full render and QC]
    G --> H[Video, captions, cover and copy]
```

## The nine-minute delivery path

```mermaid
flowchart TB
    M3[M3 · Short proof] --> A[Dialogue + character poses]
    A --> B[Voice + music + background]
    B --> C[Burned captions + MP4 + SRT]
    C --> R[Human review]
    R -->|approved| M4[M4 · Full-length render]
    M4 --> D[45 line-level voice tracks]
    D --> E[Actual-duration timeline + captions]
    E --> F[Character changes + background scenes]
    F --> G[Approximately 9-minute H.264/AAC]
    G --> M5[M5 · Release package]
    M5 --> H[Decode check + editorial review]
    H --> I[Cover + chapters + platform copy]
    I --> M6[M6 · Clean-project reproduction]
    M6 --> J[Rebuild the video and delivery folder from episode sources]
```

| Milestone | Required output | Acceptance gate |
|---|---|---|
| M3 · Short proof | 10–30 s Sun Wukong/Zhu Bajie MP4, dialogue, character poses, background, music, burned-in captions and SRT | Speech is intelligible on a phone. Captions are readable and in frame. Audio and video decode. Editing one line reuses unaffected audio. |
| M4 · Full episode | Approx. 9 min, 1280×720 at 30 fps, H.264/AAC, line-level voice, timing, captions, characters and background | All 45 dialogue lines match the approved script. Durations come from generated audio. No line is silently cut. Interrupted work can resume. |
| M5 · Publish package | Reviewed MP4, SRT, cover, chapters, platform copy, asset attributions and QC report | Automated media checks pass. A human reviews the beginning, scene changes, long captions, ending and factual claims. Private voice references are excluded. |
| M6 · Reproducible delivery | Rebuild the same episode in a clean output directory and export a portable project folder | Sources, settings and generated files are traceable. The result opens and plays. No hidden local paths are required. |

The reference episode is **“Work Is Tiring, but Not Working Makes Me Anxious”**, approximately 9:09, with 45 dialogue lines, 241 subtitle segments, character portraits, background footage and two music beds. It defines the M4–M6 acceptance target. The full master is not included in this repository yet.

### Demo preview

The preview below comes from the short Sun Wukong and Zhu Bajie Minecraft-parkour demo included in this repository. Source and attribution details are in [examples/media/SOURCES.md](examples/media/SOURCES.md).

![Sun Wukong and Zhu Bajie demo preview](assets/wukong-bajie-preview.gif)

The nine-minute master is about **213 MB**. GitHub blocks regular Git objects larger than 100 MiB, so the master should live as a GitHub Release asset or another explicitly chosen media host, while README keeps a small preview. A single GitHub Release asset may be up to 2 GiB. The master has not been uploaded. See [GitHub file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) and [release assets](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

## Current capabilities

| Stage | Capability | Status |
|---|---|---|
| M0 | CLI foundation, episode schema checks and safe demo creation | Complete |
| M1 | Asset registration, SHA-256 inventory, rights status and read-only legacy scan | Complete |
| M2 | Standard WAV assembly, sample-accurate timing and SRT generation | Offline core complete |
| M3–M6 | Render, review UI, packaging and nine-minute reproduction | Planned |
| M7 | Portrait documentary and explanatory graphics template | Later extension |

## Quick start

Requires Python 3.11+. M0–M2 run on the Python standard library. Video encoding and TTS are future integrations.

```bash
python3.11 -m venv .venv
.venv/bin/python -m app.cli doctor
.venv/bin/python -m app.cli demo --out ./episode-demo
.venv/bin/python -m app.cli validate --episode ./episode-demo
.venv/bin/python -m app.cli plan --episode ./episode-demo
.venv/bin/python -m app.cli import-preview --source "/path/to/legacy-episode"
.venv/bin/python -m app.cli add-asset --episode ./episode-demo --id bg01 --file "/path/to/background.mp4" --type video --rights unknown --origin "local import"
```

`audio-build` is available once every line has an `audio_asset` pointing to a registered 22050 Hz, mono, 16-bit PCM WAV.

```bash
.venv/bin/python -m app.cli audio-build --episode ./episode-demo
python3.11 -m unittest discover -s tests -v
```

## Project map

```text
app/                    Python CLI and production primitives
schemas/                Machine-readable JSON Schemas
docs/                   Bilingual workflow, architecture and media guidance
presets/                Dialogue and documentary starting configurations
templates/              Reusable episode and shot-list files
examples/               Attributed demo footage and starter project
tests/                  Offline, deterministic checks
IMPLEMENTATION.md       Verified milestone log
```

## Principles

- **Creator-led:** generated drafts are proposals. The creator chooses the point and approves every claim.
- **Audio is the clock:** captions, scene cuts and chapters follow measured audio, not estimated script length.
- **Edit by line:** a changed sentence should not invalidate unrelated takes.
- **Rights are visible:** unknown rights remain unknown. A filename never proves permission.
- **Local by default:** no account, cloud upload or model call is required for the current core.
- **Review before release:** technical success and editorial approval are separate states.

## Documentation

- [Product workflow](docs/workflow.md)
- [Architecture and data flow](docs/architecture.md)
- [Episode and media schemas](docs/content-schema.md)
- [Media, backgrounds and attribution](docs/media-and-backgrounds.md)
- [Security and privacy](docs/security-and-privacy.md)
- [Milestones and acceptance](docs/roadmap.md)
- [中文使用与开发说明](README.zh-CN.md)

## Privacy and rights

The current tree contains source code, documentation, a short attributed demo video and its preview. It does not include personal source recordings, private voice references, model weights, credentials or account data. Earlier commits contain author email metadata and a machine-specific path in a prior README revision. Those remain visible in history until an approved history rewrite. New commits use a GitHub noreply address. Demo-footage attribution is documented in [SOURCES.md](examples/media/SOURCES.md).

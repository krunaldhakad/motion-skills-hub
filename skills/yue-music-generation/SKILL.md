---
name: yue-music-generation
description: "Use when working with multimodal-art-projection/YuE (audio-music-ai) \u2014 YuE / YuE2 frontier open-source lyrics-to-song AI music generation with symbolic planning and covers. Includes 2 skills such as yue2-music, yue2-instrumental."
---

# multimodal-art-projection/YuE

## Overview

YuE / YuE2 frontier open-source lyrics-to-song AI music generation with symbolic planning and covers.

- **GitHub:** `https://github.com/multimodal-art-projection/YuE`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/multimodal-art-projection__YuE`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/yue-music-generation`
- **Category:** `audio-music-ai`
- **Install Status:** `installed`
- **Python Virtualenv:** `/home/antigravity/motion-skills-hub/venvs/multimodal-art-projection__YuE` (activate or run `/home/antigravity/motion-skills-hub/venvs/multimodal-art-projection__YuE/bin/python`)

### Installed Manifests & Tooling

- Python (`pyproject.toml`): installed into venv `/home/antigravity/motion-skills-hub/venvs/multimodal-art-projection__YuE`

### Platform & Environment Notes

- YuE2 music generation CLI & Python package installed (CPU PyTorch backend); HuggingFace weights download on first inference.

## Detailed Skill Instructions (From Repository)

### Source: `skills/yue2-music/SKILL.md` (`yue2-music`)

Preserved copy: `subskills/skills/yue2-music/skill.ref.md`

> Generate instrumental music and songs, cover, transcribe, and edit with YuE2 and SheetSage2/MERT2. Use for text-to-instrumental generation, instrumental covers, YuE2 full/melody/off generation, audio-to-ABC covers, style or lyric changes, score editing, agentic reharmonization, melody preservation, singable lyric adaptation, and reproducible listening comparisons; also for YuE2 纯音乐生成、器乐翻奏、翻唱、改编、改谱、换词和智能体编辑.

# YuE2 Music

Turn a musical request into a reproducible song and an audible comparison. Use released
model interfaces. Retain an original song and its plan before making changes.

Recommended agent: **GPT-6 Astra**. YuE2 composes the default score and renders the audio;
the agent operates the workflow and checks the results.

## Instrumental generation and covers

For instrumental, no-vocals, or 纯音乐 requests, follow
[instrumental/SKILL.md](instrumental/SKILL.md). A simple style description is enough.
Default to YuE2 planning, move every Vocal note to Ins, and render the revised score.
Only write a new score with the agent when the user explicitly asks for agent composition.
Given audio or ABC, use the instrumental cover workflow and retain the reference melody.
Deliver playable audio and the actual prompt; the user does not need to specify voice names
or inference parameters. Script and setup paths in that workflow are relative to `instrumental/`.

## Choose the workflow

| Request | Workflow |
| --- | --- |
| Instrumental music from text, audio, or ABC | [Instrumental workflow](instrumental/SKILL.md) → audio + prompt |
| Generate with editable melody and harmony | YuE2 `cot="full"` → ABC → song |
| Generate with a melody plan and free accompaniment | YuE2 `cot="melody"` → chord-free ABC → song |
| Generate without symbolic planning | YuE2 `cot="off"` → song; no editable ABC |
| Cover a recording | SheetSage2 → inspect/correct ABC → strip chords → YuE2 `melody` |
| Cover an ABC melody | Inspect/convert native ABC → strip chords → YuE2 `melody` |
| Change harmony, instruments, tempo, structure, or lyrics | Copy full plan → edit ABC/text → regenerate |
| Agentic editing | Export plan/baseline → bounded editing agent → check invariants → render → compare |
| Analyze musical features | Use MERT2 only when continuous features are needed |

```text
audio → SheetSage2 [loads MERT-v2-FullSong itself] → ABC
style + lyrics → YuE2 full/melody planning        → ABC
                                                  edit/validate
style + lyrics + ABC → YuE2 semantic generation → synthesis → latents → VAE → song
style + lyrics      → YuE2 off generation      → synthesis → latents → VAE → song
```

Do not feed public MERT feature tensors to YuE2 as codec tokens. YuE2 exposes no
audio-reference, phoneme-alignment, or local-inpainting argument.

## Set up the needed models

Read [models-and-setup.md](references/models-and-setup.md). Install the YuE2 runtime
from the official GitHub repository source. Use a separate environment
for SheetSage2 because dependency pins differ. Download the public model snapshots and
record their revisions. This skill's original instructions, helpers, and templates are
licensed under [Apache 2.0](LICENSE). Copyright (c) 2026 the YuE2 authors.
The bundled instrumental helpers retain their [MIT license](instrumental/LICENSE).
Model weights and third-party dependencies retain their applicable licenses.

Use the supported baseline: one request at a time, BF16-capable NVIDIA GPU with 24 GB
VRAM, default YuE2 settings. Do not silently shorten a requested song or lower inference
settings to hide an OOM. Free allocations or choose suitable hardware; report changes.

Use `YuE2-Vae` for listening and `YuE2-Vae-legacy` when reproducing the supplied benchmark
protocol. Keep decoded files separate. Do not infer their roles from the word “legacy.”

Run helper paths below relative to this skill folder, with the appropriate environment's
Python. Select snapshots using `--model`, `--revision`, and `--vae-revision`, or local
model directories plus `--offline`. Use fresh output directories.

## Generate and retain the plan

Start with [assets/prompt.json](assets/prompt.json), an original example. Put genre,
instruments, vocal character, language and intended tempo in `style`; put section tags
and actual words in `lyrics`. Keep implementation notes out of lyrics.

```bash
python scripts/run_yue2.py generate --request assets/prompt.json --output outputs/pop
python scripts/run_yue2.py all-modes --request assets/prompt.json --output outputs/modes
python scripts/run_yue2.py plan --request assets/prompt.json --output outputs/plan
```

Inspect `result.json`, truncation, `score.abc`, `request.json`, and audio. Keep exact
tokens and `latent.npy`; the helper saves native artifacts. Preserve all requested modes
and failures. A successful process or playable file does not establish musical quality.

Read [generation-and-covers.md](references/generation-and-covers.md) for Python, CLI,
exact plan continuation, CFG, sampling, and cached decoding. Load unchanged plans with
`SymbolicPlan.load`; submit modified ABC as a new input. CLI `--resume` verifies a
completed result; it does not continue interrupted generation.

## Cover a recording

1. Transcribe in the SheetSage2 environment. Select the vocal melody or the full lead
   melody, including instrumental passages.
2. Inspect warnings and correct missed notes, meter or key before attributing errors
   to YuE2. Preserve source audio and raw transcription.
3. Export chord-free ABC. Select a retained voice explicitly when dropping a part;
   removing chords alone should preserve both melodic voices and their rests.
4. Render with `cot="melody"`, target style and suitable lyrics. This supplies a symbolic
   melody condition; it does not preserve the source singer's identity or waveform.

```bash
# SheetSage2 environment.
python scripts/transcribe.py reference.wav --task melody-full --output outputs/transcription
python scripts/abc_tools.py strip-chords outputs/transcription/score.abc outputs/cover.abc

# YuE2 environment; the request supplies target style and lyrics.
python scripts/run_yue2.py generate --request assets/prompt.json --cot melody \
  --abc-file outputs/cover.abc --output outputs/cover-song
```

`cot="melody"` does not remove chord symbols automatically. To retain the original
harmony as well, use full transcription and `cot="full"`; call this score-conditioned
regeneration with melody and harmony.

## Edit or delegate an edit

Read [editing-workflows.md](references/editing-workflows.md) and
[abc-editing.md](references/abc-editing.md) before changing a score.

1. Render a baseline from the full plan. Freeze its original directory.
2. Define invariants: exact pitches; pitch plus rhythm; contour only; or bounded melodic
   adaptation. Specify voices/passages, lyrics, instruments, tempo, meter and structure.
3. If delegation is available, give a score-editing agent raw ABC, prompt, lyrics, the
   requested change and the [edit brief](assets/edit-brief.md). Request a new ABC,
   revised style/lyrics as needed, and an edit manifest. Give a separate reviewer the
   before/after artifacts and constraints. Without delegation, perform these stages
   yourself. Keep model generation sequential per GPU.
4. Check musical events, not character strings: ties, accidentals and compressed rests
   matter. Run:

   ```bash
   python scripts/abc_tools.py inspect edits/jazz.abc
   python scripts/abc_tools.py compare outputs/plan/score.abc edits/jazz.abc --voices Vocal
   python scripts/run_yue2.py generate --request edits/jazz.json --cot full \
     --abc-file edits/jazz.abc --output outputs/jazz
   ```

   Add `--allow-tempo-change` for intentional tempo changes. Exact comparison should
   fail for intentional rhythm changes; audit permitted differences from its report
   instead of relabeling the result “melody preserved.”
   Keep the edited score connected through `--abc-file` or request `abc_path`;
   omitting both with `abc: null` generates a fresh plan and discards the edit.
5. Regenerate after changing style, lyrics or ABC. Old acoustic latents can be decoded
   again, but cannot implement a musical or lyric edit.
6. Compare full songs and short passages around the edit. Revise when the requested
   effect fails; retain each attempt and its actual prompt.

For lyric translation, adapt syllables, stress, vowels and breath points. Keep a
syllable/phoneme-to-note sidecar. Do not invent a `phonemes` field or mistake the sidecar
for hard acoustic alignment. Use ASR/PER and listening as separate evidence.

## Deliver an audible result

Read [listening-and-evaluation.md](references/listening-and-evaluation.md). Return playable
audio, full prompt/lyrics, before/after ABC, invariant checks and requested evaluations.
Keep model/decoder identity and failures visible.

```bash
python scripts/listen.py outputs/pop outputs/jazz --output outputs/comparison
```

This creates a local HTML player, copies audio, and includes the exact requests. It does
not publish or upload. Distinguish symbolic checks, ASR, listening and quality scores.
Deliver custom edit manifests and before/after comparison reports alongside the page;
the player copies a fixed set of native artifacts, not arbitrary sidecars.
Do not claim exact note realization, instrument removal or sample-accurate preservation
from an ABC check or SongBench score alone.

### Source: `skills/yue2-music/instrumental/SKILL.md` (`yue2-instrumental`)

Preserved copy: `subskills/skills/yue2-music/instrumental/skill.ref.md`

> 用 YuE2 生成纯音乐或制作纯音乐 cover。默认由 YuE2 写谱，自动将 Vocal 音符移到 Ins 后生成；只有用户明确要求 agent 作曲时才由 agent 写谱。支持文字描述、ABC 或音频参考，交付试听、真实 prompt 和转谱检查。

# YuE2 纯音乐与器乐 cover

用户只需描述音乐或提供参考。你负责环境、转谱、运行和交付；用户不需要懂声部格式或推理参数。

推荐使用 GPT-6 Astra 作为执行本 skill 的 agent；默认作曲与声音生成仍由 YuE2 完成。

## 选择来源

- **文字生成，默认模式**：调用 YuE2 的符号规划器写谱，保存原谱，将 Vocal 旋律移到 Ins 后重新生成音频。不要自己写 events/ABC 替代这一步，也不要套用示例旋律。
- **用户明确要求 agent 作曲**：才由你写谱，使用 `--composer agent`。复杂谱可以写 [events.json](references/event-schema.md)。
- **用户给了 ABC**：以用户曲谱为准，直接转为纯音乐条件，不重新作曲。只有不规范输入才读 [修谱规则](references/abc-repair.md)；保留原件与改动说明。
- **纯音乐 cover**：读 [cover 流程](references/cover.md)。音频先经 SheetSage2 转谱，再做相同的 Vocal → Ins 转换。默认保留旋律、让 YuE2 重新配伴奏；要求保留原和声时加 `--keep-harmony`。这不是直接去人声或伴奏分离。

模型规划失败或曲谱无法解析时保留原始输出，定位问题后至多重试一次。不要自动切换成 agent 作曲；音乐性修改必须符合用户授权。严格时长和音频逐音跟谱不是模型保证。

## 一条命令

首次运行读 [安装与迁移](references/setup.md)。下面路径相对本 skill 目录，输出使用新目录。

```bash
.venv/bin/python scripts/instrumental.py run \
  --style "Instrumental, warm solo piano, lyrical and gentle, no vocals" \
  --output work/song
```

默认 `--composer model`。脚本先保存 `planning/` 中的 YuE2 原始计划，再转谱和生成。最终歌词为空或只有曲式标签，不含歌词正文。`--plan-mode melody` 可让模型只规划旋律；默认规划旋律与和弦。

已有 ABC 可用 `run --abc work/source.abc ...`。明确让 agent 作曲时用 `run --composer agent --events work/events.json ...`。`--prepare-only` 在生成音频前停止；新写模型计划本身仍需要 GPU，已有 ABC/events 的准备只需 CPU。已有离线模型加 `--models-root models --offline`。

## 转谱规则

转换的是音符事件，不是轨名字符串：

- Vocal 的全部音高、起音和时值移到 Ins；Vocal 只留休止和和弦。
- 保留原 Ins 中不与 Vocal 重叠的前奏、间奏和填充。
- Ins 只能是单旋律。两轨重叠时默认 Vocal 优先：保留全部 Vocal 音符，仅保留原 Ins 音符未重叠的部分，逐项记录。`--overlap error` 可拒绝任何这类缩编。
- 校验连音、变音、速度、拍号和保留的和弦时刻；失败不继续生成。原谱、转换后谱和 `conversion/transfer.json` 都保留。

修改过的曲谱作为新的固定 ABC 输入，不能直接继续旧计划的 token 前缀。脚本检查实际生成前缀和保存的 ABC 与转换后输入一致。

## 输出

- `listen/index.html`：可播放音频、实际完整 prompt、标准谱。
- `listen/listening.mp3` 或 `listen/audio.flac`：直接交付的试听。
- `planning/` 或 `transcription/`：真实来源；`conversion/`：转谱与保留检查；`prepared/` 和 `generation/`：完整本地记录。

直接展示音频与实际风格 prompt，链接完整 `prompt.txt`，并说明曲谱由 YuE2、用户、SheetSage2 或明确授权的 agent 提供。报告实际时长。文件检查不等于已确认无人声或听觉旋律保真；没有听音能力时不编造听感结论。

试听用 **m-a-p/YuE2-Vae**；保持默认采样、BF16 AR/NAR、FP32 VAE 和 32 步，每张 GPU 顺序运行。环境不足时解决资源问题，不暗中改歌长或降设置。

发布 skill 只用核验后的发布包。`listen/` 不带原始会话、机器配置和日志，但仍包含用户作品与 prompt，只交给本人或授权对象。见 [分发与隐私](PRIVACY.md)。

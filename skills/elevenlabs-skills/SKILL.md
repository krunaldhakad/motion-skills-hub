---
name: elevenlabs-skills
description: "Use when working with elevenlabs/skills (audio-voice) \u2014 Collections of skills for building with ElevenLabs. Includes 14 skills such as update-skills-from-changelog, agents, dubbing, migration, music, onboarding."
---

# elevenlabs/skills

## Overview

Collections of skills for building with ElevenLabs.

- **GitHub:** `https://github.com/elevenlabs/skills`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/elevenlabs__skills`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/elevenlabs-skills`
- **Category:** `audio-voice`
- **Install Status:** `skills-ready`

## Included Sub-Skills (14 total)

All original `SKILL.md` files and supporting scripts/references are preserved in `/home/antigravity/motion-skills-hub/skills/elevenlabs-skills/subskills/` (and in `/home/antigravity/motion-skills-hub/repos/elevenlabs__skills`).

| Skill Name | Path | Trigger / Summary |
|---|---|---|
| `update-skills-from-changelog` | `subskills/.agents/skills/update-skills-from-changelog/skill.ref.md` | Update ElevenLabs agent skills from a merged weekly changelog in elevenlabs-dx, then open a pull request in elevenlabs/skills. Trigger after |
| `agents` | `subskills/agents/skill.ref.md` | Build voice AI agents with ElevenLabs. Use when creating voice assistants, customer service bots, interactive voice characters, or any real- |
| `dubbing` | `subskills/dubbing/skill.ref.md` | Dub audio and video into other languages using the ElevenLabs Dubbing API (dubbing_v2), preserving the original speakers' voices. Use when t |
| `migration` | `subskills/migration/skill.ref.md` | Move a project's OpenAI speech code to ElevenLabs, in any language. Use when the user wants to migrate, switch, port or replace OpenAI text  |
| `music` | `subskills/music/skill.ref.md` | Generate music using ElevenLabs Music API. Use when creating instrumental tracks, songs with lyrics, background music, jingles, or any AI-ge |
| `onboarding` | `subskills/onboarding/skill.ref.md` | Add ElevenLabs to a project from scratch. Use when the user wants to start using ElevenLabs, add text to speech, speech to text, voice agent |
| `realtime` | `subskills/realtime/skill.ref.md` | Use ElevenLabs Realtime models (`eleven_realtime_v1_mini`, `eleven_realtime_v1_max`), the low-latency models built for voice conversation. U |
| `setup-api-key` | `subskills/setup-api-key/skill.ref.md` | Fix or hand-configure an existing ElevenLabs API key. Use when a key stopped working (401 or invalid_api_key), when an administrator issued  |
| `sound-effects` | `subskills/sound-effects/skill.ref.md` | Generate sound effects from text descriptions using ElevenLabs. Use when creating sound effects, generating audio textures, producing ambien |
| `speech-engine` | `subskills/speech-engine/skill.ref.md` | Add real-time voice conversations to a custom agent runtime with ElevenLabs Speech Engine. Use when building Speech Engine servers, WebSocke |
| `speech-to-text` | `subskills/speech-to-text/skill.ref.md` | Transcribe audio to text using ElevenLabs Scribe v3. Use when converting audio/video to text, generating subtitles, transcribing meetings, o |
| `text-to-speech` | `subskills/text-to-speech/skill.ref.md` | Convert text to speech using ElevenLabs voice AI. Use when generating audio from text, creating voiceovers, building voice apps, or synthesi |
| `voice-changer` | `subskills/voice-changer/skill.ref.md` | Transform the voice in an audio recording into a different target voice while preserving emotion, timing, and delivery using the ElevenLabs  |
| `voice-isolator` | `subskills/voice-isolator/skill.ref.md` | Remove background noise and isolate vocals/speech from audio using ElevenLabs Voice Isolator (audio isolation) API. Use when cleaning up noi |

## Repository Guide & Usage Excerpt

Full README preserved at `references/` and `/home/antigravity/motion-skills-hub/repos/elevenlabs__skills/README.md`.

![LOGO](/logo.png)

# ElevenLabs Skills

Agent skills for [ElevenLabs](https://elevenlabs.io) developer products. These skills follow the [Agent Skills specification](https://agentskills.io/specification) and can be used with any compatible AI coding assistant.

## Installation

```bash
npx skills add elevenlabs/skills
```

## Available Skills

| Skill | Description |
|-------|-------------|
| [text-to-speech](./text-to-speech) | Convert text to lifelike speech using ElevenLabs' AI voices |
| [speech-to-text](./speech-to-text) | Transcribe audio files to text with timestamps |
| [speech-engine](./speech-engine) | Add real-time voice conversations to a custom LLM or chat agent |
| [realtime](./realtime) | Run agents on ElevenLabs Realtime models, or migrate an OpenAI Realtime voice app to them |
| [migration](./migration) | Move a project's speech code from another provider to ElevenLabs (OpenAI text to speech and transcription today) |
| [agents](./agents) | Build conversational voice AI agents |
| [sound-effects](./sound-effects) | Generate sound effects from text descriptions |
| [music](./music) | Generate music tracks using AI composition |
| [voice-changer](./voice-changer) | Transform the voice in an audio recording into a different target voice (speech-to-speech) |
| [voice-isolator](./voice-isolator) | Remove background noise and isolate vocals/speech from audio |
| [dubbing](./dubbing) | Dub audio/video into other languages while preserving the original speakers' voices |
| [onboarding](./onboarding) | Add ElevenLabs to a project from scratch: sign-in, API key, SDK and a first request |
| [setup-api-key](./setup-api-key) | Fix or hand-configure an existing ElevenLabs API key |

## Configuration

All skills require an ElevenLabs API key in `ELEVENLABS_API_KEY`. The `onboarding` skill puts one in your project's env file for you. To set one by hand:

```bash
export ELEVENLABS_API_KEY="your-api-key"
```

Keys come from the [API keys page](https://elevenlabs.io/app/api/api-keys?quickstart=true); the `setup-api-key` skill helps with an existing key that stopped working or was issued by an administrator.

## SDK Support

Most skills include examples for:

- **Python** - `pip install elevenlabs`
- **JavaScript/TypeScript** - `npm install @elevenlabs/elevenlabs-js`
- **CLI** - `npm install -g @elevenlabs/cli` or `brew install elevenlabs/tap/elevenlabs` (wraps the REST API; reads `ELEVENLABS_API_KEY` automatically)

> **JavaScript SDK Warning:** Always use `@elevenlabs/elevenlabs-js`. Do not use `npm install elevenlabs` (that's an outdated v1.x package).

See the installation guide in any skill's `references/` folder for complete setup instructions including migration from deprecated packages.

## Evaluations

The `evals/` directory contains trigger and functional evaluations for all skills.

```bash
# Run all evaluations (trigger + functional)
python3 evals/run_all.py -v

# Trigger evals only — tests if skills fire for the right queries (~3 min)
python3 evals/run_all.py --trigger-only -v

# Functional evals only — tests if skills produce correct output (~15 min)
python3 evals/run_all.py --functional-only -v

# Specific skills
python3 evals/run_all.py --skills text-to-speech agents -v

# Custom model (see `cursor-agent --list-models`)
python3 evals/run_all.py --model gpt-5.4-high -v
```

Results are saved to `evals/results/<timestamp>/` with a `report.md` summary and `results.json` for programmatic access.

Functional evals use an isolat

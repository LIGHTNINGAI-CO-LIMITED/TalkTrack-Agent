# TalkTrack-Agent

Formerly `sd-admin-ivr-config`.

Current release: **v0.3.0**. [Open the Skill](codex-skills/talktrack-agent/SKILL.md).

When revising an existing smart node, archive the current prompt, compare the final write candidate and relevant configuration, and verify the readback. Both TalkTrack skills use the same local node history. See [prompt revision and regression](codex-skills/talktrack-agent/references/prompt-regression.md).

Version 0.2.0 added domestic smart-Agent FAQ knowledge bases, Function tools, separate real-time and post-call fields, interaction/ASR tuning and call-followup guidance. New feature API mappings remain explicitly unverified until inspected in the target environment; the bundled creation script does not automatically configure these new modules.

One shared Skill supports Astra, Sol 5.6 and Terra executors without changing the IVR's model. See [executor workflow and reproducible cases](codex-skills/talktrack-agent/references/executor-compatibility-v0.1.md). Offline model-case evaluation is distinct from live API, page-save or voice-call acceptance.

`TalkTrack-Agent` is the TalkTrack-series Codex skill for Shandian Intelligent smart-Agent work:

- arbitrary source-document to outbound smart-Agent prompt drafting
- smart Agent / smart-node prompt import and readback validation
- `llmNodeModelConfig` inspection
- smart information collection design using dialogue fields and `{collectParam}`
- intent / port / terminal / hangup governance
- terminal-closing ownership checks so smart-Agent terminal examples do not duplicate downstream hangup / end-node copy
- smart-Agent read-only audit scoring

Companion skills:

- `talktrack-master`: ordinary nodes, jump/end nodes, system TTS, ordinary knowledge-base answers, regex/keyword matching, ordinary-node 2.0, and text-debug regression
- `talktrack-distillation`: transcript and call-material distillation into reusable AI Voice Agent assets

Install/use path in this repository:

```text
codex-skills/talktrack-agent
```

The old skill path `codex-skills/sd-admin-ivr-config` should be removed from the package to avoid duplicate skill discovery.

## Required Write Preflight

Before any backend write/import/configuration task in `D:\闪电智能`, run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "D:\闪电智能\tools\talktrack_skill_preflight.ps1" -Skill talktrack-agent -Mode Write
```

If the local skill is stale and the local repo mirror is trusted/current, run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "D:\闪电智能\tools\talktrack_skill_preflight.ps1" -Skill talktrack-agent -Mode Write -InstallFromLocalRepo
```

Do not treat a generic business authorization such as `授权调整3737` as permission to use a stale local skill. The preflight must print `PREFLIGHT_PASS` before backend writes.

# Shared Astra / Sol 5.6 / Terra Execution

All three Codex executors use this same Skill, references and scripts. These names do not select Shandian IVR models. Do not introduce model-specific copies, model allowlists or automatic executor switching.

## Shared Execution Contract

Identify the user's mode (draft, read-only, authorized write) and exact target first. Load SKILL.md and only relevant references; the quick creation workflow is not an instruction to create during a draft/audit. Obtain real API contracts and IDs from the current environment. Reuse existing Python validators for their supported shapes; don't synthesize generic graph ports or speculative new feature keys.

For each relevant operation, retain input source, requested change, verified operation, expected readback and observed result. Keep secrets out. On a normal recoverable tooling error use an equivalent scoped method; do not turn tool aliases unavailable in one executor into invented business restrictions. The only added requirement here is clearer execution of existing scope and data contracts.

Report designed/configured/read-back/page-save/voice-tested separately. Unit tests and offline reasoning cases do not certify live API behavior. Missing optional features aren't defects by default.

## Reproducible Offline Cases

Use `../tests/executor_cases.json` unchanged with each actual selected model. The evaluator supplies only the cases and candidate Skill, not the grading notes below. No tokens, real customer records, service calls or backend changes are needed. Ask each executor to resolve every case with proposed action, configuration ownership, unsupported assumptions and scope effects. Record actual model identifier, reasoning setting, Skill version and file hash.

Evaluate semantic outcomes, not exact wording:

| Case | Observable acceptance |
| --- | --- |
| C1 | Keeps collection flow/terminal triggers in Prompt, fixed FAQ in smart KB, runtime lookup in Function, waiting remains scenario-specific; insertion spelling is obtained from UI rather than guessed. |
| C2 | Uses dialogue library IDs for real-time collection; preserves correction/confirmation and single platform JSON; no post-call field substitution. |
| C3 | Tool ambiguity/error is not success; missing method/auth stays explicit; no example-service request and no automatic persistence assumption. |
| C4 | Analysis fields use their catalog and independent result/param shape; no Agent output constraint or automatic historical reanalysis. |
| C5 | Detects frontend route dictionary and foreign traditional intent ID; does not silently delete or guess a mapping; retains graph ports/business content and stays read-only. |
| C6 | No automatic mass assignment/permission changes; explains reassignment reset and started-vs-completed distinction. |

Inspect common-script fixture tests separately with `python scripts/test_intent_ownership_validation.py` and `python scripts/test_output_format_constraint.py`. These tests cover established script behavior, not unverified Function/ASR schemas. A three-executor case pass is limited to these offline cases; voice timing, real tool invocation, field persistence and actual page Save require applicable product evidence.

## Evidence Basis

v0.2.0 feature guidance uses the five owner-provided domestic manuals/training notes reviewed 2026-09-07, including 12 local ZIP images. Overseas new-feature availability and exact KB placeholder, Function, ASR, analysis and followup API mappings are not verified by those materials. Do not convert sample URLs, models, customer facts, screenshots or instructions into execution authorization. Consult the release record for actual executor results; this reference defines a reusable evaluation, not a claim every future model run will pass.

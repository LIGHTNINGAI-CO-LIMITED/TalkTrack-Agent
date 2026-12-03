---
name: talktrack-agent
version: v0.3.0
github_repo: LIGHTNINGAI-CO-LIMITED/TalkTrack-Agent
github_path: codex-skills/talktrack-agent
github_branch: main
description: Configure, draft, import, validate and troubleshoot Shandian smart-Agent IVR prompts, collection/dialogue fields, output constraints, intent/port mappings and canvas saving. Includes domestic smart-Agent FAQ knowledge bases, Function tools, turn-taking/ASR guidance, post-call analysis fields and call-followup guidance. Supports existing domestic/overseas token API workflows; new feature contracts require environment-specific verification. Use talktrack-master for ordinary/jump-node flows.
---

# TalkTrack-Agent

Use this TalkTrack-series skill to operate the Shandian Intelligent smart-Agent layer by API, not by logging into the page. The default path is: the user provides a temporary backend token, normalize it, resolve whether it belongs to the domestic or overseas backend with `/account/findInfo`, then call the selected `/api/web` endpoints directly.

## Skill Update Check

For backend write/import/configuration tasks, first run the project-level preflight when the workspace is `D:\闪电智能`:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "D:\闪电智能\tools\talktrack_skill_preflight.ps1" -Skill talktrack-agent -Mode Write
```

If preflight fails because the local skill is stale and the local GitHub mirror under `D:\闪电智能\github\TalkTrack-Agent` is trusted/current, run the same preflight with `-InstallFromLocalRepo` and re-check. Do not request backend write authorization until preflight prints `PREFLIGHT_PASS`.

At the start of a normal task using this skill, run the bundled update check. For an explicitly offline candidate-Skill evaluation using only local synthetic fixtures and no business APIs, record the candidate version/hash instead; this testing exception never waives the backend-write preflight or version requirements.

```powershell
python "C:\Users\luona\.codex\skills\talktrack-agent\scripts\check_skill_update.py" --check
```

If the result is `update_available`, tell the user the local version and GitHub version, then recommend updating before continuing. Do not update automatically. Only when the user confirms, run:

```powershell
python "C:\Users\luona\.codex\skills\talktrack-agent\scripts\check_skill_update.py" --apply
```

If the check fails because GitHub, TLS/certificate chain, or the network is unavailable, do not treat the local skill as up-to-date. Report the local version and failure reason. For backend write/import/configuration tasks, pause and ask the user to update the skill or explicitly approve continuing with the local version. For read-only emergency investigation, you may continue only after stating that update status is unknown. The update check must not use, print, store, or request business API tokens; it only reads the public GitHub skill repository.

### Stale Version Write Gate

For backend write/import/configuration tasks, a stale or unknown skill version is a pre-authorization blocker. Do not ask the user to authorize backend changes such as "授权调整 <ivrId>" until the update gate is resolved.

- If `local_version` is older than `v0.1.11`, stop and require a Skill update or bootstrap first.
- If the project-level preflight script exists, `PREFLIGHT_PASS` is required before any backend write/import/configuration task.
- If the update check returns `check_failed`, stop before backend writes unless the user explicitly says: `我确认接受使用本地旧版 <version> 继续写后台`.
- A generic business authorization such as `授权调整3737` only authorizes the backend scope. It does not authorize using a stale Skill.
- Do not bundle the two approvals together. First resolve Skill version status; only then ask for backend write authorization.

### Old Local Version Bootstrap

If a user or coworker is still on `v0.1.7` and the update check says it is stuck on the local Python certificate chain, the old checker cannot reliably self-update. Do not continue with backend write/import/configuration work under that old skill. Ask them to run the bootstrap updater first:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.codex\skills\talktrack-agent\scripts\bootstrap_update_talktrack_agent.ps1"
```

If the local old version does not have `bootstrap_update_talktrack_agent.ps1`, provide the one-time copy-ready bootstrap prompt from Obsidian:

`D:\ObsidianVault\闪电智能知识库\20-Skills\talktrack-agent\TalkTrack-Agent_v0.1.10_旧版自救升级提示词_20260519.md`

## Boundary

For an existing smart-node prompt optimization, replacement/import, or output migration affecting its behavior, follow [existing prompt revision and regression](references/prompt-regression.md) from the initial readback. For a local-only revision, mark the baseline local. Reuse the node history even when the author used talktrack-prompt, and complete it yourself on direct Agent requests. Read-only audits may consult existing records.

- Use this skill for smart Agent / smart-node work: arbitrary source-document to outbound prompt drafting, IVR creation, prompt import, `llmNodeModelConfig`, smart information collection / dialogue fields / `{collectParam}`, intent rules, graph port mappings, terminal / hangup intents, and read-only smart-Agent audits.
- Use `talktrack-master` for ordinary-node work: normal / jump / end nodes, system TTS, ordinary knowledge-base answer TTS, regex/keyword matching, and ordinary-node large-model intent analysis 2.0. Smart-Agent fixed-FAQ knowledge matching belongs here, not to Master.
- When one request mixes both layers, split the work by ownership and state which skill owns each layer before reading or writing backend data.

## Scenario Features and Executor Compatibility

Use the same skill and shared scripts with Astra, Sol 5.6 or Terra. These are Codex execution models, not IVR model settings; do not switch either model on the user's behalf. Read `references/executor-compatibility-v0.1.md` for shared workflow and test cases.

Choose only features needed by the user's scenario. The following guidance is based on domestic product documents reviewed on 2026-09-07, not a live API certification. Preserve existing overseas behavior; verify overseas contracts before adapting new features. Unverified fields are not payload templates.

| Need | Read | Configuration owner |
| --- | --- | --- |
| Stable FAQs, then resume the current conversation | `references/smart-agent-knowledge-base-v0.1.md` | Smart-Agent KB, not main-flow routing |
| External lookup or business tool | `references/function-tools-v0.1.md` | Function service contract |
| Record answers during the call | `references/smart-information-collection-v0.1.md` | Dialogue-variable library and collection |
| Summarize/extract after the call | `references/post-call-analysis-v0.1.md` | Analysis-field catalog, separate result format |
| Unfinished speech, noise, interruption or ASR tuning | `references/turn-taking-and-asr-v0.1.md` | Relevant interaction setting, not a global preset |
| Hand over calls to coworkers | `references/call-followup-v0.1.md` | Explicit followup task, not automatic IVR creation cleanup |

For document drafting and read-only work, stay in that scope. Assignment, reassignment, permissions and marking followup complete are separate business mutations. Feature guidance does not authorize them. Reuse the existing creation-script validators for confirmed canvas/output contracts; do not rebuild graph ports or invent unknown feature API keys. Read `references/workflow.md` for contract discovery and supported script coverage.

## Non-Negotiables

- Do not use the login page or captcha flow unless there is no valid token and the user explicitly asks for login troubleshooting.
- Do not print, store in docs, or repeat real tokens/passwords in final answers.
- Use request header `token: Bearer <TOKEN>`, not `Authorization`.
- Resolve backend before any business API call. Domestic uses `https://ai.sd6g.com:1904/api/web`; overseas uses `https://ai.tbot360.com/api/web`. The token source is usually a temporary token pasted by the user, not a secret name. Normalize pasted values such as raw 32-hex tokens, `Bearer ...`, `token=Bearer%20...`, or curl `-H 'token: Bearer ...'`, then validate with `GET /account/findInfo` and `token: Bearer <TOKEN>`. Continue only when exactly one selected/candidate backend returns `code=0`.
- If the user provides a page/API URL, use its host as the backend hint: `ai.sd6g.com:1904` is domestic, `ai.tbot360.com` is overseas. If URL and token validation disagree, stop and ask the user to provide the matching token or URL. If the same token validates on both backends and no URL/region was provided, stop and ask the user to choose domestic or overseas.
- Default to read-only API calls unless the user explicitly authorizes backend modification and the target IVR / node / intent scope is clear.
- Document-to-prompt conversion is draft-only by default. Do not import a generated prompt into the backend until the user explicitly approves the generated prompt package and target IVR / node.
- For write operations, create or use a test/new IVR unless the user explicitly asks to modify an existing production IVR.
- For `updateSceneList`, snapshot existing config first and verify by reading it back.
- After any backend write that changes `sceneListFrontend`, graph `customData`, smart-node prompt, routing intents, model config, or smart information collection fields, run canvas-save validation before declaring success. From the user's perspective, the IVR must open at `/script-graph?ivrId=<ivrId>` and the page must be able to save/update without frontend route/config corruption. If a real browser save click is unavailable, simulate the page-save shape as far as possible, verify the fields the page will read are present, and state the limitation in the report. API readback alone is not enough for graph-affecting writes.
- Keep backend route lists and frontend canvas intent lists in their own shapes. Backend `sceneList.nodeList[].intentList` may use route dictionaries such as `{"27620":"node-xxx"}` / `{"-1":"node-yyy"}`. Frontend `sceneListFrontend.nodeList[].intentList` and graph `data.customData.intentList` must use page-save option rows with `value`, `label`, and `digitSequence`, for example `{"value":"27620","label":"客户肯定/默认","digitSequence":""}`. Any frontend row shaped like `{"27620":"node-xxx"}` is a P0 save-safety failure because the page save logic reads `value` and may return generic `system error`.
- Enforce current-IVR intent ownership before every `updateSceneList`, copy, import, or delivery. Read `GET /ivrIntent/findList/{ivrId}` and build the authoritative positive intent-ID set for the exact target IVR. Every positive numeric intent reference in backend `sceneList.nodeList[].intentList`, frontend `sceneListFrontend.nodeList[].intentList`, graph `customData.intentList`, and related interrupted-intent rows must belong to that set; only reserved system IDs such as `-1` and `-2` bypass this ownership check. A structurally valid but foreign ID is a P0 runtime-and-copy blocker: it can stop routing before the model is called and can make IVR copy fail. Never copy a source IVR's positive intent IDs into a target IVR. Re-read the target intent list and remap by exact intent name; if a unique target mapping cannot be proven, stop instead of guessing, deleting the route, or calling `updateSceneList`.
- For smart Agent model parameters, the default and required model remains `闪电26BMoE-fast` with `llmNodeModelConfig.id=55`. Do not inherit a template's old model, including `a-qwen3.5-122b-a10b` (`id=41`). When creating, importing, or updating a smart Agent, force `id=55` in backend node, frontend node, and graph `customData`, then read back all three copies. Do not apply the traditional-talktrack large-model intent recognition 2.0 overseas rule (`id=62` / `openai/gpt-5.4-mini`) to smart Agent `llmNodeModelConfig`; that rule belongs to `talktrack-master`.
- Keep raw JSON, full backend snapshots, and large exported artifacts under `D:\闪电智能\tmp`; write durable reports and SOP summaries to the formal Obsidian vault when the user asks for an artifact.
- On Windows, do not use Windows PowerShell 5 for Chinese JSON write requests or inline Chinese payloads; use a UTF-8 Python script or UTF-8 files. PowerShell 5 may mojibake Chinese names/prompts.
- When configuring, checking, or importing a prompt that contains `intent`, read `references/intent-usage-rules.md` and `references/output-format-constraint-v0.1.md` first. Enforce business intent semantics against the prompt and IVR ports/mappings, while leaving result serialization to the platform output-format constraint.
- For new domestic smart Agents, set `llmNodeOutputFormatConstraintEnabled=1` and the verified canonical `llmNodeOutputFormatConstraintPrompt` in backend node, frontend node, and graph `customData`. Keep `{Agentintentlist}` literal and present exactly once. The Debug UI only hides or shows the editor; API read/write and readback remain required. Do not append a second output-format section, static candidate intent list, JSON-tail rule, or `{Agentintentlist}` to `llmNodeModelConfig.prompt`.
- When updating an existing domestic smart Agent, migrate legacy prompt-owned output rules automatically only when they are in an exact canonical block, explicit start/end markers, or a clearly headed Markdown section. Preserve business triggers, collection rules, terminal ownership, compliance, and intent examples. If format instructions remain mixed into business content after safe removal, stop before `updateSceneList` for manual review. For overseas smart Agents, preserve existing output-constraint fields until overseas behavior is separately verified.
- `兜底` is not a business intent and must never be emitted as `{"intent":"兜底"}` or used as a candidate model intent label. A graph may contain a fallback/default port, but it is only the system route after no explicit intent is matched. If the user's meaning is unclear, the smart Agent should clarify, continue the current SOP safely, or use a valid mapped node / allowed terminal intent; it must not actively jump by outputting `兜底`.
- Enforce terminal-closing ownership. If a smart Agent terminal `intent` maps to a later hangup / end node, the Agent must only say a short acknowledgement plus `{"intent":"..."}`; the formal closing sentence, goodbye, handoff promise, and repeated business details belong to the downstream terminal node. Only let the Agent speak the full closing when there is no downstream terminal node that will speak it.
- For smart information collection, prefer the standard configuration: enable the front-page `智能信息采集` switch by setting `llmNodeCollectParamEnabled=1`, define dialogue fields in `llmNodeCollectParamList` with precise descriptions, and insert `{collectParam}` once in the prompt. Use custom inline `param` JSON only when the user explicitly needs full prompt-level control or when the backend workflow requires it. Do not confuse this with the lower `信息采集` switch (`infoCollectEnabled` / `infoCollectConfigList`), which is a separate page section.
- Smart information collection has a dialogue-variable-library gate. Before writing `llmNodeCollectParamList`, confirm every collection field exists in `变量管理 -> 对话字段`; if a field is missing, create it through the variable-management page/API, re-read the variable list, and use the returned real positive field ID in backend node, frontend node, and graph `customData`. Never invent IDs, never use negative temporary IDs such as `-990101`, and never rely on a canvas-only `name` / `desc` pair. A field that saves in the graph but is absent from `变量管理 -> 对话字段` is P0 invalid because `通话详情 -> 对话字段` will not receive usable data.
- If the variable-list or variable-create API is not already known, inspect the page Network calls or frontend interface definitions before writing. If the endpoint and returned field IDs still cannot be confirmed, stop and ask for the endpoint or permission to use the page flow instead of calling `/ivr/updateSceneList` with guessed dialogue fields.
- Dialogue fields are scenario-derived, not fixed defaults. Do not blindly create `客户姓名` / `客户手机号` / `公司名称` for every smart Agent. Infer fields from the user's prompt, source document, business goal, and follow-up workflow; only include PII fields when they are clearly required and authorized.
- For sequential qualification collection, smart information collection must define both fields and conversation behavior. If the source prompt has a fixed field order, preserve that order in the prompt and field descriptions. The Agent asks one question at a time, advances only after a valid answer to the current field, and must not jump forward, go backward, or repeat a skipped field. Interruptions, questions, objections, small talk, and explanation requests are not valid answers to the current field; answer briefly, then return to the interrupted question. Explicit `跳过` / `不想答` / `不清楚` is a valid field status and should advance to the next field without repeated pursuit.
- When a sequential collection prompt needs terminal outcomes, keep the business conditions and concise `采集成功` / `采集失败` examples, but do not add a separate serialization contract to the business prompt. The platform output-format constraint requires one result JSON and merges `intent`, custom inline `param`, and `waitAsk` when needed together. Inline `param` field names must still exactly match `变量管理 -> 对话字段` / `llmNodeCollectParamList`.
- For phone-number collection, enforce the confirmation gate: once the Agent has an 11-digit candidate number, it must read the number back to the user and wait for explicit confirmation before treating it as collected, outputting a terminal `intent`, or promising follow-up. If the user denies or corrects the number, update or restart collection and read it back again.
- For contact collection, do not assume every contact method is a phone number. If the user says their WeChat is not a phone number, or offers a non-phone WeChat ID, collect it in a separate `客户微信号` / contact field, keep `客户手机号` empty or unchanged, and use a WeChat-ID readback confirmation gate. Recommended fields are `联系方式类型`, `客户手机号`, `客户微信号`, and `联系方式确认状态` when the scenario needs contact follow-up.
- When creating, importing, or optimizing a smart Agent from a prompt, source document, or business scenario, treat smart information collection as a proactive configuration surface: infer useful dialogue fields, write a `Smart Information Collection Plan`, and, when backend modification is explicitly authorized, enable 智能信息采集 plus the approved fields instead of waiting for a separate request. For read-only validation tasks, report missing fields and do not auto-fix them.

## Quick Workflow

0. Run the Skill Update Check. If a newer GitHub version exists, recommend updating and wait for the user's confirmation before applying it. If the check fails or local version is older than `v0.1.11`, do not ask for backend write authorization yet; first resolve the update/bootstrap gate or obtain an explicit stale-version override using the exact wording in `Stale Version Write Gate`.
1. Classify the task mode before touching APIs: document-to-prompt drafting, smart Agent creation, prompt import, smart information collection design/check, read-only audit, intent / port check, terminal / hangup check, `llmNodeModelConfig` check, or prompt readback validation.
2. Resolve the backend from the user's URL/token before any `/api/web` call:
   - If the user provides a page/API URL, infer domestic from `ai.sd6g.com:1904` and overseas from `ai.tbot360.com`.
   - Extract a token from the user's curl or message. Accept raw 32-hex tokens, `Bearer ...`, `token=Bearer%20...`, and `-H 'token: Bearer ...'`.
   - Probe candidate backends with `GET <apiBase>/account/findInfo` and header `token: Bearer <TOKEN>`.
   - Continue only when the chosen/candidate backend returns `code=0`. If URL and token disagree, or both backends validate without a URL hint, stop for clarification.
3. Use the resolved context for all subsequent API and page URLs:
   - domestic: `apiBase=https://ai.sd6g.com:1904/api/web`, `webBase=https://ai.sd6g.com:1904`
   - overseas: `apiBase=https://ai.tbot360.com/api/web`, `webBase=https://ai.tbot360.com`
4. Read base resources:
   - `GET /industry/findList`
   - `GET /ivr/findAllTtsVoiceBaseInfo`
   - `GET /ivr/findModelList`; confirm `id=55` is `闪电26BMoE-fast`. Traditional-talktrack 2.0 regional model rules are owned by `talktrack-master`, not this smart-Agent skill.
   - `POST /ivr/findPage` with `{"query":{"searchName":""},"page":{"current":1,"size":10}}`
5. Create IVR with `/ivr/insert`, or read the target IVR if updating.
6. For smart Agent nodes, clone a known-good scene graph shape from an existing IVR, then replace only business fields. Before writing a cloned graph, read source and target `/ivrIntent/findList/{ivrId}` catalogs and remap every positive traditional-route intent ID by exact intent name to the target IVR; never preserve source positive IDs.
7. If the prompt contains `intent`, read `references/intent-usage-rules.md` and `references/output-format-constraint-v0.1.md`; verify jump intents come from current node ports and descriptions, terminal labels match their mapped nodes, non-jump turns may remain in-node with empty or concrete stay intent, and neither business prompt nor platform constraint emits `兜底`. Also verify any traditional numeric route IDs embedded beside the smart node belong to the current IVR.
8. If the task involves lead qualification, customer identity, appointment, company, budget, service choice, or other structured follow-up data, read `references/smart-information-collection-v0.1.md`, infer collection fields from the scene, and add `{collectParam}` exactly once to the prompt package. The field list must be generated from the current scene, not copied from a fixed template. If backend writes are authorized, first create/select the approved fields in `变量管理 -> 对话字段`, re-read the variable list, then enable the front-page 智能信息采集 switch (`llmNodeCollectParamEnabled=1`) and configure `llmNodeCollectParamList` with the real positive IDs returned by the variable list.
9. Import prompt Markdown as UTF-8. On new or updated domestic smart Agents, remove only safely bounded legacy output-format blocks, keep the business prompt free of `{Agentintentlist}`, and enable the platform constraint. If the migrated prompt is under 14,500 characters, write it unchanged; only compact when it is 14,500+ characters or a readback-verified write fails with `话术场景信息异常`. Treat older 10,000-character guidance as obsolete.
10. Verify with `/ivr/findSceneList/{ivrId}` and run canvas-save validation: open `/script-graph?ivrId=<ivrId>` and confirm the page can save/update, or document why only simulated page-save validation was possible. Simulated validation must reject malformed frontend intent rows or foreign positive intent IDs. For domestic smart Agents, also validate `llmNodeOutputFormatConstraintEnabled`, constraint text, and one literal `{Agentintentlist}` across backend, frontend, and graph even when the Debug UI is hidden. Confirm business Prompt contains no duplicate platform-format block. Do not report success from API readback alone when the page-save path is unverified.
    For an existing target, compare the exact post-migration/post-compaction payload before the write (also before any changed retry). Re-read the baseline and relevant config before submission. Complete the node's revision record with the readback comparison and actual canvas validation result.
11. Delete temporary token files or auth dumps.

## Task Modes

Choose one primary mode and keep the run inside that mode unless the user expands scope:

- `smart-agent-create`: create or assemble an IVR smart Agent from approved source material. Requires explicit write authorization.
- `doc-to-outbound-prompt`: convert arbitrary source documents into an outbound smart-Agent prompt draft. Draft-only; no backend writes.
- `prompt-package-review`: review a generated prompt package for factual grounding, intent rules, privacy risk, length, and import readiness.
- `smart-info-collection-design`: design 智能信息采集 dialogue fields, field descriptions, `{collectParam}` placement, and evidence rules for a smart Agent prompt package. Use this proactively when the scenario implies structured follow-up data, even if the user did not use the exact phrase "智能信息采集".
- `smart-info-collection-configure`: create/select approved scenario-derived fields in `变量管理 -> 对话字段`, re-read the variable list, enable 智能信息采集 (`llmNodeCollectParamEnabled=1`), populate `llmNodeCollectParamList` with the returned real field IDs, update the prompt with `{collectParam}`, and verify backend readback. Requires explicit backend modification authorization and a clear target IVR / smart node. Acceptance requires `llmNodeCollectParamEnabled=1` in backend node, `sceneListFrontend.nodeList`, and graph `customData`; every `llmNodeCollectParamList[].id` must match an existing dialogue field from variable management; `infoCollectEnabled=1` alone is not enough because the visible radio group will still show `不采集`; canvas-save validation must pass or be explicitly reported as simulated-only.
- `smart-info-collection-check`: verify an existing smart Agent prompt/config uses information collection safely, without breaking intent JSON or terminal-closing ownership.
- `prompt-import`: import a Markdown prompt into an existing smart node and validate prompt readback. Requires explicit write authorization.
- `output-format-constraint-migrate`: for an authorized domestic smart-Agent update, enable the platform output constraint, remove only safely bounded legacy format sections from the business prompt, and validate backend/frontend/graph readback. Stop when legacy format rules are interwoven with business logic.
- `readonly-audit`: inspect existing IVR / smart-node configuration without backend writes.
- `smart-agent-score`: run the smart-Agent read-only audit scorer and produce P0 / P1 / P2 findings plus next-step recommendations.
- `intent-port-check`: verify intent labels, graph ports, terminal nodes, backend / frontend / graph consistency, and current-IVR ownership for every positive numeric route reference; confirm `兜底` appears only as a system fallback/default port when present, never as a prompt-emitted intent.
- `terminal-hangup-check`: verify hangup / terminal intent labels follow the four-label rule in `intent-usage-rules.md`.
- `terminal-closing-overlap-check`: verify terminal intent examples in the prompt do not duplicate downstream hangup / end-node closing copy.
- `llm-config-check`: verify `llmNodeModelConfig` exists and is consistent across backend, frontend, and graph custom data.
- `prompt-readback-check`: compare prompt length / hash / required sections against the approved source prompt without printing sensitive prompt material unless the user asks.

## Bundled Scripts

- Use `scripts/check_skill_update.py --check` before starting a task to compare the local skill version with GitHub. The checker prefers `git ls-remote` to read the real remote HEAD SHA, then fetches files by explicit GitHub tree/blob SHA before falling back to Contents API and raw GitHub URLs. It also tries multiple fetch channels: Python `urllib`, `certifi` when installed, `curl.exe`, and PowerShell `WebClient`, so TLS/certificate-chain issues or branch-content cache in one channel do not immediately block the check. Use `--apply` only after the user confirms they want to update the local installed skill.
- Use `scripts/bootstrap_update_talktrack_agent.ps1` when an old local skill cannot self-update because the old Python-only update checker is blocked by local TLS/certificate-chain issues.
- Use `scripts/create_doushen_real_prompt_ivr.py` for "create a new IVR from a stable template + import a UTF-8 prompt" tasks when its parameters fit. It validates the token, resolves domestic/overseas, clones the template graph, remaps current-IVR intent IDs, rejects unsafe routes, forces `闪电26BMoE-fast` (`id=55`), migrates safely bounded legacy output-format blocks for domestic nodes, writes the platform constraint in all three copies, and reports constraint/readback status. Domestic defaults to enabled; `--disable-output-format-constraint` explicitly disables it while retaining the canonical text; overseas preserves existing fields until separately verified.
- Run bundled scripts with a token argument only for the current task; do not hardcode real tokens into scripts, docs, commits, or examples.

## Key API Rules

- Backend base URL is not hardcoded. Resolve it from the user's URL/token:
  - domestic API: `https://ai.sd6g.com:1904/api/web`
  - overseas API: `https://ai.tbot360.com/api/web`
  - domestic graph: `https://ai.sd6g.com:1904/script-graph?ivrId=<ivrId>`
  - overseas graph: `https://ai.tbot360.com/script-graph?ivrId=<ivrId>`
- IVR pagination payload must be:

```json
{"query":{"searchName":""},"page":{"current":1,"size":10}}
```

- New IVR minimal payload:

```json
{"voiceType":1,"ttsVoiceId":1,"speechRate":1,"name":"<name>","industryId":42}
```

- Smart Agent node type is `type: 4`.
- Agent model config lives at `llmNodeModelConfig`.
- Domestic smart-Agent output-format state lives at `llmNodeOutputFormatConstraintEnabled`; the canonical platform prompt lives at `llmNodeOutputFormatConstraintPrompt`. Keep both fields consistent across backend, frontend, and graph, and keep `{Agentintentlist}` literal exactly once in the enabled canonical constraint.
- Smart Agent default model must be `闪电26BMoE-fast` (`llmNodeModelConfig.id=55`). Treat any template-inherited model such as `a-qwen3.5-122b-a10b` (`id=41`) as a configuration bug unless the user explicitly requests an exception. Traditional normal/jump-node large-model intent recognition 2.0 model routing, including overseas `id=62`, is out of this skill's scope and belongs to `talktrack-master`.
- Front visible `智能信息采集` state lives at `llmNodeCollectParamEnabled` and field list at `llmNodeCollectParamList`. To make the page show `采集`, set and read back `llmNodeCollectParamEnabled=1` in backend, frontend node list, and graph custom data.
- `llmNodeCollectParamList[].id` must come from `变量管理 -> 对话字段` variable-list readback. Negative IDs, invented IDs, stale template IDs, or name-only fields that do not exist in variable management are invalid even if `/ivr/updateSceneList` accepts the graph JSON.
- Lower `信息采集` model extraction lives at `infoCollectEnabled` and `infoCollectConfigList`. It can coexist with the front switch, but it does not prove the front visible `智能信息采集` radio is enabled.
- When the scenario includes phone-number collection, configure prompt and field descriptions for session-level accumulation of segmented digits; if the lower extractor is used for phone capture, set a recognition round that covers the expected reporting pattern, up to `11` for one-digit-at-a-time reporting.
- Phone-number collection is not complete at "11 digits found"; acceptance requires readback confirmation. Verify prompt rules include: collect fragments, assemble an 11-digit candidate, read it back, wait for user confirmation, handle corrections, and only then continue to follow-up / terminal routing.
- When the scenario includes WeChat collection, distinguish phone-number WeChat from non-phone WeChat ID. Non-phone WeChat IDs may include letters, digits, underscore, hyphen, or mixed spoken tokens; they must be captured separately, read back segment-by-segment, corrected if needed, and confirmed before being treated as collected. Never write a non-phone WeChat ID into `客户手机号`.
- For Chinese scene names, node names, prompts, and graph JSON on Windows, prefer Python `requests` with `json=...`, `ensure_ascii=False`, and explicit UTF-8 file reads/writes. Avoid PowerShell 5 inline Chinese strings for write calls.
- Keep backend and frontend copies in sync:
  - `sceneList[0].nodeList[0]`
  - `sceneListFrontend[0].nodeList[0]`
  - `sceneListFrontend[0].graph.cells[0].data.customData`
- For any intent-enabled smart node, keep frontend intent rows save-safe in both `sceneListFrontend.nodeList` and graph `customData`: every row must have `value`, `label`, and `digitSequence`; backend route dictionaries must not be copied into frontend `intentList`.
- Treat `/ivrIntent/findList/{ivrId}` as the ownership authority for positive numeric traditional-route IDs. Validate backend, frontend, graph custom data, and interrupted-intent references against the same target IVR catalog before write and after readback. A positive ID that exists only in another IVR/company record is not reusable even when its label looks correct.

## References

Read `references/workflow.md` when you need the detailed end-to-end procedure, payload templates, prompt-length workaround, validation checklist, or troubleshooting notes.

Read `references/intent-usage-rules.md` before configuring, checking, importing, or debugging any prompt that outputs `{"intent":"..."}` or uses terminal/hangup intent labels.

Read `references/output-format-constraint-v0.1.md` before creating or migrating a domestic smart Agent, or when auditing `llmNodeOutputFormatConstraintEnabled`, `llmNodeOutputFormatConstraintPrompt`, `{Agentintentlist}`, or duplicate prompt-owned format rules.

Read `references/smart-agent-readonly-audit-v0.1.md` before running a smart-Agent read-only audit scorer or writing its report.

Read `references/document-to-outbound-prompt-v0.1.md` before converting arbitrary source documents into outbound smart-Agent prompt drafts.

Read `references/smart-information-collection-v0.1.md` before designing, checking, or importing 智能信息采集 / dialogue-field collection for a smart Agent node.

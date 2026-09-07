# Smart-Agent FAQ Knowledge Base

Use for domestic smart-Agent fixed FAQ design/configuration. Source: AI operations training notes dated 2026-08-27, reviewed 2026-09-07. Notes are AI-generated; exact placeholder/API fields and runtime behavior still require target-environment verification. This is not ordinary-node regex matching.

## Content and Workflow

1. Identify stable source-grounded answers (organization, address, service format). Keep main conversation steps, intent triggers, collection order and terminal ownership in the business Prompt.
2. Title each FAQ with its full trigger scenario, e.g. `用户询问电话号码来源`, rather than a tiny trigger word. Training describes smart Agent title-based semantic matching; short-keyword optimization for ordinary nodes is not the strategy here.
3. In an authorized configuration flow, enable smart-Agent knowledge matching. The prompt area then exposes an insertion button, as confirmed by the product owner. Inspect/use that button's actual insertion and persistence contract. The placeholder spelling is not supplied in the training notes: do not guess it or substitute `{collectParam}` / `{Agentintentlist}`.
4. Per training, insert the KB placeholder at the start or end of the Prompt, not mid-sentence. Select only the relevant knowledge resources using real returned IDs and the verified schema; don't reuse a different IVR's IDs.
5. Keep the instruction to answer the FAQ and resume the interrupted business/collection step. Training says context is retained and no additional jump is needed; verify that behavior when running a real test.

The training's very-low-trigger keywords are an optional workaround, not a universal required keyword preset. Do not describe this feature as arbitrary RAG or a complete product database. Dynamic inventory/vehicle data may need a Function.

## Evidence and Failure Handling

- Draft output: FAQ title, grounded answer, retained business rules, intended insertion location and unresolved mapping, if any.
- Write/readback: actual enabled value, selected resources and inserted content in relevant persisted node copies. Preserve existing canvas rendering structures.
- Behavioral cases: known FAQ during collection; unrelated question; FAQ followed by a correction. Check return to the same question, no repeated already-answered step and no invented facts.
- If matching fails, inspect linkage, title/answer and insertion before changing main intent routing. A configured checkbox alone is not behavioral acceptance.
- Overseas behavior is not validated by these domestic notes; retain existing overseas settings while investigating.

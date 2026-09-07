# Post-Call Analysis Fields

Use for domestic call summaries and structured extraction after a call. Sources: `模型通话分析中提取分析字段.zip` (text/three images) and 2026-08-27 training, reviewed 2026-09-07. API field paths and reanalysis semantics remain unverified.

## Separate Configuration and Output

1. Derive analysis fields from reporting needs: definition, accepted values, missing value, evidence, corrections and whether inference is permitted. Do not invent facts absent from the conversation.
2. Confirm/create fields in system field management -> `分析字段`, when that scope is authorized. This is not IVR `变量管理 -> 对话字段`; names/IDs are not interchangeable and values do not automatically synchronize.
3. Configure `模型通话分析` with extraction instructions and the independent result structure below. Match `param[].name` exactly to analysis field names.

```json
{"result":"Call summary grounded in the transcript","param":[{"name":"city","value":"confirmed city"}]}
```

Names/values above are illustrative, not default fields. Keep the smart Agent's `intent`, `waitAsk`, `{Agentintentlist}` and real-time output-constraint text out of this separate result contract. The screenshot's `{paramName}` requires confirmation in the actual analysis editor; it is not an alias of `{collectParam}` or the KB placeholder.

4. Inspect the actual analysis model separately. The screenshot's model is an example, not an instruction to use Agent model 55 or traditional overseas model 62.
5. Verify configuration readback and, when analysis execution is requested, inspect call-detail analysis fields and exported values. Configuration success alone does not prove extraction ran.

## Corrections, Tags and Reanalysis

- Prefer the customer's final explicit correction. Define missing-value behavior in the extraction instructions; distinguish not mentioned from a negative answer.
- If a tool provided a value, distinguish tool evidence from customer confirmation when the field requires confirmation.
- Do not reproduce inconsistent example values in the manual as extraction logic.
- Automatic intention tags are mentioned in training, but a tag schema is not supplied. Verify current configuration before automating tag updates.
- A screenshot shows `再次分析`; overwrite, retry and scope behavior must be checked before rerunning it. Don't automatically reprocess historical calls or assume results append rather than replace.
- Reading call details is different from changing account-wide analysis configuration. Confirm target scope from the user's actual task; creating an IVR does not authorize account-wide changes.

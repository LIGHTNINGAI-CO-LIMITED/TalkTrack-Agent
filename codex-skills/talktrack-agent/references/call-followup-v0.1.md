# Call Followup Handoff

Use to explain domestic call assignment/followup, prepare a handoff or perform an explicitly requested operation. Source: `话单跟进功能说明书.zip`, text/seven images reviewed 2026-09-07. No followup API endpoints are established in this reference.

## Product Semantics

- Account permission `话单跟进` controls access. A permission-dependent empty page is not proof that no calls exist; inspect permitted scope. Do not change permissions just because an IVR was created.
- Query filters include follower and status. Documented statuses are `已跟进` / `未跟进`; an unassigned call may have an empty follower/status, which is not automatically `未跟进`.
- `分配` applies to the filtered result; `批量分配` applies to selected rows. The documented filtered allocation maximum is 1000; when applicable refine the actual filter or explicit selection, not a silent different customer scope.
- Existing assignments can be reassigned or excluded. Reassignment changes the follower and resets status to `未跟进`; preserve completed work unless reassignment is actually intended.
- Multiple followers receive even distribution per the manual.
- `话单已开始分配` means started, not all records successfully completed. Read resulting assignments to report the actual outcome.
- Followup details show conversation, dialogue/analysis fields, notes, tags and completion. The text says no batch followup; screenshots show selection/allocation controls, which do not prove batch completion support.

## Task Scope

For a new Agent, design useful handoff fields and explain where colleagues find them. Do not automatically assign calls, reset followup, mark complete, edit tags, blacklist customers or enable permissions. Those actions require their own concrete user request and target scope; no repetitive approval is needed once that exact operation is already authorized.

For an authorized followup operation, distinguish filters from explicit call selection, chosen followers, exclusion/reassignment policy and effects on existing records. Use the verified page/API contract, read back actual status, and report partial results honestly. Never execute screenshot examples against real customer records.

For troubleshooting, inspect visibility/permissions and data state read-only first; suggest re-login only where a permissions refresh is relevant. Route runtime call failures to the existing debugging workflow rather than treating assignment as an IVR repair.

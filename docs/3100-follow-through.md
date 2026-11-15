# Apple 3.10.0 follow-through, 2026-11-14

Backend and copy changes made for Apple 3.10.0 that touch Linux. Apple's roadmap stays the cross-repository priority owner; the Apple plan is `../miniti/docs/releases/3.10.0.md`.

## No ampersands in copy (done here, not released)

Every ampersand in Linux copy is replaced with "and": the Settings destinations ("Account and Plan", "Recording and Audio", "AI and Models", "Calendar and Meetings", "Data and Export", "Privacy and Support"), the Settings search labels, "terms and privacy", "join and take notes", "End and start next", "End and start new", and "Deepgram and OpenAI". Old changelog entries are left as written. `tsc` and `vite build` pass. Ships with the next Linux release.

## Account cloud switch (`cloud_enabled`, `cloud_version` on `/api/usage`)

The backend fixed a reader bug: the account's stored cloud switch was never sent back to devices. Step 1 (one-step writer, readback still off) deployed on 2026-11-14. Step 2 turns readback on with `ACCOUNT_CLOUD_READBACK=on` and is not done yet.

Linux does not read `cloud_enabled` or `cloud_version` today (`UsageInfo` in `src-tauri/src/api/mod.rs` has neither), so nothing changes for Linux at either step. Follow-up to decide on the Linux line: whether Linux should follow the account switch the way the Apple apps do (apply an account value only when its version is newer than the one last applied). Until then a Linux device keeps its own setting.

Also new, local and not deployed: `PUT /api/account/cloud` accepts an optional `intent`, a positive whole number that grows with each write a device sends. The backend refuses a write whose number is not above the last it accepted from that installation (`409 stale_intent`, carrying that number), so a request that timed out and lands late cannot undo a newer choice. Writes without it land as before. If Linux implements the switch, it should send it.

## Complimentary Pro (`entitlement_source`, `comp_until` on `/api/usage`)

New on the backend, built locally and not deployed: an operator can give an account Pro for a fixed time. While it applies, `/api/usage` reports `tier: "pro"` with Pro limits plus two additive fields, `entitlement_source: "comp"` and `comp_until` (ISO instant). `entitlement_via_account` is never set with them, `subscription_status` stays as the record had it (usually null), and `resets_at` stays the calendar-month reset.

Linux today, from reading `src/views/Settings.tsx`: the plan card shows tier "pro" and the right minutes, so recording works as Pro. It also shows "Manage subscription", which opens the portal link; for a comp there is no subscription and the backend answers `404 no_subscription`. No Linux UI work is planned for 3.10.0 (Apple decision P-1). Follow-up for a later Linux release: decode the two fields, show "Pro until {date}" with "Added by miniti. Nothing to pay.", and hide "Manage subscription" for a comp. Do not emit or depend on the fields before the backend deploy.

## Folder suggestions (`mode=folders` on `/api/insights`)

New on the backend, built locally and not deployed: the Apple apps can ask for a folder suggestion for meetings their own rules cannot place, from titles and existing summaries only. Linux has no folders feature, so nothing changes here. If Linux adds folders, the request and response shapes and the two prompts for BYOK are in `../miniti-api/docs/agents/04-api-reference.md` and `lib/insights.ts` (`FOLDER_SUGGEST_SYSTEM_PROMPT`, `buildFolderSuggestPrompt`).

## Transcript gap alerts (`transcript_starvation_detected`)

Built locally on the backend, not deployed: a transcript gap now emails the operator only when something proves words were missing. Linux sends `transcript_starvation_detected` with `gap_seconds` and no explanation, so once this deploys a Linux gap reported by the loudness detector alone goes to the weekly digest, not to email. Correction, 2026-11-15: Linux has no other signal that still emails. The Apple apps send `deepgram_reconnect_exhausted`, `transcript_reconnect_reattempt` and `recording_final`; Linux (0.7.2 and current source, `src-tauri/src/state.rs`, `src-tauri/src/deepgram/live.rs`) sends none of them. It sends `deepgram_stream_failed` when streaming gives up, and the backend does not accept that event name. So after the deploy a Linux transcript that dies reaches the operator through the weekly digest only. Follow-up for the Linux line, worth doing before or soon after that deploy: emit `deepgram_reconnect_exhausted` when the reconnect ladder gives up, `transcript_reconnect_reattempt` on a retry after that, and `recording_final` with `speech_seen`, `transcript_seen` and `duration_seconds` at the end of a recording, using the Apple field names. Nothing changes in the Linux client until then. The Apple apps will add evidence fields (`gap_reason` and others, listed in `../miniti-api/docs/agents/09-followups.md`); they are additive and Linux need not send them. If Linux later changes its detector, the measured result to follow is in `../miniti/scripts/stall-probe`.

## Not affected

No change to auth vectors, prompts, the Deepgram query contract or `/api/version` for Linux.

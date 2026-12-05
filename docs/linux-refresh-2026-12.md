# Linux refresh assessment — 5 December 2026

Status: Linux-only implementation authorized on 5 December; no release approval or Apple/backend edits. The other agent owns the Apple 3.12/backend work. ARM64 Linux support is requested. Ian confirmed Sasha is using Omarchy on Apple Silicon and has no matching build to download; an installation error is not a prerequisite. Linux keeps its independent version line. Do not rename it 3.12 just to match Apple.

## Verified baseline

- Public [v0.7.2](https://github.com/12ian34/miniti-linux/releases/tag/v0.7.2), published 9 November 2026, contains only an x86_64 tarball/checksum and amd64 Debian package. The GitHub release API was checked on 5 December.
- Local source: `4766dd5`, five commits ahead of the locally tracked remote. Existing uncommitted additions to AGENTS.md and PLAN.md belong to Apple 3.12 tracking and are preserved. The remote default branch was last pushed on 10 November. Since v0.7.2 the local runtime changes are mostly copy; the many parity notes are not implemented features.
- Latest actual [Linux CI run](https://github.com/12ian34/miniti-linux/actions/runs/42923677687) passed on 10 November at `28cb7af`. December scheduled workflows are not fresh application CI evidence.
- Fresh Mac checks on 5 December: `cargo test --locked --manifest-path src-tauri/Cargo.toml` passes 220 tests, with one live test ignored; `npm run build` passes TypeScript and Vite. Logs: `/tmp/miniti-linux-audit-rust-20261205.log` and `/tmp/miniti-linux-audit-ui-20261205.log`. The latter uses installed dependencies, not a fresh frozen install. These do not exercise Linux-only GTK, PipeWire, keyring, tray or hardware paths.
- The released BYOK model migration is already present: Luna for summaries/helpers and pinned quality mini for specialist modes. The missing 3.12 work is output-language prompt semantics, not that migration.
- The complete, non-truncated `omacom/omarchy-pkgs` master tree returned no `miniti` path on 5 December. The local recipe exists; upstream listing and pacman availability must not be claimed. This agrees with the open listing item in [the Linux roadmap](linux-roadmap.md).

## First useful artifact and working environment

First milestone: a private/test ARM64 Linux tarball and locally installable ARM64 pacman package, alongside the retained x86_64 build, using existing functionality. It must launch, load synthetic history and run CLI checks on ARM Linux. No backend deployment is required for that packaging milestone; new account-policy capabilities stay unsupported until implemented and verified. This is an early test artifact, not completion of the refresh or approval to publish a release.

At implementation start, use a 60–90 minute first check-in target for packaging edits and the first native CI result; report the actual queue/build outcome then rather than allowing broader feature work to delay feedback. This is a checkpoint estimate, not a promised successful build time.

Development can start on this Mac: Rust portable tests, frontend build, source changes and workflow/package authoring. Use native Linux builders for GTK/WebKit and artifacts. [GitHub documents `ubuntu-22.04-arm`](https://docs.github.com/en/actions/reference/runners/github-hosted-runners), allowing a native ARM build while retaining the existing Ubuntu 22.04/glibc 2.35 baseline. Use `ubuntu-22.04` for x86_64. Confirm runner access and dependency installation in the actual workflow.

Ian's Linux PC is needed for real x86_64 desktop/audio acceptance, not to begin coding. Sasha's ARM Omarchy machine (or an equivalent ARM Linux machine) is needed for ARM desktop/audio acceptance. A Linux VM on the Mac is useful for install/launch testing, but its virtual audio does not prove native MacBook microphone, system monitor, Bluetooth or suspend behavior. [Omarchy's official site](https://omarchy.org/) now advertises Apple Silicon installation; no blanket assertion that Omarchy is x86-only is appropriate.

The target is `aarch64-unknown-linux-gnu`, not a macOS ARM binary. No separate M2/M3/M4/M5 application build is planned. Exact hardware/OS information belongs in the eventual hardware test record.

## Work packages and progress

The order below is the proposed Linux implementation sequence. ARM support is confirmed scope; feature choices after the compatibility/core audit remain proposed. The long-term macOS parity target is retained, without making every Apple-only implementation a prerequisite for an ARM test artifact.

| Package | Concrete work and dependency | Acceptance / current status |
|---|---|---|
| L1 ARM distribution | Matrix native builds; architecture-aware tarball and README; verify actual ELF architecture; architecture-specific checksums, PKGBUILD sources and `.omarchy/package.json` mappings; arm64 Debian bundle. Preserve x86 and glibc baseline. | Test artifacts built at `8e1f619`; native ARM/x86 CI and offline launch checks pass. Test both tarballs/CLI and clean installs. Reject wrong/mislabeled binaries. Keep artifacts from both jobs; publish only after both required outputs pass. Provide workflow artifacts on non-tag runs. |
| L2 Current-backend compatibility | Refresh #29/#30 against current source; typed 426/maintenance/policy-change presentation; server-authoritative plan/lookup scope and reset; truthful account copy. Read optional capabilities, including unknown revision handling. | Source gaps confirmed. Test released/new requests against legacy, account mode, active policy and unavailable readiness using isolated backend fixtures. Recording and same-account repair must remain usable. No arbitrary Linux version bump unlocks the backend's Apple-only allowlists. |
| L3 Recording integrity | Audit Linux's mic-driven mixer, 500 ms system ring, full-queue drops, reconnect timeline, bounded Stop and failed persistence. Reproduce before selecting corrections; port RF1 outcomes rather than Swift mechanisms. | Implementation evidence pending. Numbered PCM with irregular clocks, absent/stalled mic, monitor restart, slow socket and Stop/reconnect; disk reopen after interrupted save. Hardware call and 60+ minute resource run on both architectures. |
| L4 Language and identity | Explicit output language including English for BYOK; separate output language and transcription mode; safe in-call switching/Automatic with capability checks; optional segment evidence, coverage-aware Coaching and conservative speaker names. Reuse current canonical fixtures. Depends on L3 lifecycle safety. | Proposed parity. Mixed English/Russian request/parser fixtures, held response across switch, no duplicated session/usage, names and quotes preserved, unknown tags retain text. Managed Automatic requires deployed policy; BYOK prompts are local. Voice learning is not a current Linux feature. |
| L5 Account connections and meeting provenance | Full B5 selection/none/disconnect plus owner-fenced cache, OAuth and queued delivery; explicit account review. Determine B4 behavior for Linux's local-only rows before any future cloud producer. Coordinate independently tested backend compatibility thresholds. | Proposed larger package; do not equate L2 refusal UI with full compatibility. Test A→B→C, lost replies, revoked credentials, paused transitions and late provider responses. New cloud sync requires its own storage/consent design and is not silently bundled into an ARM port. |
| L6 Everyday product catch-up | Triage #19–25 and #28: calendar qualification/title/start/status retry, search by person/date/text, History/Home stats and useful layout/accessibility parity. Keep custom templates (#15), recovery UI (#16), Jev (#18) and local models (#17) explicit in the backlog. | Proposed after L1–L3. Review against current source before porting; benchmark 10/100/1,000 meetings, validate result semantics and real keyboard/scale/narrow-window journeys. No UIKit/SwiftData/Core ML implementation is copied into Rust. |
| L7 Candidate and release | Linux-native checks, upgrade fixture from 0.7.2, actual desktop/audio matrix, accurate docs/assets, independent version and release checklist; upstream Omarchy submission and availability verification. | Pending all selected packages. Test candidate, public release, upstream package adoption and backend activation are separate gates. No publication or production change in this assessment. |

Apple references: [3.12 checklist](../../miniti/docs/releases/3.12.0.md), [current ownership contract](../../miniti/docs/releases/3.12.0.md#current-account-and-registry-contract), [language plan](../../miniti/docs/plans/in-call-language.md), [field feedback](../../miniti/docs/plans/3.12-field-feedback.md). Existing historical tracking remains in [PLAN.md](../PLAN.md); this document supplies the current Linux entry point, not a replacement history.

## Findings register

Severity describes consequence if left unresolved, not a claim of a reproduced hardware defect.

| ID / severity | Evidence and consequence | Disposition, owner and verification |
|---|---|---|
| F1 blocker | `.github/workflows/release.yml` has one x86 runner; `packaging/make-tarball.sh` hardcodes x86; PKGBUILD and upstream asset mapping contain x86 only. Sasha has no native download. | L1 test artifacts now supplied with native ELF/Debian/launch checks; physical Omarchy install/audio and public distribution remain open. |
| F2 high | Distribution prose implies upstream listing and says ARM is just a source line. The upstream tree has no miniti entry; builder, tarball, metadata, checksums and package paths all need work. | Plan corrected; distribution note updated. L1/L7 must prove actual listing and both architecture paths before claiming pacman availability. |
| F3 high | `api::Usage` ignores ownership capabilities; `ApiError` has generic HTTP fallback; Settings promises meetings, usage and connections move. Backend `lib/appVersion.ts` and `lib/dataOwnership.ts` currently exclude every Linux version. | L2 before changed-account support. Source contract is `account_owns=1` plus separate policy/readiness, not #29's obsolete legacy/preparing/account_v1 stage design. Test each auth entry point, active-policy loss and no-write refusals. Production mode was not re-read in this investigation. |
| F4 high | `state.rs` drives stereo emission from mic frames and uses `try_send`, dropping full PCM queues; `audio/dual.rs` drops old system samples above 8,000. Healthy system audio cannot independently advance that mic-driven output. | L3 targeted failure fixtures and measured correction. Source risk established; no claim that Sasha experienced audio loss. Check bounded memory and graceful Stop without restoring blocking-send deadlocks. |
| F5 medium | `insights/provider.rs` omits English directives and describes transcript language as output language. Only one stored language controls the provider path. | L4 explicit prompts and separate mode; canonical language-output fixture, full/incremental/helpers and mixed-language evidence. Existing models need no repeat migration. |
| F6 high | `state.rs::persist_final` immediately calls SQLite `add_segment`, but save failure is only logged. Apple CK1's five-second SwiftData timer is not Linux's persistence architecture. | L3 disk failure/retry/reopen and user-visible save state; preserve already durable final text. Do not add a five-second buffer merely to imitate CK1. |
| F7 medium | `db::search_meetings` searches title/summary/notes/topics; cloud sync, folders and 3.12 provenance fields are not implemented. Apple notes do not establish parity. | L5/L6 separately scoped data/UI work, old-store migration and result fixtures; preserve local history and consent. |
| F8 high | Initial audit had only November Linux CI. L1 now has fresh ARM/x86 native CI and offline launch results; present-day managed recording and hardware evidence are still absent. | L3/L7 native tests and opt-in real-provider calls. Mac compilation and synthetic audio do not close this finding. |

## Cross-cutting acceptance

| Concern | Disposition and concrete acceptance |
|---|---|
| Upgrade/data | Implementation evidence pending for L3–L6. Copy a synthetic released-0.7.2 SQLite store; preserve IDs, notes, transcripts, edits, settings and credentials through upgrade/restart. Interrupted writes, deletion during held completion and failed storage must not resurrect or silently lose text. Back up fixtures; no live user-store experiments. |
| API/backward compatibility | Covered by current Apple/backend contract, Linux implementation pending in L2/L5. Exercise old/new responses, unknown optional fields and revisions, retry/426/503/409 and mutation-time authorization. Backend additive deployment precedes enabled clients; never turn off owner enforcement as rollback. No production activation inferred from Apple publication. |
| UI/design/accessibility | Implementation evidence pending in L2/L4–L6. Use existing CSS tokens/dark theme and shared controls; keyboard focus, readable errors, cancellable pending states, long translations and all three interface scales. Inspect actual Linux webview, not only browser rendering. |
| Performance/cost | Implementation evidence pending in L3/L4/L6. Measure queue depth/drop counts, transcript persistence latency, search latency, CPU and memory slope against 0.7.2 on the same hardware. Preserve bounds; no extra continuous provider stream or duplicate reporting. |
| Security/privacy | Covered by device-bound auth design; changed paths require L2/L5 evidence. Keep secrets/content out of logs, fence late responses by account/meeting/credential identity, preserve private local rows and explicit send/consent choices. Test revoke/disconnect and queued destinations. L1 only changes artifact production. |
| Operations | L1/L7 pending. Per-architecture build/install evidence and actual upstream listing; actionable failures and tested rollback artifacts. L2/L5 need separately approved sibling-backend work before declaring Linux account transitions compatible. RG1/SEC1 are backend work, not Linux features to reimplement. |

## Release surface register

| Surface | Action / owner / timing / evidence |
|---|---|
| `AGENTS.md`, `PLAN.md`, this record | Current assessment linked now; L1–L7 update this record with measured outcomes, leaving historical records dated. |
| `.github/workflows/{ci,release}.yml`, `packaging/make-tarball.sh`, `packaging/omarchy-pkgs/miniti-bin/{PKGBUILD,.omarchy/package.json}` | L1 architecture matrix, runnable artifact generation, machine-type check and matching sources/digests. Verify real artifacts before pinning publication hashes. |
| `docs/distribution.md`, `docs/linux-roadmap.md`, `README.md` | L1/L7 accurate architecture and upstream availability; README must not promise an installable repository package before listing. Keep distribution formats; no AUR/Flatpak/AppImage/Snap. |
| `CHANGELOG.md`, `package.json`, `src-tauri/{Cargo.toml,Cargo.lock,tauri.conf.json}`, `packaging/com.miniti.linux.metainfo.xml` | L7 update version/release entries only for implemented outcomes. Potential future bullet: native Linux ARM64 downloads, including Omarchy on Apple Silicon. No version change now. |
| `docs/screenshots/{recording-questions,coaching}.png`, AppStream screenshot references | L7 replace Mac captures with real Linux synthetic-data captures if those screens change; add architecture install/account/language states as implemented. No fictional screenshots or premature website claims. |
| `../miniti-docs/platforms/linux.mdx`, `../minitidotapp/{llms.txt,llms-full.txt,changelog/index.html}` | L7 coordinate accurate availability, limitations and generated changelog. Sibling edits require their workflow authorization; untouched here. |
| `../miniti-api/lib/{appVersion,dataOwnership}.ts`, Linux version configuration; GitHub issues #29/#30 | L2/L5 coordinate actual contract/threshold and lookup copy after tested implementation. L7 version metadata after assets are public. No changes or activation here; issue text is known stale. |
| `../miniti-omarchy`, external `omacom/omarchy-pkgs` | L1/L7 inspect widget compatibility and submit/verify package listing in its own authorized workflow. A local recipe or 24-hour quarantine description is not proof of repository distribution. |

## Evidence boundary

The initial assessment established a usable sequence and concrete source gaps. Linux packaging implementation followed with the authorization above. It does not assert that the whole application still works against production or that every historical parity item has been audited. ARM packaging and native runtime evidence remain open. Packaging/workflow code and Linux documentation are changed. App runtime source, versions, public releases, backend settings, external issues and sibling repositories are unchanged by this work. Debian dependency metadata now includes the existing system-audio command-line tools.

## L1 implementation checkpoint

The native release matrix builds on Ubuntu 22.04 for x86_64 and aarch64. Tarballs derive their architecture from the executable ELF header; Mac, unsupported and mismatched binaries fail before completion generation. The local pacman recipe stages one or both same-version tarballs with computed checksums and selects its extracted directory using `CARCH`. The published x86_64 0.7.2 pin remains intact; public ARM sources and upstream mapping wait for an actual release.

Manual workflow runs only upload test artifacts. Tag publication is a separate job requiring both native build jobs, both Debian bundles and a matching version. Artifact provenance records the source SHA; launch artifacts include only the log/window list/screenshot, excluding the disposable app data.

Local checks: three packaging regression tests cover both ELF machines, malformed/Mac/unsupported headers, wrong archive architecture, duplicate architectures, mixed versions and exact generated checksums. Shell syntax, YAML parsing, whitespace, Markdown links and private-reference checks pass. These synthetic headers do not establish native runtime support. The earlier 220 portable Rust tests and frontend build remain baseline evidence; application source has not changed.

Native CI and test downloads: complete for the packaging candidate below. Real Omarchy installation, synthetic-history rendering, Wayland/tray, microphone/system audio, Bluetooth/route changes and sustained recording remain hardware acceptance; the Xvfb launch check is narrower.

The package audit also found the Debian bundle omitted `pulseaudio-utils`, which supplies `parec` and `pactl` ([Ubuntu ARM64 file list](https://packages.ubuntu.com/jammy/arm64/pulseaudio-utils/filelist)). The dependency is now explicit and checked in the generated Debian metadata. Tarball instructions include the tools and explain that an existing PulseAudio-compatible service is required without changing the user's audio server. Future release-note draft: “fix: Debian installs include the tools needed to capture system audio”.

### Native artifact handoff — 5 December 2026

[Final native run](https://github.com/12ian34/miniti-linux/actions/runs/47527149803) passes at source `8e1f619c497edc02a34e8ef1caebe6367cf83fc1`. Each architecture passes 221 Rust tests (one live test ignored), Clippy, TypeScript/Vite, the three packaging regressions, desktop metadata validation, native release compilation, Debian architecture/dependency checks and extracted-tarball launch in an offline network namespace. Publication was skipped. Both downloaded screenshots have the same SHA-1 (`45bca6b9248c896ca8535f3eae1c958b67190c1b`) as the inspected first-launch terms screen. This is startup evidence, not an interactive recording/history journey.

Artifacts `linux-aarch64` and `linux-x86_64` contain the tarball/checksum, Debian package, checksummed local Omarchy test bundle and exact source SHA. Downloaded copies are under the ignored `dist-release/test-8e1f619/{aarch64,x86_64}/` directories; all downloaded checksums pass. The Debian control archives independently confirm `arm64`/`amd64` and the `pulseaudio-utils` dependency.

ARM deliverables:

- `miniti-omarchy-aarch64-test.tar.gz`: SHA-256 `c9a57dedc932e9ae6dfe24e4091befc411bf1f1cb2f84ffb70c6c09e355d7fef`. Extract, enter `omarchy-aarch64`, run `makepkg -si` as the normal user on ARM Omarchy. This has not yet been executed on Sasha's machine.
- `miniti-0.7.2-aarch64-unknown-linux-gnu.tar.gz`: SHA-256 `6d05a1d1e8ee9b27ab1c8b54d9b7bda629a6e8b44259d91c306bbc73360b95da`.
- `miniti_0.7.2_arm64.deb`: SHA-256 `df291955d91a05a2f88b3f51e9c9acc9b1909f2190b26b6f92b56358de4e9163`.

These are unreleased test packages reporting 0.7.2; they do not replace public release assets. The first native build/launch pass completed in about fourteen minutes of CI, followed by the bounded final package correction run. The 60–90 minute check-in target did not delay the artifact behind feature catch-up. Actual pacman installation, synthetic-history UI, physical audio and later L2–L6 work remain open. No backend work was necessary for L1, and no Apple/backend files or production settings were changed.

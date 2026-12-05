# Distribution — binary tarball, `.deb`, Omarchy package repository

miniti Linux ships as a **normal dynamically linked desktop binary**, not
Flatpak/AppImage/Snap. Downloads are GitHub Release tarballs and `.deb` files.
The prepared `miniti-bin` recipe installs the tarball with pacman; the intended
repository channel is [omacom/omarchy-pkgs](https://github.com/omacom/omarchy-pkgs),
pending upstream listing.

Status checked 2026-12-05: public 0.7.2 assets are x86_64/amd64 only. The
local Omarchy recipe is prepared, but the complete upstream master tree has
no `miniti` entry; repository listing and `pacman -S miniti-bin` availability
are not established. The Omarchy flow below describes the intended channel
after listing. [The refresh assessment](linux-refresh-2026-12.md) owns ARM64
delivery and its validation gates.

**The AUR is not used and never will be** (decision 2026-09-07). Do not add
AUR packages, `.SRCINFO` files, or install instructions that mention it.

## Artifacts

| Artifact | Contents | Audience |
|---|---|---|
| `miniti-VERSION-x86_64-unknown-linux-gnu.tar.gz` | `miniti` binary, `miniti.desktop`, AppStream metainfo, man page, completions, icons, LICENSE, README (runtime deps) | Direct install / non-Arch |
| `miniti_VERSION_amd64.deb` | Tauri bundler output with the same file set | Debian / Ubuntu |
| Local `miniti-bin` recipe | PKGBUILD re-wraps the release tarball; no compiling; upstream listing pending | Omarchy, Arch |

ARM64 (`aarch64`) Linux is now required for Omarchy on Apple Silicon. It needs
a native Linux builder, architecture-aware tarball naming/content, an arm64
Debian bundle, matching PKGBUILD sources/checksums and upstream asset metadata,
plus install/launch and audio checks on ARM Linux. The candidate workflow now
builds `aarch64` tarballs and `arm64` Debian packages alongside x86_64; public
0.7.2 remains x86-only. See the assessment for actual CI and hardware evidence.

Build the tarball with `packaging/make-tarball.sh` after building the release
binary (it stages the binary, `.desktop`, metainfo, man page, completions
generated from the binary, hicolor icons and a runtime-deps README, and emits
`miniti-<version>-<arch>-unknown-linux-gnu.tar.gz` plus a `.sha256`). It reads
the ELF machine type and requires a matching native Linux host before running
the binary for completions. `MINITI_ARCH` optionally asserts the expected
architecture; `MINITI_BIN` selects a different native build.

### Tarball layout

```
miniti-1.0.0-x86_64-unknown-linux-gnu/
  miniti
  miniti.desktop
  com.miniti.linux.metainfo.xml
  miniti.1
  completions/{miniti.bash,_miniti,miniti.fish}   # generated from the binary
  icons/hicolor/.../apps/miniti.png, scalable/apps/miniti.svg, symbolic/apps/miniti-symbolic.svg
  LICENSE
  README.md          # depends + install hints
```

Install hint for tarball users: copy the binary to `~/.local/bin` or
`/usr/local/bin`, the desktop file, metainfo, man page, completions and icons
to the XDG data dirs (the README in the tarball has the exact commands).

## Runtime dependencies

Arch names (Debian equivalents are in the tarball README):

- `webkit2gtk-4.1`, `gtk3`, `libsoup3`, `librsvg`
- `alsa-lib` (cpal microphone capture), `pipewire`, `pipewire-pulse`, `libpulse` (system audio through `parec`)
- `libsecret` (device id and credentials), `libnotify`
- tray: `libayatana-appindicator`
- optional: `gtk-layer-shell` (floating surface on wlr compositors), `gnome-keyring`, `xdg-desktop-portal` (idle inhibit fallback), `xdg-utils`

The PKGBUILD's `depends=()` and the tarball README are the two places these
are written down; keep them in step, and check with `ldd` / `namcap` when a
crate changes.

## Builder baseline (glibc)

Prebuilt binaries must be produced on an **old-enough** image that still has
WebKitGTK 4.1 — **Ubuntu 22.04** (glibc 2.35) is the default. Building on
bleeding-edge Arch would break older glibc hosts. The Omarchy repository
package re-wraps this same tarball, so Omarchy users get the CI binary, not a
local compile.

CI (`.github/workflows/release.yml`, native x86_64 and ARM64, no app secrets):

1. `ubuntu-22.04` and `ubuntu-22.04-arm`: frozen frontend install, packaging
   regressions, Rust tests/clippy, release binary and desktop metadata checks.
2. Generate completions/tarball and use `pnpm tauri bundle --bundles deb` for
   the already-built binary. Both Debian bundles are required and include
   `pulseaudio-utils` for `parec`/`pactl`. Check the ELF
   machine and Debian architecture, then launch the extracted tarball under
   Xvfb in an offline network namespace. This does not validate physical audio
   or Wayland behavior.
3. Always upload `linux-x86_64` and `linux-aarch64` workflow artifacts, with
   tarball, checksum, Debian package, source SHA and local Omarchy test bundle.
   Manual `workflow_dispatch` runs stop here and never publish a release.
4. Only a `v*` tag push publishes, after both architecture jobs succeed and
   the tag matches the app version. Publication remains a separate operation.

### Unreleased ARM / Omarchy test package

Download `linux-aarch64` from the selected successful workflow run. On the
ARM Omarchy machine, unpack `miniti-omarchy-aarch64-test.tar.gz`, enter
`omarchy-aarch64`, and run `makepkg -si` as the normal user. It uses the bundled
tarball and its SHA-256, with no source compilation or backend change.
The equivalent x86_64 bundle is available for the existing Linux PC.

To stage a recipe from one or both locally built native tarballs:

```bash
python3 packaging/prepare-local-package.py --output dist-release/local-package \
  dist-release/miniti-0.7.2-aarch64-unknown-linux-gnu.tar.gz
```

Use a new output directory. The helper checks each archive's executable ELF
architecture, rejects mixed versions/duplicate architectures, and pins actual
checksums. It leaves the public recipe's released version/checksum unchanged.
For a future public ARM release, add the verified `source_aarch64` and
`sha256sums_aarch64`, both values in `arch`, and the aarch64 asset mapping in
`.omarchy/package.json` together after the release assets exist.

## The Omarchy package repository

Every Omarchy machine has the `[omarchy]` pacman repository enabled, so a
listed package installs with `sudo pacman -S miniti-bin` and updates with the
system. Packages are PKGBUILDs in `pkgbuilds/<name>/` of
[omacom/omarchy-pkgs](https://github.com/omacom/omarchy-pkgs) with Omarchy
metadata in `.omarchy/package.json`; outside contributors add packages by pull
request (recent examples: `schist-bin`, `openclaw`, `omakade`).

Our copy lives in `packaging/omarchy-pkgs/miniti-bin/`. Once listed, keep it in
step with `pkgbuilds/miniti-bin/` in that repository:

- `PKGBUILD`: `source_x86_64=` points at the release tarball, `sha256sums_x86_64=`
  pins it, `package()` installs the tarball's file set.
- `.omarchy/package.json`: `source: local` (we own the PKGBUILD),
  `release_ring: fast` (builds for the edge, rc and stable channels),
  `min_release_age: 24h` (a release is quarantined for a day before the
  repository picks it up, so a bad tag can be pulled), and an `upstream`
  block that follows this repository's GitHub releases with `digests: true`
  (checksums come from GitHub's release API; nothing is downloaded to sync).

How it flows after listing: we tag `vX.Y.Z` → CI publishes the tarball → the
repository's scheduled `bin/sync-upstream` sees the release once it is 24 h
old, rewrites `pkgver` and the checksum, and the builder ships it to `edge`,
then on to `rc` and `stable` with the next Omarchy release train. No AUR, no
manual PKGBUILD bump on their side. A maintainer can pull a release in early
with `BYPASS_MIN_RELEASE_AGE=1 bin/sync-upstream miniti-bin`.

### Getting listed (one-time)

1. Fork `omacom/omarchy-pkgs`, copy `packaging/omarchy-pkgs/miniti-bin/` to
   `pkgbuilds/miniti-bin/`.
2. Verify in a clean `archlinux:base-devel` container: `makepkg -s`, `pacman -U`,
   `miniti --version`, `namcap` (expect only prebuilt-binary warnings), and
   `bin/sync-upstream miniti-bin` reporting no update at the pinned version.
3. Open the PR in the style of the `schist-bin` submission: what the package
   is, provenance (the pinned sum matches GitHub's digest and an independent
   download), and the validation you ran. The maintainers review PKGBUILDs
   closely (dependencies that pull unnecessary packages into the builder,
   `optdepends` vs `depends`).

### Local test on any Arch machine

```bash
cd packaging/omarchy-pkgs/miniti-bin && makepkg -si
```

The checked-in recipe currently pins released x86_64 0.7.2. For unpublished
ARM or x86 tarballs, use the generated local recipe above.

## Local release (no CI)

If you drive `cargo` yourself instead of `pnpm tauri build`, pass
`--features custom-protocol` for any binary that will be run outside
`tauri dev`; without it the window looks for the Vite dev server.

```bash
pnpm build && cargo build --release --features custom-protocol --manifest-path src-tauri/Cargo.toml
packaging/gen-completions.sh src-tauri/target/release/miniti packaging/completions   # the .deb bundles these
pnpm tauri bundle --bundles deb        # .deb from the built binary
packaging/make-tarball.sh              # native-architecture tarball + .sha256
```

## Release checklist

1. Add the version's entry at the top of `CHANGELOG.md` (public wording, no
   implementation details) and bump `version` in `package.json`,
   `src-tauri/tauri.conf.json`, and `src-tauri/Cargo.toml`. Do **not** touch
   the PKGBUILD yet: `pkgver` and `sha256sums_x86_64` change together in
   step 4, after the asset exists.
2. Push `main`, wait for `ci` to pass, then tag `vX.Y.Z` and push the tag; the
   `release` workflow publishes the tarball, `.sha256`, and `.deb`.
3. Paste the changelog entry into the GitHub Release notes.
4. In one commit: bump `pkgver` and put the tarball's sha256 into
   `packaging/omarchy-pkgs/miniti-bin/PKGBUILD` (the `.sha256` asset has it),
   reset `pkgrel=1`. The Omarchy repository syncs itself from the release; if
   its copy drifts from ours (a `depends` change, say), open a PR there.
5. Update `LINUX_LATEST_VERSION` (and `LINUX_MIN_VERSION` if the release is a
   forced floor) on the backend.

## Updates

| Channel | Mechanism |
|---|---|
| Omarchy / Arch | `pacman -Syu` from the Omarchy repository |
| Tarball / `.deb` users | GitHub Releases; the in-app "new version" notice links to the install steps |
| Critical break | `GET /api/version` → `min_version` force gate → `download_url` |

No Tauri updater: pacman and the release page own updates.

## Desktop entry and installed files

`packaging/miniti.desktop`, `packaging/com.miniti.linux.metainfo.xml`,
`packaging/miniti.1`, `packaging/icons/` and the generated completions are the
single source for every artifact; [docs/desktop-integration.md](desktop-integration.md)
lists where each lands.

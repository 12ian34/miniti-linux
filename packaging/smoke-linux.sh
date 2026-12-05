#!/usr/bin/env bash
# Exercise a packaged binary on a disposable Linux CI display. No enrollment,
# keys or recording; this only proves first-launch rendering.
set -euo pipefail
bin="$(realpath "$1")"
output="$2"
mkdir -p "$output"
output="$(realpath "$output")"
export XDG_CONFIG_HOME="$output/config" XDG_DATA_HOME="$output/data"
export XDG_STATE_HOME="$output/state" XDG_CACHE_HOME="$output/cache"
export XDG_RUNTIME_DIR="$output/runtime"
mkdir -p "$XDG_RUNTIME_DIR"
chmod 700 "$XDG_RUNTIME_DIR"
export WEBKIT_DISABLE_DMABUF_RENDERER=1 LIBGL_ALWAYS_SOFTWARE=1 RUST_LOG=info
xvfb-run -a -s '-screen 0 1400x900x24' dbus-run-session -- bash -euo pipefail -c '
  "$1" > "$2/app.log" 2>&1 &
  app_pid=$!
  trap '\''kill "$app_pid" 2>/dev/null || true'\'' EXIT
  sleep 12
  kill -0 "$app_pid"
  xwininfo -root -tree > "$2/windows.txt"
  import -window root "$2/screenshot.png"
' smoke "$bin" "$output"
if grep -qi panic "$output/app.log"; then
  cat "$output/app.log"
  exit 1
fi
grep -qi miniti "$output/windows.txt"
test "$(identify -format '%k' "$output/screenshot.png")" -ge 40
echo 'Packaged Linux app launched and painted under Xvfb.'

# DEPLOY — makehuman2 (desktop app, not a service)

There is no server to deploy and no CI gate in tree. "Deploy" = a user-ready
desktop install + asset packs. Per `README.md` (verified by read).

## Install (per README)
- Linux/macOS: `python3 -m venv venv`, activate, then
  `pip install -r requirements.txt` (never into system python on Linux).
- Windows: python.org Python 3, then `pip install -r requirements.txt`.
- Run: `python3 makehuman.py` (first start asks for workspace folders; keep
  program code and assets separate).
- Windows exe is experimental: builder via pynsist/nsis (Linux/macOS-tested),
  produces a test `.exe`; not a release channel yet.

## Assets (downloaded, never in repo)
- In-app downloader (`gui/downloads.py`) fetches from makehuman mirrors:
  System Assets, Additional Assets, CubeMaps packs.
- First start writes config outside the repo; user space can move — use
  `-r/--repository` to rebuild the repo index after a move.

## Pre-ship checks (no automation exists; run manually until gated)
1. `python --version`, `pip check` vs `requirements.txt`.
2. `python makehuman.py --help` (headless-safe).
3. Byte-compile all packages; headless `compile_targets.py -n` round trip on
   hm08 data.
4. Blender round trip: export `.mh2b`/socket → import via
   `extern/blender_addons/io_makehuman` (v0.0.2).

## Rules
- Never delete release binaries during builds; version string lives only in
  `data/makehuman2_version.json` (2.0.1 development) — never hardcode it in app
  logic.
- No shell this pass: none of the above was executed; all unverified.

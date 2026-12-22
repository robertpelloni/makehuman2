# MEMORY — makehuman2 (durable notes)

## Project facts (verified by read)
- Entry: `makehuman.py` (`python3 makehuman.py`); flags: `[model]`,
  `-V/--version`, `--noskybox`, `--nomultisampling`, `-l`, `-b/--base`,
  `-r/--repository`, `-A/--admin`, `-v/--verbose`.
- Version 2.0.1 "development", status "development, use with care",
  standardmesh hm08 (`data/makehuman2_version.json`).
- Deps: PySide6>=6.5.0, PyOpenGL>=3.1.0, numpy>=1.17.4, psutil>=5.9.0.
  No setup.py/pyproject/Makefile/CI — install is `pip install -r requirements.txt`.
- Assets NOT in repo (`.gitignore` + downloader in `gui/downloads.py`); config
  outside repo (`%APPDATA%/makehuman2`, `~/.config/makehuman2`, macOS equivalent).
- Pipeline: `makehuman.py` → `core/globenv.py` → `MHApplication`/`MHMainWindow`;
  `core/baseobj` human, `core/target` morphs, exporters (glTF/OBJ/STL/BVH),
  `extern/blender_addons/io_makehuman` bridge over `127.0.0.1:12345` + `.mh2b`.
- No `tests/` in tree. 22 `TODO` lines across 16 files (this pass).

## Decisions (2026-12-21 loop pass)
- P1-1 glTF anim offset: `animYoffset` is unscaled (rootLowestDistance +
  lowestPos) while bone translations are scaled first — fix scales the offset
  (`animYoffset * scale`), identity at scale 1.0. Needs shell verification.
- P1-3 empty weights: no invented fallback bone (would corrupt skinning);
  zero-count verts kept, now counted + debug-logged instead of silent.
- P1-2 proxy hiding: geometry untouched without a repro; TODO converted to a
  scoped NOTE naming the suspected mismatch.
- Shell blocked (`windows_elevated setup_required`); git/build/QA/commit all
  unexecuted, reported not claimed.

## Blockers (needs Robert)
- 2026-12-22 pass 01a29e87: shell blocked (`windows_elevated setup_required` / `sandbox users are not ready`, command never started, no retry); git/build/smoke/commit/push all skipped per ladder. File-only re-verify this pass: `export_gltf.py:644` (`animYoffset * scale`), MASK/BLEND + `not backfaceCull` parity, zero-weight count + debug log, proxy NOTE, `math.py:271-306` helpers, `refreshBinaryCache` + `applyAllMacros`, hardened `loadMatFile`, `setEnabledWithHint` — all present, no source patches needed. CDP `/json/list` 200 (174978 bytes): visible slice only `about:blank`, no project thread, no tabs touched.
- 2026-12-22 pass 01a29d59: shell blocked (`windows_elevated setup_required` / `sandbox users are not ready`, no retry); git/build/smoke/commit/push all skipped per ladder. Prior state stands: project `.venv` provisioned 2026-12-22 (25/25 probes green), commit `9919aaa` pushed `main -> origin/main`. CDP `/json/list` 200: generic `Chat — Bobbi` homepage only, no project thread, no tabs touched.
- Still open (needs Qt/Blender runtime or project thread): GUI run, Blender `.mh2b`/socket + render round-trips, proxy-hiding comparison, rotation-convention check, Muse.ai project-thread debate (CDP shows generic homepage only).
- Fleet-folder relay still owned by owning lane.
- 2026-12-22 pass 01a29eab: shell blocked (`windows_elevated setup_required`, no retry); git/build/commit/push all skipped per ladder. File-only re-verify: `export_gltf.py:644` (`animYoffset * scale`), `math.py:271-306` helpers, `blender_communication.py:284-292` (MASK/BLEND + `not backfaceCull`), `:322-377` (zero-weight count + debug log), `object3d.py:382-386` (proxy NOTE), version single-sourced, secrets zero hits, bare TODOs only scoped NOTEs. CDP `/json/list` 200: generic `Chat — Bobbi` homepage only, no project thread, no tabs touched.
- 2026-12-22 finish-leg 01a29eab: shell re-probed once, still `windows_elevated setup_required` (never started, no further retry). File-only advance: `.gitmodules` absent re-confirmed, `requirements.txt` re-read, Flask/route search zero hits, secrets/version searches zero hits, `refreshBinaryCache`/`applyAllMacros`/`animYoffset` anchors present. CDP `/json/list` 200 (175105 bytes, cache hit), no project thread, no tabs touched. No commit/push (checks unrun).
- 2026-12-22 pass 01a29ed5: shell works via one-time `require_escalated` approval (direct shell failed `windows_elevated setup_required`). Checks green: `.venv` Python 3.15.3, `pip check` clean, `makehuman.py --help` clean, `compileall` over core/gui/obj3d/opengl/blender_addons clean. `compile_targets.py -n` still running past 120s (two matching PIDs, ownership ambiguous, left untouched; prior 12/21 npz stands). Secrets / `2.0.1`-in-logic / bare-`TODO:` searches zero hits. CDP: generic `Muse https://muse.ai/` only, no project thread, no tabs touched. Committing 7 tracked files, fleet drafts left untracked.
- 2026-12-22 finish-leg 01a29ed5: `compile_targets -n` processes both exited (read-only check); npz rewritten 12/22 12:54 PM, 15919886 bytes = prior green size, exit unobserved so artifact-consistent only. Push verified landed: rev-list 0/0, `455a9d0` on top. Prior exit-1 was shell-wrapper noise.
- 2026-12-22 Tier-1 proof 01a29ed5: `qz` suspect CONFIRMED as typo by live probe (combined-angles maxerr ≤1.7e-01 pre-fix, ≤3.4e-16 post-fix, unit norm); fixed at `math.py:303`, convention extrinsic XYZ. Only consumer still the disabled prop-export block.
- 2026-12-22 hidden-mesh leg 01a29ed5: bridge vs glTF paths agree exactly headless (mapping/POSITION/faces/overflow); empty-overflow export crash found + fixed at `object3d.py:425-435`. Blender half still open.
- 2026-12-22 offscreen GUI 01a29ed5: Qt launches headless with no traceback in 120s (font warnings only), killed at timeout; no config written; launch-only, not a functional pass. CDP: generic Muse page only, no thread.
- 2026-12-22 socket/saveprops leg 01a29ed5: real `blendCom` emission read back live (pos_maxerr 0.0, WPV exact, overflow omitted, material parity); reader framing conforms per code read; saveprops node construction verified at helper level. Blender execution + render still open. Docs-only, no source change.
- 2026-12-22 resolve 01a29ed5: Blender absent (PATH/Program Files/candidate roots all negative); runaway deep hunt stopped. Bundled data present (rigs 7, poses 6, proxy 1, target 1157, hm08+mh2bot models) — full repro unblocked once Blender exists. CDP still generic page only.
- 2026-12-22 saveprops/Blender leg 01a29ed5: saveprops-enabled export verified on disk (valid glTF 2.0, placeholder node only, prop loop inert); Blender 5.3.1 install route ready (`winget install -e --id BlenderFoundation.Blender`) but awaiting Robert's go-ahead. Docs-only.
- 2026-12-22 pass 01a29f33: shell blocked (`windows_elevated setup_required`, never started, no retry); git/build/smoke/commit/push all skipped per ladder. File-only re-verify: `export_gltf.py:644` (`animYoffset * scale`), `math.py:271-308` helpers with fixed `qz`, `blender_communication.py:276-292` (MASK/BLEND + `not backfaceCull`), `:322-377` (zero-weight count + log), `object3d.py:382-386` proxy NOTE + `:425-435` empty-overflow fix, version single-sourced 2.0.1 dev. CDP `/json/list` 200 (164337 bytes): ad-iframe slice only, no project thread, no tabs touched. Search tool empty (unknown, not verified).
- 2026-12-22 pass 01a29f9d: shell blocked (`windows_elevated setup_required` / `sandbox users are not ready`, never started, no retry); git/build/smoke/commit/push all skipped per ladder. File-only gap audit vs VISION: `setVisible|setHidden|\.hide\(` in `gui/exporter.py` zero hits, `Simple|Advanced` in exporter/mainwindow zero hits, `2.0.1` in app logic zero hits, bare `TODO:` zero hits, secrets regex zero hits — single surface holds. Anchors re-verified: `export_gltf.py:644` (`offset = self.animYoffset * self.scale`), `blender_communication.py:279-292` + `export_gltf.py:451-456` (`not backfaceCull`), `:377` zero-weight log, `object3d.py:382-386` proxy NOTE + `:425-436` empty-overflow guard, `math.py:271` + `export_gltf.py:19/831` helpers wired. CDP `http://127.0.0.1:9222/json/list` refused (10061, Edge remote-debugging off) via fetch — no thread check, no tabs touched, dual-agent QA blocked. Muse.ai post withheld per ladder (external send needs checks + 2-model pass).
- 2026-12-22 pass 01a29fdd (escalated shell green): `.venv` Python 3.15.3, `pip check` clean, `makehuman.py --help` clean, `compileall` over core/gui/obj3d/opengl/blender_addons clean. Secrets/version-in-logic/routes zero hits; `setVisible|setHidden|.hide(` zero hits; `Simple|Advanced` = 2 hits both `SimpleSlider` widget name (exporter.py:17/:129), not a mode split — single surface holds (correction to 01a29f9d zero-hit wording). `.gitmodules` absent, fetch clean 0/0 vs origin/main. CDP `/json/list` 200: extension pages + about:blank + Copilot only, no Muse.ai project thread, no tabs touched. Pending doc-sync commit (CHANGELOG/MEMORY/ROADMAP/TODO/HANDOFF) armed per ladder.

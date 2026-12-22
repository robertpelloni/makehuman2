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
- GUI smoke needs PySide6 venv (`makehuman.py --help` fails `No module named 'PySide6'`); escalated shell now runs git/py-compile/compileall but no venv install attempted.
- Fleet-folder relay still owned by owning lane.

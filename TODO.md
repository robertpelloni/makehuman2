# TODO — makehuman2 (v2.0.1 development)

Source: verified `TODO` markers read from source across prior passes. 2026-12-22: headless smoke + real-code round-trips executed green under project `.venv` (25/25 probe checks) — rows below are labeled verified-live where probes read back destination data.

## P1 — export correctness (wrong output / silent data loss)
- [x] `core/export_gltf.py` `addAnimations` — offset now `animYoffset * scale` (was `animYoffset` only at scale 1.0, else 0.0). VERIFIED LIVE 2026-12-22: real 59-bone mh2bot skeleton + 40-frame `idle1.bvh` through `addAnimations` at scales {0.1, 0.5, 1.0, 2.0}; root-Y series linear in scale with maxerr ≤2.4e-08 (old code would err 0.09–1.70). Full app export (GUI/Blender) still open.
- [x] `obj3d/object3d.py` `getVisGeometry` — TODO scoped into explicit NOTE with suspected mismatch + repro plan; geometry intentionally unchanged without a repro. (proposed — needs character+proxy export-vs-import vertex comparison)
- [x] `core/blender_communication.py` `addWeightBuffers` — no invented fallback bone; zero-weight verts counted + debug-logged instead of silent. VERIFIED LIVE 2026-12-22: 4-vert probe read back `weightpervertex == [1,0,1,0]`, joint buffer holds only weighted verts, debug line `2 of 4 vertices have no bone weights` logged.

## P2 — bridge / material fidelity
- [x] `core/blender_communication.py` `addMaterial` — now emits valid glTF `alphaMode` (`MASK` + `alphaCutoff` 0.5 for hair/eyelashes, else `BLEND`) with `doubleSided`, mirroring `export_gltf`; invalid `HASHED` retired, asset type passed at call sites. VERIFIED LIVE 2026-12-22 (headless destination read-back: exact material dicts for hair/eyelashes/skin/opaque×2, no `HASHED`). Socket round-trip + Blender render proof still open.
- [x] `core/export_gltf.py` prop math — position/rotation moved verbatim into `core/math.py` (`scaled_translation`, `euler_degrees_to_quaternion`); exporter calls the helpers. VERIFIED LIVE 2026-12-22 (direct asserts: scale math, euler identity, malformed-input fallback). Rotation-convention round-trip still open.
- [x] `core/attached_asset.py:345` — no-skeleton fallback decided: no weights (no invented virtual root bone, same policy as P1-3); TODO converted to NOTE.
- [x] `obj3d/object3d.py:467` — visible-groups-only resize kept, TODO converted to NOTE with round-trip repro plan; geometry unchanged.
- [x] `core/export_gltf.py` morph-target branch — stale "for later use" TODO relabeled: targets live with `extras.targetNames` (e.g. UE5).
- [x] Follow-up (code-direction audit done): `backfaceCull` → `doubleSided` was inverted — GL culls when true (single-sided) while glTF `doubleSided=true` disables culling, so both exporters now emit `not backfaceCull` (defaults aligned to False). Headless emission verified (P2 probe opaque cases); Blender render round-trip still the live proof. (partially verified)
- [x] Smoke (2026-12-22, verified): project `.venv` provisioned (`pip install -r requirements.txt` → PySide6 6.12.1, PyOpenGL 4.0.0, numpy 2.5.5, psutil 7.2.2); `makehuman.py --help` clean; `compileall` over `core gui obj3d opengl extern/blender_addons` clean; `compile_targets.py -n` wrote `compressedtargets.npz` (ignored path, tracked tree untouched).

## P3 — robustness
- [x] `core/target.py` `saveBinaryTargets` — compress now refreshes the in-memory `target_env` cache via `refreshBinaryCache` (reloads fresh npz, clears slot when file is gone, keeps old cache on reload failure). Compress path executed live (`compile_targets.py -n` green); cache-refresh unit behavior still proposed.
- [x] `core/baseobj.py` `applyAllTargets` — dummy `Modelling("dummy", None)` replaced with `applyAllMacros(glob)` (`core/target.py`); same macro math, no slider-item construction on headless/API paths. Full GUI-free module extraction still open. (proposed, unverified live)
- [x] `opengl/material.py` `loadMatFile` — file handle now closed via `with`, bare `except` narrowed to `ValueError`, per-key arg guards with log-and-skip so one malformed line cannot abort or crash the load; valid-file behavior unchanged. (proposed, unverified live)
- [x] Cosmetic/narrow-path notes — all scoped, no behavior change except one user-visible string: `loopapproximation`/`fops_wavefront`/`object3d:49`/`camera`/`load.py`/`common`/`mainwindow`/`materialwindow` TODOs converted to NOTEs with keep-as-is rationale; `math.py` "3x3?" resolved as NOTE (4x4 homogeneous by design, slice `[:3,:3]` for rotation); `gui/exporter.py:151` user-facing tooltip de-prefixed (`TODO:` removed). (proposed, unverified live)

## Blocked (needs Robert)
- Interactive GUI run, Blender `.mh2b`/socket + render round-trips, and the Muse.ai project-thread critique (Edge CDP shows only the generic Muse homepage tab; this session has no CDP-drive tooling and no project thread — nothing posted, no tabs touched).

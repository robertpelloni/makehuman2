# TODO — makehuman2 (v2.0.1 development)

Source: verified `TODO` markers read from source across prior passes; this pass (2026-12-21) was a read-only parity/gap audit — no code changed, shell blocked so nothing executed. All P1/P2/P3 rows stay proposed/unverified live until smoke + round-trips run.

## P1 — export correctness (wrong output / silent data loss)
- [x] `core/export_gltf.py` `addAnimations` — offset now `animYoffset * scale` (was `animYoffset` only at scale 1.0, else 0.0). Fix applied this pass; scaled round-trip check still needs shell. (proposed, unverified live)
- [x] `obj3d/object3d.py` `getVisGeometry` — TODO scoped into explicit NOTE with suspected mismatch + repro plan; geometry intentionally unchanged without a repro. (proposed)
- [x] `core/blender_communication.py` `addWeightBuffers` — no invented fallback bone; zero-weight verts counted + debug-logged instead of silent. Policy decision recorded. (proposed, unverified live)

## P2 — bridge / material fidelity
- [x] `core/blender_communication.py` `addMaterial` — now emits valid glTF `alphaMode` (`MASK` + `alphaCutoff` 0.5 for hair/eyelashes, else `BLEND`) with `doubleSided`, mirroring `export_gltf`; invalid `HASHED` retired, asset type passed at call sites. (proposed, unverified live — needs socket round-trip)
- [x] `core/export_gltf.py` prop math — position/rotation moved verbatim into `core/math.py` (`scaled_translation`, `euler_degrees_to_quaternion`); exporter calls the helpers. (proposed, unverified live — block sits in the disabled saveprops path)
- [x] `core/attached_asset.py:345` — no-skeleton fallback decided: no weights (no invented virtual root bone, same policy as P1-3); TODO converted to NOTE.
- [x] `obj3d/object3d.py:467` — visible-groups-only resize kept, TODO converted to NOTE with round-trip repro plan; geometry unchanged.
- [x] `core/export_gltf.py` morph-target branch — stale "for later use" TODO relabeled: targets live with `extras.targetNames` (e.g. UE5).
- [x] Follow-up (code-direction audit done): `backfaceCull` → `doubleSided` was inverted — GL culls when true (single-sided) while glTF `doubleSided=true` disables culling, so both exporters now emit `not backfaceCull` (defaults aligned to False). Blender render round-trip still the live proof. (proposed, unverified live)

## P3 — robustness
- [x] `core/target.py` `saveBinaryTargets` — compress now refreshes the in-memory `target_env` cache via `refreshBinaryCache` (reloads fresh npz, clears slot when file is gone, keeps old cache on reload failure). (proposed, unverified live — needs background-compress run)
- [x] `core/baseobj.py` `applyAllTargets` — dummy `Modelling("dummy", None)` replaced with `applyAllMacros(glob)` (`core/target.py`); same macro math, no slider-item construction on headless/API paths. Full GUI-free module extraction still open. (proposed, unverified live)
- [x] `opengl/material.py` `loadMatFile` — file handle now closed via `with`, bare `except` narrowed to `ValueError`, per-key arg guards with log-and-skip so one malformed line cannot abort or crash the load; valid-file behavior unchanged. (proposed, unverified live)
- [x] Cosmetic/narrow-path notes — all scoped, no behavior change except one user-visible string: `loopapproximation`/`fops_wavefront`/`object3d:49`/`camera`/`load.py`/`common`/`mainwindow`/`materialwindow` TODOs converted to NOTEs with keep-as-is rationale; `math.py` "3x3?" resolved as NOTE (4x4 homogeneous by design, slice `[:3,:3]` for rotation); `gui/exporter.py:151` user-facing tooltip de-prefixed (`TODO:` removed). (proposed, unverified live)

## Blocked (needs Robert)
- Shell sandbox broken (`windows_elevated setup_required`); git log/status, smoke tests, and fix verification all blocked.

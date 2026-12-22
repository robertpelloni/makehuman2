# QA PREP — makehuman2 dual-agent E2E (staged, not yet run)

makehuman2 is a desktop Qt/OpenGL app per `VISION.md` non-goals: there are no
web routes to crawl (verified: Flask/FastAPI/`@app.route`/sitemap search over
`core/`+`gui/`+`makehuman.py` returns zero hits). "E2E" here means headless
smoke + exporter/bridge round-trips, run in two contexts (local shell + a
second agent/browser context) once tooling is available.

## Preconditions (all currently blocked)
- Working shell (today: `windows_elevated setup_required`, no retry per tooling).
- GUI env for smoke: `pip install -r requirements.txt`
  (PySide6, PyOpenGL, numpy, psutil); asset packs via in-app downloader.
- CDP-drive tooling + a project Muse.ai chat thread (today: `/json/list`
  reachable at 200 but no project thread, no tabs touched).

## Leg 1 — headless smoke (local shell, in order)
1. `python --version`, `pip check` vs `requirements.txt`.
2. `python makehuman.py --help` (headless-safe flags verified in source).
3. Byte-compile: all packages under `core/`, `gui/`, `obj3d/`, `opengl/`.
4. `compile_targets.py -n` round trip on hm08 data (no writes to repo).

## Leg 2 — exporter / bridge round-trips (the P1/P2 repro paths)
- P1-1 scaled animation: export glTF with `scale != 1.0` + `onground`, check
  root-bone Y against ground contact; scale-1.0 output must be byte-identical
  to pre-fix behavior (`offset = animYoffset * 1.0` is identity).
- P1-2 proxy hiding: export character + proxy with `displayhidden False`,
  compare exported vertex set vs Blender `.mh2b`/socket import vertex set and
  weight mapping (`obj3d/object3d.py:374-386` NOTE).
- P1-3 zero weights: socket export of asset with unweighted verts; expect the
  `addWeightBuffers` debug count, no invented bone
  (`core/blender_communication.py:322-377`).
- P2 material parity: same asset via glTF file export and socket bridge —
  expect identical `alphaMode`/`alphaCutoff`/`doubleSided`
  (`export_gltf.py:446-468`, `blender_communication.py:276-292`).
- P2 `backfaceCull` direction: one Blender render round-trip of a
  single-sided vs double-sided material pair (audit says `not backfaceCull`
  is correct; render is the live proof).
- Convention note: glTF `lowestPos` is stored unscaled (`:733`) and scaled at
  use (`:742`, `:644`); BVH/OBJ/bridge pre-scale (`export_bvh.py:220`,
  `export_obj.py:198`, `blender_communication.py:525`). Keep per-exporter
  convention; do not "unify" without a numeric round-trip.

## Leg 3 — second context (Muse.ai internal browser / second agent)
Post the Leg-2 matrix and ask for an independent pass over the same payloads;
cross-verify discrepancies (localhost leaks, env/asset differences). Consensus
is advisory: Robert decides; no consensus / irreversible / billing-or-rights
steps stop and go to Robert.

## Payload discipline
- Non-destructive markers only; clean up test records afterward.
- Never trigger billing, credential, or third-party-rights actions.
- Claims ladder: verified (checked live this pass) / reported / proposed /
  unknown. Presence is not round-trip: read back every write from its
  destination before reporting it done.

# CHANGELOG — makehuman2

Version source: `data/makehuman2_version.json` (2.0.1, "development").

## Unreleased (2026-12-22 file-only passes 01a29f33 + 01a29f9d; shell blocked, anchors re-verified by read/search, no source change)
- Fixed: glTF animation ground offset now scale-aware
  (`core/export_gltf.py` — `animYoffset * scale`; scale-1.0 path identical).
- Changed: Blender-bridge `addWeightBuffers` counts + debug-logs zero-weight
  verts instead of passing them silently (`core/blender_communication.py`).
- Docs: `getVisGeometry` proxy-hiding TODO scoped into an explicit NOTE with
  repro plan (`obj3d/object3d.py`); no geometry change.
- Docs: created `TODO.md`, `ROADMAP.md`, `HANDOFF.md`, `MEMORY.md`,
  `DEPLOY.md`, `IDEAS.md`, `VISION.md`, `CHANGELOG.md` (this file).

## 2.0.1 development (reported, from repo)
- Alpha III state per `README.md`; glTF export, animation, PBR shading, extra
  base meshes; hm08 cube-aligned (19158 verts); Blender `.mh2b`/socket bridge
  (addon v0.0.2); legacy export formats dropped.

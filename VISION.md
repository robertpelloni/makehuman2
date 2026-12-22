# VISION — MakeHuman II

Version source: `data/makehuman2_version.json` (2.0.1, "development").

MakeHuman II succeeds the decade-old MakeHuman 1 standalone app: a free,
open-source desktop tool for creating parametric 3D humans — body morphs,
clothes/hair/eyes attachments, poses, animation, measurement — for export to
Blender and game engines. Stack: Python + PySide6 (Qt) GUI, PyOpenGL
rendering, numpy. Modern pipeline: extra base meshes, animation, PBR shading,
glTF standard export; some legacy MH1 export formats dropped. The hm08 base
mesh stays compatible but cube-aligned (19158 verts) for more correct
attachments.

Principles:
- One complete surface: every capability lives on the single UI, organized by
  tabs/sections — no hidden Advanced mode, no tier-gated features.
- Backing before surface: never narrow a feature to make a screen pass; fix
  the exporter/bridge until reality matches.
- Export fidelity first: what Blender/glTF receives must match what the user
  built — morphs, hidden-vertex masking, weights, materials, ground contact.
- Free and community-led (maintainer "black punkduck"; see
  `data/licenses/credits.txt`).

Non-goals: web/mobile ports, cloud accounts, billing-gated features.

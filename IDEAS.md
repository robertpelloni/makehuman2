# IDEAS — makehuman2 (aggressive / exploratory, none committed)

All proposed; none approved by Robert. Rule: one UI, no tier gates.

- Headless test harness: drive `compile_targets.py -n`, glTF/BVH exporters,
  and `.mh2b` socket round trip without a display; first real gate for a repo
  with zero tests.
- Exporter math consolidation: move position/rotation/quaternion helpers into
  the math module (`export_gltf.py:825` notes this); shared by glTF, BVH, OBJ,
  and the Blender bridge.
- glTF morph-target support: `addMesh` already carries a `morph_data` branch
  labeled "for later use" — promote or remove; UE5 `targetNames` extras hint
  at the target consumer.
- Material parity: full `alphaMode`/`alphaCutoff`/`doubleSided`/transmission
  across socket bridge + glTF (P2 item generalizes to a material-parity pass).
- Weight tooling: visualizer for zero-weight verts (now logged, not shown);
  explicit fallback policy per asset type (P1-3 follow-up).
- Asset-manager UX: mirror reachability, resume, checksum verify before the
  multi-hundred-MB first download; offline-first behavior.
- macOS GLSL 1.2 vs 3.3+ parity checklist with screenshots per screen.
- Windows release channel: promote the pynsist/nsis experiment to a signed,
  versioned artifact — or drop it and say so.

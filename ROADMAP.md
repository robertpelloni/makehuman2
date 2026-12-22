# ROADMAP — makehuman2 (v2.0.1 development, Alpha III per README)

Single-project portfolio: desktop parametric-human generator (Python + PySide6 + PyOpenGL + numpy).

## Near-term (Tier 1)
- Export correctness: scaled-animation offset VERIFIED LIVE 2026-12-22 (59-bone + 40-frame BVH headless round-trip, maxerr ≤2.4e-08); empty-weight fallback VERIFIED LIVE (buffers + debug read-back). Proxy-hiding parity with Blender still proposed — needs character+proxy export-vs-import comparison (TODO.md P1).
- Blender bridge fidelity: socket `addMaterial` transparency (`MASK`+cutoff / `BLEND`, `doubleSided`) VERIFIED LIVE headless; `backfaceCull`→`doubleSided` direction settled by code audit (`buffers.py:296-299` enables `GL_CULL_FACE` when true, so `not backfaceCull` is correct) with headless emission verified — socket round-trip + Blender render proof still open.

## Supporting (Tier 2)
- Code health: prop math in `core/math.py`, binary-target cache refresh, GUI-free macro math (`core/macrocalc.py`, no Qt imports; `Modelling` delegates, `baseobj` imports `macrocalc` directly), mhmat loader hardening, inverted `backfaceCull`→`doubleSided` corrected in both exporters, cosmetic TODO sweep (all proposed, unverified).
- Docs/tests: no `tests/`, CI, or lint gate in tree — propose headless smoke path (`makehuman.py --help`, py-compile, `compile_targets.py -n` round trip on hm08).

## Long-horizon (Tier 3, keep warm)
- glTF morph-target support, multi-base-mesh workflows, PBR/macOS GLSL 1.2 parity checks.
- White-label/theme and help-text (`data/help/`) consistency per parity-first rule; no Simple/Advanced split without Robert's per-surface ruling. (2026-12-21 audit, verified by read: exporter is a single surface with per-format `setEnabled`, tooltips on every control; mainwindow organizes by tool/category modes with no Simple/Advanced split in reads; `env.admin` gates only System binary creation, not user features.)

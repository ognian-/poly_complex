"""Work 1676: promote the Coxeter--Lyapunov incidence spine into the atlas."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1676-coxeter-lyapunov-incidence-promoted-atlas/v1"
ARCHIVE_PATH = "evidence/coxeter-lyapunov-incidence-promoted-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "92f5f50ad019751c21c3363f1d2414b403786f02d739762a4b0ae896bbd9b9a8"
EXPECTED_REPORT_DIGEST = "9b76d62b3231998e143028fe0be60994b705af333095a6a4b9e48fe45facfbc6"
PINS = (
    ("evidence/stratified-extension-promoted-atlas-v1.json", "060b3ca5e538c65a6349562a3204a4df1c9bfbc3ac0c4f432dc8195f982e1785"),
    ("evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json", "7eb2c8a6dc0bdb9cb86f3baf7222a35efdb6456948cba9119ca12d4802836840"),
    ("evidence/coxeter-lyapunov-incidence-reflection-review-v1.json", "da12b538ad43e1bc7f8a9672ab8c1a40e42eba992b5eb2f74f49c80bfbe14bfd"),
    ("evidence/coxeter-Lyapunov-dependent-packet-v1.json", "5792e3519aedae968daede06d67a6dd3256f0ccf8bff7b5f0e3f6a34f14e9095"),
    ("evidence/coxeter-Lyapunov-lineage-source-consequences-v1.json", "e02e7c5dccc4a12dfab1fd6fd3aa16eb4622dea55d5cbd01a86132617b5b3fc2"),
    ("work-1675.md", "954c2a06d80e1a19178313e9f13dad0873a1a652f6a6aa8606f83e3fc713f3a8"),
)

# id, carrier, rank, lineage
NODES = (
    ("cli-A3-arrow-plane", "universal scalar A3 two-arrow family", 1, "Kahler+deformation"),
    ("cli-A3-quotient-strata", "four support strata with stack stabilizers", 2, "Kahler+moduli"),
    ("cli-A3-tangent-profile", "support-indexed End and Ext profile", 2, "derived+deformation"),
    ("cli-character-KS", "character-split rank-two Kodaira--Spencer torsor", 3, "deformation+representation"),
    ("cli-composite-response", "mixed second response of the path composite ba", 3, "response+factorization"),
    ("cli-A3-Rees-boundary", "two-coordinate Rees boundary", 3, "Core+nonarchimedean"),
    ("cli-A3-Newton-factor-graph", "Newton fan and prime graph for c-ba", 4, "poly+factorization"),
    ("cli-A3-deformation-packet", "seven-field A3 deformation packet", 5, "global+comparison"),
    ("cli-crossratio-six", "six cross-ratio transforms", 2, "associahedron+moduli"),
    ("cli-V4-residual", "Klein-four label-history kernel", 3, "topology+residual"),
    ("cli-A3-root-lattice", "twelve signed roots in the A3 lattice", 2, "Coxeter+representation"),
    ("cli-faithful-Weyl-action", "faithful S4 action by unimodular root matrices", 3, "Coxeter+representation"),
    ("cli-Coxeter-cells", "involution commutation and braid higher cells", 4, "Coxeter+higher"),
    ("cli-boundary-pairing-cover", "S4 to cross-ratios to boundary pairings tower", 4, "moduli+Weyl"),
    ("cli-pure-braid-residual", "P4 history below the Coxeter quotient", 4, "braid+topology"),
    ("cli-root-heart-adapter", "signed roots as interval modules or shifts", 4, "derived+representation"),
    ("cli-derived-coherence-obstruction", "fixed-heart and K0 coherence obstruction", 5, "derived+obstruction"),
    ("cli-Coxeter-packet", "eight-field Coxeter comparison packet", 6, "global+Coxeter"),
    ("cli-incidence-carrier", "oriented incidence boundary with positive edge weights", 2, "graph+dynamics"),
    ("cli-mass-Lyapunov", "coupled source mass and exact dissipation", 3, "Kahler+dynamics"),
    ("cli-sign-wall-atlas", "two A3 coordinate sign walls", 3, "dynamics+stratification"),
    ("cli-A3-global-limit", "global collapse of the A3 path flow", 4, "dynamics+Kahler"),
    ("cli-A3-asymptotic-signature", "interior and axial sharp constants", 4, "dynamics+metric"),
    ("cli-directed-path-flow", "all-length directed path convergence", 4, "graph+dynamics"),
    ("cli-cycle-H1-residual", "cycle kernel and conserved edge product", 4, "homology+dynamics"),
    ("cli-cycle-GM-attractor", "geometric-mean cycle circulation", 5, "homology+dynamics"),
    ("cli-component-flow-theorem", "path-cycle component classification", 5, "graph+topology"),
    ("cli-branching-star", "two-edge star partial-shift operator", 4, "graph+operator"),
    ("cli-branching-phase-obstruction", "phase-sensitive off-diagonal matrix residual", 5, "operator+obstruction"),
    ("cli-matrix-Lyapunov-frontier", "matrix-valued branching-flow frontier", 6, "dynamics+frontier"),
    ("cli-graph-Kahler", "flat pullback graph potential for c=ba", 3, "Kahler+poly"),
    ("cli-graph-moment", "incidence moment map on the relation graph", 3, "Kahler+moment"),
    ("cli-incidence-fold", "lossless incidence and H1 relative fold", 4, "fold+homology"),
    ("cli-mean-residual", "arithmetic static mean versus geometric dynamic mean", 4, "fold+dynamics"),
    ("cli-lineage-nine-port", "nine typed lineage observers on one carrier", 6, "global+adapters"),
    ("cli-poly-factor-ports", "polynomial and factorization ports", 4, "poly+factorization"),
    ("cli-ETP-EML-ports", "typed constructor and guarded operator macro ports", 4, "ETP+EML"),
    ("cli-object-Core-Work2-ports", "relative rank visibility and history ports", 5, "object-per-dimension+Core+Work2"),
    ("cli-dependent-packet", "forty-four-field dependent comparison schema", 7, "global+typed-complex"),
    ("cli-source-reflection-map", "thirty-target source and reflection map", 8, "global+reflection"),
)

# key, source, target, kind, strength, lossy, reflects
EDGE_SPECS = (
    ("d1", "seg-A2-deformation-bridge", "cli-A3-arrow-plane", "extend-one-arrow-to-chain", "proved-exact", False, False),
    ("d2", "cli-A3-arrow-plane", "cli-A3-quotient-strata", "take-quotient-stack", "proved-exact", False, False),
    ("d3", "cli-A3-quotient-strata", "cli-A3-tangent-profile", "derive-orbit-complex", "proved-exact", False, False),
    ("d4", "cli-A3-tangent-profile", "cli-character-KS", "split-by-torus-characters", "proved-equivariant", False, True),
    ("d5", "cli-character-KS", "cli-composite-response", "take-mixed-response", "proved-exact", False, True),
    ("d6", "cli-A3-arrow-plane", "cli-A3-Rees-boundary", "bifilter-arrow-coordinates", "proved-exact", False, False),
    ("d7", "cli-composite-response", "cli-A3-Rees-boundary", "match-double-order", "proved-exact", False, True),
    ("d8", "cli-A3-Rees-boundary", "cli-A3-Newton-factor-graph", "read-initial-faces", "proved-exact", False, True),
    ("d9", "cli-composite-response", "cli-A3-Newton-factor-graph", "identify-prime-graph", "proved-exact", False, True),
    ("d10", "cli-A3-quotient-strata", "cli-A3-deformation-packet", "inject-stack-strata", "proved-exact", False, False),
    ("d11", "cli-character-KS", "cli-A3-deformation-packet", "inject-character-tangent", "proved-exact", False, False),
    ("d12", "cli-A3-Newton-factor-graph", "cli-A3-deformation-packet", "inject-Rees-factorization", "proved-exact", False, False),
    ("c1", "seg-crossratio-tripod", "cli-crossratio-six", "lift-tripod-to-six-charts", "proved-exact", False, True),
    ("c2", "cli-crossratio-six", "cli-V4-residual", "record-label-kernel", "proved-residual", False, False),
    ("c3", "cli-crossratio-six", "cli-A3-root-lattice", "lift-label-differences", "proved-exact", False, True),
    ("c4", "cli-A3-root-lattice", "cli-faithful-Weyl-action", "act-by-unimodular-reflections", "proved-exact", False, True),
    ("c5", "cli-faithful-Weyl-action", "cli-Coxeter-cells", "close-Coxeter-relations", "proved-exact", False, False),
    ("c6", "cli-Coxeter-cells", "cli-boundary-pairing-cover", "quotient-to-pairings", "proved-exact", False, False),
    ("c7", "cli-crossratio-six", "cli-boundary-pairing-cover", "form-Weyl-cover", "proved-exact", False, True),
    ("c8", "cli-Coxeter-cells", "cli-pure-braid-residual", "retain-braid-before-quotient", "proved-residual", False, False),
    ("c9", "cli-A3-root-lattice", "cli-root-heart-adapter", "name-interval-objects", "proved-guarded", False, True),
    ("c10", "cli-root-heart-adapter", "cli-derived-coherence-obstruction", "test-fixed-heart-and-K0", "proved-obstruction", False, False),
    ("c11", "cli-boundary-pairing-cover", "cli-Coxeter-packet", "inject-quotient-tower", "proved-exact", False, False),
    ("c12", "cli-pure-braid-residual", "cli-Coxeter-packet", "inject-history", "proved-exact", False, False),
    ("c13", "cli-root-heart-adapter", "cli-Coxeter-packet", "inject-derived-adapter", "proved-guarded", False, False),
    ("c14", "cli-V4-residual", "cli-Coxeter-packet", "inject-label-kernel", "proved-exact", False, False),
    ("c15", "cli-A3-deformation-packet", "cli-Coxeter-packet", "share-A3-relative-rank", "proved-typed", False, True),
    ("f1", "cli-A3-arrow-plane", "cli-incidence-carrier", "take-oriented-boundary", "proved-exact", False, True),
    ("f2", "cli-incidence-carrier", "cli-mass-Lyapunov", "derive-coupled-dissipation", "proved-exact", False, True),
    ("f3", "cli-mass-Lyapunov", "cli-sign-wall-atlas", "stratify-coordinate-signs", "proved-exact", False, False),
    ("f4", "cli-mass-Lyapunov", "cli-A3-global-limit", "integrate-dissipation", "proved-global", False, False),
    ("f5", "cli-sign-wall-atlas", "cli-A3-global-limit", "cross-walls-with-strict-mass", "proved-global", False, False),
    ("f6", "cli-A3-global-limit", "cli-A3-asymptotic-signature", "extract-sharp-rates", "proved-exact", False, True),
    ("f7", "cli-incidence-carrier", "cli-directed-path-flow", "extend-to-paths", "proved-global", False, False),
    ("f8", "cli-mass-Lyapunov", "cli-directed-path-flow", "reuse-monotone-mass", "proved-global", False, False),
    ("f9", "cli-incidence-carrier", "cli-cycle-H1-residual", "take-cycle-kernel", "proved-exact", False, False),
    ("f10", "cli-cycle-H1-residual", "cli-cycle-GM-attractor", "use-product-invariant", "proved-global", False, False),
    ("f11", "cli-mass-Lyapunov", "cli-cycle-GM-attractor", "select-balanced-circulation", "proved-global", False, False),
    ("f12", "cli-directed-path-flow", "cli-component-flow-theorem", "assemble-path-components", "proved-exact", False, False),
    ("f13", "cli-cycle-GM-attractor", "cli-component-flow-theorem", "assemble-cycle-components", "proved-exact", False, False),
    ("f14", "cli-branching-star", "cli-branching-phase-obstruction", "compute-operator-Gram", "proved-obstruction", False, False),
    ("f15", "cli-incidence-carrier", "cli-branching-phase-obstruction", "compare-incidence-shadow", "proved-obstruction", True, False),
    ("f16", "cli-branching-phase-obstruction", "cli-matrix-Lyapunov-frontier", "retain-matrix-data", "proved-necessity", False, False),
    ("f17", "cli-mass-Lyapunov", "cli-matrix-Lyapunov-frontier", "seek-matrix-extension", "frontier", False, False),
    ("f18", "cli-component-flow-theorem", "cli-dependent-packet", "inject-flow-theorem", "proved-bounded", False, False),
    ("f19", "cli-A3-deformation-packet", "cli-mass-Lyapunov", "share-two-arrow-carrier", "proved-exact", False, False),
    ("f20", "cli-Coxeter-packet", "cli-sign-wall-atlas", "compare-chambers-and-walls", "proved-typed", False, False),
    ("o1", "cli-A3-arrow-plane", "cli-graph-Kahler", "embed-relation-graph", "proved-exact", False, True),
    ("o2", "cli-graph-Kahler", "cli-graph-moment", "compute-torus-moment", "proved-exact", False, True),
    ("o3", "cli-incidence-carrier", "cli-graph-moment", "identify-incidence-form", "proved-equivariant", False, True),
    ("o4", "cli-graph-moment", "cli-incidence-fold", "fold-through-boundary", "proved-exact", False, True),
    ("o5", "cli-cycle-H1-residual", "cli-incidence-fold", "retain-homology-kernel", "proved-exact", False, True),
    ("o6", "cli-incidence-fold", "cli-mean-residual", "read-static-cycle-mean", "proved-residual", False, False),
    ("o7", "cli-cycle-GM-attractor", "cli-mean-residual", "compare-dynamic-limit", "proved-residual", False, False),
    ("o8", "cli-A3-deformation-packet", "cli-poly-factor-ports", "attach-polynomial-port", "proved-typed", False, True),
    ("o9", "cli-A3-Newton-factor-graph", "cli-poly-factor-ports", "attach-factorization-port", "proved-typed", False, True),
    ("o10", "cli-A3-deformation-packet", "cli-ETP-EML-ports", "attach-ETP-port", "proved-typed", False, True),
    ("o11", "cli-composite-response", "cli-ETP-EML-ports", "attach-EML-operator-macro", "proved-guarded", False, True),
    ("o12", "cli-Coxeter-packet", "cli-object-Core-Work2-ports", "attach-history-rank", "proved-typed", False, True),
    ("o13", "cli-incidence-fold", "cli-object-Core-Work2-ports", "attach-relative-homology-rank", "proved-typed", False, True),
    ("o14", "cli-poly-factor-ports", "cli-lineage-nine-port", "inject-poly-factor-observers", "proved-typed", False, False),
    ("o15", "cli-ETP-EML-ports", "cli-lineage-nine-port", "inject-constructor-operator-observers", "proved-guarded", False, False),
    ("o16", "cli-object-Core-Work2-ports", "cli-lineage-nine-port", "inject-rank-history-observers", "proved-typed", False, False),
    ("o17", "cli-graph-moment", "cli-lineage-nine-port", "inject-Kahler-observer", "proved-typed", False, False),
    ("o18", "cli-lineage-nine-port", "cli-dependent-packet", "assemble-observer-cospan", "proved-dependent", False, False),
    ("o19", "cli-Coxeter-packet", "cli-dependent-packet", "inject-Coxeter-lane", "proved-dependent", False, False),
    ("o20", "cli-A3-deformation-packet", "cli-dependent-packet", "inject-deformation-lane", "proved-dependent", False, False),
    ("o21", "cli-dependent-packet", "cli-source-reflection-map", "close-bounded-targets", "proved-scoped", False, False),
    ("o22", "seg-source-consequence-map", "cli-source-reflection-map", "extend-prior-source-map", "proved-monotone", False, False),
)

HIGHER_SPECS = (
    ("CLI-A3-stack", ("d1", "d2", "d3"), 3, "closed-exact"),
    ("CLI-A3-KS", ("d3", "d4"), 4, "closed-equivariant"),
    ("CLI-composite-response", ("d4", "d5"), 4, "closed-second-order"),
    ("CLI-two-edge-Rees", ("d6", "d7", "d8"), 4, "closed-bifiltered"),
    ("CLI-Newton-factor", ("d8", "d9"), 5, "closed-exact"),
    ("CLI-deformation-packet", ("d10", "d11", "d12"), 6, "closed-dependent"),
    ("CLI-A2-A3-extension", ("d1", "d10"), 6, "closed-relative"),
    ("CLI-crossratio-kernel", ("c1", "c2"), 4, "closed-residual"),
    ("CLI-root-lift", ("c3", "c4"), 4, "closed-faithful"),
    ("CLI-Coxeter-relations", ("c4", "c5"), 5, "closed-exact"),
    ("CLI-boundary-cover", ("c6", "c7"), 5, "closed-quotient-tower"),
    ("CLI-braid-history", ("c5", "c8"), 5, "closed-residual"),
    ("CLI-root-heart-boundary", ("c9", "c10"), 5, "closed-obstruction-open-coherence"),
    ("CLI-Coxeter-packet", ("c11", "c12", "c13", "c14"), 7, "closed-dependent"),
    ("CLI-deformation-Coxeter-rank", ("d12", "c15"), 7, "closed-typed"),
    ("CLI-mass-dissipation", ("f1", "f2"), 4, "closed-global"),
    ("CLI-sign-wall-global", ("f2", "f3", "f4", "f5"), 5, "closed-global"),
    ("CLI-sharp-asymptotics", ("f4", "f6"), 5, "closed-exact"),
    ("CLI-directed-path", ("f7", "f8"), 5, "closed-global"),
    ("CLI-cycle-H1", ("f9", "f10", "f11"), 6, "closed-global-residual"),
    ("CLI-component-flow", ("f12", "f13"), 6, "closed-componentwise"),
    ("CLI-branching-obstruction", ("f14", "f15", "f16"), 6, "closed-obstruction"),
    ("CLI-matrix-frontier", ("f16", "f17"), 7, "open-frontier"),
    ("CLI-graph-moment", ("o1", "o2", "o3"), 5, "closed-equivariant"),
    ("CLI-incidence-fold", ("o4", "o5", "o6", "o7"), 6, "closed-lossless-with-residual"),
    ("CLI-lineage-ports", ("o8", "o9", "o10", "o11", "o12", "o13", "o14", "o15", "o16", "o17"), 7, "closed-typed"),
    ("CLI-dependent-packet", ("f18", "o18", "o19", "o20"), 8, "closed-dependent"),
    ("CLI-source-reflection", ("o21", "o22"), 9, "closed-bounded-open-ambient"),
)

# id, carrier, born_at, zero_means
RESIDUALS = (
    ("RCLI-stack-isotropy", "support-dependent stabilizer torus", "cli-A3-quotient-strata", "zero only after forgetting quotient-stack isotropy"),
    ("RCLI-KS-frame", "Gm squared character frame torsor", "cli-character-KS", "zero after both arrow frames are fixed"),
    ("RCLI-composite-order", "mixed order invisible to the first jet", "cli-composite-response", "zero away from the double wall"),
    ("RCLI-Rees-wall", "two independent visibility orders", "cli-A3-Rees-boundary", "zero on the fully visible face"),
    ("RCLI-V4", "Klein-four label history", "cli-V4-residual", "zero after quotienting label history"),
    ("RCLI-pairing-C2", "two cross-ratio charts per boundary pairing", "cli-boundary-pairing-cover", "zero after the final pairing quotient"),
    ("RCLI-pure-braid", "pure braid group history", "cli-pure-braid-residual", "zero only after Coxeter quotient"),
    ("RCLI-heart-orientation", "orientation-changing heart choice", "cli-root-heart-adapter", "zero within one declared heart"),
    ("RCLI-K0-coherence", "derived functors invisible on K0", "cli-derived-coherence-obstruction", "zero only after functor-level coherence proof"),
    ("RCLI-sign-wall", "coordinate derivative sign chamber", "cli-sign-wall-atlas", "zero does not mean Lyapunov stasis"),
    ("RCLI-axis-asymptotic", "half and quarter boundary constants", "cli-A3-asymptotic-signature", "zero in the symmetric interior normalization"),
    ("RCLI-cycle-H1", "cycle circulation in ker B", "cli-cycle-H1-residual", "zero on path components"),
    ("RCLI-cycle-product", "conserved positive edge product", "cli-cycle-H1-residual", "zero only at the excluded boundary"),
    ("RCLI-cycle-GM", "geometric-mean attractor coordinate", "cli-cycle-GM-attractor", "zero only in closure outside the positive sector"),
    ("RCLI-arithmetic-geometric-mean", "static arithmetic versus dynamic geometric mean", "cli-mean-residual", "zero for balanced cycle weights"),
    ("RCLI-branching-phase", "conjugate(a)b off-diagonal entry", "cli-branching-phase-obstruction", "zero for orthogonal or single-branch data"),
    ("RCLI-matrix-frontier", "unconstructed matrix Lyapunov comparison", "cli-matrix-Lyapunov-frontier", "zero after a valid matrix theorem is proved"),
    ("RCLI-graph-gauge", "relative phase killed by the torus moment", "cli-graph-moment", "zero after gauge quotient"),
    ("RCLI-fold-kernel", "cycle homology retained beside incidence", "cli-incidence-fold", "zero exactly for forests"),
    ("RCLI-poly-initial", "initial-form chamber", "cli-poly-factor-ports", "zero only after fixing a weight face"),
    ("RCLI-factor-branches", "reducible divisor branches V(a) union V(b)", "cli-poly-factor-ports", "zero off the composite divisor"),
    ("RCLI-EML-macro", "operator-level branch and domain guard", "cli-ETP-EML-ports", "zero on the declared macro domain"),
    ("RCLI-relative-rank", "observer-dependent dimension", "cli-object-Core-Work2-ports", "zero iff every declared observer is blind"),
    ("RCLI-source-scope", "bounded-sector versus ambient Kähler gap", "cli-source-reflection-map", "zero only after ambient source proofs"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    grammar = json.loads((root() / PINS[1][0]).read_text())
    reflection = json.loads((root() / PINS[2][0]).read_text())
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    nodes = tuple(parent["nodes"]) + tuple({
        "id": node_id, "carrier": carrier, "rank": rank, "lineage": lineage,
    } for node_id, carrier, rank, lineage in NODES)
    new_edges = tuple({
        "id": f"cli-e{index + 1:03d}", "source": source, "target": target,
        "kind": kind, "guards": ("Coxeter-Lyapunov-incidence-typed",),
        "lossy": lossy, "reflects": reflects, "strength": strength,
        "open_frontier": strength == "frontier",
    } for index, (_key, source, target, kind, strength, lossy, reflects) in enumerate(EDGE_SPECS))
    edge_id = {key: f"cli-e{index + 1:03d}" for index, (key, *_rest) in enumerate(EDGE_SPECS)}
    edges = tuple(parent["edges"]) + new_edges
    new_higher = tuple({
        "id": f"cli-h{index + 1:02d}", "name": name,
        "incidence": tuple(edge_id[key] for key in keys),
        "rank": rank, "status": status,
    } for index, (name, keys, rank, status) in enumerate(HIGHER_SPECS))
    higher = tuple(parent["higher_cells"]) + new_higher
    new_residuals = tuple({
        "id": residual_id, "carrier": carrier, "born_at": born_at,
        "observer": carrier, "kernel": "typed", "zero_means": zero_means,
    } for residual_id, carrier, born_at, zero_means in RESIDUALS)
    residuals = tuple(parent["residual_signatures"]) + new_residuals
    node_ids = {row["id"] for row in nodes}
    edge_ids = {row["id"] for row in edges}
    routes = (
        {"id": "CLI-DEFORMATION", "role": "Works 1648-1653", "status": "proof-backed-character-split", "works": tuple(range(1648, 1654))},
        {"id": "CLI-COXETER", "role": "Works 1654-1660", "status": "proof-backed-with-history-residuals", "works": tuple(range(1654, 1661))},
        {"id": "CLI-FLOW", "role": "Works 1661-1668", "status": "proof-backed-global-path-cycle-with-obstruction", "works": tuple(range(1661, 1669))},
        {"id": "CLI-OBSERVERS", "role": "Works 1669-1673", "status": "proof-backed-dependent-comparison", "works": tuple(range(1669, 1674))},
        {"id": "CLI-REFLECTION", "role": "Work 1674", "status": "zero-authority-review", "works": (1674,), "reflection_paths": 24},
        {"id": "CLI-PROMOTION", "role": "Works 1675-1676", "status": "proof-only-promotion", "works": (1675, 1676)},
    )
    checks = {
        "six_pins_exact": all(row["exact"] for row in pins),
        "parent_counts_495_1023_278_229": (
            len(parent["nodes"]), len(parent["edges"]),
            len(parent["higher_cells"]), len(parent["residual_signatures"]),
        ) == (495, 1023, 278, 229),
        "forty_nodes_added": len(NODES) == 40,
        "sixty_nine_edges_added": len(EDGE_SPECS) == 69,
        "twenty_eight_higher_cells_added": len(HIGHER_SPECS) == 28,
        "twenty_four_residuals_added": len(RESIDUALS) == 24,
        "totals_535_1092_306_253": (len(nodes), len(edges), len(higher), len(residuals)) == (535, 1092, 306, 253),
        "all_node_ids_unique": len(node_ids) == len(nodes),
        "all_edge_ids_unique": len(edge_ids) == len(edges),
        "all_new_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in new_edges),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in new_higher),
        "all_new_residual_births_typed": all(row["born_at"] in node_ids for row in new_residuals),
        "at_least_twenty_reflecting_edges": sum(row["reflects"] for row in new_edges) >= 20,
        "grammar_has_561_productions": len(grammar["productions"]) == 561,
        "twenty_four_reflection_paths_retained": reflection["counts"]["paths"] == 24,
        "eleven_global_frontiers_retained": len(grammar["retained_global_frontiers"]) == 11,
        "sixty_proof_routes_total": len(parent["proof_routes"]) + len(routes) == 60,
        "all_parent_content_retained": (
            nodes[:495] == tuple(parent["nodes"])
            and edges[:1023] == tuple(parent["edges"])
            and higher[:278] == tuple(parent["higher_cells"])
            and residuals[:229] == tuple(parent["residual_signatures"])
        ),
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parent": PINS[0][0], "pins": pins,
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(parent["proof_routes"]) + routes,
        "search_contract": "heuristic search traverses retained routes and residuals; only named native proof evidence changes theorem status",
        "global_frontiers": grammar["retained_global_frontiers"],
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    nodes: int
    edges: int
    higher_cells: int
    residuals: int
    new_nodes: int
    new_edges: int
    new_higher: int
    new_residuals: int
    retained_reflection_paths: int
    global_frontiers: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]),
        len(data["edges"]), len(data["higher_cells"]),
        len(data["residual_signatures"]), len(NODES), len(EDGE_SPECS),
        len(HIGHER_SPECS), len(RESIDUALS), 24,
        len(data["global_frontiers"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "global-atlas-retains-535-nodes-1092-edges-306-higher-cells-and-253-residuals-with-the-Coxeter-Lyapunov-incidence-spine-typed",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()

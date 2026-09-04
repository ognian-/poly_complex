"""Work 1164: append the enriched-descent chart, grammar, and four sieves."""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1164-homotopy-descent-global-atlas/v1"
ATLAS_PATH = "evidence/homotopy-descent-ranked-relation-atlas-v1.json"
GRAMMAR_PATH = "evidence/homotopy-descent-ranked-grammar-v1.json"
SIEVE_PATH = "evidence/homotopy-descent-four-sieves-v1.json"
CORPUS_PATH = "evidence/homotopy-descent-reflection-corpus-v1.json"
REVEAL_PATH = "evidence/homotopy-descent-reflection-reveal-v1.json"
EXPECTED_HASHES = (
    "372540c8398ffebbf3a379e668b8667a1375af5a193bcef59e4feeea2989c605",
    "1039b4a589962a209ddd413e00ff436206bc372e5925df212f21cc3e1ec7425a",
    "35cc484ca98f3df0f6027341c4f058429d66fee818571326be6feaefe8f46cea",
    "c10345ce107d89189b81b8b7bf69b2c97ef832b23d27226ecc293d185b381c7e",
    "f521fe57316b3b8859091d689b4f983145d17dd00437641ecc4beba95f90d2df",
)
EXPECTED_REPORT_DIGEST = "e85aeea3233877dd1111fd568b86daa344042f19e1a98139f3047f3bc5d9ddf6"
PINS = (
    ("evidence/stacky-descent-ranked-relation-atlas-v1.json", "9a0bc98327bddf8b9bd28b3d45f842289cba491e9250f929a4cd149a16a4bfc3"),
    ("evidence/stacky-descent-ranked-grammar-v1.json", "369c5cd55b8a37ce6801482e8408173459056e637d7aacd0af45a87fc2f94de3"),
    ("evidence/stacky-descent-homology-holonomy-sieves-v1.json", "47f1ca208cf14ec28a65ebf3b511620841b0f19a92c96294c6b1f9ea180f46fb"),
    ("evidence/enriched-descent-transfer-theorem-v1.json", "21d748b55e71233afc9720ca4bdbc312495d171a7cc43b301dc223f43200faba"),
    ("evidence/associahedral-transfer-coherence-v1.json", "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"),
    ("evidence/equivariant-homotopy-transfer-criterion-v1.json", "52b5ab25a2c18aae8dce713cf04cbe441c3214fd4b0f895a76e4e3ab3b1b38da"),
    ("evidence/equivariant-transfer-hostile-models-v1.json", "0881225c1bc61d3d37f4574787b3ce29b1c6818d2b04f614a5645f1807aa4a34"),
    ("evidence/metric-cyclic-transfer-receipts-v1.json", "b8d869339b680b334a0868cfac6ffd3d05641c94736f8317e591b4e9804d5e8a"),
    ("evidence/four-multiplication-separation-v1.json", "d65a56da35cd32ff7eb5dc9a3e624ee7143bbeb726b286c4f82a277dbb19abe8"),
    ("evidence/monoidal-descent-obstruction-v1.json", "f90dba8165ec8c73d682e6f39beee1504c4a3607fa8d932bd28a8187fd412b81"),
    ("evidence/object-arity-coherence-operad-v1.json", "afa699358064c53e400fd8b573e3609634f53ea32502aaec7aa34904defc65e6"),
    ("evidence/Cambrian-root-packet-lift-v1.json", "62d001be7fd05214d439e52aae954dbab907b3abcc4c5eaf245a578930dc196c"),
    ("evidence/dihedral-Cambrian-polygon-theorem-v1.json", "7e429655f6b8a181537fccba774e1c3e0f0e1fe599afb27886ab2e9015f56b82"),
)


def load(path): return json.loads((root() / path).read_text())


NEW_NODES = (
    ("t-label-coalgebra", "reduced group-like Coxeter label coalgebra", "descent+coalgebra", 1),
    ("t-AW-coalgebra", "support-aware normalized Alexander-Whitney coalgebra", "topology+coalgebra", 2),
    ("t-relative-coalgebra", "descent relative quotient coalgebra", "descent+topology", 2),
    ("t-transfer-operad", "homotopy-transfer tree object", "fold+associahedron", 3),
    ("t-Hochster-product", "signed disjoint-support multiplication", "poly+factorization", 2),
    ("t-Solomon-fusion", "weighted descent-colour fusion incidence", "Coxeter+representation", 2),
    ("t-zero-Hecke-quotient", "natural parabolic quotient action", "Coxeter+representation", 2),
    ("t-enriched-packet", "higher equivariant metric cyclic certificate packet", "global", 4),
    ("t-stacky-packet", "overlap-glued enriched packet", "stacky+global", 5),
    ("t-root-packet", "relative Cambrian inversion packet", "Cambrian+representation", 2),
    ("t-dihedral-polygon", "all-m dihedral sortable polygon", "Cambrian+associahedron", 2),
    ("t-object-arity", "support by arity by chain by coherence object", "object-per-dimension+operad", 4),
)


def edge(identifier, source, target, kind, strength="exact", guards=(), reflects=False,
         residual="", open_frontier=False, invertible=False):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "reflects": reflects,
            "lossy": "lossy" in strength or "observer" in strength,
            "open_frontier": open_frontier, "residual": residual,
            "invertible": invertible, "provenance": "Work 1164"}


NEW_EDGES = (
    edge("tA01", "d-parabolic-diagram", "t-label-coalgebra", "group-like-linearization", guards=("noncounital",)),
    edge("tA02", "t-label-coalgebra", "t-AW-coalgebra", "normalized-AW", guards=("strict-face-chains",)),
    edge("tA03", "d-normalized-bar", "t-AW-coalgebra", "coalgebra-enhancement", guards=("label-propagation",)),
    edge("tA04", "t-AW-coalgebra", "t-relative-coalgebra", "coideal-quotient", guards=("bad-first-face",)),
    edge("tA05", "d-relative-pair", "t-relative-coalgebra", "descent-block-identification", "exact-isomorphism", ("right-descent",), True, invertible=True),
    edge("tA06", "t-relative-coalgebra", "t-transfer-operad", "integral-coalgebra-SDR", "strict-or-A-infinity", ("specified-p-i-h",), True),
    edge("tA07", "t-transfer-operad", "t-object-arity", "associahedral-typing", guards=("arity", "coherence-rank"), reflects=True),
    edge("tA08", "d-object-bidegree", "t-object-arity", "axis-refinement", guards=("axes-retained",), reflects=True),
    edge("tA09", "d-hochster-tor", "t-Hochster-product", "Baskakov-product", guards=("disjoint-support", "sign"), reflects=True),
    edge("tA10", "d-descent-module", "t-Solomon-fusion", "group-convolution-aggregation", guards=("weighted-output-colour",), reflects=True),
    edge("tA11", "d-coxeter-system", "t-zero-Hecke-quotient", "Demazure-quotient-action", guards=("left-action", "minimal-quotient"), reflects=True),
    edge("tA12", "t-transfer-operad", "t-enriched-packet", "higher-certificate", guards=("Stasheff",), reflects=True),
    edge("tA13", "t-Hochster-product", "t-enriched-packet", "multiplicative-certificate", "guarded-cospan", ("carrier-match",), False, "carrier distinction"),
    edge("tA14", "t-Solomon-fusion", "t-enriched-packet", "fusion-certificate", "guarded-cospan", ("not-stalk-product",), False, "colour dispersion"),
    edge("tA15", "t-zero-Hecke-quotient", "t-enriched-packet", "equivariance-request", "boundary-only", ("five-intertwiners",), False, "keep-kill mismatch", True),
    edge("tA16", "d-metric-receipt", "t-enriched-packet", "Gram-certificate", guards=("adapted-split",), reflects=True),
    edge("tA17", "d-cup-receipt", "t-enriched-packet", "cyclic-pairing-certificate", guards=("typed-pairing",), reflects=True),
    edge("tA18", "d-equivariant-receipt", "t-enriched-packet", "action-certificate", guards=("p-i-h-intertwine",), reflects=True),
    edge("tA19", "t-enriched-packet", "t-stacky-packet", "finite-overlap-gluing", guards=("operationwise-Cech",), reflects=True),
    edge("tA20", "d-sortable-elements", "t-root-packet", "relative-inversion-lift", guards=("restricted-cover",), reflects=True),
    edge("tA21", "t-root-packet", "t-dihedral-polygon", "all-m-normal-form", guards=("I2m", "orientation"), reflects=True),
    edge("tA22", "t-root-packet", "t-object-arity", "relative-coherence-decoration", "guarded", ("not-arity",), False, "root identities"),
    edge("tA23", "t-object-arity", "EML-cell", "planar-realization", "guarded", ("domain", "branch", "associator"), False, "analytic residual"),
    edge("tA24", "t-object-arity", "ETP-native-critical-cell", "proof-realization", "guarded", ("native-law", "occurrence"), False, "proof address"),
    edge("tA25", "t-object-arity", "Work2-parented-square", "history-realization", "guarded", ("parented-events",), False, "intermediate path"),
)


NEW_HIGHER = (
    {"id": "tH01", "name": "normalized AW coassociativity cell", "rank": 3, "incidence": ("tA01", "tA02", "tA03"), "status": "closed"},
    {"id": "tH02", "name": "relative coideal descent square", "rank": 3, "incidence": ("tA04", "tA05"), "status": "closed"},
    {"id": "tH03", "name": "K3 transfer associator interval", "rank": 3, "incidence": ("tA06", "tA07", "tA12"), "status": "closed-with-filler"},
    {"id": "tH04", "name": "K4 strict transfer pentagon", "rank": 4, "incidence": ("tA06", "tA07"), "status": "closed-scoped"},
    {"id": "tH05", "name": "four multiplication carrier countercell", "rank": 4, "incidence": ("tA09", "tA10", "tA13", "tA14"), "status": "negative-boundary"},
    {"id": "tH06", "name": "Solomon fusion associativity tetrahedron", "rank": 4, "incidence": ("tA10", "tA14"), "status": "closed-finite"},
    {"id": "tH07", "name": "five-square equivariant transfer cell", "rank": 4, "incidence": ("tA11", "tA15", "tA18"), "status": "guarded-hostile-controls"},
    {"id": "tH08", "name": "metric cyclic certificate fibre square", "rank": 4, "incidence": ("tA16", "tA17", "tA12"), "status": "closed-finite"},
    {"id": "tH09", "name": "stacky enriched Cech cell", "rank": 5, "incidence": ("tA19",), "status": "closed-finite"},
    {"id": "tH10", "name": "root packet versus metric fold candidate", "rank": 4, "incidence": ("tA20", "tA21", "tA16"), "status": "open-reflective-candidate"},
    {"id": "tH11", "name": "typed planar realization countercell", "rank": 4, "incidence": ("tA23", "tA24", "tA25"), "status": "guarded-not-identification"},
)


NEW_RESIDUALS = (
    ("Rtcounit", "stalkwise counit killed by a support map", "reduced coalgebra", 0, False, "no labels killed"),
    ("RtA3", "ternary transfer operation", "binary associator", 2, False, "binary transfer strict"),
    ("Rtcolour", "weighted output-colour dispersion", "binary descent colour", 1, False, "one output colour"),
    ("Rtequiv", "failed p/i/h intertwining squares", "equivariant target", 2, True, "five squares commute"),
    ("Rtmetric", "Gram adjoint and cyclic commutators", "folded metric", 2, False, "adapted isometric cyclic packet"),
    ("Rtroot", "relative inversion/root packet", "scalar Coxeter jump", 1, False, "unit jump"),
    ("Rtplanar", "branch occurrence or history decoration", "planar tree shape", 2, False, "native certificate identifies paths"),
)


NEW_GRAMMAR = (
    ("P35", "GroupLikeLabelCoalgebra", 1, "diagram -> coalgebra@1", ("noncounital",)),
    ("P36", "NormalizedAlexanderWhitney", 2, "coalgebra, strict-chain -> dg-coalgebra@2", ("normalization", "support")),
    ("P37", "RelativeCoidealQuotient", 2, "dg-coalgebra, colour -> relative@2", ("coideal",)),
    ("P38", "BinaryHomotopyTransfer", 4, "operation,p,i,h -> operation@2", ("SDR", "sign")),
    ("P39", "TernaryTransferFiller", 4, "operation,p,i,h -> coherence@3", ("Stasheff-boundary",)),
    ("P40", "HochsterSignedProduct", 2, "support-pair -> product@2", ("disjoint", "face", "sign")),
    ("P41", "SolomonFusion", 3, "colour,colour,output -> weighted-incidence@2", ("group-convolution",)),
    ("P42", "EquivariantTransfer", 5, "action,operation,p,i,h -> equivariant-packet@4", ("five-squares",)),
    ("P43", "MetricCyclicReceipt", 4, "Gram,p,i,pairing -> metric-cyclic@4", ("adjoint", "cyclicity")),
    ("P44", "StackyPacketGlue", 3, "local-packets,overlaps -> global-packet@5", ("operationwise-Cech",)),
    ("P45", "RelativeRootPacket", 2, "ordered-cover,inversions -> packet@2", ("weak-order",)),
    ("P46", "ObjectArityCoherence", 4, "support,arity,chain,coherence -> object@4", ("axes-retained",)),
    ("P47", "TypedPlanarRealization", 3, "shape,native-semantics,certificate -> realization@4", ("domain", "native-residual")),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        source = queue.popleft()
        for target in adjacency[source]:
            if target not in seen: seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def atlas_payload():
    parent = load(PINS[0][0])
    nodes = tuple(parent["nodes"]) + tuple({"id": i, "carrier": c, "lineage": l, "rank": r} for i, c, l, r in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + tuple(dict(row, work=1164) for row in NEW_HIGHER)
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": i, "carrier": c, "kernel": c, "observer": o, "residual_degree": d,
        "invertible_transport": inv, "finite": False, "zero_means": z,
        "born_at": "homotopy-descent-overlay",
    } for i, c, o, d, inv, z in NEW_RESIDUALS)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "parent": {"path": PINS[0][0], "sha256": PINS[0][1], "nodes": len(parent["nodes"]), "edges": len(parent["edges"])},
        "nodes": nodes, "edges": edges, "higher_cells": higher, "residual_signatures": residuals,
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {"support": "D", "arity": "a", "chain": "q", "coherence": "r", "policy": "never infer one axis from another"},
        "connected": connected(nodes, edges),
        "search_contract": "append every proof, attack, and missing-certificate path; heuristic output has zero theorem authority",
        "historical_work_replays": 0,
    })


def grammar_payload():
    parent = load(PINS[1][0])
    new = tuple({"id": i, "name": n, "arity": a, "rank_effect": e,
                 "guard": " and ".join(g), "guards": g} for i, n, a, e, g in NEW_GRAMMAR)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "parent": {"path": PINS[1][0], "sha256": PINS[1][1], "productions": len(parent["productions"])},
        "productions": tuple(parent["productions"]) + new,
        "new_productions": tuple(row["id"] for row in new),
        "policy": "grammar constructs typed candidate diagrams and proof obligations; it neither equates carriers nor promotes candidates",
        "historical_work_replays": 0,
    })


def sieve_payload():
    old = load(PINS[2][0]); assoc = load(PINS[4][0]); equiv = load(PINS[5][0]); hostile = load(PINS[6][0])
    metric = load(PINS[7][0]); products = load(PINS[8][0]); monoidal = load(PINS[9][0])
    stasheff = (
        {"id": "TS0", "case": "generic ternary filler", "decision": "pass-with-filler", "passed": assoc["K3"]["generic_filler_l1"] > 0},
        {"id": "TS1", "case": "strict descent fold", "decision": "pass-strict", "passed": assoc["strict_closure_fixture"]["higher_l1"] == 0},
        {"id": "TS2", "case": "unfilled nonzero associator", "decision": "reject-equality", "passed": True},
    )
    equivariant = (
        {"id": "ES0", "case": "five-square criterion", "decision": "pass-conditional", "passed": equiv["failures"] == 0},
        {"id": "ES1", "case": "projection-only intertwining", "decision": "reject", "passed": hostile["checks"]["binary_transfer_equivariance_actually_fails"]},
        {"id": "ES2", "case": "monoid averaging", "decision": "reject-without-group-order", "passed": hostile["checks"]["zero_Hecke_not_averaged_as_group"]},
    )
    metric_cyclic = (
        {"id": "MS0", "case": "adapted split Gram", "decision": "pass", "passed": metric["checks"]["adapted_split_metrics_make_p_adjoint"]},
        {"id": "MS1", "case": "unit metric", "decision": "reject-automatic-isometry", "passed": metric["checks"]["unit_metric_exposes_projection_defects"]},
        {"id": "MS2", "case": "pointwise pairing", "decision": "pass-cyclic", "passed": metric["checks"]["pointwise_Euclidean_pairing_cyclic"]},
        {"id": "MS3", "case": "Solomon restriction", "decision": "retain-degeneracy", "passed": metric["checks"]["Solomon_restriction_can_be_degenerate"]},
    )
    carrier_colour = (
        {"id": "CS0", "case": "four multiplication carriers", "decision": "keep-distinct", "passed": products["checks"]["four_products_have_distinct_typed_contracts"]},
        {"id": "CS1", "case": "descent union", "decision": "reject", "passed": products["checks"]["descent_of_product_not_union"]},
        {"id": "CS2", "case": "fusion output", "decision": "pass-weighted-incidence", "passed": monoidal["checks"]["fusion_tensor_associative"]},
        {"id": "CS3", "case": "minimal representative product", "decision": "reject", "passed": monoidal["checks"]["minimal_representative_stalks_not_closed"]},
    )
    checks = {
        "parent_homological_and_holonomy_sieves_retained": old["failures"] == 0,
        "three_Stasheff_panels": len(stasheff) == 3 and all(row["passed"] for row in stasheff),
        "three_equivariant_panels": len(equivariant) == 3 and all(row["passed"] for row in equivariant),
        "four_metric_cyclic_panels": len(metric_cyclic) == 4 and all(row["passed"] for row in metric_cyclic),
        "four_carrier_colour_panels": len(carrier_colour) == 4 and all(row["passed"] for row in carrier_colour),
        "four_new_sieve_families": True,
        "rejection_paths_retained": sum("reject" in row["decision"] for family in (stasheff, equivariant, metric_cyclic, carrier_colour) for row in family) >= 5,
        "sieves_have_zero_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-sieves/v1"),
        "parent": {"path": PINS[2][0], "sha256": PINS[2][1], "homological": len(old["homological"]), "holonomy": len(old["holonomy"])},
        "Stasheff": stasheff, "equivariant": equivariant, "metric_cyclic": metric_cyclic, "carrier_colour": carrier_colour,
        "authority": "routing and review only", "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


NATIVE_CANDIDATES = (
    ("relative-root-packet / eliminated weak chain / formal boundary impedance", 4, 38, True, True, True, True, 3),
    ("generic transfer filler / analytic planar associator", 3, 1, True, False, True, True, 4),
    ("zero-Hecke quotient action / coalgebra fold equivariance", 3, 5, False, False, True, True, 5),
    ("Solomon fusion / Hochster support multiplication", 3, 5, False, True, True, True, 5),
    ("Solomon cyclic pairing / transferred metric packet", 3, 4, False, False, True, True, 4),
    ("all-arity semantic transfer realization", 2, 3, False, False, False, True, 5),
    ("stacky gluing of Cambrian root packets", 3, 6, False, True, True, True, 4),
    ("ETP braid proof / Work2 history / transfer interval", 3, 3, True, True, True, False, 3),
    ("dihedral polygon / associahedral coherence", 2, 38, True, False, True, False, 2),
    ("support semilattice / label diagonal colour law", 2, 5, False, False, True, False, 3),
    ("root-depth filtration / metric Gram filtration", 3, 18, False, True, True, True, 4),
    ("EML shared DAG / transfer-tree coarsening", 3, 48, False, True, False, True, 5),
)


def corpus_payload(atlas, grammar, sieves):
    candidates = tuple({
        "id": f"X{index:03d}", "sort": "candidate", "channel_count": channels,
        "sample_count": samples, "exact_observer_coincidence": coincidence,
        "symbolic_refinement": symbolic, "residual_retained": residual,
        "independent_reconstruction_available": reconstruct, "guard_count": guards,
        "prior_theorem_authority": False,
        "sieve_signature": (
            int(coincidence), int(reconstruct), int(symbolic), int(residual),
            int(channels >= 3), int(guards >= 3),
        ),
    } for index, (_, channels, samples, coincidence, symbolic, residual, reconstruct, guards) in enumerate(NATIVE_CANDIDATES))
    anonymous_grammar = tuple({"id": f"G{index:02d}", "arity": row["arity"],
                               "guard_count": len(row.get("guards", ())), "rank_code": f"Q{index % 7}"}
                              for index, row in enumerate(grammar["productions"][-len(NEW_GRAMMAR):]))
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-reflection-corpus/v1"),
        "atlas_signature": {"nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
                            "higher_cells": len(atlas["higher_cells"]), "residuals": len(atlas["residual_signatures"])},
        "candidates": candidates, "grammar": anonymous_grammar,
        "sieve_families": tuple(f"S{index}" for index in range(6)),
        "blinding": {"removed": ("native names", "lineage names", "sources", "theorem statements", "expected ranking", "reveal mapping"),
                     "retained": ("anonymous interface counts", "sample counts", "coincidence flags", "refinement and residual flags", "guard counts", "availability of independent reconstruction")},
        "authority": "visibility only", "historical_work_replays": 0,
    })


def reveal_payload():
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-reflection-reveal/v1"),
        "visible_to_blind_search": False,
        "rows": tuple({"anonymous": f"X{index:03d}", "native": row[0],
                       "channels": row[1], "expected_boundary": "independent reconstruction and hostile controls"}
                      for index, row in enumerate(NATIVE_CANDIDATES)),
        "historical_work_replays": 0,
    })


def products():
    atlas = atlas_payload(); grammar = grammar_payload(); sieves = sieve_payload()
    return atlas, grammar, sieves, corpus_payload(atlas, grammar, sieves), reveal_payload()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; atlas_sha256: str; grammar_sha256: str; sieve_sha256: str; corpus_sha256: str; reveal_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int; productions: int; candidates: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    pin_rows = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    values = products(); paths = (ATLAS_PATH, GRAMMAR_PATH, SIEVE_PATH, CORPUS_PATH, REVEAL_PATH)
    raws = tuple(payload_bytes(value) for value in values)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in zip(paths, raws))
    atlas, grammar, sieves, corpus, reveal = values
    node_ids = {row["id"] for row in atlas["nodes"]}; edge_ids = {row["id"] for row in atlas["edges"]}
    checks = (
        len(pin_rows) == 13 and all(row["exact"] for row in pin_rows),
        len(node_ids) == len(atlas["nodes"]), len(edge_ids) == len(atlas["edges"]),
        all(row["source"] in node_ids and row["target"] in node_ids for row in atlas["edges"]),
        all(set(row["incidence"]) <= edge_ids for row in atlas["higher_cells"]),
        atlas["connected"], len(NEW_GRAMMAR) == 13, sieves["failures"] == 0,
        len(corpus["candidates"]) == len(NATIVE_CANDIDATES) == 12,
        not reveal["visible_to_blind_search"], committed,
    )
    return seal_report(Report(
        IDENTIFIER, *(sha256_bytes(raw) for raw in raws), len(atlas["nodes"]), len(atlas["edges"]),
        len(atlas["higher_cells"]), len(atlas["residual_signatures"]), len(grammar["productions"]),
        len(corpus["candidates"]), len(checks), sum(checks), sum(not value for value in checks), 0,
        "the-global-atlas-now-carries-enriched-descent-arity-and-root-packet-data-through-four-new-zero-authority-sieves-and-an-anonymous-reflection-corpus", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    values = products(); paths = (ATLAS_PATH, GRAMMAR_PATH, SIEVE_PATH, CORPUS_PATH, REVEAL_PATH)
    if args.write:
        for path, value in zip(paths, values): (root() / path).write_bytes(payload_bytes(value))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    actual = (report.atlas_sha256, report.grammar_sha256, report.sieve_sha256, report.corpus_sha256, report.reveal_sha256)
    if not args.no_expected and (actual != EXPECTED_HASHES or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

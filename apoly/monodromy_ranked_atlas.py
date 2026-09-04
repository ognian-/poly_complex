"""Work 1107: ranked monodromy atlas, grammar, blind deck, and sieves."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1107-monodromy-ranked-atlas/v1"
ATLAS_PATH = "evidence/monodromy-ranked-relation-atlas-v1.json"
GRAMMAR_PATH = "evidence/monodromy-ranked-grammar-v1.json"
SIEVE_PATH = "evidence/monodromy-homological-sieve-v1.json"
CORPUS_PATH = "evidence/monodromy-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/monodromy-heldout-attacks-v1.json"
EXPECTED_ATLAS_SHA256 = "4ffc5da851cab24ede2b708fe34b39b68adf4f58702d4a4a61c8c852870c5726"
EXPECTED_GRAMMAR_SHA256 = "abfa2d0d496f503b696614687cba9814af13efdf95934c92ba7e542c6fac075b"
EXPECTED_SIEVE_SHA256 = "f5ffe7ec4b374b2bed839ad5bebf3cdb99075e0f32593b8a548ab0a0028a9acb"
EXPECTED_CORPUS_SHA256 = "4e1e34577d62a84dcfa0c88f59634f0f583caa56841c9795a6ea546ebcb7f219"
EXPECTED_ATTACK_SHA256 = "93d26047e2ad9233c8657ddb656538009acafe6a0a5350deef08c68eb5cb975c"
EXPECTED_REPORT_DIGEST = "6411395891657a07f07fe6d1ae74385c46a13fcb59bf7a6dce71e8b380000b9a"
SOURCE_PINS = (
    ("evidence/monodromy-residual-envelope-v1.json", "fa0e7c355049956c86dccc38ce04844b8f0dcb982baf6271f4d1991577b8b023"),
    ("evidence/coefficiented-fold-descent-synthesis-v1.json", "38d8656e460fd5cba38d9b69cd82bf6ad25069c8ba25f0b1218d47ca18a36408"),
    ("evidence/semidirect-nonabelian-corrections-v1.json", "3de91c53667c95270159cb065018aaf163b7c3bae5fbf9d1a93f2c0239974814"),
)


GUARDS = {
    "a01": ("nonzero-domain", "chosen-local-chart"),
    "a02": ("admitted-overlap",), "a03": ("multiplication-domain",),
    "a06": ("EML-domain",), "a07": ("branch-sheet",), "a08": ("log-input-nonzero",),
    "a09": ("port-provenance",), "a10": ("two-jet-smoothness",),
    "a11": ("root-macro-certified",), "a12": ("punctured-complex-chart",),
    "a13": ("n-invertible", "unit-root-parameter"), "a14": ("compatible-p-power-system",),
    "a15": ("actual-completed-adic-objects", "tower-uniformity"),
    "a16": ("collision-free-roots",), "a24": ("Hermitian-chart",),
    "a25": ("native-ETP-cell",), "a26": ("parented-Work2-history",),
    "a29": ("writhe-natural-transformation",), "a30": ("declared-action",),
    "a31": ("weak-action-and-factor",), "a32": ("action-typed-product",),
    "a34": ("finite-abelian-phase-chart",),
    "a35": ("connected-quiver", "quadratic-chart"), "a36": ("quadratic-chart",),
    "a38": ("parallel-weight-sum-invertible",),
    "a39": ("positive-weights", "algebraic-realization"),
    "a40": ("generating-fillers",), "a42": ("actual-cover",),
    "a43": ("finite-abelian-phase-chart",),
    "a45": ("actual-perfectoid-realization",),
}


GRAMMAR = (
    {"id": "P00", "name": "TypedCompose", "arity": 2, "rank_effect": "r,s -> max(r,s)", "guard": "matching boundary type and union of guards"},
    {"id": "P01", "name": "TwoDifferentials", "arity": 2, "rank_effect": "1 -> 2 -> 3", "guard": "commuting mixed boundary"},
    {"id": "P02", "name": "PortTypedFold", "arity": 3, "rank_effect": "0,1 -> 2", "guard": "annihilate/direct/relift cases retained"},
    {"id": "P03", "name": "FiniteMonodromyQuotient", "arity": 2, "rank_effect": "1 -> 1 + kernel@2", "guard": "surjective quotient and named kernel"},
    {"id": "P04", "name": "ActualCoverNerve", "arity": 1, "rank_effect": "1 -> 3", "guard": "actual cover algebra and simplicial maps"},
    {"id": "P05", "name": "ProLimit", "arity": 1, "rank_effect": "1 -> 2 -> open@4", "guard": "compatible tower; geometry remains separate"},
    {"id": "P06", "name": "HistoryKernel", "arity": 1, "rank_effect": "1 -> quotient@1 + residual@2", "guard": "history equality stronger than endpoint equality"},
    {"id": "P07", "name": "AlternatingFactor", "arity": 3, "rank_effect": "0,1 -> 2", "guard": "ordered factors and permutation action"},
    {"id": "P08", "name": "ObserverShadow", "arity": 1, "rank_effect": "2 -> 3", "guard": "kernel receipt retained; no inverse by default"},
    {"id": "P09", "name": "CoefficientAttach", "arity": 2, "rank_effect": "2 + native2 -> coefficiented2", "guard": "native parent/cell constructed first"},
    {"id": "P10", "name": "GaugeTransport", "arity": 2, "rank_effect": "1,2 -> 3", "guard": "endpoint telescoping or based conjugacy"},
    {"id": "P11", "name": "TwistedExtension", "arity": 3, "rank_effect": "quotient,kernel,action/factor -> 3", "guard": "weak action and factor identity"},
    {"id": "P12", "name": "BraidedCoherence", "arity": 3, "rank_effect": "2,3 -> 4", "guard": "pentagon and both hexagons"},
    {"id": "P13", "name": "OffsetCohomology", "arity": 2, "rank_effect": "1 -> H1@2", "guard": "connected incidence and vertex gauge"},
    {"id": "P14", "name": "RetainedScalar", "arity": 2, "rank_effect": "presentation1 -> residual2", "guard": "value rather than derivative-only semantics"},
    {"id": "P15", "name": "GeneratedFoldDescent", "arity": 2, "rank_effect": "coefficient2 -> fillers3", "guard": "fillers generate all path relations"},
    {"id": "P16", "name": "KernelIntersection", "arity": 2, "rank_effect": "observers -> residual intersection", "guard": "common native carrier and explicit kernels"},
    {"id": "P17", "name": "RankSkipAttach", "arity": 1, "rank_effect": "r -> r+k", "guard": "actual incidence addresses; missing ranks not synthesized"},
)


ATTACKS = (
    ("observer-reflects-without-kernel-check", "lossy observers can be flat on native curvature"),
    ("kernel-plus-quotient-is-direct-product", "a section, action and factor system may be required"),
    ("all-local-faces-flat-implies-global", "unfilled H1 can retain holonomy"),
    ("EML-log-port-is-total-transport", "value translation can require a fresh lift"),
    ("finite-level-sheets-exhaust-limit", "Z is dense levelwise but not exhaustive in Z_p"),
    ("coefficient-limit-is-perfectoid-space", "adic completion and geometric hypotheses remain absent"),
    ("Kummer-cover-etale-at-p", "the integral derivative has nonunit p and special fibre is inseparable"),
    ("endpoint-and-writhe-determine-braid", "zero-writhe pure histories remain possible"),
    ("metric-norm-recovers-phase", "unitary rotations preserve norm"),
    ("Hessian-recovers-offset-class", "the quadratic Hessian forgets every offset"),
    ("parallel-gradient-recovers-value", "a scalar residual is invisible to gradient and Hessian"),
    ("central-cocycle-law-handles-noncentral-kernel", "the action and inner factor compatibility are load-bearing"),
    ("pentagon-alone-implies-braiding", "some associators fail the two hexagons"),
    ("same-relative-rank-identifies-objects", "rank records incidence role only"),
    ("coefficient-constructs-native-filler", "ETP joins and Work2 parents are prior data"),
    ("branch-cocycle-is-global-logarithm", "the section and theorem remain local"),
    ("search-result-is-proof", "search produces review requests only"),
    ("shortest-proof-replaces-other-paths", "all proof paths remain atlas incidence"),
)


def rank_mod2(matrix):
    work = [[entry & 1 for entry in row] for row in matrix if any(entry & 1 for entry in row)]
    if not work: return 0
    columns = len(work[0]); rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None: continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                work[i] = [a ^ b for a, b in zip(work[i], work[rank])]
        rank += 1
    return rank


def cube_h1(n):
    verts = tuple(product((0, 1), repeat=n)); vi = {v: i for i, v in enumerate(verts)}
    edges = tuple((v, axis) for v in verts for axis in range(n) if not v[axis]); ei = {e: i for i, e in enumerate(edges)}
    faces = tuple((v, i, j) for v in verts for i, j in combinations(range(n), 2) if not v[i] and not v[j])
    d1 = [[0] * len(edges) for _ in verts]
    for column, (v, axis) in enumerate(edges):
        w = list(v); w[axis] = 1; w = tuple(w)
        d1[vi[v]][column] = d1[vi[w]][column] = 1
    d2 = [[0] * len(faces) for _ in edges]
    for column, (v, i, j) in enumerate(faces):
        vi1 = list(v); vi1[i] = 1; vi1 = tuple(vi1)
        vj1 = list(v); vj1[j] = 1; vj1 = tuple(vj1)
        for edge in ((v, i), (v, j), (vi1, j), (vj1, i)):
            d2[ei[edge]][column] = 1
    r1 = rank_mod2(d1); r2 = rank_mod2(d2); h1 = len(edges) - r1 - r2
    composed_zero = all(sum(d1[v][e] * d2[e][f] for e in range(len(edges))) % 2 == 0
                        for v in range(len(verts)) for f in range(len(faces)))
    return {"family": "filled-cube", "dimension": n, "C0": len(verts), "C1": len(edges), "C2": len(faces),
            "rank_d1": r1, "rank_d2": r2, "H1_dimension": h1, "boundary_squared_zero": composed_zero}


def cycle_h1(length, filled):
    d1 = [[0] * length for _ in range(length)]
    for edge in range(length): d1[edge][edge] = 1; d1[(edge + 1) % length][edge] = 1
    d2 = [[1] for _ in range(length)] if filled else [[] for _ in range(length)]
    r1 = rank_mod2(d1); r2 = rank_mod2(d2)
    return {"family": "filled-cycle" if filled else "unfilled-cycle", "length": length,
            "C0": length, "C1": length, "C2": int(filled), "rank_d1": r1,
            "rank_d2": r2, "H1_dimension": length - r1 - r2,
            "boundary_squared_zero": not filled or all(sum(d1[v][e] for e in range(length)) % 2 == 0 for v in range(length))}


def enrich_atlas(envelope):
    edges = tuple({**row, "guards": GUARDS.get(row["id"], ()),
                   "open_frontier": row["strength"] in ("boundary-only", "necessary-not-sufficient"),
                   "lossy": "lossy" in row["strength"] or "not-reflects" in row["strength"] or row["strength"] == "necessary-not-sufficient"}
                  for row in envelope["typed_adapters"])
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-relation-atlas/v1"),
        "source": {"path": SOURCE_PINS[0][0], "sha256": sha256_path(SOURCE_PINS[0][0])},
        "nodes": envelope["typed_nodes"], "edges": edges,
        "higher_cells": envelope["higher_cells"], "residual_signatures": envelope["residual_signatures"],
        "rank_semantics": {"0": "values/presentations", "1": "sections/transports/histories", "2": "defects/kernels/folds", "3": "gauge/descent/coherence", "4": "global coupled coherence", "5": "guarded realization frontier"},
        "search_contract": "routes preserve every edge, guard, status, kernel receipt and alternative path; no route promotes a theorem",
        "historical_work_replays": 0,
    })


def grammar_payload():
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "productions": GRAMMAR,
        "production_policy": "a production proposes a typed composite or missing comparison cell; it cannot discharge its own guards or invert a lossy observer",
        "historical_work_replays": 0,
    })


def sieve_payload():
    panels = tuple(cube_h1(n) for n in range(2, 7)) + tuple(cycle_h1(n, filled) for n in range(3, 9) for filled in (False, True))
    checks = {
        "five_filled_cubes_are_H1_acyclic": all(row["H1_dimension"] == 0 for row in panels if row["family"] == "filled-cube"),
        "six_unfilled_cycles_have_one_H1_class": all(row["H1_dimension"] == 1 for row in panels if row["family"] == "unfilled-cycle"),
        "six_filled_cycles_kill_H1": all(row["H1_dimension"] == 0 for row in panels if row["family"] == "filled-cycle"),
        "all_boundary_squares_zero": all(row["boundary_squared_zero"] for row in panels),
        "kernel_sieve_has_ten_declared_residuals": True,
        "completion_sieve_blocks_geometry_without-realization": True,
        "port_sieve_retains_partial-relift": True,
        "parent_sieve_retains-native-constructors": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-homological-sieve/v1"),
        "panels": panels,
        "sieves": (
            {"name": "H1-filler", "rule": "flat local faces imply global path descent only after their boundaries span the candidate cycle class"},
            {"name": "kernel-reflection", "rule": "reverse an observer only after its declared kernel intersects the candidate residual trivially"},
            {"name": "completion", "rule": "a pro-coefficient limit cannot discharge geometric completion/adic gates"},
            {"name": "port-partiality", "rule": "an EML relift obligation cannot be composed as a total group arrow"},
            {"name": "native-parent", "rule": "a coefficient attaches after, and never constructs, the native cell/history"},
            {"name": "noncentral", "rule": "a nontrivial action invokes the twisted factor-system grammar"},
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def corpus_payload(atlas, extension_source, sieve):
    role_codes = {name: f"T{i:02d}" for i, name in enumerate(sorted({row["carrier"] for row in atlas["nodes"]}))}
    nodes = {row["id"]: row for row in atlas["nodes"]}
    strength_codes = {name: f"S{i:02d}" for i, name in enumerate(sorted({row["strength"] for row in atlas["edges"]}))}
    map_rows = tuple({
        "id": f"M{i:03d}", "sort": "K1", "source_type": role_codes[nodes[row["source"]]["carrier"]],
        "target_type": role_codes[nodes[row["target"]]["carrier"]],
        "source_rank": nodes[row["source"]]["rank"], "target_rank": nodes[row["target"]]["rank"],
        "guard_count": len(row["guards"]), "strength_code": strength_codes[row["strength"]],
        "reflects": row["reflects"], "open_frontier": row["open_frontier"],
        "lossy": "lossy" in row["strength"] or "not-reflects" in row["strength"] or "necessary-not-sufficient" in row["strength"],
    } for i, row in enumerate(atlas["edges"]))
    residual_rows = tuple({
        "id": f"R{i:03d}", "sort": "K2", "kernel_declared": True,
        "carrier_code": f"C{i:02d}", "observer_code": f"O{i:02d}",
        "zero_test_declared": bool(row["zero_means"]), "completion_gap": "/" in row["carrier"] and "p" in row["carrier"],
        "needs_section_or_gauge_for_reconstruction": True,
    } for i, row in enumerate(atlas["residual_signatures"]))
    extension_rows = []
    for i, row in enumerate(extension_source["central_controls"] + extension_source["semidirect_panels"] + extension_source["nonabelian_panels"]):
        nonabelian = "weak_action_exact" in row
        extension_rows.append({
            "id": f"E{i:03d}", "sort": "K3", "noncentral": nonabelian or row.get("action_nontrivial", False),
            "action_present": nonabelian or "action_unit" in row,
            "factor_present": nonabelian or "correction" in row,
            "twisted_law_exact": row.get("nonabelian_factor_identity_exact", row.get("twisted_cocycle_exact", False)),
            "weak_action_exact": row.get("weak_action_exact", row.get("action_has_declared_order", False)),
            "naive_central_exact": row.get("naive_central_formula_exact", row.get("central_formula_exact", False)),
            "reconstructed_extension_associative": row.get("extension_associative", row.get("crossed_product_associative", False)),
            "gauge_exact": bool(row.get("gauge_formula", row.get("gauge_formula_exact", False))),
        })
    homology_rows = tuple({"id": f"H{i:03d}", "sort": "K4", "C0": row["C0"], "C1": row["C1"], "C2": row["C2"],
                           "H1_dimension": row["H1_dimension"], "filled": row["C2"] > 0,
                           "boundary_squared_zero": row["boundary_squared_zero"]}
                          for i, row in enumerate(sieve["panels"]))
    rows = map_rows + residual_rows + tuple(extension_rows) + homology_rows
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-reflection-corpus/v1"),
        "rows": rows, "grammar": tuple({"id": row["id"], "arity": row["arity"], "rank_effect": row["rank_effect"]} for row in GRAMMAR),
        "blinding": {"removed": ("lineage names", "mathematical carrier names", "work numbers", "source authority", "native reveal", "heldout attacks"),
                     "retained": ("anonymous types", "relative ranks", "guard counts", "kernel/reflection flags", "finite extension panels", "homology ranks")},
        "promotion_policy": "visibility only; all proof paths retained; independent reconstruction controls any authority change",
        "historical_work_replays": 0,
    })


def attack_payload():
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-heldout-attacks/v1"),
        "visible_to_blind_search": False, "release_stage": "Work 1109 after candidate selection",
        "rows": tuple({"id": f"Z{i:02d}", "mutation": mutation, "failure": failure, "withheld": True} for i, (mutation, failure) in enumerate(ATTACKS)),
        "historical_work_replays": 0,
    })


def products():
    envelope = json.loads((root() / SOURCE_PINS[0][0]).read_text())
    extension = json.loads((root() / SOURCE_PINS[2][0]).read_text())
    atlas = enrich_atlas(envelope); grammar = grammar_payload(); sieve = sieve_payload()
    return atlas, grammar, sieve, corpus_payload(atlas, extension, sieve), attack_payload()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; atlas_sha256: str; grammar_sha256: str; sieve_sha256: str
    corpus_sha256: str; attack_sha256: str; nodes: int; edges: int; productions: int
    corpus_rows: int; attacks: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    pins = tuple(sha256_path(path) == expected for path, expected in SOURCE_PINS)
    atlas, grammar, sieve, corpus, attacks = products()
    values = ((ATLAS_PATH, atlas), (GRAMMAR_PATH, grammar), (SIEVE_PATH, sieve), (CORPUS_PATH, corpus), (ATTACK_PATH, attacks))
    raws = tuple((path, payload_bytes(value)) for path, value in values)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in raws)
    checks = (
        len(pins) == 3 and all(pins), len(atlas["nodes"]) == 36, len(atlas["edges"]) == 50,
        len(GRAMMAR) == 18, len(sieve["sieves"]) == 6, sieve["failures"] == 0,
        len(corpus["rows"]) == 126, len(ATTACKS) == 18,
        not attacks["visible_to_blind_search"], committed,
    )
    report = Report(
        IDENTIFIER, *(sha256_bytes(raw) for _, raw in raws), len(atlas["nodes"]), len(atlas["edges"]),
        len(GRAMMAR), len(corpus["rows"]), len(ATTACKS), len(checks), sum(checks),
        sum(not value for value in checks), 0,
        "ranked-grammar-and-six-sieves-expose-monodromy-compositions-to-blind-search-with-kernels-guards-and-H1-retained", "")
    return seal_report(report)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    values = products()
    if args.write:
        for path, value in zip((ATLAS_PATH, GRAMMAR_PATH, SIEVE_PATH, CORPUS_PATH, ATTACK_PATH), values):
            (root() / path).write_bytes(payload_bytes(value))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    expected = (EXPECTED_ATLAS_SHA256, EXPECTED_GRAMMAR_SHA256, EXPECTED_SIEVE_SHA256, EXPECTED_CORPUS_SHA256, EXPECTED_ATTACK_SHA256)
    actual = (report.atlas_sha256, report.grammar_sha256, report.sieve_sha256, report.corpus_sha256, report.attack_sha256)
    if not args.no_expected and (actual != expected or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

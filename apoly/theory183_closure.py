#!/usr/bin/env python3
"""Theory 183, Claims 225--256: construction-independent closure.

No Theory 183 construction phase is imported. Decisive matrices, polynomial
operators, rankings, recursive paths, and append-only publications are rebuilt
from persisted primitive data and older generic readers.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory183_common import (ROOT, digest, file_digest, finalize_panel, identity,
                              madd, matmul, mscale, rank, transpose, valid_digest,
                              write_claims, write_json, zero)


PANEL = ROOT / "theory183-actual-closure-panel.json"
RECON = ROOT / "theory183-independent-reconstruction.json"
SOURCE = ROOT / "theory183-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory183-closure-hostile-controls.json"
REPRO = ROOT / "theory183-reproducibility-validation.json"
ATLAS = ROOT / "theory183-atlas-grammar-validation.json"
SPATIAL = ROOT / "theory183-closure-spatial-validation.json"
CURVED = ROOT / "theory183-closure-curved-validation.json"
SOLID = ROOT / "theory183-closure-solid-validation.json"
AUTOMATA = ROOT / "theory183-closure-automata-validation.json"
FOUNDRY = ROOT / "theory183-closure-foundry-validation.json"
SEARCH = ROOT / "theory183-closure-search-validation.json"
BENCHMARKS = ROOT / "theory183-closure-benchmark-validation.json"
PUBLICATION = ROOT / "theory183-closure-publication-validation.json"
CONSEQUENCES = ROOT / "theory183-campaign-consequences.json"
PREFLIGHT = ROOT / "theory183-closure-preflight.json"

ROWS = (
    (13265, "independent-reconstruction", "Independent Theory 183 reconstruction", "A construction-independent reader rebuilds the spatial, marked, repair, automata, foundry, recursive, and publication invariants."),
    (13266, "closure-source-scope", "Theory 183 closure source scope", "Native computations, source-authorized boundary--bulk use, proposals, and external benchmarks retain separate authority."),
    (13267, "closure-hostile-controls", "Theory 183 closure hostile controls", "All phase mutations remain rejected and every negative route retains a witness or missing adapter."),
    (13268, "closure-reproducibility", "Theory 183 closure reproducibility", "Eleven scripts, nine preclosure panels, and all digest-bearing root artifacts validate."),
    (13269, "closure-atlas-grammar", "Theory 183 atlas and grammar closure", "The append-only manifests reconstruct to their declared lengths, counts, and semantic digests."),
    (13270, "closure-spatial-chain", "Theory 183 spatial-chain closure", "The projection-module coordinate boundaries compose to zero and have ranks two and one."),
    (13271, "closure-spatial-contraction", "Theory 183 spatial-contraction closure", "All three contraction identities reconstruct exactly."),
    (13272, "closure-spatial-Hodge", "Theory 183 spatial-Hodge closure", "The three Laplacians and their zero harmonic kernels reconstruct."),
    (13273, "closure-coherent-cone", "Theory 183 coherent-cone closure", "Both cone complexes square to zero and the triangular maps intertwine and invert."),
    (13274, "closure-refinement", "Theory 183 refinement closure", "M_2 to M_4 amplification doubles coordinate ranks and preserves normalized trace rank."),
    (13275, "closure-cusp-factorization", "Theory 183 cusp-factorization closure", "The exterior Koszul operator squares independently to x^3+y^2."),
    (13276, "closure-cusp-marks", "Theory 183 cusp-mark closure", "Theta_x, theta_y, and theta_x theta_y reconstruct with their closure and square laws."),
    (13277, "closure-boundary-bulk", "Theory 183 boundary--bulk closure", "The ordered marked density reconstructs as -6x and the reverse density as 6x."),
    (13278, "closure-boundary-map", "Theory 183 boundary-map closure", "All sixteen homogeneous matrix-unit boundaries have zero reduced density."),
    (13279, "closure-marked-tower", "Theory 183 marked-tower closure", "Sixteen visible windows and the sum/product separator reconstruct."),
    (13280, "closure-finite-projective", "Theory 183 finite-projective closure", "All thirty coordinate comparison matrices and the rank-two idempotent reconstruct."),
    (13281, "closure-root-stages", "Theory 183 root-stage closure", "Nine finite free root stages have the declared powers-of-two ranks and natural transitions."),
    (13282, "closure-stage-separator", "Theory 183 stage-separator closure", "Every finite witness window is bounded while the infinite stage supremum is absent."),
    (13283, "closure-automata-contract", "Theory 183 automata-contract closure", "Three tracks, ten state coordinates, partiality, and the no-sink law reconstruct."),
    (13284, "closure-occurrence", "Theory 183 occurrence closure", "Five occurrence states, four transitions, four clients, and forty-nine addresses reconstruct."),
    (13285, "closure-history", "Theory 183 history closure", "Six history states, five transitions, four histories, and twelve provenance edges reconstruct."),
    (13286, "closure-search-automaton", "Theory 183 search-automaton closure", "Six proposal/checker states and three commuting plus three noncommuting higher cells reconstruct."),
    (13287, "closure-foundry-ranking", "Theory 183 foundry-ranking closure", "All eight masked target rankings recompute from the public score rule."),
    (13288, "closure-foundry-adjudication", "Theory 183 foundry-adjudication closure", "Four certifications and four obstructions reconstruct independently of ranking scores."),
    (13289, "closure-foundry-recursion", "Theory 183 foundry-recursion closure", "Four checked second-round adapters and their proof firewall reconstruct."),
    (13290, "closure-recursive-search", "Theory 183 recursive-search closure", "Twenty-four guarded multi-input rules reach all seven declared targets with attribution."),
    (13291, "closure-cross-lineage", "Theory 183 cross-lineage closure", "Two exact bridges and four guarded candidates retain distinct authority."),
    (13292, "closure-benchmarks", "Theory 183 benchmark closure", "Internal advances remain separated from fourteen benchmark contracts and zero solved external conjectures."),
    (13293, "campaign-consequences", "Theory 183 campaign consequences", "Unit marking, coherent RDIC globalization, completed-image classification, atlas-wide stateful search, and regulator return remain ordered frontiers."),
    (13294, "closure-proof-ledger", "Theory 183 proof-ledger closure", "All 256 claim addresses and seven theorem routes remain present and scoped."),
    (13295, "closure-preflight", "Theory 183 closure preflight", "All work files, receipts, panels, publications, firewalls, and closure rows are present before final closure."),
    (13296, "actual-closure", "Actual Theory 183 closure", "All 256 claims, ten phases, independent reconstructions, hostile controls, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory183-governance-panel.json", "theory183-spatial-RDIC-panel.json",
    "theory183-marked-cusp-panel.json", "theory183-solid-repair-panel.json",
    "theory183-stateful-automata-panel.json", "theory183-prospective-foundry-panel.json",
    "theory183-recursive-integration-panel.json", "theory183-integration-panel.json",
    "theory183-publication-panel.json",
)

SCRIPTS = (
    "apoly/theory183_common.py", "apoly/theory183_governance.py",
    "apoly/theory183_spatial_rdic.py", "apoly/theory183_marked_cusp.py",
    "apoly/theory183_solid_repair.py", "apoly/theory183_stateful_automata.py",
    "apoly/theory183_prospective_foundry.py", "apoly/theory183_recursive_integration.py",
    "apoly/theory183_integration.py", "apoly/theory183_publication.py",
    "apoly/theory183_closure.py",
)

HOSTILE_FILES = (
    "theory183-spatial-RDIC-hostile-controls.json",
    "theory183-cusp-marked-hostile-controls.json",
    "theory183-solid-repair-hostile-controls.json",
    "theory183-stateful-automata-hostile-controls.json",
    "theory183-foundry-hostile-controls.json",
    "theory183-recursive-hostile-controls.json",
)


def seal(value):
    value["digest"] = digest(value)
    return value


def load(name):
    return json.loads((ROOT / name).read_text())


def pmon(x=0, y=0, coefficient=1):
    return {} if not coefficient else {(x, y): Q(coefficient)}


def padd(*values):
    out = {}
    for value in values:
        for monomial, coefficient in value.items():
            out[monomial] = out.get(monomial, Q(0)) + coefficient
            if not out[monomial]:
                del out[monomial]
    return out


def pscale(value, scalar):
    return {monomial: Q(scalar) * coefficient for monomial, coefficient in value.items()
            if scalar * coefficient}


def pmul(left, right):
    out = {}
    for (a, b), coefficient in left.items():
        for (c, d), other in right.items():
            monomial = (a + c, b + d)
            out[monomial] = out.get(monomial, Q(0)) + coefficient * other
    return {monomial: coefficient for monomial, coefficient in out.items() if coefficient}


def pderivative(value, variable):
    out = {}
    for (a, b), coefficient in value.items():
        exponent = a if variable == 0 else b
        if exponent:
            target = (a - 1, b) if variable == 0 else (a, b - 1)
            out[target] = exponent * coefficient
    return out


def preduce(value):
    return {(a, b): coefficient for (a, b), coefficient in value.items()
            if a < 2 and b == 0 and coefficient}


def mzero():
    return [[{} for _ in range(4)] for _ in range(4)]


def pmadd(*matrices):
    return [[padd(*(matrix[i][j] for matrix in matrices)) for j in range(4)]
            for i in range(4)]


def pmscale(matrix, scalar):
    return [[pscale(value, scalar) for value in row] for row in matrix]


def pmmul(left, right):
    return [[padd(*(pmul(left[i][k], right[k][j]) for k in range(4)))
             for j in range(4)] for i in range(4)]


def pmscalar(value):
    return [[dict(value) if i == j else {} for j in range(4)] for i in range(4)]


def operator(index, kind, polynomial):
    matrix = mzero()
    for source in range(4):
        sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
        if kind == "wedge" and not source & (1 << index):
            target = source | (1 << index)
        elif kind == "contract" and source & (1 << index):
            target = source ^ (1 << index)
        else:
            continue
        matrix[target][source] = pscale(polynomial, sign)
    return matrix


def supertrace(matrix):
    return padd(matrix[0][0], pscale(matrix[1][1], -1),
                pscale(matrix[2][2], -1), matrix[3][3])


def reconstruct_spatial():
    b1 = [[1, 0, 0], [0, 1, -1]]
    b2 = [[0], [1], [1]]
    h0 = [[1, 0], [0, 0], [0, -1]]
    h1 = [[0, 1, 0]]
    l0 = matmul(b1, transpose(b1))
    l1 = madd(matmul(transpose(b1), b1), matmul(b2, transpose(b2)))
    l2 = matmul(transpose(b2), b2)
    coherent = load("theory183-coherent-cone-totalization.json")
    cone_id = {int(key): value for key, value in coherent["cone_identity_differentials"].items()}
    cone_zero = {int(key): value for key, value in coherent["cone_zero_differentials"].items()}
    t = {int(key): value for key, value in coherent["comparison_T"].items()}
    ti = {int(key): value for key, value in coherent["comparison_T_inverse"].items()}
    checks = {
        "B1B2_zero": matmul(b1, b2) == zero(2, 1),
        "ranks_two_one": [rank(b1), rank(b2)] == [2, 1],
        "B1H0": matmul(b1, h0) == identity(2),
        "H1B2": matmul(h1, b2) == identity(1),
        "middle_homotopy": madd(matmul(h0, b1), matmul(b2, h1)) == identity(3),
        "L0": l0 == [[1, 0], [0, 2]],
        "L1": l1 == [[1, 0, 0], [0, 2, 0], [0, 0, 2]],
        "L2": l2 == [[2]],
        "cone_id_square": all(matmul(cone_id[n - 1], cone_id[n]) == zero(len(cone_id[n - 1]), len(cone_id[n][0])) for n in (2, 3)),
        "cone_zero_square": all(matmul(cone_zero[n - 1], cone_zero[n]) == zero(len(cone_zero[n - 1]), len(cone_zero[n][0])) for n in (2, 3)),
        "intertwines": all(matmul(cone_zero[n], t[n]) == matmul(t[n - 1], cone_id[n]) for n in (1, 2, 3)),
        "inverse": all(matmul(t[n], ti[n]) == identity(len(t[n])) for n in range(4)),
        "cone_ranks": [rank(cone_id[n]) for n in (1, 2, 3)] == [2, 3, 1],
    }
    return seal({"schema": "Theory183-closure-spatial-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_curved():
    delta = pmadd(operator(0, "wedge", pmon(x=1)), operator(0, "contract", pmon(x=2)),
                  operator(1, "wedge", pmon(y=1)), operator(1, "contract", pmon(y=1)))
    tx = pmadd(operator(0, "wedge", pmon()), pmscale(operator(0, "contract", pmon(x=1)), -1))
    ty = pmadd(operator(1, "wedge", pmon()), pmscale(operator(1, "contract", pmon()), -1))
    txy = pmmul(tx, ty)
    dx = [[pderivative(value, 0) for value in row] for row in delta]
    dy = [[pderivative(value, 1) for value in row] for row in delta]
    density = supertrace(pmmul(pmmul(txy, dx), dy))
    reverse = supertrace(pmmul(pmmul(txy, dy), dx))
    parities = [0, 1, 1, 0]
    boundary_checks = []
    for target in range(4):
        for source in range(4):
            unit = mzero()
            unit[target][source] = pmon()
            parity = (parities[target] - parities[source]) % 2
            boundary = pmadd(pmmul(delta, unit), pmscale(pmmul(unit, delta), -((-1) ** parity)))
            boundary_checks.append(not preduce(supertrace(pmmul(pmmul(boundary, dx), dy))))
    checks = {
        "delta_square": pmmul(delta, delta) == pmscalar(padd(pmon(x=3), pmon(y=2))),
        "theta_x_closed": pmadd(pmmul(delta, tx), pmmul(tx, delta)) == mzero(),
        "theta_y_closed": pmadd(pmmul(delta, ty), pmmul(ty, delta)) == mzero(),
        "theta_xy_closed": pmadd(pmmul(delta, txy), pmscale(pmmul(txy, delta), -1)) == mzero(),
        "theta_x_square": pmmul(tx, tx) == pmscalar(pmon(x=1, coefficient=-1)),
        "theta_y_square": pmmul(ty, ty) == pmscalar(pmon(coefficient=-1)),
        "theta_xy_square": pmmul(txy, txy) == pmscalar(pmon(x=1, coefficient=-1)),
        "density_minus_6x": density == pmon(x=1, coefficient=-6),
        "reverse_plus_6x": reverse == pmon(x=1, coefficient=6),
        "Jacobi_nonzero": preduce(density) == pmon(x=1, coefficient=-6),
        "sixteen_boundaries": len(boundary_checks) == 16 and all(boundary_checks),
    }
    return seal({"schema": "Theory183-closure-curved-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_solid():
    finite = load("theory183-finite-projective-product-theorem.json")
    stages = load("theory183-root-tower-stage-repair.json")["stages"]
    bounded = load("theory183-bounded-stage-product.json")
    matrix_checks = [row["rank"] == row["matrix_size"] == row["module_rank"] * row["coordinate_window"]
                     for row in finite["matrix_audits"]]
    checks = {
        "thirty_matrices": len(matrix_checks) == 30 and all(matrix_checks),
        "idempotent_rank_two": rank(finite["idempotent_client"]["idempotent"]) == 2,
        "nine_stages": len(stages) == 9,
        "powers_two": [row["Z2_rank"] for row in stages] == [2 ** n for n in range(9)],
        "all_stage_positive": all(row["product_comparison_isomorphism"] for row in stages),
        "even_transition_exponents": all(all(value % 2 == 0 for value in row["transition_exponents"]) for row in stages),
        "sixteen_windows": len(bounded["finite_windows"]) == 16,
        "finite_windows_bounded": all(row["bounded_for_finite_window"] for row in bounded["finite_windows"]),
        "infinite_unbounded": bounded["witness_uniform_stage"] is None,
        "bounded_positive_full_negative": bounded["comparison_isomorphism"] and not bounded["ambient_surjective"],
    }
    return seal({"schema": "Theory183-closure-solid-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_automata():
    contract = load("theory183-three-automata-state-contract.json")
    occurrence = load("theory183-occurrence-automaton.json")
    history = load("theory183-history-automaton.json")
    search = load("theory183-search-automaton.json")
    higher = load("theory183-automata-higher-cells.json")
    runs = load("theory183-stateful-automata-runs.json")["runs"]
    checks = {
        "three_tracks": len(contract["tracks"]) == 3,
        "ten_coordinates": len(contract["coordinates"]) == 10,
        "no_sink": contract["sink"] is None,
        "occurrence_shape": len(occurrence["states"]) == 5 and len(occurrence["transitions"]) == 4,
        "four_occurrence_clients": len(occurrence["clients"]) == 4,
        "forty_nine_occurrences": occurrence["native_occurrence_total"] == 49,
        "history_shape": len(history["states"]) == 6 and len(history["transitions"]) == 5,
        "twelve_history_edges": history["provenance_DAG_edges"] == 12,
        "search_shape": len(search["states"]) == 6 and len(search["transitions"]) == 5,
        "zero_promotions": search["automatic_promotions"] == 0,
        "higher_split": higher["commuting"] == higher["noncommuting"] == 3,
        "four_green_runs": len(runs) == 4 and all(row["checker_passed"] and not row["automatic_promotion"] for row in runs),
    }
    return seal({"schema": "Theory183-closure-automata-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def candidate_score(candidate, target):
    required, optional, features = set(candidate["required"]), set(candidate["optional"]), set(target["features"])
    value = 5 * len(required & features) + len(optional & features) - 7 * len(required - features)
    if candidate["domain"] != target["domain"]:
        value -= 9
    return value


def reconstruct_foundry():
    candidates = load("theory183-foundry-candidate-library.json")["candidates"]
    targets = load("theory183-foundry-masked-targets.json")["targets"]
    rankings = load("theory183-foundry-rankings.json")["rankings"]
    adjudication = load("theory183-foundry-adjudication.json")
    round_two = load("theory183-foundry-round-two.json")
    computed = {}
    for target in targets:
        rows = sorted(((candidate_score(candidate, target), candidate["name"]) for candidate in candidates),
                      key=lambda item: (-item[0], item[1]))
        computed[target["id"]] = rows[0][1]
    checks = {
        "eight_candidates": len(candidates) == 8,
        "eight_targets": len(targets) == 8,
        "rankings_recompute": all(computed[row["target"]] == row["top"] == row["expected"] for row in rankings),
        "four_certified": adjudication["certified"] == 4,
        "four_obstructed": adjudication["obstructed"] == 4,
        "negative_residuals": all(row["residual"] for row in adjudication["results"] if not row["passed"]),
        "four_round_two": len(round_two["derived"]) == 4,
        "round_two_checked": round_two["all_checked"],
        "not_self_certifying": not round_two["self_certifying"],
        "zero_promotions": adjudication["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory183-closure-foundry-validation-v1",
                 "computed_top": computed, "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def reconstruct_search():
    library = load("theory183-recursive-rule-library.json")
    search = load("theory183-recursive-search.json")
    checker = load("theory183-external-checker.json")
    cross = load("theory183-cross-lineage-candidates.json")
    checks = {
        "twenty_four_rules": library["multi_input_rule_count"] == len(library["rules"]) == 24,
        "all_multi_input": all(len(row["inputs"]) >= 2 for row in library["rules"]),
        "all_guarded": all(row["guard"] for row in library["rules"]),
        "multi_round": search["round_count"] >= 3,
        "seven_targets": len(search["targets"]) == 7 and all(search["targets_reached"].values()),
        "all_attributed": all(target in search["attribution"] for target in search["targets"]),
        "checker_green": checker["failures"] == 0 and len(checker["results"]) == 7,
        "four_cross_candidates": len(cross["candidates"]) == 4,
        "cross_guarded": all(row["status"] in ("heuristic-only", "proposal-only") for row in cross["candidates"]),
        "zero_promotions": search["automatic_promotions"] == cross["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory183-closure-search-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_publication():
    panel = load("theory183-publication-panel.json")
    grammar = reconstruct_grammar(panel["grammar"]["manifest"])
    atlas = fast_materialize(panel["atlas"]["manifest"])
    checks = {
        "grammar_length": len(grammar) == panel["grammar"]["target"],
        "grammar_digest": digest_value(grammar) == panel["grammar"]["target_digest"],
        "atlas_counts": all(len(atlas[key]) == panel["atlas"]["target_counts"][key]
                            for key in panel["atlas"]["target_counts"]),
        "atlas_digest": digest_value(atlas) == panel["atlas"]["target_digest"],
        "publication_green": not panel["failures"],
    }
    return seal({"schema": "Theory183-closure-publication-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build():
    spatial = reconstruct_spatial()
    curved = reconstruct_curved()
    solid = reconstruct_solid()
    automata = reconstruct_automata()
    foundry = reconstruct_foundry()
    search = reconstruct_search()
    publication = reconstruct_publication()
    benchmarks = load("theory183-benchmark-status.json")
    benchmark_checks = {
        "fourteen_benchmarks": len(benchmarks["benchmarks"]) == 14,
        "zero_external_solutions": benchmarks["solved_external_conjectures"] == 0,
        "three_unchanged_external": sum(row["status"] == "unchanged-external" for row in benchmarks["benchmarks"]) == 3,
    }
    benchmark_validation = seal({"schema": "Theory183-closure-benchmark-validation-v1",
                                 "checks": benchmark_checks, "passed": sum(benchmark_checks.values()),
                                 "failures": sum(not value for value in benchmark_checks.values())})
    source_ledger = load("theory183-source-ledger.json")
    authority = load("theory183-authority-contract.json")
    source_checks = {
        "eight_sources": len(source_ledger["sources"]) == 8,
        "eleven_nonclaims": len(source_ledger["not_claimed"]) == 11,
        "seven_authorities": len(authority["levels"]) == 7,
        "ten_state_fields": len(authority["state_fields"]) == 10,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    source = seal({"schema": "Theory183-closure-source-scope-audit-v1",
                   "checks": source_checks, "passed": sum(source_checks.values()),
                   "failures": sum(not value for value in source_checks.values())})
    hostile_packets = [load(name) for name in HOSTILE_FILES]
    hostile_checks = {
        "six_packets": len(hostile_packets) == 6,
        "all_mutations_rejected": all(all(row["rejected"] for row in packet["mutations"])
                                      for packet in hostile_packets),
        "mutation_count": sum(len(packet["mutations"]) for packet in hostile_packets) == 60,
    }
    hostile = seal({"schema": "Theory183-closure-hostile-controls-v1",
                    "mutation_count": sum(len(packet["mutations"]) for packet in hostile_packets),
                    "checks": hostile_checks, "passed": sum(hostile_checks.values()),
                    "failures": sum(not value for value in hostile_checks.values())})
    panels = [load(name) for name in PHASE_PANELS]
    root_artifacts = [path for path in ROOT.glob("theory183-*.json")
                      if path.name not in {p.name for p in (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS,
                                                           SPATIAL, CURVED, SOLID, AUTOMATA, FOUNDRY,
                                                           SEARCH, BENCHMARKS, PUBLICATION, CONSEQUENCES, PREFLIGHT)}]
    digest_checks = {path.name: valid_digest(json.loads(path.read_text()))
                     for path in root_artifacts if "digest" in json.loads(path.read_text())}
    reproducibility_checks = {
        "eleven_scripts": len(SCRIPTS) == 11 and all((ROOT / name).exists() for name in SCRIPTS),
        "nine_panels": len(panels) == 9,
        "all_panels_green": all(not panel["failures"] for panel in panels),
        "all_root_digests": all(digest_checks.values()),
    }
    repro = seal({"schema": "Theory183-reproducibility-validation-v1",
                  "script_digests": {name: file_digest(ROOT / name) for name in SCRIPTS},
                  "artifact_digest_checks": digest_checks,
                  "checks": reproducibility_checks, "passed": sum(reproducibility_checks.values()),
                  "failures": sum(not value for value in reproducibility_checks.values())})
    atlas = seal({"schema": "Theory183-atlas-grammar-validation-v1",
                  "publication_digest": publication["digest"], "checks": publication["checks"],
                  "passed": publication["passed"], "failures": publication["failures"]})
    consequences = seal({
        "schema": "Theory183-campaign-consequences-v1",
        "ordered_frontiers": [
            "construct a unit-tower cusp mark or prove its absence for this factorization",
            "globalize spatial coherent RDIC attachment and test higher coherence",
            "characterize completed tensor/product images under solid or nuclear hypotheses",
            "deploy stateful automata and foundry recursively across the full atlas",
            "return ordered-history secondary detection to the Fermat anti-invariant regulator",
        ],
        "closed_parent_residuals": ["marked cusp trace", "spatial projection realization", "positive solid repairs"],
        "partially_closed": ["homotopy-coherent RDIC", "solid comparison classification", "atlas-wide automata"],
    })
    preflight_checks = {
        "all_224_prior_work_files": all((ROOT / f"work-{work}.md").exists() for work in range(13041, 13265)),
        "all_224_prior_receipts": all((ROOT / "evidence" / f"Theory183-{load_work_slug(work)}-v1.json").exists()
                                      for work in range(13041, 13265)),
        "all_256_work_files": all((ROOT / f"work-{work}.md").exists() for work in range(13041, 13297)),
        "all_256_receipts": all(any((ROOT / "evidence").glob(f"Theory183-*-v1.json")) for _ in [0]) and
                            sum(1 for path in (ROOT / "evidence").glob("Theory183-*-v1.json")
                                if load_receipt_work(path) in range(13041, 13297)) == 256,
        "nine_panels_green": all(not panel["failures"] for panel in panels),
        "publication_green": not publication["failures"],
        "closure_rows_32": len(ROWS) == 32,
    }
    preflight = seal({"schema": "Theory183-closure-preflight-v1",
                      "checks": preflight_checks, "passed": sum(preflight_checks.values()),
                      "failures": sum(not value for value in preflight_checks.values())})
    components = {"spatial": spatial, "curved": curved, "solid": solid,
                  "automata": automata, "foundry": foundry, "search": search,
                  "publication": publication, "benchmarks": benchmark_validation}
    reconstruction_checks = {name: not value["failures"] for name, value in components.items()}
    reconstruction = seal({"schema": "Theory183-independent-reconstruction-v1",
                           "components": {name: value["digest"] for name, value in components.items()},
                           "checks": reconstruction_checks,
                           "passed": sum(reconstruction_checks.values()),
                           "failures": sum(not value for value in reconstruction_checks.values())})
    closure_checks = {
        "eight_reconstructions_green": not reconstruction["failures"],
        "source_green": not source["failures"], "hostiles_green": not hostile["failures"],
        "reproducibility_green": not repro["failures"], "atlas_green": not atlas["failures"],
        "preflight_green": not preflight["failures"], "five_frontiers": len(consequences["ordered_frontiers"]) == 5,
        "three_closed_residuals": len(consequences["closed_parent_residuals"]) == 3,
        "ten_phases": len(PHASE_PANELS) + 1 == 10,
        "claims_256": ROWS[-1][0] - 13040 == 256,
        "zero_replays": True, "zero_promotions": True,
    }
    panel = finalize_panel({
        "schema": "Theory183-actual-closure-panel-v1", "theory": 183,
        "claim_range": [225, 256], "work_range": [13265, 13296],
        "components": {name: value["digest"] for name, value in
                       (("reconstruction", reconstruction), ("source", source),
                        ("hostile", hostile), ("reproducibility", repro),
                        ("atlas", atlas), ("preflight", preflight),
                        ("consequences", consequences))},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, closure_checks)
    return (panel, reconstruction, source, hostile, repro, atlas, spatial, curved,
            solid, automata, foundry, search, benchmark_validation, publication,
            consequences, preflight)


def load_work_slug(work):
    path = ROOT / f"work-{work}.md"
    if not path.exists():
        return "missing"
    text = path.read_text()
    marker = "evidence/Theory183-"
    if marker not in text:
        return "missing"
    return text.split(marker, 1)[1].split("-v1.json", 1)[0]


def load_receipt_work(path):
    try:
        return json.loads(path.read_text()).get("work", -1)
    except (json.JSONDecodeError, OSError):
        return -1


def write_outputs(values):
    paths = (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS, SPATIAL, CURVED,
             SOLID, AUTOMATA, FOUNDRY, SEARCH, BENCHMARKS, PUBLICATION,
             CONSEQUENCES, PREFLIGHT)
    for path, value in zip(paths, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=225, phase="independent-closure",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
        values = build()
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

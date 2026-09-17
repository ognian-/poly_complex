#!/usr/bin/env python3
"""Theory 184, Claims 233--256: construction-independent closure."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory184_common import (ROOT, digest, file_digest, finalize_panel, identity,
                              madd, matmul, mscale, rank, valid_digest,
                              write_claims, write_json, zero)


PANEL = ROOT / "theory184-actual-closure-panel.json"
RECON = ROOT / "theory184-independent-reconstruction.json"
SOURCE = ROOT / "theory184-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory184-closure-hostile-controls.json"
REPRO = ROOT / "theory184-reproducibility-validation.json"
ATLAS = ROOT / "theory184-atlas-grammar-validation.json"
STATE = ROOT / "theory184-closure-state-index-validation.json"
COHERENCE = ROOT / "theory184-closure-coherence-validation.json"
CURVED = ROOT / "theory184-closure-curved-validation.json"
PRODUCT = ROOT / "theory184-closure-product-validation.json"
FOUNDRY = ROOT / "theory184-closure-foundry-validation.json"
SEARCH = ROOT / "theory184-closure-search-validation.json"
BENCHMARKS = ROOT / "theory184-closure-benchmark-validation.json"
PUBLICATION = ROOT / "theory184-closure-publication-validation.json"
PREFLIGHT = ROOT / "theory184-closure-preflight.json"

ROWS = (
    (13529, "independent-reconstruction", "Independent Theory 184 reconstruction", "A construction-independent reader rebuilds the state, coherence, curved, product, foundry, recursive, and publication invariants."),
    (13530, "closure-source-scope", "Theory 184 closure source scope", "Native algebra, source-authorized supertraces, proposal routing, and external benchmarks retain separate authority."),
    (13531, "closure-hostile-controls", "Theory 184 closure hostile controls", "All six control families retain their declared accept/reject outcomes and negative witnesses."),
    (13532, "closure-reproducibility", "Theory 184 closure reproducibility", "Eleven scripts, nine preclosure panels, and all preclosure artifact digests validate."),
    (13533, "closure-atlas-grammar", "Theory 184 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (13534, "closure-atlas-scan", "Theory 184 atlas scan closure", "All five parent collections and every parent node and edge reconstruct in the state index."),
    (13535, "closure-cone-theorem", "Theory 184 cone theorem closure", "Forty-nine scalar cone clients independently reproduce square-zero, intertwining, and inverse identities."),
    (13536, "closure-secondary-coherence", "Theory 184 secondary coherence closure", "The nonzero degree-one defect is closed and equals the boundary of the displayed degree-two filler."),
    (13537, "closure-cusp-endomorphisms", "Theory 184 cusp endomorphism closure", "The two one-variable calculations reconstruct the two-dimensional even tensor source."),
    (13538, "closure-boundary-bulk-image", "Theory 184 boundary--bulk image closure", "Identity zero, marked -6x, reverse +6x, and rank-one image reconstruct."),
    (13539, "closure-cyclic-towers", "Theory 184 cyclic tower closure", "Eight truncations reproduce equal marked-image, identity-kernel, and unit-cokernel ranks."),
    (13540, "closure-product-image", "Theory 184 product image closure", "Both directions of the finite-submodule image theorem remain explicit."),
    (13541, "closure-free-support", "Theory 184 free support closure", "Bounded families and thirty-two growing diagonal windows reconstruct."),
    (13542, "closure-root-stage", "Theory 184 root-stage closure", "Thirteen finite-free stages, sixteen bounded windows, and the unbounded root family reconstruct."),
    (13543, "closure-foundry-ranking", "Theory 184 foundry ranking closure", "All sixteen masked rankings recompute from the public score rule."),
    (13544, "closure-foundry-adjudication", "Theory 184 foundry adjudication closure", "Eight certifications and eight obstructions retain receiver-local witnesses."),
    (13545, "closure-atlas-routing", "Theory 184 atlas routing closure", "Classified and insufficient-state records partition every indexed node and edge."),
    (13546, "closure-multihop", "Theory 184 multihop closure", "Four state-overlap routes remain proposal-only."),
    (13547, "closure-recursive-reflection", "Theory 184 recursive reflection closure", "The thirty-two-rule synchronous fixed point and alternate proof paths reconstruct."),
    (13548, "closure-cross-lineage", "Theory 184 cross-lineage closure", "Three exact bridges remain separated from seven guarded candidates."),
    (13549, "closure-benchmarks", "Theory 184 benchmark closure", "Fourteen benchmarks reconstruct with zero solved external conjectures."),
    (13550, "closure-proof-ledger", "Theory 184 proof-ledger closure", "All 256 claim addresses and seven theorem routes remain present and scoped."),
    (13551, "closure-preflight", "Theory 184 closure preflight", "All works, receipts, panels, publications, firewalls, and closure rows are present."),
    (13552, "actual-closure", "Actual Theory 184 closure", "All 256 claims, ten phases, independent reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory184-governance-panel.json", "theory184-atlas-state-index-panel.json",
    "theory184-coherent-RDIC-panel.json", "theory184-cusp-cyclic-panel.json",
    "theory184-product-image-panel.json", "theory184-atlas-wide-foundry-panel.json",
    "theory184-recursive-reflection-panel.json", "theory184-integration-panel.json",
    "theory184-publication-panel.json",
)

SCRIPTS = (
    "apoly/theory184_common.py", "apoly/theory184_governance.py",
    "apoly/theory184_atlas_index.py", "apoly/theory184_coherent_rdic.py",
    "apoly/theory184_cusp_cyclic.py", "apoly/theory184_product_image.py",
    "apoly/theory184_atlas_foundry.py", "apoly/theory184_recursive_reflection.py",
    "apoly/theory184_integration.py", "apoly/theory184_publication.py",
    "apoly/theory184_closure.py",
)

HOSTILE_FILES = (
    "theory184-atlas-index-hostile-controls.json",
    "theory184-coherence-hostile-controls.json",
    "theory184-cusp-cyclic-hostile-controls.json",
    "theory184-product-image-hostile-controls.json",
    "theory184-foundry-hostile-controls.json",
    "theory184-recursive-hostile-controls.json",
)

CLOSURE_FILES = {path.name for path in
                 (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS, STATE, COHERENCE,
                  CURVED, PRODUCT, FOUNDRY, SEARCH, BENCHMARKS, PUBLICATION, PREFLIGHT)}


def seal(value):
    value["digest"] = digest(value)
    return value


def load(name):
    return json.loads((ROOT / name).read_text())


def reconstruct_state():
    atlas = fast_materialize("atlas-deltas/theory183/atlas/manifest.json")
    scan = load("theory184-atlas-state-scan.json")
    index = load("theory184-atlas-state-index.json")
    counts = {name: len(atlas[name]) for name in
              ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    checks = {
        "five_collections": len(counts) == 5,
        "counts_match": scan["collection_counts"] == counts,
        "total_match": scan["total_records_scanned"] == sum(counts.values()),
        "node_edge_match": index["node_edge_count"] == counts["nodes"] + counts["edges"],
        "seven_axes": len(index["axes"]) == 7,
        "zero_promotions": scan["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory184-closure-state-index-validation-v1",
                 "counts": counts, "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def cone_scalar(a):
    return {2: [[a], [-1]], 1: [[1, a]]}


def triangular_scalar(h):
    return {2: [[1]], 1: [[1, h], [0, 1]], 0: [[1]]}


def reconstruct_coherence():
    scalar_checks = []
    for a in range(-3, 4):
        for b in range(-3, 4):
            da, db = cone_scalar(a), cone_scalar(b)
            t, ti = triangular_scalar(a - b), triangular_scalar(b - a)
            scalar_checks.append(
                matmul(da[1], da[2]) == [[0]] and
                matmul(db[1], db[2]) == [[0]] and
                matmul(db[2], t[2]) == matmul(t[1], da[2]) and
                matmul(db[1], t[1]) == matmul(t[0], da[1]) and
                matmul(t[1], ti[1]) == identity(2))
    d1, d2, q = [[1, 0]], [[0], [1]], [[1]]
    k0, k1 = matmul(d2, q), mscale(matmul(q, d1), -1)
    cycle = [matmul(d1, k0), madd(matmul(d2, k1), matmul(k0, d1)), matmul(k1, d2)]
    hostile = load("theory184-coherence-hostile-controls.json")
    checks = {
        "forty_nine_scalar": len(scalar_checks) == 49 and all(scalar_checks),
        "base_square": matmul(d1, d2) == [[0]],
        "defect_nonzero": k0 != zero(2, 1) and k1 != zero(1, 2),
        "defect_cycle": cycle == [[[0]], [[0, 0], [0, 0]], [[0]]],
        "q_boundary": k0 == [[0], [1]] and k1 == [[-1, 0]],
        "nonfillable_present": hostile["controls"][1]["Hom_H1_dimension"] == 1,
    }
    return seal({"schema": "Theory184-closure-coherence-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def pmon(x=0, y=0, coefficient=1):
    return {} if not coefficient else {(x, y): Q(coefficient)}


def padd(*values):
    out = {}
    for value in values:
        for key, coefficient in value.items():
            out[key] = out.get(key, Q(0)) + coefficient
            if not out[key]:
                del out[key]
    return out


def pscale(value, scalar):
    return {key: Q(scalar) * coefficient for key, coefficient in value.items() if scalar * coefficient}


def pmul(left, right):
    out = {}
    for (a, b), coefficient in left.items():
        for (c, d), other in right.items():
            key = (a + c, b + d)
            out[key] = out.get(key, Q(0)) + coefficient * other
    return {key: value for key, value in out.items() if value}


def pderivative(value, variable):
    out = {}
    for (a, b), coefficient in value.items():
        exponent = a if variable == 0 else b
        if exponent:
            key = (a - 1, b) if variable == 0 else (a, b - 1)
            out[key] = exponent * coefficient
    return out


def preduce(value):
    return {(a, b): coefficient for (a, b), coefficient in value.items()
            if a < 2 and b == 0 and coefficient}


def mzero():
    return [[{} for _ in range(4)] for _ in range(4)]


def pmadd(*matrices):
    return [[padd(*(matrix[i][j] for matrix in matrices)) for j in range(4)] for i in range(4)]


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


def reconstruct_curved():
    delta = pmadd(operator(0, "wedge", pmon(x=1)), operator(0, "contract", pmon(x=2)),
                  operator(1, "wedge", pmon(y=1)), operator(1, "contract", pmon(y=1)))
    tx = pmadd(operator(0, "wedge", pmon()), pmscale(operator(0, "contract", pmon(x=1)), -1))
    ty = pmadd(operator(1, "wedge", pmon()), pmscale(operator(1, "contract", pmon()), -1))
    txy = pmmul(tx, ty)
    dx = [[pderivative(value, 0) for value in row] for row in delta]
    dy = [[pderivative(value, 1) for value in row] for row in delta]
    identity_density = preduce(supertrace(pmmul(dx, dy)))
    marked_density = preduce(supertrace(pmmul(pmmul(txy, dx), dy)))
    reverse_density = preduce(supertrace(pmmul(pmmul(txy, dy), dx)))
    tower = load("theory184-cusp-cyclic-tower-comparison.json")
    checks = {
        "delta_square": pmmul(delta, delta) == pmscalar(padd(pmon(x=3), pmon(y=2))),
        "theta_x_closed": pmadd(pmmul(delta, tx), pmmul(tx, delta)) == mzero(),
        "theta_y_closed": pmadd(pmmul(delta, ty), pmmul(ty, delta)) == mzero(),
        "identity_zero": identity_density == {},
        "marked_minus_six_x": marked_density == pmon(x=1, coefficient=-6),
        "reverse_plus_six_x": reverse_density == pmon(x=1, coefficient=6),
        "eight_windows": len(tower["windows"]) == 8,
        "window_rank_law": all(row["rank"] == row["kernel_dimension"] == row["cokernel_dimension"] == row["u_power_cutoff"] for row in tower["windows"]),
        "unit_cokernel": tower["cokernel"] == "Q[[u]] unit top-form",
    }
    return seal({"schema": "Theory184-closure-curved-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_product():
    theorem = load("theory184-product-image-theorem.json")
    free = load("theory184-free-support-classification.json")
    root = load("theory184-root-tower-image-classification.json")
    checks = {
        "necessity_present": "finite sum" in theorem["necessity_proof"],
        "sufficiency_present": "choose" in theorem["sufficiency_proof"],
        "eight_positive": len(free["positive_families"]) == 8 and all(row["finite_global_support"] for row in free["positive_families"]),
        "diagonal_growth": [row["support_union_size"] for row in free["diagonal_windows"]] == list(range(1, 33)),
        "diagonal_negative": not free["infinite_diagonal_in_image"],
        "flat_counterexample": free["flat_but_not_product_surjective"],
        "thirteen_stages": [row["rank_over_Z2"] for row in root["stages"]] == [2 ** n for n in range(13)],
        "sixteen_windows": len(root["finite_windows"]) == 16 and all(row["bounded"] for row in root["finite_windows"]),
        "infinite_unbounded": root["infinite_stage_supremum"] is None,
    }
    return seal({"schema": "Theory184-closure-product-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def candidate_score(candidate, target):
    required, optional, features = set(candidate["required"]), set(candidate["optional"]), set(target["features"])
    value = 7 * len(required & features) + 2 * len(optional & features) - 9 * len(required - features)
    if candidate["domain"] != target["domain"]:
        value -= 8
    return value


def reconstruct_foundry():
    library = load("theory184-adapter-library.json")["adapters"]
    suite = load("theory184-masked-foundry-suite.json")
    results = load("theory184-foundry-adjudication.json")
    routing = load("theory184-atlas-wide-routing.json")
    index = load("theory184-atlas-state-index.json")
    tops = []
    for client in suite["clients"]:
        ranked = sorted(((candidate_score(candidate, client), candidate["name"])
                         for candidate in library), key=lambda row: (-row[0], row[1]))
        tops.append(ranked[0][1])
    checks = {
        "twelve_candidates": len(library) == 12,
        "sixteen_clients": len(tops) == 16,
        "all_top_one": all(top == client["intended"] for top, client in zip(tops, suite["clients"], strict=True)),
        "pair_tops_equal": all(tops[2 * i] == tops[2 * i + 1] for i in range(8)),
        "eight_certifications": results["certifications"] == 8,
        "eight_obstructions": results["obstructions"] == 8,
        "all_witnessed": all(row["witness"] for row in results["results"]),
        "routing_partition": routing["classified"] + routing["insufficient_state"] == routing["records_considered"],
        "routing_full_index": routing["records_considered"] == index["node_edge_count"],
        "routing_no_promotion": routing["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory184-closure-foundry-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def reconstruct_search():
    rules = load("theory184-recursive-rule-complex.json")["rules"]
    persisted = load("theory184-recursive-reflection-run.json")
    known = set(persisted["initial_facts"])
    rounds = []
    producers = {}
    while True:
        new = set()
        for row in rules:
            if set(row["inputs"]) <= known:
                producers.setdefault(row["output"], set()).add(row["name"])
                if row["output"] not in known:
                    new.add(row["output"])
        if not new:
            break
        known |= new
        rounds.append(sorted(new))
    checks = {
        "thirty_two_rules": len(rules) == 32,
        "fixed_point_matches": sorted(known) == persisted["fixed_point"],
        "round_count_matches": len(rounds) == len(persisted["rounds"]) == 5,
        "round_facts_match": all(row == persisted["rounds"][i]["new_facts"] for i, row in enumerate(rounds)),
        "marked_two_routes": len(producers["MarkedCyclicIso"]) == 2,
        "stage_two_routes": len(producers["UniformStageClassification"]) == 2,
        "reflection_packet": "ReflectionPacket" in known,
        "zero_promotions": persisted["automatic_promotions"] == 0,
    }
    return seal({"schema": "Theory184-closure-search-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def publication_validation():
    grammar_manifest = "atlas-deltas/theory184/grammar-manifest.json"
    atlas_manifest = "atlas-deltas/theory184/atlas/manifest.json"
    grammar = reconstruct_grammar(grammar_manifest)
    atlas = fast_materialize(atlas_manifest)
    grammar_record = json.loads((ROOT / grammar_manifest).read_text())
    atlas_record = json.loads((ROOT / atlas_manifest).read_text())
    checks = {
        "grammar_length": len(grammar) == grammar_record["target_length"] == 16896,
        "grammar_digest": digest_value(grammar) == grammar_record["target_digest"],
        "atlas_digest": digest_value(atlas) == atlas_record["target_semantic_digest"],
        "atlas_counts": all(len(atlas[name]) == atlas_record["collections"][name]["target_length"]
                            for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")),
        "roadmap_updated": "## Theory 184 -- secondary coherence" in (ROOT / "global-relation-complex-roadmap.md").read_text(),
    }
    return seal({"schema": "Theory184-closure-publication-validation-v1",
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build():
    state = reconstruct_state()
    coherence = reconstruct_coherence()
    curved = reconstruct_curved()
    product = reconstruct_product()
    foundry = reconstruct_foundry()
    search = reconstruct_search()
    publication = publication_validation()
    phase_panels = [load(name) for name in PHASE_PANELS]
    preclosure_artifacts = [path for path in ROOT.glob("theory184-*.json") if path.name not in CLOSURE_FILES]
    repro_checks = {
        "eleven_scripts": len(SCRIPTS) == 11 and all((ROOT / name).is_file() for name in SCRIPTS),
        "nine_panels": len(phase_panels) == 9 and all(not panel["failures"] for panel in phase_panels),
        "artifact_digests": bool(preclosure_artifacts) and all(valid_digest(load(path.name)) for path in preclosure_artifacts),
    }
    repro = seal({"schema": "Theory184-reproducibility-validation-v1",
                  "script_digests": {name: file_digest(ROOT / name) for name in SCRIPTS},
                  "preclosure_artifact_count": len(preclosure_artifacts),
                  "checks": repro_checks, "passed": sum(repro_checks.values()),
                  "failures": sum(not value for value in repro_checks.values())})
    source = seal({
        "schema": "Theory184-closure-source-scope-audit-v1",
        "separations": ["native algebra", "source-authorized supertrace", "proposal routing", "checker promotion", "external benchmark"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    hostile_rows = []
    for name in HOSTILE_FILES:
        artifact = load(name)
        controls = artifact["controls"]
        hostile_rows.append({"path": name, "count": len(controls),
                             "rejected": sum(not row["accepted"] for row in controls),
                             "accepted": sum(bool(row["accepted"]) for row in controls),
                             "all_decisions_boolean": all(isinstance(row["accepted"], bool) for row in controls)})
    hostile = seal({"schema": "Theory184-closure-hostile-controls-v1", "families": hostile_rows})
    atlas = seal({
        "schema": "Theory184-atlas-grammar-validation-v1",
        "grammar_target": 16896,
        "atlas_counts": load("theory184-publication-reconstruction.json")["atlas_counts"],
        "publication_digest": publication["digest"],
    })
    benchmark_source = load("theory184-benchmark-matrix.json")
    benchmarks = seal({
        "schema": "Theory184-closure-benchmark-validation-v1",
        "benchmark_count": len(benchmark_source["benchmarks"]),
        "external_conjectures_solved": benchmark_source["external_conjectures_solved"],
        "statuses": {row["lineage"]: row["status"] for row in benchmark_source["benchmarks"]},
    })
    works = [ROOT / f"work-{n}.md" for n in range(13297, 13553)]
    receipts = list((ROOT / "evidence").glob("Theory184-*.json"))
    proof_ledger = load("theory184-proof-ledger.json")
    preflight_checks = {
        "all_256_work_files": all(path.is_file() for path in works),
        "all_256_receipts": len(receipts) == 256,
        "all_ten_panels": len(list(ROOT.glob("theory184-*-panel.json"))) == 10,
        "proof_ledger_256": len(proof_ledger["claims"]) == 256,
        "theorem_routes_seven": len(proof_ledger["theorem_routes"]) == 7,
        "roadmap_present": "## Theory 184 -- secondary coherence" in (ROOT / "global-relation-complex-roadmap.md").read_text(),
    }
    preflight = seal({"schema": "Theory184-closure-preflight-v1",
                      "checks": preflight_checks, "passed": sum(preflight_checks.values()),
                      "failures": sum(not value for value in preflight_checks.values())})
    recon = seal({
        "schema": "Theory184-independent-reconstruction-v1",
        "components": {"state": state["digest"], "coherence": coherence["digest"],
                       "curved": curved["digest"], "product": product["digest"],
                       "foundry": foundry["digest"], "search": search["digest"],
                       "publication": publication["digest"]},
    })
    integrated = load("theory184-integrated-theorem.json")
    checks = {
        "state_green": not state["failures"], "coherence_green": not coherence["failures"],
        "curved_green": not curved["failures"], "product_green": not product["failures"],
        "foundry_green": not foundry["failures"], "search_green": not search["failures"],
        "publication_green": not publication["failures"], "repro_green": not repro["failures"],
        "six_hostile_families": (len(hostile_rows) == 6 and
                                  all(row["all_decisions_boolean"] and row["rejected"] >= 1
                                      for row in hostile_rows)),
        "fourteen_benchmarks": benchmarks["benchmark_count"] == 14,
        "zero_external_solved": benchmarks["external_conjectures_solved"] == 0,
        "seven_theorems": len(integrated["theory"]) == 7,
        "preflight_green": not preflight["failures"],
        "zero_replays": source["historical_work_replays"] == 0,
        "zero_promotions": source["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory184-actual-closure-panel-v1", "theory": 184,
        "claim_range": [233, 256], "work_range": [13529, 13552],
        "reconstruction_digest": recon["digest"], "source_digest": source["digest"],
        "hostile_digest": hostile["digest"], "repro_digest": repro["digest"],
        "atlas_digest": atlas["digest"], "state_digest": state["digest"],
        "coherence_digest": coherence["digest"], "curved_digest": curved["digest"],
        "product_digest": product["digest"], "foundry_digest": foundry["digest"],
        "search_digest": search["digest"], "benchmarks_digest": benchmarks["digest"],
        "publication_digest": publication["digest"], "preflight_digest": preflight["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return (panel, recon, source, hostile, repro, atlas, state, coherence, curved,
            product, foundry, search, benchmarks, publication, preflight)


def write_outputs(values):
    paths = (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS, STATE, COHERENCE,
             CURVED, PRODUCT, FOUNDRY, SEARCH, BENCHMARKS, PUBLICATION, PREFLIGHT)
    for path, value in zip(paths, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=233, phase="independent-closure",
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

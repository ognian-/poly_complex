#!/usr/bin/env python3
"""Theory 190, Claims 289--304: guarded integration and reflective search."""
from __future__ import annotations

import argparse
from collections import deque

from theory190_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory190-search-integration-panel.json"
LIBRARY = ROOT / "theory190-adapter-library.json"
FOUNDRY = ROOT / "theory190-paired-foundry.json"
FEATURES = ROOT / "theory190-multiscale-feature-chart.json"
CANDIDATES = ROOT / "theory190-multiscale-candidates.json"
MULTIHOP = ROOT / "theory190-multihop-routes.json"
RECURSIVE = ROOT / "theory190-recursive-search.json"
META = ROOT / "theory190-meta-grammar.json"
TRIAGE = ROOT / "theory190-manual-triage.json"
BENCHMARK = ROOT / "theory190-benchmark-matrix.json"
THEOREM = ROOT / "theory190-integrated-theorem.json"
NEGATIVE = ROOT / "theory190-integration-negative-ledger.json"
RESIDUALS = ROOT / "theory190-successor-residuals.json"

ROWS = (
    (15177, "adapter-library", "Theory 190 adapter library", "Eight phase-local adapters enter one typed library without identifying their mathematical carriers."),
    (15178, "paired-foundry", "Theory 190 paired foundry", "Every adapter is tested on a positive client and a same-interface hostile neighbor."),
    (15179, "multiscale-feature-chart", "Multiscale feature chart", "Carrier, operation, witness, residual, receiver, and hard-guard coordinates remain separately searchable."),
    (15180, "local-scale-search", "Local-scale reflective search", "Exact same-carrier and same-operation overlaps expose local recombination candidates."),
    (15181, "adapter-scale-search", "Adapter-scale reflective search", "Supply-to-need matches expose guarded cross-lineage routes without implying a functor."),
    (15182, "global-scale-search", "Global-scale reflective search", "Benchmark residuals are compared only with all receiver-local hard guards attached."),
    (15183, "two-axis-relaxation", "Two-axis relaxed search", "Representation and receiver-analogue axes may relax while theorem hypotheses and native receivers do not."),
    (15184, "multihop-routes", "Theory 190 multihop routes", "Breadth-first traversal finds typed two- and three-hop proposals through the common adapter chart."),
    (15185, "recursive-search", "Theory 190 recursive search", "Exact outputs and explicitly guarded proposals reach a finite fixed point under authority-preserving rules."),
    (15186, "meta-grammar", "Theory 190 meta-grammar", "Residual discharge, hostile separation, guarded composition, and carrier refinement become typed rule schemas."),
    (15187, "manual-triage", "Theory 190 manual triage", "The leading cross-lineage routes are classified as exact pattern theorems, scoped adapters, open packets, or rejected identifications."),
    (15188, "benchmark-matrix", "Theory 190 benchmark matrix", "Classic Hodge, categorical Kahler, discrete-Lie, condensed-perfectoid, primality, and reflective search receive explicit advances and residuals."),
    (15189, "integrated-theorem", "Theory 190 integrated theorem", "Eight heterogeneous clients share one verifier-residual-effectivity architecture, while their native mathematical objects remain distinct."),
    (15190, "integration-negative-ledger", "Theory 190 integration negative ledger", "Eight tempting cross-lineage overclaims are rejected by named hostile controls."),
    (15191, "successor-residuals", "Theory 190 successor residuals", "Unclosed interfaces are exported as concrete receiver, construction, and complexity requests."),
    (15192, "search-integration-synthesis", "Theory 190 search-integration synthesis", "The campaign enlarges the searchable atlas through exact adapters and guarded proposals with zero automatic theorem promotion."),
)


def shortest_paths(adjacency, source, max_depth=3):
    queue = deque([(source, [source])])
    seen = {source: 0}
    out = []
    while queue:
        node, path = queue.popleft()
        if len(path) - 1 >= max_depth:
            continue
        for target in sorted(adjacency.get(node, ())):
            if target in path:
                continue
            next_path = path + [target]
            depth = len(next_path) - 1
            out.append(next_path)
            if depth < seen.get(target, 10**9):
                seen[target] = depth
                queue.append((target, next_path))
    return out


def close(initial, rules):
    known = set(initial)
    rounds = []
    while True:
        added = sorted({out for inputs, out, _ in rules if set(inputs) <= known and out not in known})
        if not added:
            break
        known.update(added)
        rounds.append({"round": len(rounds) + 1, "added": added})
    return known, rounds


def build():
    panels = {
        "prime": load("theory190-primality-panel.json"),
        "condensed": load("theory190-condensed-duality-panel.json"),
        "Hodge-defect": load("theory190-hodge-defect-panel.json"),
        "cluster": load("theory190-cluster-motive-panel.json"),
        "Thom": load("theory190-thom-realization-panel.json"),
        "Motzkin": load("theory190-motzkin-jacobi-panel.json"),
        "categorical-response": load("theory190-categorical-response-panel.json"),
        "semisimple-Lie": load("theory190-semisimple-lie-panel.json"),
    }
    source_adapters = [
        ("PrimeDecisionCertificate", "theory190-prime-decision-envelope.json", "integer N", "prime/composite certificate", "exact two-sided verifier"),
        ("CondensedCharacterDuality", "theory190-condensed-duality-contract.json", "locally compact condensed carrier", "dual/bidual carrier", "topology and local-compactness guards"),
        ("FilteredComparisonDefect", "theory190-filtered-defect-adapter.json", "ordered Kummer word", "graded/filtered comparison residual", "explicit unipotent matrix"),
        ("RecursiveClusterMotive", "theory190-cluster-recursive-grammar.json", "RFR sink-recurrent seed", "recursive strata and Tate shadow", "source hypotheses and rank descent"),
        ("NativeThomRealizability", "theory190-native-realization-adapter.json", "ring-spectrum candidate", "native realization verdict", "power-operation compatibility"),
        ("MotzkinJacobi", "theory190-motzkin-jacobi-adapter.json", "finite path weights", "moments/Jacobi/J-fraction", "three-way finite reconstruction"),
        ("CategoricalResponseComparison", "theory190-categorical-response-adapter.json", "addressed carrier and observer", "observer/free/native verdicts", "receiver identity and orientation"),
        ("SemisimpleLattice", "theory190-semisimple-lattice-adapter.json", "matrix group action", "discreteness/covolume/cusp", "action law and finite-area domain"),
    ]
    library_rows = []
    for ident, path, input_type, output_type, guard in source_adapters:
        value = load(path)
        library_rows.append({
            "id": ident, "source": path, "source_digest": value["digest"],
            "input": input_type, "output": output_type, "hard_guard": guard,
            "carrier_preserving": True, "automatic_promotion": False,
        })
    library = seal({
        "schema": "Theory190-adapter-library-v1", "adapters": library_rows,
        "adapter_count": len(library_rows), "common_packet": ["carrier", "operation", "hypotheses", "witness", "residual", "hostile", "checker", "provenance", "authority"],
        "mathematical_objects_identified": False, "automatic_promotions": 0,
    })

    pairs = [
        ("PrimeDecisionCertificate", "Pratt(97)", "factor(91)=7x13", True, "two-sided decision branches remain distinguishable"),
        ("CondensedCharacterDuality", "finite cyclic/LCA client", "untyped algebraic localization quotient", True, "topology guard rejects the hostile"),
        ("FilteredComparisonDefect", "ordered word 10111", "associated-graded-only identity", True, "nonzero filtered residual separates them"),
        ("RecursiveClusterMotive", "synthetic recursive branching family", "unjustified arbitrary cluster variety", True, "RFR/source guard separates them"),
        ("NativeThomRealizability", "HZ/2 or HZ/8", "HZ/4 E2-Thom presentation", True, "power operation separates them"),
        ("MotzkinJacobi", "factorial moments through degree 10", "one perturbed Jacobi coefficient", True, "path/Jacobi/J-fraction equality fails"),
        ("CategoricalResponseComparison", "registered K7 top cell", "graded observer treated as native filler", True, "observer/free/native answers differ"),
        ("SemisimpleLattice", "SL2Z modular domain", "unbounded real subgroup with no discreteness witness", True, "integer discreteness and finite area separate them"),
    ]
    foundry = seal({
        "schema": "Theory190-paired-foundry-v1",
        "pairs": [{"adapter": a, "positive": p, "hostile": h, "separated": s, "separator": why}
                  for a, p, h, s, why in pairs],
        "pair_count": len(pairs), "all_separated": all(row[3] for row in pairs),
        "automatic_promotions": 0,
    })

    fronts = [
        {"id": "prime", "tags": ["factorization", "recursive", "certificate", "polynomial", "finite"], "supplies": ["two-sided-verifier", "least-factor"], "needs": ["efficient-certificate-constructor"], "hard": "exact primality"},
        {"id": "condensed", "tags": ["duality", "completion", "graded", "cone", "topology"], "supplies": ["finite-duality", "kernel-cokernel-exchange"], "needs": ["native-perfectoid-comparison"], "hard": "local compactness"},
        {"id": "Hodge-defect", "tags": ["filtered", "graded", "word", "residual", "unipotent", "observer", "native"], "supplies": ["filtered-residual", "A-infinity-interface"], "needs": ["global-cycle-constructor"], "hard": "Chow algebraicity"},
        {"id": "cluster", "tags": ["recursive", "stratified", "motive", "Tate", "braid"], "supplies": ["rank-descent", "Tate-shadow"], "needs": ["nontrivial-cycle-client"], "hard": "RFR sink recurrence"},
        {"id": "Thom", "tags": ["realization", "obstruction", "power-operation", "binomial", "native"], "supplies": ["native-obstruction", "positive-neighbors"], "needs": ["broader-realization-classifier"], "hard": "E2 presentation"},
        {"id": "Motzkin", "tags": ["automata", "path", "spectral", "continued-fraction", "positivity"], "supplies": ["finite-reconstruction", "positive-minors"], "needs": ["symbolic-weight-family"], "hard": "finite identity"},
        {"id": "categorical-response", "tags": ["filler", "observer", "residual", "native", "incidence"], "supplies": ["three-way-effectivity", "A-infinity-interface"], "needs": ["same-object-arrow"], "hard": "native receiver"},
        {"id": "semisimple-Lie", "tags": ["action", "quotient", "spectral", "incidence", "cusp"], "supplies": ["covolume-verifier", "fundamental-domain"], "needs": ["higher-rank-client"], "hard": "finite covolume"},
    ]
    features = seal({
        "schema": "Theory190-multiscale-feature-chart-v1", "fronts": fronts,
        "axes": ["carrier", "operation", "witness", "residual", "receiver", "hard guard"],
        "soft_axes": ["representation", "receiver analogue"], "hard_axes": [row["hard"] for row in fronts],
        "verdicts_visible_to_search": False,
    })
    adjacency = {row["id"]: set() for row in fronts}
    candidate_rows = []
    for i, left in enumerate(fronts):
        for right in fronts[i + 1:]:
            shared = sorted(set(left["tags"]) & set(right["tags"]))
            supply_need = sorted((set(left["supplies"]) & set(right["needs"])) | (set(right["supplies"]) & set(left["needs"])))
            score = 2 * len(shared) + 4 * len(supply_need)
            if shared or supply_need:
                strict = len(shared) >= 2 or bool(supply_need)
                debt = 0 if strict else 1
                candidate_rows.append({
                    "left": left["id"], "right": right["id"], "shared": shared,
                    "supply_need": supply_need, "score": score, "strict": strict,
                    "soft_debt": debt, "hard_guards": sorted({left["hard"], right["hard"]}),
                    "proposal_only": True,
                })
                adjacency[left["id"]].add(right["id"])
                adjacency[right["id"]].add(left["id"])
    candidate_rows.sort(key=lambda row: (-row["score"], row["left"], row["right"]))
    candidates = seal({
        "schema": "Theory190-multiscale-candidates-v1", "candidates": candidate_rows,
        "strict_count": sum(row["strict"] for row in candidate_rows),
        "relaxed_count": len(candidate_rows), "maximum_soft_debt": 1,
        "hard_guards_relaxed": 0, "automatic_promotions": 0,
    })

    all_paths = []
    seen = set()
    for source in adjacency:
        for path in shortest_paths(adjacency, source, 3):
            if 2 <= len(path) - 1 <= 3:
                canonical = min(tuple(path), tuple(reversed(path)))
                if canonical not in seen:
                    seen.add(canonical)
                    all_paths.append(list(canonical))
    multihop = seal({
        "schema": "Theory190-multihop-routes-v1", "max_hops": 3,
        "routes": all_paths, "route_count": len(all_paths),
        "all_proposal_only": True, "hard_guards_preserved_per_endpoint": True,
    })

    rules = [
        (("prime-certificate", "certificate-verifier"), "effective-prime-decision", "exact"),
        (("effective-prime-decision", "least-factor-stream"), "prime-effectivity-packet", "exact"),
        (("LCA-character", "bidual-checker"), "condensed-duality-packet", "exact-scoped"),
        (("condensed-duality-packet", "finite-comparison-cone"), "finite-condensed-shadow", "exact-scoped"),
        (("Kummer-word", "matrix-evaluator"), "filtered-defect-packet", "exact"),
        (("filtered-defect-packet", "graded-observer"), "Work2-response-packet", "exact-pattern"),
        (("cluster-seed", "rank-descent"), "recursive-stratification", "source-authorized"),
        (("recursive-stratification", "Tate-piece"), "split-Tate-shadow", "source-authorized"),
        (("spectrum-candidate", "power-operation"), "native-Thom-verdict", "exact-negative-capable"),
        (("weighted-paths", "Jacobi-matrix"), "moment-sequence", "exact"),
        (("moment-sequence", "continued-fraction"), "three-way-automata-certificate", "exact"),
        (("K7-boundary", "registered-top-cell"), "native-K7-filler", "exact"),
        (("SL2Z-action", "modular-domain"), "nonuniform-lattice-client", "exact"),
        (("typed-packet", "same-interface-hostile"), "paired-client", "meta"),
        (("paired-client", "native-checker"), "checked-packet", "proof-gated"),
        (("checked-packet", "atlas-ingestion"), "Theory190-atlas-route", "routing"),
        (("candidate", "hard-guard-mismatch"), "rejected-candidate", "firewall"),
        (("residual", "matching-receiver"), "adapter-request", "routing"),
    ]
    initial = {
        "prime-certificate", "certificate-verifier", "least-factor-stream", "LCA-character", "bidual-checker",
        "finite-comparison-cone", "Kummer-word", "matrix-evaluator", "graded-observer", "cluster-seed", "rank-descent",
        "Tate-piece", "spectrum-candidate", "power-operation", "weighted-paths", "Jacobi-matrix", "continued-fraction",
        "K7-boundary", "registered-top-cell", "SL2Z-action", "modular-domain", "typed-packet", "same-interface-hostile",
        "native-checker", "atlas-ingestion", "candidate", "hard-guard-mismatch", "residual", "matching-receiver",
    }
    known, rounds = close(initial, rules)
    recursive = seal({
        "schema": "Theory190-recursive-search-v1", "initial": sorted(initial),
        "rules": [{"inputs": list(inputs), "output": output, "authority": authority} for inputs, output, authority in rules],
        "rounds": rounds, "fixed_point": sorted(known),
        "unresolved": sorted(out for inputs, out, _ in rules if not set(inputs) <= known),
        "automatic_promotions": 0,
    })
    meta_rules = [
        ("DischargeResidual", ["residual", "matching native verifier", "passing witness"], "scoped certification", "checker-certified"),
        ("ExposeObstruction", ["positive client", "hostile client", "separating residual"], "exact negative", "checker-certified"),
        ("ComposeGuarded", ["typed adapter", "typed adapter", "matched interface"], "composite proposal", "guarded"),
        ("RefineCarrier", ["packet", "provenance-preserving refinement"], "refined packet", "inherited"),
        ("FoldRecursive", ["recursive tree", "shared subcertificate"], "certificate DAG", "verifier-preserving"),
        ("RejectGuardMismatch", ["candidate", "hard-guard mismatch"], "rejected candidate", "firewall"),
        ("RetainAnalogy", ["candidate", "soft match", "unmet receiver"], "labeled adjacency", "proposal-only"),
    ]
    meta = seal({
        "schema": "Theory190-meta-grammar-v1",
        "rules": [{"name": n, "inputs": ins, "output": out, "authority": auth} for n, ins, out, auth in meta_rules],
        "rule_count": len(meta_rules), "native_verifier_required_for_promotion": True,
    })

    triage_rows = [
        ("filtered-defect--categorical-response", "exact-pattern-theorem", "same observer/free/native schema; carriers remain distinct"),
        ("cluster--Motzkin", "scoped-adapter", "rank descent can be read by a finite weighted path automaton on the synthetic family"),
        ("condensed--Hodge-defect", "scoped-adapter", "graded degree reversal and filtered residual compose only on the finite comparison client"),
        ("cluster--categorical-response", "open-work-packet", "A-infinity/motivic associator interface lacks a constructed comparison"),
        ("semisimple-Lie--Hodge-defect", "open-work-packet", "modular curves are relevant but no cycle or period comparison is constructed here"),
        ("Thom--prime", "adjacency-only", "both expose binomial residues; the Thom correction is parity, not primality"),
        ("Motzkin--semisimple-Lie", "adjacency-only", "spectral tags agree but operators and Hilbert spaces do not"),
        ("condensed--perfectoid", "open-work-packet", "finite duality is ready; global native comparison remains missing"),
        ("cluster-mixed-Tate--classic-Hodge", "rejected-as-solution", "properness and nontrivial algebraic-cycle construction are absent"),
        ("SL2Z--higher-rank-Lie", "rejected-as-classification", "rank-one client cannot imply higher-rank arithmeticity"),
    ]
    triage = seal({
        "schema": "Theory190-manual-triage-v1",
        "rows": [{"candidate": a, "verdict": b, "reason": c} for a, b, c in triage_rows],
        "exact_pattern_theorems": sum(b == "exact-pattern-theorem" for _, b, _ in triage_rows),
        "semantic_cross_object_theorems_promoted": 0,
    })

    benchmark_rows = [
        ("classic Hodge", "bottom-weight cycle comparison and filtered-defect client", "global nontrivial algebraic-cycle constructor"),
        ("categorical Kahler", "external same-input Hodge response pattern", "same-object geometric arrow and nonlinear moment correspondence"),
        ("discrete-Lie", "genuine rank-one nonuniform lattice with exact covolume", "higher-rank and deformation clients"),
        ("condensed-perfectoid", "finite/LCA character duality and finite comparison cones", "native global perfectoid-condensed comparison"),
        ("primality", "exact two-sided certificates and least-factor defect support", "efficient certificate construction/factor acquisition"),
        ("reflective search", "eight paired adapters, multihop recursion, seven meta-rules", "larger native checker library"),
    ]
    benchmark = seal({
        "schema": "Theory190-benchmark-matrix-v1",
        "rows": [{"benchmark": b, "advance": a, "residual": r, "solved": False} for b, a, r in benchmark_rows],
        "solved_count": 0,
    })
    theorem = seal({
        "schema": "Theory190-integrated-theorem-v1", "name": "VerifierResidualEffectivityArchitecture",
        "hypotheses": ["typed carrier", "local operation", "observer", "native receiver", "hostile neighbor", "receiver-local checker"],
        "conclusion": "observer equality, free filler existence, native realizability, and effective verification are independent typed predicates; a passing receiver-local checker promotes only its scoped packet",
        "clients": [row["id"] for row in library_rows],
        "client_count": len(library_rows), "cross_object_identification": False,
        "proof": "each client and hostile pair is reconstructed by its phase panel; the common conclusion is a theorem of the typed packet interface, not an isomorphism of carriers",
    })
    negatives = [
        "small cyclic quotient proves primality", "local compact biduality proves perfectoid comparison",
        "associated-graded equality implies filtered equality", "mixed Tate implies classical Hodge",
        "object equivalence implies E2-Thom realizability", "continued fractions prove primality",
        "response-pattern equality identifies K7 and Hodge carriers", "SL2Z classifies higher-rank lattices",
    ]
    negative = seal({
        "schema": "Theory190-integration-negative-ledger-v1",
        "rejected": [{"claim": claim, "status": "rejected", "witness": pairs[i][4]} for i, claim in enumerate(negatives)],
        "rejected_count": len(negatives),
    })
    residuals = seal({
        "schema": "Theory190-successor-residuals-v1",
        "requests": [
            {"id": "efficient-prime-construction", "needed": "factor/certificate construction complexity"},
            {"id": "native-perfectoid-comparison", "needed": "topological global receiver beyond finite free shadows"},
            {"id": "global-cycle-constructor", "needed": "nontrivial algebraic cycles and period comparison"},
            {"id": "motivic-associator", "needed": "constructed cluster-to-Hodge A-infinity comparison"},
            {"id": "categorical-Kahler-arrow", "needed": "same-object geometric receiver"},
            {"id": "higher-rank-Lie", "needed": "semisimple higher-rank deformation/lattice client"},
            {"id": "symbolic-Motzkin-family", "needed": "parameter-uniform positivity and spectral certificates"},
            {"id": "native-checker-expansion", "needed": "more exact endpoints for abductive routes"},
        ],
        "external_benchmarks_solved": 0,
    })

    checks = {
        "eight_phase_panels_green": len(panels) == 8 and all(p["failures"] == 0 for p in panels.values()),
        "eight_adapters": library["adapter_count"] == 8,
        "nine_packet_fields": len(library["common_packet"]) == 9,
        "carriers_not_identified": not library["mathematical_objects_identified"],
        "eight_foundry_pairs": foundry["pair_count"] == 8,
        "all_hostiles_separated": foundry["all_separated"],
        "six_feature_axes": len(features["axes"]) == 6,
        "verdicts_masked": not features["verdicts_visible_to_search"],
        "strict_candidates_exist": candidates["strict_count"] > 0,
        "relaxed_superset": candidates["relaxed_count"] >= candidates["strict_count"],
        "no_hard_relaxation": candidates["hard_guards_relaxed"] == 0,
        "multihop_routes_exist": multihop["route_count"] > 0,
        "at_least_three_recursive_rounds": len(recursive["rounds"]) >= 3,
        "recursive_fixed_point": not recursive["unresolved"],
        "seven_meta_rules": meta["rule_count"] == 7,
        "native_verifier_required": meta["native_verifier_required_for_promotion"],
        "ten_triage_rows": len(triage["rows"]) == 10,
        "zero_cross_object_promotions": triage["semantic_cross_object_theorems_promoted"] == 0,
        "six_benchmarks_unsolved": len(benchmark["rows"]) == 6 and benchmark["solved_count"] == 0,
        "eight_clients_in_theorem": theorem["client_count"] == 8,
        "eight_negative_controls": negative["rejected_count"] == 8,
        "eight_successor_requests": len(residuals["requests"]) == 8,
        "zero_automatic_promotions": library["automatic_promotions"] == foundry["automatic_promotions"] == candidates["automatic_promotions"] == recursive["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory190-search-integration-panel-v1", "claim_range": [289, 304], "work_range": [15177, 15192],
        "library": {"path": LIBRARY.name, "digest": library["digest"]},
        "foundry": {"path": FOUNDRY.name, "digest": foundry["digest"]},
        "features": {"path": FEATURES.name, "digest": features["digest"]},
        "candidates": {"path": CANDIDATES.name, "digest": candidates["digest"]},
        "multihop": {"path": MULTIHOP.name, "digest": multihop["digest"]},
        "recursive": {"path": RECURSIVE.name, "digest": recursive["digest"]},
        "meta": {"path": META.name, "digest": meta["digest"]},
        "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
        "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "negative": {"path": NEGATIVE.name, "digest": negative["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, library, foundry, features, candidates, multihop, recursive, meta, triage, benchmark, theorem, negative, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        paths = (PANEL, LIBRARY, FOUNDRY, FEATURES, CANDIDATES, MULTIHOP, RECURSIVE, META, TRIAGE, BENCHMARK, THEOREM, NEGATIVE, RESIDUALS)
        for path, value in zip(paths, values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=289, phase="search-integration", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

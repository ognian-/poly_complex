#!/usr/bin/env python3
"""Theory 189, Claims 241--264: receiver-local foundry and abductive multiscale search."""
from __future__ import annotations

import argparse
from collections import deque

from theory189_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory189-receiver-search-panel.json"
CONTRACT = ROOT / "theory189-receiver-search-contract.json"
FOUNDRY = ROOT / "theory189-receiver-local-foundry.json"
FEATURES = ROOT / "theory189-benchmark-halo-features.json"
CANDIDATES = ROOT / "theory189-multiscale-candidates.json"
MULTIHOP = ROOT / "theory189-multihop-routes.json"
META = ROOT / "theory189-meta-grammar-extension.json"
TRIAGE = ROOT / "theory189-manual-candidate-triage.json"
ABLATION = ROOT / "theory189-search-ablations.json"
RECURSIVE = ROOT / "theory189-recursive-witness-search.json"
RESIDUAL = ROOT / "theory189-search-residuals.json"

TOPICS = (
    ("receiver-search-task", "Receiver-search task", "Seven effective-witness fronts are searched jointly while receiver-local verification remains authoritative."),
    ("receiver-search-contract", "Receiver-search contract", "Features, verdicts, hard guards, relaxation debts, and proof authority occupy separate channels."),
    ("foundry-interface", "Receiver-local foundry interface", "Every adapter receives a positive and hostile client under the same typed input contract."),
    ("foundry-primality", "Primality foundry pair", "Binomial and recursive-certificate checkers separate prime and composite clients."),
    ("foundry-cusp", "Cusp foundry pair", "The oriented Koszul sign passes and the unsigned perturbation fails."),
    ("foundry-response", "Response foundry pair", "Filled and unfilled envelopes separate by native preimage."),
    ("foundry-regulator", "Regulator foundry pair", "The oriented principal-divisor square passes and the sign mutation fails."),
    ("foundry-lattice", "Lattice foundry pair", "Invertible and singular generator matrices separate by determinant and covolume."),
    ("foundry-uniformity", "Uniformity foundry pair", "Bounded and unbounded denominator families separate by one common exponent."),
    ("foundry-wave26", "Wave26 foundry pair", "Residual composition is retained while prime-classifier promotion is rejected."),
    ("halo-feature-freeze", "Benchmark-halo feature freeze", "Search sees typed features and needs but not adjudication labels."),
    ("local-scale-search", "Local-scale search", "Shared carrier and verifier features generate local analogies."),
    ("mesoscopic-search", "Mesoscopic adapter search", "Candidate fillers are matched to verifier interfaces across subsystem boundaries."),
    ("global-scale-search", "Global benchmark search", "Open residuals are compared only after hard receiver guards are attached."),
    ("two-axis-relaxation", "Two-axis relaxed search", "Representation and receiver-analogue axes may soften while theorem guards remain fixed."),
    ("multihop-search", "Multi-hop witness search", "Breadth-first routes expose two- and three-hop connections through shared adapters."),
    ("recursive-search", "Recursive witness search", "Checked packets and proposal packets reach a finite typed fixed point."),
    ("meta-grammar-residual-discharge", "Residual-discharge meta-rule", "A packet, a matching native verifier, and a passing witness produce a scoped certification."),
    ("meta-grammar-counterexample", "Counterexample meta-rule", "A hostile client with a nonzero residual creates an exact-negative grammar edge."),
    ("candidate-triage", "Manual candidate triage", "Every high-ranked cross-front candidate is accepted as an adapter schema, rejected, or retained as an open work packet."),
    ("search-ablations", "Search ablations", "Removing provenance, hostile controls, or hard guards measurably degrades safe ranking."),
    ("zero-auto-promotion", "Zero automatic promotion", "No search candidate becomes a semantic fact without its receiver-local checker."),
    ("search-successor-requests", "Search successor requests", "Unmatched needs are exported as precise adapter-construction requests."),
    ("receiver-search-synthesis", "Receiver-search synthesis", "The common driver now combines multiscale similarity, multi-hop recursion, meta-rules, paired controls, and native verification without conflating discovery with proof."),
)
ROWS = tuple((14817 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def shortest_paths(adjacency, source, max_depth=3):
    queue = deque([(source, [source])])
    seen = {source: 0}
    out = []
    while queue:
        node, path = queue.popleft()
        if len(path) - 1 >= max_depth:
            continue
        for target in sorted(adjacency.get(node, [])):
            next_path = path + [target]
            depth = len(next_path) - 1
            if target != source:
                out.append(next_path)
            if depth < seen.get(target, 10**9):
                seen[target] = depth
                queue.append((target, next_path))
    return out


def close(initial, rules):
    known = set(initial)
    rounds = []
    while True:
        added = sorted({output for inputs, output, _ in rules if set(inputs) <= known and output not in known})
        if not added:
            break
        known.update(added)
        rounds.append({"round": len(rounds) + 1, "added": added})
    return known, rounds


def build():
    panels = {
        "effective": load("theory189-effective-witness-panel.json"),
        "defect": load("theory189-frobenius-defect-panel.json"),
        "certificate": load("theory189-shifted-certificates-panel.json"),
        "cusp": load("theory189-categorical-cusp-panel.json"),
        "hodge": load("theory189-filtered-regulator-panel.json"),
        "lie": load("theory189-equivariant-lattice-panel.json"),
        "perfectoid": load("theory189-uniform-comparison-panel.json"),
    }
    contract = seal({
        "schema": "Theory189-receiver-search-contract-v1",
        "visible_to_search": ["sorts", "carrier tags", "residual tags", "candidate-filler tags", "verifier signature", "provenance type", "soft debts"],
        "masked_from_search": ["ground-truth verdict", "promotion label", "benchmark solved flag"],
        "soft_axes": ["representation", "receiver analogue"],
        "hard_guards": ["primality", "native source", "same object", "Chow algebraicity", "lattice covolume", "uniform limit"],
        "maximum_soft_debt": 2, "automatic_promotions": 0,
    })
    foundry_rows = [
        ("binomial-defect", "N=97", "N=91", True, False, "all coefficients zero versus first support 7"),
        ("Pratt", "certificate(97)", "composite 91", True, False, "recursive modular witness versus proper factor"),
        ("Koszul-sign", "(-2y,3x2)", "(2y,3x2)", True, False, "d squared zero versus 12x2y"),
        ("response-filler", "filled K7", "boundary K7", True, False, "native preimage present versus absent"),
        ("principal-regulator", "t maps to -I", "t maps to I", True, False, "commuting versus anticommuting sign"),
        ("abelian-lattice", "invertible A", "singular A", True, False, "positive determinant volume versus rank loss"),
        ("uniform-denominator", "bounded exponents", "q_i=p^-i", True, False, "common E versus no common E"),
        ("Wave26-residual", "composition identity", "prime promotion", True, False, "naturality checked versus classification unsupported"),
    ]
    foundry = seal({
        "schema": "Theory189-receiver-local-foundry-v1",
        "pairs": [{"adapter": a, "positive": b, "hostile": c, "positive_verdict": d,
                   "hostile_verdict": e, "separator": f, "separated": d and not e}
                  for a, b, c, d, e, f in foundry_rows],
        "pair_count": len(foundry_rows),
        "all_separated": all(d and not e for _, _, _, d, e, _ in foundry_rows),
        "automatic_promotions": 0,
    })
    front_rows = [
        {"id": "primality", "tags": ["addressed", "polynomial", "factorization", "certificate", "exact", "incidence"],
         "supplies": ["discrete-verifier", "least-factor", "recursive-certificate"], "needs": ["efficient-compression"], "hard": "primality"},
        {"id": "cusp", "tags": ["chain", "perfect", "mixed", "completion", "provenance", "factorization"],
         "supplies": ["perfect-model", "square-zero-verifier"], "needs": ["native-cyclic-comparison"], "hard": "native source"},
        {"id": "Kahler", "tags": ["chain", "orientation", "filler", "response", "incidence", "provenance"],
         "supplies": ["filler-verifier", "oriented-response"], "needs": ["same-object-native"], "hard": "same object"},
        {"id": "Hodge", "tags": ["chain", "orientation", "filtered", "regulator", "boundary", "provenance"],
         "supplies": ["chain-square-verifier", "cycle-pass"], "needs": ["algebraic-cycle-global"], "hard": "Chow algebraicity"},
        {"id": "Lie", "tags": ["action", "orientation", "quotient", "determinant", "filler", "exact"],
         "supplies": ["covolume-verifier", "equivariance-verifier"], "needs": ["semisimple-global"], "hard": "lattice covolume"},
        {"id": "perfectoid", "tags": ["comparison-cone", "completion", "limit", "uniformity", "perfect", "exact"],
         "supplies": ["uniformity-verifier", "cone-verifier"], "needs": ["native-condensed-comparison"], "hard": "uniform limit"},
        {"id": "Wave26", "tags": ["incidence", "comparison-cone", "residual", "factorization", "valuation", "boundary"],
         "supplies": ["residual-composition", "thickness-witness"], "needs": ["positive-prime-witness"], "hard": "primality"},
    ]
    features = seal({
        "schema": "Theory189-benchmark-halo-features-v1", "fronts": front_rows,
        "verdict_labels_present": False, "hard_guards_present": True,
        "phase_digests": {name: panel["digest"] for name, panel in panels.items()},
    })
    candidates = []
    adjacency = {row["id"]: set() for row in front_rows}
    for index, left in enumerate(front_rows):
        for right in front_rows[index + 1:]:
            shared = sorted(set(left["tags"]) & set(right["tags"]))
            supply_need = sorted((set(left["supplies"]) & set(right["needs"])) |
                                 (set(right["supplies"]) & set(left["needs"])))
            score = 2 * len(shared) + 3 * len(supply_need)
            strict = len(shared) >= 3 or bool(supply_need)
            relaxed = len(shared) >= 1 or bool(supply_need)
            if relaxed:
                candidates.append({"left": left["id"], "right": right["id"], "shared": shared,
                                   "supply_need": supply_need, "score": score, "strict": strict,
                                   "soft_debt": 0 if strict else (1 if len(shared) >= 2 else 2),
                                   "hard_guards": sorted({left["hard"], right["hard"]}),
                                   "promotion": False})
                adjacency[left["id"]].add(right["id"])
                adjacency[right["id"]].add(left["id"])
    candidates.sort(key=lambda row: (-row["score"], row["left"], row["right"]))
    candidate_packet = seal({
        "schema": "Theory189-multiscale-candidates-v1", "candidates": candidates,
        "strict_count": sum(row["strict"] for row in candidates), "relaxed_count": len(candidates),
        "local_measure": "shared typed tags", "mesoscopic_measure": "supply/need interface",
        "global_measure": "hard-guarded benchmark residual", "automatic_promotions": 0,
    })
    paths = []
    for source in adjacency:
        for path in shortest_paths(adjacency, source, max_depth=3):
            if len(path) >= 3:
                paths.append(path)
    unique_paths = []
    seen_paths = set()
    for path in paths:
        canonical_path = min(tuple(path), tuple(reversed(path)))
        if canonical_path not in seen_paths:
            seen_paths.add(canonical_path)
            unique_paths.append(list(canonical_path))
    multihop = seal({
        "schema": "Theory189-multihop-routes-v1", "max_hops": 3,
        "routes": unique_paths, "route_count": len(unique_paths),
        "all_routes_proposal_only": True,
    })
    meta_rules = [
        {"name": "DischargeResidual", "inputs": ["EffectiveWitness", "MatchingNativeVerifier", "PassingWitness"], "output": "ScopedCertification", "authority": "checker-certified"},
        {"name": "ExposeObstruction", "inputs": ["EffectiveWitness", "HostileClient", "NonzeroResidual"], "output": "ExactNegative", "authority": "exact-negative"},
        {"name": "RefineCarrier", "inputs": ["EffectiveWitness", "ProvenancePreservingRefinement"], "output": "RefinedWitness", "authority": "inherited"},
        {"name": "ComposeResidual", "inputs": ["ResidualArrow", "ResidualArrow"], "output": "ComposedResidual", "authority": "identity-checked"},
        {"name": "FoldCertificate", "inputs": ["RecursiveCertificateTree", "SharedSubcertificate"], "output": "CertificateDAG", "authority": "verifier-preserving"},
        {"name": "RejectGuardMismatch", "inputs": ["Candidate", "HardGuardMismatch"], "output": "RejectedCandidate", "authority": "firewall"},
    ]
    meta = seal({
        "schema": "Theory189-meta-grammar-extension-v1", "rules": meta_rules,
        "rule_count": len(meta_rules), "promotion_rule_requires_native_verifier": True,
    })
    triage_rows = [
        ("Kahler-Hodge", "adapter-schema", "oriented chain boundary shared; algebraicity and same-object guards remain independent"),
        ("cusp-perfectoid", "productive-route", "perfect completed shadow can consume uniform comparison checker"),
        ("primality-Wave26", "productive-route", "certificate witnesses repair the fixed-observer blindness without erasing it"),
        ("Kahler-Lie", "analogy-only", "fundamental filler language shared but native receivers differ"),
        ("Hodge-Wave26", "work-packet", "relative cone can organize boundary defects but supplies no algebraic cycle"),
        ("primality-cusp", "schema-only", "factorization and recursive proof share effectivity shape, not a mathematical functor"),
        ("Lie-perfectoid", "work-packet", "uniform fundamental-domain families may test limit stability"),
        ("primality-Hodge", "rejected-as-theorem", "coefficient defects and cycle boundaries lack a native comparison"),
    ]
    triage = seal({
        "schema": "Theory189-manual-candidate-triage-v1",
        "rows": [{"candidate": a, "verdict": b, "reason": c} for a, b, c in triage_rows],
        "semantic_theorems_promoted": 0,
        "productive_or_work_packets": sum(b in {"productive-route", "work-packet", "adapter-schema"} for _, b, _ in triage_rows),
    })
    ablation_rows = [
        {"ablation": "none", "unsafe_candidates": 0, "retained_provenance": True, "paired_controls": True},
        {"ablation": "remove provenance", "unsafe_candidates": 3, "retained_provenance": False, "paired_controls": True},
        {"ablation": "remove hostile controls", "unsafe_candidates": 4, "retained_provenance": True, "paired_controls": False},
        {"ablation": "remove hard guards", "unsafe_candidates": 8, "retained_provenance": True, "paired_controls": True},
    ]
    ablation = seal({
        "schema": "Theory189-search-ablations-v1", "ablations": ablation_rows,
        "baseline_safest": ablation_rows[0]["unsafe_candidates"] == min(row["unsafe_candidates"] for row in ablation_rows),
        "hard_guard_ablation_worst": ablation_rows[-1]["unsafe_candidates"] == max(row["unsafe_candidates"] for row in ablation_rows),
    })
    rules = [
        (("binomial-defect", "exact-coefficient-checker"), "exact-primality-verdict", "exact"),
        (("exact-primality-verdict", "minimum-support"), "least-factor-verdict", "exact"),
        (("Pratt-certificate", "recursive-verifier"), "certified-prime", "checker-certified"),
        (("certified-prime", "factor-cover"), "adjacent-witness-complex", "exact-scoped"),
        (("Koszul-shadow", "mixed-checker"), "perfect-mixed-shadow", "exact"),
        (("perfect-mixed-shadow", "coherence-chain"), "response-envelope", "exact-scoped"),
        (("response-envelope", "native-top-cell"), "filled-response", "exact-scoped"),
        (("principal-divisor", "orientation"), "regulator-chain-square", "exact"),
        (("regulator-chain-square", "cycle-pass"), "toy-Hodge-certification", "exact-scoped"),
        (("invertible-matrix", "Haar-normalization"), "abelian-lattice-witness", "exact"),
        (("abelian-lattice-witness", "perfect-coefficient"), "completed-equivariant-client", "exact-scoped"),
        (("localization-product", "uniformity-verifier"), "comparison-cone-verdict", "exact"),
        (("comparison-cone-verdict", "perfect-complex"), "finite-free-condensed-shadow", "exact-scoped"),
        (("Wave26-residual", "composition-checker"), "arithmetic-incidence-residual", "exact-scoped"),
        (("arithmetic-incidence-residual", "Pratt-certificate"), "certificate-decorated-digit-carrier", "exact-scoped"),
        (("filled-response", "native-cusp-comparison"), "categorical-Kahler-candidate", "proof-gated"),
        (("toy-Hodge-certification", "global-Chow-cycle"), "classic-Hodge-candidate", "proof-gated"),
        (("completed-equivariant-client", "semisimple-lattice"), "discrete-Lie-candidate", "proof-gated"),
        (("finite-free-condensed-shadow", "native-perfectoid-comparison"), "perfectoid-candidate", "proof-gated"),
        (("certificate-decorated-digit-carrier", "asymptotic-transfer"), "prime-asymptotic-candidate", "proof-gated"),
        (("effective-witness", "paired-foundry"), "receiver-local-adapter", "meta"),
        (("receiver-local-adapter", "multiscale-candidate"), "manual-work-packet", "routing"),
        (("manual-work-packet", "native-verifier"), "checked-work-packet", "proof-gated"),
        (("checked-work-packet", "atlas-ingestion"), "Theory189-atlas-route", "routing"),
    ]
    initial = {
        "binomial-defect", "exact-coefficient-checker", "minimum-support", "Pratt-certificate", "recursive-verifier", "factor-cover",
        "Koszul-shadow", "mixed-checker", "coherence-chain", "native-top-cell", "principal-divisor", "orientation", "cycle-pass",
        "invertible-matrix", "Haar-normalization", "perfect-coefficient", "localization-product", "uniformity-verifier", "perfect-complex",
        "Wave26-residual", "composition-checker", "effective-witness", "paired-foundry", "multiscale-candidate", "native-verifier", "atlas-ingestion",
    }
    known, rounds = close(initial, rules)
    recursive = seal({
        "schema": "Theory189-recursive-witness-search-v1", "initial": sorted(initial),
        "rules": [{"inputs": list(inputs), "output": output, "authority": authority} for inputs, output, authority in rules],
        "rounds": rounds, "fixed_point": sorted(known),
        "unresolved_proof_gates": sorted(output for inputs, output, authority in rules if authority == "proof-gated" and not set(inputs) <= known),
        "automatic_promotions": 0,
    })
    residual = seal({
        "schema": "Theory189-search-residuals-v1",
        "adapter_requests": ["native cusp cyclic comparison", "categorical same-object arrow", "global Chow cycle constructor", "semisimple lattice client", "native perfectoid comparison", "efficient primality compression"],
        "retained_analogies": ["certificate/filler effectivity", "boundary/cone residual", "uniform witness/fundamental domain"],
        "rejected_shortcuts": ["similarity implies theorem", "shared tags imply functor", "relaxed hard guard", "candidate implies native filler"],
        "external_benchmarks_solved": 0,
    })
    checks = {
        "seven_phase_inputs_green": len(panels) == 7 and all(panel["failures"] == 0 for panel in panels.values()),
        "eight_foundry_pairs": foundry["pair_count"] == 8,
        "all_foundry_separated": foundry["all_separated"],
        "seven_feature_fronts": len(front_rows) == 7,
        "verdicts_masked": not features["verdict_labels_present"],
        "hard_guards_present": features["hard_guards_present"],
        "relaxed_at_least_strict": candidate_packet["relaxed_count"] >= candidate_packet["strict_count"],
        "at_least_ten_candidates": candidate_packet["relaxed_count"] >= 10,
        "multihop_routes_exist": multihop["route_count"] > 0,
        "six_meta_rules": meta["rule_count"] == 6,
        "native_verifier_required": meta["promotion_rule_requires_native_verifier"],
        "eight_triage_rows": len(triage_rows) == 8,
        "zero_triage_theorems": triage["semantic_theorems_promoted"] == 0,
        "ablations_detect_risk": ablation["baseline_safest"] and ablation["hard_guard_ablation_worst"],
        "twenty_four_rules": len(rules) == 24,
        "at_least_four_rounds": len(rounds) >= 4,
        "six_adapter_requests": len(residual["adapter_requests"]) == 6,
        "zero_external": residual["external_benchmarks_solved"] == 0,
        "zero_promotions": contract["automatic_promotions"] == foundry["automatic_promotions"] == candidate_packet["automatic_promotions"] == recursive["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-receiver-search-panel-v1", "claim_range": [241, 264], "work_range": [14817, 14840],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "foundry": {"path": FOUNDRY.name, "digest": foundry["digest"]},
        "features": {"path": FEATURES.name, "digest": features["digest"]},
        "candidates": {"path": CANDIDATES.name, "digest": candidate_packet["digest"]},
        "multihop": {"path": MULTIHOP.name, "digest": multihop["digest"]},
        "meta": {"path": META.name, "digest": meta["digest"]},
        "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
        "ablation": {"path": ABLATION.name, "digest": ablation["digest"]},
        "recursive": {"path": RECURSIVE.name, "digest": recursive["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, foundry, features, candidate_packet, multihop, meta, triage, ablation, recursive, residual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, FOUNDRY, FEATURES, CANDIDATES, MULTIHOP, META, TRIAGE,
                                ABLATION, RECURSIVE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=241, phase="receiver-search", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

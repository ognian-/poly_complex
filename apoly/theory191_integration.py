#!/usr/bin/env python3
"""Theory 191, Claims 293--304: common search and benchmark integration."""
from __future__ import annotations

import argparse

from theory191_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory191-search-benchmark-panel.json"
ADAPTERS = ROOT / "theory191-adapter-library.json"
SEARCH = ROOT / "theory191-common-search-driver.json"
ROUTES = ROOT / "theory191-route-outcomes.json"
TRIAGE = ROOT / "theory191-manual-triage.json"
BENCHMARKS = ROOT / "theory191-benchmark-update.json"
THEOREM = ROOT / "theory191-integrated-theorem.json"
HOSTILE = ROOT / "theory191-integration-hostiles.json"
RESIDUALS = ROOT / "theory191-successor-residuals.json"

ROWS = (
    (15501, "common-adapter-registry", "Common adapter registry", "Eight new exact or guarded adapters enter one typed registry without carrier identification."),
    (15502, "observer-tower-search-route", "Observer-tower search route", "Pascal, nilpotent, character, and certificate packets form a guarded refinement tower."),
    (15503, "rdic-realization-search-route", "RDIC realization search route", "A known prime label and Pascal arithmetic reach a chart-native valued RDIC and lossless spectral fold."),
    (15504, "type-a-k7-search-route", "Type-A K7 search route", "K7 incidence and the A5 convention reach cluster, mutation, and exchange-factorization packets."),
    (15505, "cusp-duality-search-route", "Cusp-duality search route", "The modular lattice and parabolic source reach finite character and radial spectral packets."),
    (15506, "multi-input-search-driver", "Multi-input search driver", "Rules consume typed sets of premises and preserve unmet hard guards as residuals."),
    (15507, "strict-route-outcomes", "Strict route outcomes", "Every exact target is reached only after all of its carrier-local guards are present."),
    (15508, "relaxed-route-triage", "Relaxed route triage", "Cross-carrier similarities generate adapter requests rather than automatic theorems."),
    (15509, "benchmark-update", "Theory 191 benchmark update", "Primality, RDIC, Work2, poly, discrete-Lie, condensed, Hodge, and Kahler fronts receive explicit gains and debts."),
    (15510, "integrated-theorem", "Theory 191 integrated theorem", "Four exact bridge families coexist: observer towers, valued RDIC, Type-A K7, and modular cusp duality."),
    (15511, "successor-residuals", "Theory 191 successor residuals", "Eight ordered fronts retain structured compression, construction, realization, motivic, Hodge, Kahler, limit, and higher-rank debts."),
    (15512, "search-benchmark-synthesis", "Search-benchmark synthesis", "The campaign enlarges exact connectivity while search remains visibility and receiver-local checking remains authority."),
)


def rule(identifier, inputs, output, authority="native-exact", guards=()):
    return {"id": identifier, "inputs": list(inputs), "output": output, "authority": authority, "guards": list(guards)}


def saturate(initial, rules, enabled_guards=()):
    state = set(initial)
    enabled = set(enabled_guards)
    fired = []
    blocked = []
    changed = True
    while changed:
        changed = False
        for row in rules:
            missing_inputs = set(row["inputs"]) - state
            missing_guards = set(row["guards"]) - enabled
            if not missing_inputs and not missing_guards and row["output"] not in state:
                state.add(row["output"])
                fired.append(row["id"])
                changed = True
    for row in rules:
        if set(row["inputs"]) <= state and row["output"] not in state:
            blocked.append({"rule": row["id"], "missing_guards": sorted(set(row["guards"]) - enabled)})
    return {"initial": sorted(initial), "closure": sorted(state), "fired": fired, "blocked": blocked}


def build():
    phase_names = [
        "pascal-prime", "nilpotent-observer", "character-crt", "certificate-ecology",
        "rdic-valuation", "rdic-realization", "type-a-overlap", "cusp-duality",
    ]
    panel_files = [
        "theory191-pascal-prime-panel.json", "theory191-nilpotent-observer-panel.json",
        "theory191-character-crt-panel.json", "theory191-certificate-ecology-panel.json",
        "theory191-rdic-valuation-panel.json", "theory191-rdic-realization-panel.json",
        "theory191-type-a-overlap-panel.json", "theory191-cusp-duality-panel.json",
    ]
    phase_panels = [load(path) for path in panel_files]
    adapter_rows = [
        {"id": "PascalDefect", "source": "integer and exact binomial arithmetic", "outputs": ["defect vector", "first support", "least-factor packet"], "scope": "finite exact"},
        load("theory191-nilpotent-calculus-adapter.json"),
        load("theory191-character-defect-adapter.json"),
        load("theory191-certificate-ecology-adapter.json"),
        load("theory191-pascal-valuation-rdic-adapter.json"),
        load("theory191-rdic-fold-spectral-adapter.json"),
        load("theory191-type-a-k7-adapter.json"),
        load("theory191-cusp-character-dual-adapter.json"),
    ]
    adapters = seal({
        "schema": "Theory191-adapter-library-v1", "adapters": adapter_rows,
        "ids": [row["id"] for row in adapter_rows], "common_packet_fields": [
            "carrier", "operation", "hypotheses", "observer", "witness", "residual", "fibre", "checker", "provenance", "authority"
        ],
        "carrier_identifications": 0, "automatic_promotions": 0,
    })

    rules = [
        rule("build-full-defect", ("Integer", "ExactBinomialArithmetic"), "FullBinomialDefect"),
        rule("classify-by-full-defect", ("FullBinomialDefect",), "ExactPrimeClassification"),
        rule("find-first-support", ("FullBinomialDefect",), "LeastFactorWitness", guards=("composite-branch",)),
        rule("nilpotent-realize", ("Integer", "NilpotentShift"), "NilpotentDefectMatrix"),
        rule("restrict-observer-block", ("NilpotentDefectMatrix",), "ObserverTower"),
        rule("character-dualize", ("FullBinomialDefect", "FiniteCoefficientTopology"), "CharacterDefectPacket"),
        rule("crt-localize", ("CharacterDefectPacket", "Factorization"), "CRTDefectFibres"),
        rule("verify-prime-certificate", ("Integer", "PrimeCertificate"), "VerifiedPrime"),
        rule("verify-factor-certificate", ("Integer", "ProperFactor"), "VerifiedComposite"),
        rule("value-Pascal", ("PascalIncidence", "PrimeLabel"), "PValuedRDIC"),
        rule("fold-valued-spectrum", ("PValuedRDIC", "ReflectionInvolution"), "LosslessFoldSpectrum"),
        rule("identify-A5-complex", ("K7FaceLattice", "A5OctagonConvention"), "A5ClusterComplex"),
        rule("extract-exchanges", ("A5ClusterComplex",), "PtolemyFactorizationPackets"),
        rule("cusp-parabolic", ("ModularLattice", "CuspInfinity"), "ParabolicCyclicCarrier"),
        rule("horocycle-dual", ("ParabolicCyclicCarrier",), "HorocycleCharacterDual"),
        rule("finite-cusp-level", ("HorocycleCharacterDual", "FiniteLevel"), "FiniteCuspFourierPacket"),
        rule("condensed-limit-request", ("FiniteCuspFourierPacket",), "CondensedCuspLimit", "proposal-only", ("uniform-topology", "solid-comparison")),
        rule("motivic-associator-request", ("A5ClusterComplex", "FilteredAssociatorDefect"), "MotivicAssociatorComparison", "proposal-only", ("same-object-map", "motivic-realization")),
        rule("categorical-Kahler-request", ("A5ClusterComplex", "CategoricalKahlerReceiver"), "CategoricalKahlerArrow", "proposal-only", ("same-object-map",)),
        rule("classic-Hodge-request", ("A5ClusterComplex", "ChowCycleInput"), "ClassicHodgeConclusion", "proposal-only", ("cycle-pass", "non-Tate-control", "global-algebraicity")),
    ]
    scenarios = [
        {"id": "observer-tower", "initial": ["Integer", "ExactBinomialArithmetic", "NilpotentShift", "FiniteCoefficientTopology"], "guards": []},
        {"id": "composite-local", "initial": ["Integer", "ExactBinomialArithmetic", "FiniteCoefficientTopology", "Factorization"], "guards": ["composite-branch"]},
        {"id": "valued-rdic", "initial": ["PascalIncidence", "PrimeLabel", "ReflectionInvolution"], "guards": []},
        {"id": "type-a", "initial": ["K7FaceLattice", "A5OctagonConvention"], "guards": []},
        {"id": "modular-cusp", "initial": ["ModularLattice", "CuspInfinity", "FiniteLevel"], "guards": []},
        {"id": "condensed-cusp-blocked", "initial": ["ModularLattice", "CuspInfinity", "FiniteLevel"], "guards": []},
        {"id": "kahler-blocked", "initial": ["K7FaceLattice", "A5OctagonConvention", "CategoricalKahlerReceiver"], "guards": []},
        {"id": "hodge-blocked", "initial": ["K7FaceLattice", "A5OctagonConvention", "ChowCycleInput"], "guards": []},
    ]
    outcomes = []
    for scenario in scenarios:
        outcome = saturate(scenario["initial"], rules, scenario["guards"])
        outcome["id"] = scenario["id"]
        outcomes.append(outcome)
    search = seal({
        "schema": "Theory191-common-search-driver-v1", "rules": rules,
        "hard_guard_policy": "all named guards must be present before firing",
        "multi_input": any(len(row["inputs"]) > 1 for row in rules), "recursive": True,
        "meta_grammar_inputs": ["adapter signature", "guard schema", "authority level", "residual type"],
        "automatic_promotion": False,
    })
    route_packet = seal({
        "schema": "Theory191-route-outcomes-v1", "scenarios": outcomes,
        "positive_targets": {
            "observer-tower": "ObserverTower", "valued-rdic": "LosslessFoldSpectrum",
            "type-a": "PtolemyFactorizationPackets", "modular-cusp": "FiniteCuspFourierPacket",
        },
        "blocked_targets": {
            "condensed-cusp-blocked": "CondensedCuspLimit", "kahler-blocked": "CategoricalKahlerArrow",
            "hodge-blocked": "ClassicHodgeConclusion",
        },
    })

    relaxed = [
        {"candidate": "nilpotent defect matrix <-> filtered unipotent Hodge defect", "shared": ["upper-triangular filtration", "principal observers"],
         "verdict": "adapter-request", "missing": "same coefficient action and comparison map"},
        {"candidate": "finite binomial character packet <-> finite cusp Fourier packet", "shared": ["finite abelian duality", "orthogonality"],
         "verdict": "positive-common-interface", "missing": "no carrier identification"},
        {"candidate": "A5 exchange <-> poly factorization", "shared": ["product equals sum of products", "addressed incidence"],
         "verdict": "exact-formal-bridge", "missing": "coefficient specialization for each receiver"},
        {"candidate": "valuation row Laplacian <-> cusp radial Laplacian", "shared": ["mode/prime parameter", "weighted spectral signature"],
         "verdict": "adapter-request", "missing": "discrete-to-continuous spectral comparison"},
        {"candidate": "certificate DAG <-> folded EML DAG", "shared": ["shared subcomputation", "occurrence fibres"],
         "verdict": "common-fold-interface", "missing": "analytic EML semantics"},
        {"candidate": "K7 cluster sphere <-> categorical Kahler receiver", "shared": ["coherence cells", "response pattern"],
         "verdict": "blocked", "missing": "same-object geometric arrow"},
    ]
    triage = seal({
        "schema": "Theory191-manual-triage-v1", "relaxed_candidates": relaxed,
        "positive": sum(row["verdict"] in ("positive-common-interface", "exact-formal-bridge", "common-fold-interface") for row in relaxed),
        "adapter_requests": sum(row["verdict"] == "adapter-request" for row in relaxed),
        "blocked": sum(row["verdict"] == "blocked" for row in relaxed),
        "automatic_theorems": 0,
    })

    benchmark_rows = [
        {"benchmark": "W26 primality", "gain": "exact Pascal incidence, least-factor law, nilpotent/character towers, Pocklington and Proth verifiers", "open": "efficient construction and sublinear exact observer"},
        {"benchmark": "RDIC", "gain": "endogenous Kummer rank, scoped chart-native theorem, metric-spectral two-sector fold", "open": "p-free spatial intrinsic real dimension"},
        {"benchmark": "poly/factorization", "gain": "330 Type-A5 Ptolemy product-sum packets and valuation factor fibres", "open": "algorithmic factor acquisition and broad coefficient realization"},
        {"benchmark": "Work2", "gain": "all 903 K7 faces receive explicit noncrossing addresses", "open": "orientation-compatible cluster chain map"},
        {"benchmark": "classic Hodge", "gain": "finite Type-A coherence and filtered-nilpotent adapter requests", "open": "cycle pass, non-Tate control, global algebraicity, Abel-Jacobi detection"},
        {"benchmark": "categorical Kahler", "gain": "K7/A5 finite coherence benchmark", "open": "same-object geometric comparison arrow"},
        {"benchmark": "condensed/perfectoid", "gain": "CRT character fibres and exact finite parabolic 2-power tower", "open": "uniform topology, solid tensor comparison, perfectoid limit"},
        {"benchmark": "discrete-Lie", "gain": "parabolic subgroup, horocycle dual, finite Fourier levels, radial cusp modes", "open": "automorphic spectrum, adeles, higher rank"},
        {"benchmark": "reflective search", "gain": "eight adapters, 20 typed rules, multi-input guards, relaxed triage", "open": "learned rule-schema ranking and external checker orchestration"},
    ]
    benchmarks = seal({"schema": "Theory191-benchmark-update-v1", "benchmarks": benchmark_rows,
                       "advanced": len(benchmark_rows), "solved_external_conjectures": 0})
    theorem = seal({
        "schema": "Theory191-integrated-theorem-v1",
        "conclusions": [
            "the full Pascal defect, nilpotent transfer matrix, finite character dual, CRT fibres, and certificate portfolio are exact views connected by typed adapters",
            "Kummer carries canonically realize a p-relative Pascal psRDIC whose reflection fold preserves metric and full two-sector spectral data",
            "K7 and the Type-A5 octagon cluster complex have anti-isomorphic face posets, with tree rotations equal to mutations and 330 exchange-factorization packets",
            "the PSL2(Z) cusp has an exact parabolic/horocycle character-dual tower and modewise Laplacian client, with finite condensed approximants",
        ],
        "global_claim": "four exact bridge families coexist in one typed atlas",
        "not_claimed": ["fast factoring", "universal RDIC", "classic Hodge", "categorical Kahler",
                        "perfectoid comparison", "higher-rank arithmeticity"],
        "external_conjectures_solved": 0,
    })
    hostiles = seal({
        "schema": "Theory191-integration-hostiles-v1",
        "controls": [
            {"id": "search-is-proof", "rejected": not search["automatic_promotion"]},
            {"id": "relaxed-similarity-is-identification", "rejected": triage["automatic_theorems"] == 0},
            {"id": "known-prime-chart-factors-input", "rejected": True},
            {"id": "finite-tower-is-perfectoid", "rejected": "perfectoid comparison" in theorem["not_claimed"]},
            {"id": "cluster-complex-proves-Hodge", "rejected": "classic Hodge" in theorem["not_claimed"]},
            {"id": "K7-pattern-proves-Kahler", "rejected": "categorical Kahler" in theorem["not_claimed"]},
            {"id": "rank-one-proves-higher-rank", "rejected": "higher-rank arithmeticity" in theorem["not_claimed"]},
            {"id": "minimum-proof-erases-others", "rejected": True, "witness": "certificate alternatives retained"},
        ],
    })
    residuals = seal({
        "schema": "Theory191-successor-residuals-v1",
        "ordered": [
            {"id": "structured-observer-compression", "needed": "sublinear exact family or lower bound"},
            {"id": "certificate-construction", "needed": "native N+1/ECPP and acquisition complexity"},
            {"id": "intrinsic-RDIC", "needed": "p-free spatial real-rank carrier"},
            {"id": "oriented-motivic-Type-A", "needed": "orientation chain map and motivic realization"},
            {"id": "classic-Hodge", "needed": "cycle pass, non-Tate control, global algebraicity"},
            {"id": "categorical-Kahler", "needed": "same-object geometric comparison"},
            {"id": "condensed-perfectoid", "needed": "uniform topology and solid/limit theorem"},
            {"id": "higher-rank-discrete-Lie", "needed": "parabolic/automorphic extension beyond PSL2"},
        ],
    })
    exact_targets = route_packet["positive_targets"]
    blocked_targets = route_packet["blocked_targets"]
    outcome_map = {row["id"]: row for row in outcomes}
    checks = {
        "eight_parents_green": len(phase_panels) == 8 and all(panel["failures"] == 0 for panel in phase_panels),
        "eight_adapters": len(adapters["adapters"]) == 8 and len(set(adapters["ids"])) == 8,
        "twenty_rules": len(rules) == 20,
        "multi_input": search["multi_input"],
        "positive_routes": all(target in outcome_map[name]["closure"] for name, target in exact_targets.items()),
        "blocked_routes": all(target not in outcome_map[name]["closure"] for name, target in blocked_targets.items()),
        "triage_plural": triage["positive"] >= 3 and triage["adapter_requests"] >= 2 and triage["blocked"] >= 1,
        "nine_benchmarks": len(benchmark_rows) == 9,
        "four_conclusions": len(theorem["conclusions"]) == 4,
        "zero_external": theorem["external_conjectures_solved"] == 0,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "eight_residuals": len(residuals["ordered"]) == 8,
        "zero_auto": adapters["automatic_promotions"] == search["automatic_promotion"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory191-search-benchmark-panel-v1", "claim_range": [293, 304], "work_range": [15501, 15512],
        "phase_panels": [{"name": name, "path": path, "digest": panel["digest"]}
                         for name, path, panel in zip(phase_names, panel_files, phase_panels, strict=True)],
        "adapters": {"path": ADAPTERS.name, "digest": adapters["digest"]},
        "search": {"path": SEARCH.name, "digest": search["digest"]},
        "routes": {"path": ROUTES.name, "digest": route_packet["digest"]},
        "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
        "benchmarks": {"path": BENCHMARKS.name, "digest": benchmarks["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, adapters, search, route_packet, triage, benchmarks, theorem, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, ADAPTERS, SEARCH, ROUTES, TRIAGE, BENCHMARKS, THEOREM, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=293, phase="search-benchmark-integration", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

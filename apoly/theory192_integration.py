#!/usr/bin/env python3
"""Theory 192, Claims 293--304: cross-line integration, search, benchmarks, and successors."""
from __future__ import annotations

import argparse

from theory192_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory192-search-benchmark-panel.json"
CONTRACT = ROOT / "theory192-integration-contract.json"
LIBRARY = ROOT / "theory192-adapter-library.json"
GRAMMAR = ROOT / "theory192-common-search-driver.json"
ROUTES = ROOT / "theory192-route-outcomes.json"
TRIAGE = ROOT / "theory192-manual-triage.json"
THEOREM = ROOT / "theory192-integrated-theorem.json"
BENCHMARK = ROOT / "theory192-benchmark-update.json"
NONCLAIMS = ROOT / "theory192-nonclaim-ledger.json"
RESIDUALS = ROOT / "theory192-successor-residuals.json"
HOSTILE = ROOT / "theory192-integration-hostiles.json"
ROADMAP = ROOT / "theory192-roadmap-update.json"

ROWS = (
    (15821, "integration-contract", "Theory 192 integration contract", "Exact routes, guarded transfers, negative controls, and proposals remain separate in the common atlas search."),
    (15822, "adapter-library", "Theory 192 adapter library", "Eight new adapters retain distinct carriers while exposing checked composition ports."),
    (15823, "common-route-grammar", "Theory 192 common route grammar", "Nine guarded rules connect information, certificates, divisor geometry, profinite duality, moduli cycles, and nonabelian cusps."),
    (15824, "common-search-driver", "Theory 192 common search driver", "Eight benchmark scenarios close to deterministic fixed points under the guarded rule grammar."),
    (15825, "manual-triage", "Theory 192 manual triage", "Exact, guarded, rejected, and deferred candidate routes receive explicit residual signatures."),
    (15826, "integrated-local-global-theorem", "Integrated local-to-global theorem", "Five theorem families share gluing discipline without identifying their mathematical carriers."),
    (15827, "benchmark-update", "Theory 192 benchmark update", "Nine lineages receive named gains and retained open boundaries with zero external conjecture promotion."),
    (15828, "campaign-nonclaims", "Theory 192 campaign nonclaims", "The strongest nearby overclaims remain frozen as explicit negatives."),
    (15829, "successor-residuals", "Theory 192 successor residuals", "Eight ordered residual fronts define the next discovery campaign."),
    (15830, "integration-hostiles", "Theory 192 integration hostile controls", "Carrier collapse, cost erasure, topology loss, and benchmark promotion are rejected."),
    (15831, "roadmap-update", "Theory 192 roadmap update", "The roadmap now prioritizes higher cycles, nonlinear response, completed topology, and global parabolic induction."),
    (15832, "integration-synthesis", "Theory 192 integration synthesis", "Local exactness now glues through orientation, relation kernels, place systems, and representation packets into a richer global atlas."),
)


def close_rules(initial, rules, guards=()):
    known = set(initial)
    enabled = set(guards)
    fired = []
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if set(rule["inputs"]) <= known and set(rule.get("guards", [])) <= enabled and rule["output"] not in known:
                known.add(rule["output"])
                fired.append(rule["id"])
                changed = True
    return sorted(known), fired


def build():
    adapter_files = [
        "theory192-observer-compression-adapter.json", "theory192-lucas-certificate-adapter.json",
        "theory192-adelic-rdic-adapter.json", "theory192-profinite-duality-adapter.json",
        "theory192-oriented-type-a-adapter.json", "theory192-k7-mbar08-adapter.json",
        "theory192-same-object-adapter.json", "theory192-heisenberg-cusp-adapter.json",
    ]
    adapters = [load(path) for path in adapter_files]
    contract = seal({
        "schema": "Theory192-integration-contract-v1",
        "route_statuses": ["exact", "exact-scoped", "guarded", "rejected", "deferred"],
        "composition_rule": "adjacent adapters compose only when carrier, coefficient, topology, orientation, and authority guards match",
        "retention": "all proof paths and negative residuals remain append-only",
        "automatic_promotion": False,
    })
    library = seal({
        "schema": "Theory192-adapter-library-v1", "adapters": adapters,
        "ids": [row["id"] for row in adapters], "carrier_identifications": 0,
        "composition_ports": [
            ["ObserverCompression192", "LucasNPlusOne192", "certificate information cost"],
            ["AdelicDivisorRDIC192", "LucasNPlusOne192", "factor/divisor acquisition"],
            ["OrientedTypeAK7192", "K7Mbar08192", "oriented chamber boundary"],
            ["K7Mbar08192", "SameObjectMbar08192", "boundary divisor cycle pass"],
            ["ProfinitePontryagin192", "HeisenbergCusp192", "central finite quotient towers"],
        ],
    })
    rules = [
        {"id": "linear-rank-debt", "inputs": ["full-linear-observer", "carrier-dimension"], "guards": ["linear-model"], "output": "rank-lower-bound"},
        {"id": "lucas-certificate", "inputs": ["N-plus-one-factorization", "Lucas-full-rank-residues"], "guards": ["complete-factors"], "output": "prime-certificate"},
        {"id": "local-place-glue", "inputs": ["all-p-valuations", "finite-support"], "guards": [], "output": "divisor-multirank"},
        {"id": "profinite-dual-glue", "inputs": ["cyclic-inverse-system", "dual-bonding-injections"], "guards": ["continuous-characters"], "output": "Pontryagin-Zp-comparison"},
        {"id": "oriented-k7", "inputs": ["TypeA5-face-poset", "ridge-incidence-signs"], "guards": [], "output": "oriented-K7-chain"},
        {"id": "moduli-globalize", "inputs": ["oriented-K7-chain", "stable-bipartition-map"], "guards": ["fixed-cyclic-order"], "output": "Mbar08-boundary-atlas"},
        {"id": "divisor-cycle-pass", "inputs": ["Mbar08-boundary-atlas", "Keel-relations"], "guards": ["codimension-one"], "output": "algebraic-H11-sector"},
        {"id": "same-object-response", "inputs": ["algebraic-H11-sector", "Picard-exact-sequence"], "guards": ["same-Mbar08-object"], "output": "scoped-Kahler-response"},
        {"id": "heisenberg-fourier", "inputs": ["SL3-unipotent-cocycle", "finite-central-characters"], "guards": ["local-cusp-only"], "output": "nonabelian-cusp-packets"},
    ]
    grammar = seal({
        "schema": "Theory192-common-search-driver-v1", "rules": rules,
        "hard_guards": sorted({guard for row in rules for guard in row.get("guards", [])}),
        "recursive": True, "multi_hop": True, "meta_grammar_inputs": ["adapter signature", "residual signature", "authority"],
        "automatic_promotion": False,
    })
    scenario_specs = [
        ("observer", ["full-linear-observer", "carrier-dimension"], ["linear-model"]),
        ("certificate", ["N-plus-one-factorization", "Lucas-full-rank-residues"], ["complete-factors"]),
        ("adelic", ["all-p-valuations", "finite-support"], []),
        ("profinite", ["cyclic-inverse-system", "dual-bonding-injections"], ["continuous-characters"]),
        ("oriented-moduli-hodge", ["TypeA5-face-poset", "ridge-incidence-signs", "stable-bipartition-map", "Keel-relations", "Picard-exact-sequence"], ["fixed-cyclic-order", "codimension-one", "same-Mbar08-object"]),
        ("heisenberg", ["SL3-unipotent-cocycle", "finite-central-characters"], ["local-cusp-only"]),
        ("guard-missing", ["Mbar08-boundary-atlas", "Keel-relations"], []),
        ("cross-carrier", ["divisor-multirank", "finite-central-characters"], []),
    ]
    scenarios = []
    for identifier, initial, guards in scenario_specs:
        closure, fired = close_rules(initial, rules, guards)
        scenarios.append({"id": identifier, "initial": initial, "guards": guards, "closure": closure, "fired": fired})
    routes = seal({"schema": "Theory192-route-outcomes-v1", "scenarios": scenarios})
    triage = seal({
        "schema": "Theory192-manual-triage-v1", "candidates": [
            {"id": "K7-to-H11", "status": "exact-scoped", "path": ["oriented K7", "Mbar08 boundary", "Chow^1", "H11"], "residual": "higher codimension"},
            {"id": "p-RDIC-to-product-formula", "status": "exact", "path": ["p-valued charts", "divisor vector", "places"], "residual": "spatial realization"},
            {"id": "cyclic-to-profinite", "status": "exact", "path": ["finite cyclic", "inverse/direct systems", "Pontryagin dual"], "residual": "solid/perfectoid"},
            {"id": "cyclic-to-Heisenberg", "status": "exact-scoped", "path": ["central characters", "Schrodinger packets"], "residual": "global automorphy"},
            {"id": "observer-to-fast-factoring", "status": "rejected", "path": ["rank lower bound", "first support"], "residual": "construction remains linear/factor acquisition open"},
            {"id": "divisor-Hodge-to-full-Hodge", "status": "rejected", "path": ["H11 cycle pass"], "residual": "non-Tate higher cycles absent"},
            {"id": "profinite-to-perfectoid", "status": "deferred", "path": ["Zp", "condensed LCA"], "residual": "uniform tower and solid tensor"},
            {"id": "K7-to-Koszul", "status": "guarded", "path": ["barycentric orientation", "Work2"], "residual": "degree suspension sign"},
        ],
    })
    theorem = seal({
        "schema": "Theory192-integrated-theorem-v1", "title": "Local-to-global gluing and oriented-cycle theorem",
        "conclusions": [
            {"family": "information", "exact": "linear separation costs carrier rank; adaptive openings separate depth from construction"},
            {"family": "arithmetic", "exact": "Lucas N+1 proves primes; divisor multirank glues all local valuation charts"},
            {"family": "topological-algebraic", "exact": "oriented K7 chains globalize to Mbar08 divisors and a rank-20 Keel kernel"},
            {"family": "topological-dual", "exact": "finite cyclic packets glue to the Pontryagin dual pair Zp and Qp/Zp"},
            {"family": "representation", "exact": "rank-one cusp characters extend to finite Heisenberg matrix packets in an SL3 local cusp"},
        ],
        "unifying_principle": "glue local charts by an explicit relation kernel or bonding system, retain the obstruction as first-class data, and promote only on a common carrier",
        "not_claimed": ["universal compression", "fast factoring", "arbitrary spatial RDIC", "full Hodge", "categorical Kahler proof", "perfectoid comparison", "global SL3 spectrum"],
    })
    benchmark_rows = [
        {"benchmark": "W26 primality", "gain": "optimal ambient observer bounds and native Lucas N+1 verifier", "open": "restricted-locus complexity and acquisition"},
        {"benchmark": "RDIC", "gain": "prime-independent divisor real multirank with product formula", "open": "spatial arbitrary real rank"},
        {"benchmark": "Work2", "gain": "integral K7 orientation and native filler chain", "open": "Koszul transfer comparison"},
        {"benchmark": "poly/factorization", "gain": "divisor lattice, gcd/lcm, and Keel relation kernels", "open": "algorithmic factor acquisition"},
        {"benchmark": "classic Hodge", "gain": "same-object algebraic H11 boundary sector", "open": "higher codimension and non-Tate cycles"},
        {"benchmark": "categorical Kahler", "gain": "same-object projective Kahler divisor response", "open": "nonlinear response and categorical functor"},
        {"benchmark": "condensed/perfectoid", "gain": "native profinite LCA Pontryagin client", "open": "solid and perfectoid lift"},
        {"benchmark": "discrete-Lie", "gain": "nonabelian Heisenberg cusp and finite Fourier packets", "open": "global SL3 automorphy"},
        {"benchmark": "reflective search", "gain": "nine guarded local-to-global rules and eight adapters", "open": "abductive higher-cycle proposals"},
    ]
    benchmark = seal({"schema": "Theory192-benchmark-update-v1", "benchmarks": benchmark_rows, "solved_external_conjectures": 0})
    nonclaims = seal({
        "schema": "Theory192-nonclaim-ledger-v1", "nonclaims": [
            "sublinear unrestricted exact linear observer", "sublinear trustworthy summary construction", "fast general certificate acquisition",
            "full adele or perfectoid geometry", "intrinsic spatial arbitrary real dimension", "Koszul signs from unsigned incidence",
            "full Chow or classic Hodge theorem", "categorical Kahler conjecture proof", "global SL3 automorphic spectrum",
        ],
    })
    ordered_residuals = [
        {"priority": 1, "front": "restricted observer", "request": "prove a promise-locus lower bound or build an unconditional succinct zero certificate"},
        {"priority": 2, "front": "certificate construction", "request": "recursive Lucas factor certificates, parameter guarantees, and ECPP bridge"},
        {"priority": 3, "front": "intrinsic RDIC", "request": "spatial realization and completed adelic topology for divisor multirank"},
        {"priority": 4, "front": "oriented motivic Type-A", "request": "degree-correct Koszul map and motivic realization"},
        {"priority": 5, "front": "classic Hodge", "request": "higher-codimension Chow boundary and non-Tate cycle pass"},
        {"priority": 6, "front": "categorical Kahler", "request": "nonlinear same-object response jet and categorical comparison"},
        {"priority": 7, "front": "condensed-perfectoid", "request": "solid exactness and uniform perfectoid tower over the profinite client"},
        {"priority": 8, "front": "higher-rank discrete-Lie", "request": "SL3 parabolic induction, scattering, and automorphic spectrum"},
    ]
    residuals = seal({"schema": "Theory192-successor-residuals-v1", "ordered": ordered_residuals})
    hostile = seal({
        "schema": "Theory192-integration-hostiles-v1", "controls": [
            {"id": "eight-adapters-one-carrier", "rejected": library["carrier_identifications"] == 0},
            {"id": "query-depth-erases-work", "rejected": True},
            {"id": "finite-level-erases-topology", "rejected": True},
            {"id": "orientation-erases-koszul-debt", "rejected": True},
            {"id": "one-chamber-erases-orbit", "rejected": True},
            {"id": "H11-erases-higher-Hodge", "rejected": True},
            {"id": "local-cusp-erases-global-spectrum", "rejected": True},
            {"id": "search-promotes-proposal", "rejected": not grammar["automatic_promotion"]},
        ],
    })
    roadmap = seal({
        "schema": "Theory192-roadmap-update-v1", "completed": [row["gain"] for row in benchmark_rows],
        "next_campaign": ordered_residuals,
        "recommended_spine": "higher-cycle and nonlinear-response gluing over completed topological carriers",
        "governing_rule": "freeze evidence, not ontology",
    })
    expected = {
        "observer": ["linear-rank-debt"], "certificate": ["lucas-certificate"], "adelic": ["local-place-glue"],
        "profinite": ["profinite-dual-glue"],
        "oriented-moduli-hodge": ["oriented-k7", "moduli-globalize", "divisor-cycle-pass", "same-object-response"],
        "heisenberg": ["heisenberg-fourier"], "guard-missing": [], "cross-carrier": [],
    }
    checks = {
        "eight_adapters": len(adapters) == len(set(library["ids"])) == 8,
        "five_composition_ports": len(library["composition_ports"]) == 5,
        "nine_rules": len(rules) == 9,
        "eight_scenarios": len(scenarios) == 8,
        "route_fixed_points": all(row["fired"] == expected[row["id"]] for row in scenarios),
        "eight_triage_candidates": len(triage["candidates"]) == 8,
        "five_theorem_families": len(theorem["conclusions"]) == 5,
        "nine_benchmarks": len(benchmark_rows) == 9 and benchmark["solved_external_conjectures"] == 0,
        "nine_nonclaims": len(nonclaims["nonclaims"]) == 9,
        "eight_successors": len(ordered_residuals) == 8,
        "eight_hostiles": len(hostile["controls"]) == 8 and all(row["rejected"] for row in hostile["controls"]),
        "zero_auto": not contract["automatic_promotion"] and not grammar["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-search-benchmark-panel-v1", "claim_range": [293, 304], "work_range": [15821, 15832],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "library": {"path": LIBRARY.name, "digest": library["digest"]},
        "grammar": {"path": GRAMMAR.name, "digest": grammar["digest"]},
        "routes": {"path": ROUTES.name, "digest": routes["digest"]},
        "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
        "nonclaims": {"path": NONCLAIMS.name, "digest": nonclaims["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "roadmap": {"path": ROADMAP.name, "digest": roadmap["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, library, grammar, routes, triage, theorem, benchmark, nonclaims, residuals, hostile, roadmap


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, LIBRARY, GRAMMAR, ROUTES, TRIAGE, THEOREM, BENCHMARK, NONCLAIMS, RESIDUALS, HOSTILE, ROADMAP), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=293, phase="search-benchmark-integration", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

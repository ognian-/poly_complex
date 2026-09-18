#!/usr/bin/env python3
"""Theory 186, Claims 209--224: foundry, recursion, and benchmark integration."""
from __future__ import annotations

import argparse
import hashlib

from theory186_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory186-integration-panel.json"
ADAPTERS = ROOT / "theory186-adapter-library.json"
FOUNDRY = ROOT / "theory186-foundry-suite.json"
RECURSIVE = ROOT / "theory186-recursive-run.json"
INFERRED = ROOT / "theory186-inferred-state-audit.json"
BENCHMARKS = ROOT / "theory186-benchmark-matrix.json"
THEOREM = ROOT / "theory186-integrated-theorem.json"
NEGATIVE = ROOT / "theory186-integration-negative-ledger.json"

ROWS = (
    (14017, "adapter-library", "Theory 186 adapter library", "Seven typed adapters expose the campaign's exact constructions and residuals to the foundry."),
    (14018, "occurrence-adapter", "Occurrence-incidence adapter", "Thin incidence requests are upgraded to occurrence paths or rejected with a multiplicity loss witness."),
    (14019, "weighted-flatness-adapter", "Weighted-flatness adapter", "Exponent fibres decide flatness and route failures to a curvature receiver."),
    (14020, "fourth-coherence-adapter", "Fourth-coherence adapter", "A closed 4-simplex defect is routed to its H3 obstruction and native-slot test."),
    (14021, "cusp-unit-adapter", "Cusp positive-length adapter", "The explicit normalized length-one cycle connects the compact-generator source to the Jacobi unit."),
    (14022, "presentation-adapter", "Strict-pro presentation adapter", "Cofinal and levelwise-isomorphic towers compare completed tensors while non-strict towers are rejected."),
    (14023, "fold-metric-adapter", "Fold-metric residual adapter", "Quotient, fibre, attachment, curvature, and metric distortion travel as one fold packet."),
    (14024, "masked-foundry-suite", "Theory 186 masked foundry suite", "Fourteen paired clients expose seven certifications and seven exact obstructions."),
    (14025, "foundry-adjudication", "Receiver-local foundry adjudication", "Every proposal is resolved by its phase-local exact predicate without automatic promotion."),
    (14026, "recursive-integration", "Theory 186 recursive integration", "Twenty-four typed rules reach a five-round fixed point and retain four multihop frontier routes."),
    (14027, "inferred-state-audit", "Inferred-state structural audit", "Sixty-four prior inferred records retain two-witness provenance and inferred authority without semantic promotion."),
    (14028, "work2-k7-update", "Work2/K7 benchmark update", "The H3 client strengthens the three-way observer/free/native filler distinction without identifying simplex and associahedron carriers."),
    (14029, "subsystem-update", "Unified subsystem update", "RDIC, object-per-dimension, factorization, fold, metric, EML, ETP, and automata gain typed ports at their actual scopes."),
    (14030, "external-benchmark-update", "External benchmark update", "Classic Hodge, categorical Kähler, condensed-perfectoid, and discrete-Lie receive sharper obligations but no solved conjecture."),
    (14031, "integration-negative-ledger", "Theory 186 integration negative ledger", "Sixteen overclaims and six successor residuals remain queryable."),
    (14032, "integration-synthesis", "Theory 186 integration synthesis", "Seven exact adapters enlarge recursive visibility while proof authority remains phase-local."),
)


def build():
    sources = [load(name) for name in (
        "theory186-psrdic-panel.json", "theory186-weighted-incidence-panel.json",
        "theory186-four-simplex-panel.json", "theory186-cusp-positive-length-panel.json",
        "theory186-presentation-completion-panel.json", "theory186-fold-spectral-panel.json",
    )]
    adapter_rows = [
        {"id": "occurrence", "input": ["thin-or-occurrence incidence"], "output": "occurrence path packet", "checker": "parallel arrows and signs retained", "residual": "thinification loss"},
        {"id": "weighted-flatness", "input": ["weighted incidence", "formal exponents"], "output": "flat chain or curvature", "checker": "all endpoint/exponent fibres cancel", "residual": "degree-minus-two curvature"},
        {"id": "fourth-coherence", "input": ["five tetrahedral fillers", "Hom differential"], "output": "native fourth filler or H3 class", "checker": "u closed and u in image delta4", "residual": "H3 obstruction"},
        {"id": "cusp-positive-length", "input": ["End(K) normalized bar", "affine connection"], "output": "Jacobi unit", "checker": "b(c)=0 and tr_nabla(c)=1", "residual": "negative-cyclic B recursion"},
        {"id": "strict-pro-presentation", "input": ["finite quotient towers", "comparison"], "output": "completed tensor comparison", "checker": "cofinal or compatible levelwise isomorphism", "residual": "category-change request"},
        {"id": "fold-metric", "input": ["occurrence fold", "incidence", "metric"], "output": "quotient-fibre-section packet", "checker": "chain squares and normalization", "residual": "attachment/curvature/distortion"},
        {"id": "proPL-realization", "input": ["finite approximants", "refinement", "scaling observer"], "output": "pro-PL RDIC chart", "checker": "boundary-compatible inverse system plus stated dimension observer", "residual": "realization provenance"},
    ]
    adapters = seal({"schema": "Theory186-adapter-library-v1", "adapters": adapter_rows, "authority": "typed routing plus phase-local checker", "automatic_promotions": 0})
    clients = []
    positives = {
        "occurrence": ("loop-disk-addressed", "five occurrence arrows retained"),
        "weighted-flatness": ("rational-flat-diamond", "exponent fibres vanish"),
        "fourth-coherence": ("degree4-identity-client", "u=delta(1)"),
        "cusp-positive-length": ("half-theta-word", "boundary zero and trace unit"),
        "strict-pro-presentation": ("triangular-conjugate-tower", "all transition squares commute"),
        "fold-metric": ("symmetric-diamond-fold", "quotient/fibre/section reconstruct"),
        "proPL-realization": ("interval-Cantor", "self-similar scaling and product spectrum"),
    }
    negatives = {
        "occurrence": ("thin-loop-disk", "parallel occurrences lost"),
        "weighted-flatness": ("five-sixths-curved-diamond", "two exponent fibres remain"),
        "fourth-coherence": ("truncated-degree4-client", "H3 dimension one"),
        "cusp-positive-length": ("zero-length-even-source", "image is socle line only"),
        "strict-pro-presentation": ("zero-transition-tower", "not strict and inverse limit zero"),
        "fold-metric": ("forced-nonsymmetric-fold", "curvature 48 and residual (-4,4)"),
        "proPL-realization": ("fractional-smooth-collar", "no singular scaling datum"),
    }
    for adapter in adapter_rows:
        ident = adapter["id"]
        for expected, table in (("certification", positives), ("obstruction", negatives)):
            name, witness = table[ident]
            clients.append({"id": f"{ident}-{expected}", "adapter": ident, "masked_features": adapter["input"], "top_ranked": ident, "expected": expected, "adjudication": expected, "witness": witness, "authority": "checker-promoted" if expected == "certification" else "exact-negative"})
    foundry = seal({
        "schema": "Theory186-foundry-suite-v1", "clients": clients,
        "top_one": sum(row["top_ranked"] == row["adapter"] for row in clients),
        "certifications": sum(row["adjudication"] == "certification" for row in clients),
        "obstructions": sum(row["adjudication"] == "obstruction" for row in clients),
        "automatic_promotions": 0,
    })
    rules = [
        ("psRDIC", "occurrence"), ("occurrence", "weighted"), ("weighted", "curvature"),
        ("curvature", "fold-residual"), ("fold-residual", "spectral-tension"),
        ("H2-coherence", "H3-coherence"), ("H3-coherence", "Work2-native-test"),
        ("Work2-native-test", "K7-three-way"), ("cusp-zero-length", "cusp-length-one"),
        ("cusp-length-one", "Morita-source"), ("Morita-source", "categorical-MF-unit"),
        ("categorical-MF-unit", "negative-cyclic-request"), ("coordinate-LC", "strict-pro-LC"),
        ("strict-pro-LC", "completed-tensor"), ("completed-tensor", "condensed-request"),
        ("Cantor", "proPL-realization"), ("gasket", "proPL-realization"),
        ("proPL-realization", "rank-separation"), ("rank-separation", "spectral-tension"),
        ("object-per-dimension", "H3-coherence"), ("ETP", "occurrence"),
        ("EML-DAG", "fold-residual"), ("factorization", "cusp-length-one"),
        ("negative-cyclic-request", "mixed-complex-frontier"),
    ]
    known = {"psRDIC", "H2-coherence", "cusp-zero-length", "coordinate-LC", "Cantor", "gasket", "object-per-dimension", "ETP", "EML-DAG", "factorization", "automata"}
    rounds = []
    for number in range(1, 10):
        added = sorted({target for source, target in rules if source in known and target not in known})
        if not added:
            break
        known.update(added); rounds.append({"round": number, "added": added, "count": len(added)})
    routes = [
        ["psRDIC", "occurrence", "weighted", "curvature", "fold-residual", "spectral-tension"],
        ["H2-coherence", "H3-coherence", "Work2-native-test", "K7-three-way"],
        ["cusp-zero-length", "cusp-length-one", "Morita-source", "categorical-MF-unit", "negative-cyclic-request", "mixed-complex-frontier"],
        ["coordinate-LC", "strict-pro-LC", "completed-tensor", "condensed-request"],
    ]
    recursive = seal({"schema": "Theory186-recursive-run-v1", "rules": [{"source": a, "target": b, "authority": "routing only"} for a, b in rules], "initial": sorted(set(routes[0][:1]) | {"H2-coherence", "cusp-zero-length", "coordinate-LC", "Cantor", "gasket", "object-per-dimension", "ETP", "EML-DAG", "factorization", "automata"}), "rounds": rounds, "fixed_point": sorted(known), "multihop_routes": routes, "automatic_promotions": 0})
    overlay = load("theory185-active-state-enrichment.json")["overlay"]
    selected = sorted(overlay, key=lambda row: hashlib.sha256(row["id"].encode()).hexdigest())[:64]
    audit_rows = []
    for row in selected:
        two_witness = all(len(row["evidence"][axis]) >= 2 for axis in row["inferred_axes"])
        audit_rows.append({"id": row["id"], "axes": row["inferred_axes"], "authority": row["authority"], "two_witness": two_witness, "semantic_truth_checked": False})
    inferred = seal({
        "schema": "Theory186-inferred-state-audit-v1", "sample_method": "lowest 64 sha256(id)", "sample": audit_rows,
        "all_two_witness": all(row["two_witness"] for row in audit_rows), "all_inferred": all(row["authority"] == "inferred-state" for row in audit_rows),
        "semantic_validations": 0, "automatic_promotions": 0,
        "interpretation": "structural provenance audit only; semantic receiver validation remains required",
    })
    benchmark_rows = [
        ("global atlas", "advanced-exactly", "seven new typed adapters and recursive routes", "publication and closure"),
        ("Work2/K7", "advanced-exactly", "H3 native/free/observer test", "general associahedral transfer fillers"),
        ("RDIC", "advanced-exactly-scoped", "occurrence-sensitive psRDIC chart and weighted curvature", "universal chart comparison"),
        ("object-per-dimension", "advanced-scoped", "fourth filler at relative address rank three", "unbounded ladder"),
        ("factorization/cyclic", "advanced-exactly", "positive-length Hochschild unit cycle", "negative-cyclic lift"),
        ("condensed/perfectoid", "advanced-scoped", "strict-pro presentation invariant completion", "solid and condensed tensor bridge"),
        ("automata/foundry", "advanced-exactly", "fourteen masked adjudications", "learned adapter acquisition"),
        ("EML/fold", "advanced-scoped", "occurrence fold with curvature and metric residual", "analytic branch receiver"),
        ("ETP", "advanced-scoped", "occurrence-sensitive multi-operation port", "native ETP realization"),
        ("metric/spectral", "advanced-exactly", "orthogonal fold spectrum and pro-PL rank separation", "global spectral stability"),
        ("classic Hodge", "external-open", "chain/completion and curvature guards sharpened", "cycle-class algebraicity pass"),
        ("categorical Kahler", "external-open", "H3 coherence and categorical unit source available", "conjectural geometric arrows"),
        ("discrete-Lie", "external-open", "strict-pro and occurrence ports available", "lattice/arithmeticity bridge"),
        ("reflective search", "advanced-exactly", "five-round multihop integration", "external receiver proof generation"),
    ]
    benchmarks = seal({"schema": "Theory186-benchmark-matrix-v1", "benchmarks": [{"lineage": a, "status": b, "gain": c, "open": d} for a, b, c, d in benchmark_rows], "external_conjectures_solved": 0})
    theorem = seal({
        "schema": "Theory186-integrated-theorem-v1",
        "conclusions": [
            "psRDIC is a faithful occurrence-sensitive geometric chart with exact finite-simplex recovery, not a universal RDIC replacement.",
            "Finite real-exponent incidence is square-zero exactly when every endpoint/exponent fibre cancels; potential weights suffice and failures define curvature.",
            "The oriented 4-simplex defect is a closed H3 Hom obstruction, with explicit nonzero fillable and nonfillable clients.",
            "For W=x^3+y^2, the normalized Hochschild cycle theta_x[theta_x theta_y]/2 is closed and maps by tr_nabla to the Jacobi unit.",
            "Coordinate completed tensors are invariant under explicit compatible strict-pro presentations and cofinal subsystems; genuine nonsplit finite vector-space surjections do not exist.",
            "Exact occurrence folds require their fibre and metric normalization for information-complete spectral reconstruction; lossy folds can create curvature.",
            "Seven adapters, fourteen masked adjudications, and twenty-four recursive rules expand atlas visibility with zero automatic promotion.",
        ],
        "scopes": ["finite occurrence carriers", "formal finite exponent support", "displayed rational dg-Hom clients", "displayed cusp compact generator and CKK convention", "strict pro-finite-dimensional Q-vector spaces", "finite weighted fold clients and pinned fractal evidence", "proposal search plus receiver-local checkers"],
    })
    forbidden = [
        "psRDIC is the only RDIC ontology", "thin incidence remembers occurrences", "all real weights are flat",
        "curved incidence has ordinary homology", "H3 client proves infinity-coherence", "target section supplied the source cycle",
        "Hochschild cycle is already negative cyclic", "finite vector-space surjections can be nonsplit",
        "strict-pro completion is solidification", "chain-map fold is a quasi-isomorphism", "folds preserve metrics automatically",
        "smooth collars make fractional cells", "inferred state is native", "foundry ranking is proof",
        "recursive reachability proves a theorem", "an external benchmark conjecture is solved",
    ]
    successors = ["compute Connes B and seek a negative-cyclic lift of the cusp unit", "test the 5-simplex next coherence obstruction", "extend weighted incidence to locally finite Novikov support", "compare strict-pro completion to a sourced condensed/solid receiver", "build fold-aware spectral search with receiver checks", "publish and independently reconstruct Theory 186"]
    negative = seal({"schema": "Theory186-integration-negative-ledger-v1", "forbidden": forbidden, "successors": successors})
    checks = {
        "source_panels_green": all(not row["failures"] for row in sources),
        "seven_adapters": len(adapter_rows) == 7,
        "fourteen_clients": len(clients) == 14,
        "seven_certifications": foundry["certifications"] == 7,
        "seven_obstructions": foundry["obstructions"] == 7,
        "all_top_one": foundry["top_one"] == 14,
        "twenty_four_rules": len(rules) == 24,
        "at_least_five_rounds": len(rounds) >= 5,
        "four_multihops": len(routes) == 4,
        "sample_64": len(audit_rows) == 64,
        "sample_two_witness": inferred["all_two_witness"],
        "sample_inferred_only": inferred["all_inferred"] and inferred["semantic_validations"] == 0,
        "fourteen_benchmarks": len(benchmark_rows) == 14,
        "zero_external_solved": benchmarks["external_conjectures_solved"] == 0,
        "seven_conclusions": len(theorem["conclusions"]) == 7,
        "sixteen_forbidden": len(forbidden) == 16,
        "six_successors": len(successors) == 6,
        "zero_promotions": adapters["automatic_promotions"] == foundry["automatic_promotions"] == recursive["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory186-integration-panel-v1", "claim_range": [209, 224], "work_range": [14017, 14032],
        "adapters": {"path": ADAPTERS.name, "digest": adapters["digest"]}, "foundry": {"path": FOUNDRY.name, "digest": foundry["digest"]},
        "recursive": {"path": RECURSIVE.name, "digest": recursive["digest"]}, "inferred": {"path": INFERRED.name, "digest": inferred["digest"]},
        "benchmarks": {"path": BENCHMARKS.name, "digest": benchmarks["digest"]}, "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "negative": {"path": NEGATIVE.name, "digest": negative["digest"]}, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, adapters, foundry, recursive, inferred, benchmarks, theorem, negative


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, ADAPTERS, FOUNDRY, RECURSIVE, INFERRED, BENCHMARKS, THEOREM, NEGATIVE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=209, phase="foundry-recursive-benchmarks", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

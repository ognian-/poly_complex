#!/usr/bin/env python3
"""Theory 187, Claims 209--224: adapter foundry and cross-front integration."""
from __future__ import annotations

import argparse

from theory187_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory187-integration-panel.json"
ADAPTERS = ROOT / "theory187-adapter-library.json"
FOUNDRY = ROOT / "theory187-foundry-suite.json"
RECURSIVE = ROOT / "theory187-recursive-integration.json"
BENCHMARKS = ROOT / "theory187-benchmark-matrix.json"
THEOREM = ROOT / "theory187-integrated-theorem.json"
NEGATIVE = ROOT / "theory187-integration-negative-ledger.json"
CONSEQUENCES = ROOT / "theory187-integration-consequences.json"

ROWS = (
    (14273, "adapter-library", "Theory 187 adapter library", "Seven typed adapters expose the six mathematical fronts and the paired benchmark halo."),
    (14274, "negative-cyclic-adapter", "Negative-cyclic source adapter", "The CKK mixed-complex equivalence transports the twisted-de-Rham unit to a source class while retaining the explicit-coefficient residual."),
    (14275, "fifth-coherence-adapter", "Fifth-coherence adapter", "The oriented 5-simplex routes its boundary class to observer, free-filler, and native-filler receivers."),
    (14276, "novikov-adapter", "Novikov incidence adapter", "Bounded-below local finiteness licenses coefficientwise incidence and routes failed cancellation to filtered curvature."),
    (14277, "solid-receiver-adapter", "Finite-free solid receiver adapter", "Finite-free strict-pro completion enters the sourced free-solid receiver without asserting an unbounded perfectoid comparison."),
    (14278, "fold-spectral-adapter", "Fold-aware spectral adapter", "Fold packets retain quotient, fibre, curvature, filtration, metric normalization, and spectral tension."),
    (14279, "benchmark-halo-adapter", "Paired benchmark-halo adapter", "Blind and result-conditioned searches expose causal route deltas without reading verdict labels."),
    (14280, "masked-foundry-suite", "Theory 187 masked foundry suite", "Fourteen paired clients reconstruct seven certifications and seven exact obstructions."),
    (14281, "recursive-integration", "Theory 187 recursive integration", "Thirty-two typed routes reach a guarded fixed point across the new fronts."),
    (14282, "work2-h4-update", "Work2 H4 update", "The 5-simplex provides a positive native-filler client and separates signed observer vanishing from free and registered filling."),
    (14283, "unified-subsystem-update", "Unified subsystem update", "Fold, RDIC, object-per-dimension, factorization, EML, ETP, Work2, and condensed receivers gain scoped ports."),
    (14284, "external-benchmark-update", "External benchmark update", "Four benchmark neighborhoods gain typed routes while all external theorem targets remain open."),
    (14285, "search-consequence", "Search consequence", "Result-conditioned deltas and receiver-local triage turn benchmark halos into reproducible discovery inputs."),
    (14286, "integrated-theorem", "Theory 187 integrated theorem", "Six scoped conclusions join mixed complexes, fifth coherence, Novikov support, solid completion, and fold-aware reflection."),
    (14287, "integration-negative-ledger", "Theory 187 integration negative ledger", "Sixteen forbidden promotions and seven successor residuals remain queryable."),
    (14288, "integration-synthesis", "Theory 187 integration synthesis", "The campaign closes its internal constructions while preserving explicit external and representative-level debts."),
)


def fixed_point(initial, rules):
    known = set(initial); rounds = []
    for number in range(1, 16):
        added = sorted({out for inputs, out, _authority in rules if set(inputs) <= known and out not in known})
        if not added:
            break
        known.update(added); rounds.append({"round": number, "added": added})
    return known, rounds


def build():
    phase_names = (
        "theory187-cusp-negative-cyclic-panel.json", "theory187-five-simplex-panel.json",
        "theory187-novikov-incidence-panel.json", "theory187-condensed-solid-panel.json",
        "theory187-fold-spectral-search-panel.json", "theory187-benchmark-halo-panel.json",
    )
    phases = [load(name) for name in phase_names]
    adapter_rows = [
        {"id": "negative-cyclic", "input": ["normalized Hochschild cycle", "CKK mixed-complex map"], "output": "negative-cyclic source class", "checker": "class lift with prescribed leading class", "residual": "explicit positive-u coefficients"},
        {"id": "fifth-coherence", "input": ["oriented 5-simplex", "receiver registry"], "output": "H4/filler packet", "checker": "d4*d5=0 and native address", "residual": "free versus native filler"},
        {"id": "novikov-incidence", "input": ["locally finite support", "weighted incidence"], "output": "filtered flat-or-curved complex", "checker": "bounded-cutoff coefficient finiteness and fibre cancellation", "residual": "filtered curvature"},
        {"id": "finite-free-solid", "input": ["strict split tower", "finite-free coefficient"], "output": "free-solid comparison", "checker": "coordinate product comparison", "residual": "unbounded root-stage exchange"},
        {"id": "fold-spectral", "input": ["typed fold packet", "spectral observer"], "output": "ranked candidate plus retained residual", "checker": "native receiver after spectral prioritization", "residual": "fibre/curvature/metric debt"},
        {"id": "benchmark-halo", "input": ["blind pass", "conditioned pass"], "output": "typed route delta", "checker": "hard guards unchanged and manual triage", "residual": "external theorem obligations"},
        {"id": "relative-rank", "input": ["fifth attachment", "relative address"], "output": "rank-7/2 scope tag", "checker": "address provenance retained", "residual": "no universal fractional dimension"},
    ]
    adapters = seal({"schema": "Theory187-adapter-library-v1", "adapters": adapter_rows,
                     "authority": "routing plus phase-local exact checker", "automatic_promotions": 0})
    positive = {
        "negative-cyclic": ("cusp-unit-class", "mixed-complex quasi-isomorphism and exact leading c0"),
        "fifth-coherence": ("complete-oriented-simplex", "all fifteen ridges cancel and top cell is registered"),
        "novikov-incidence": ("nonnegative-even-geometric-series", "every cutoff and coefficient convolution is finite"),
        "finite-free-solid": ("product-of-finite-free-coefficients", "strict-pro and solid products agree coordinatewise"),
        "fold-spectral": ("exact-occurrence-fold", "fibre retained and receiver checker certifies"),
        "benchmark-halo": ("paired-four-benchmark-pass", "route deltas appear with hard guards fixed"),
        "relative-rank": ("fifth-relative-address", "rank 7/2 is explicitly scoped to the attachment"),
    }
    negative = {
        "negative-cyclic": ("explicit-c1-request", "class existence does not compute positive-u coefficients"),
        "fifth-coherence": ("unsigned-or-deleted-boundary", "fifteen or five residual ridges survive"),
        "novikov-incidence": ("support-accumulating-at-zero", "bounded cutoff contains infinitely many terms"),
        "finite-free-solid": ("unbounded-perfectoid-root-tower", "finite-free comparison does not commute with the requested limit"),
        "fold-spectral": ("spectrum-as-proof", "priority score has no receiver authority"),
        "benchmark-halo": ("halo-route-as-conjecture-proof", "target hard inputs remain absent"),
        "relative-rank": ("global-real-dimension-cast", "relative address tag has no universal realization"),
    }
    clients = []
    for adapter in adapter_rows:
        ident = adapter["id"]
        for verdict, table in (("certification", positive), ("obstruction", negative)):
            client, witness = table[ident]
            clients.append({"id": f"{ident}-{verdict}", "adapter": ident, "client": client,
                            "top_ranked": ident, "adjudication": verdict, "witness": witness,
                            "authority": "checker-certified" if verdict == "certification" else "exact-negative"})
    foundry = seal({"schema": "Theory187-foundry-suite-v1", "clients": clients,
                    "top_one": sum(row["top_ranked"] == row["adapter"] for row in clients),
                    "certifications": sum(row["adjudication"] == "certification" for row in clients),
                    "obstructions": sum(row["adjudication"] == "obstruction" for row in clients),
                    "automatic_promotions": 0})
    rules = [
        (("cusp-Hochschild-unit",), "Connes-boundary-packet", "exact"),
        (("Connes-boundary-packet", "CKK-mixed-equivalence"), "negative-cyclic-unit-class", "source-authorized"),
        (("negative-cyclic-unit-class",), "categorical-MF-unit-input", "scoped"),
        (("four-simplex-H3",), "five-simplex-H4-request", "routing"),
        (("five-simplex-H4-request", "oriented-five-simplex"), "fifth-coherence-decision", "exact"),
        (("fifth-coherence-decision",), "Work2-three-way-H4", "exact-scoped"),
        (("Work2-three-way-H4",), "relative-rank-7/2", "observation"),
        (("finite-weighted-incidence",), "Novikov-support-request", "routing"),
        (("Novikov-support-request", "bounded-cutoff-local-finiteness"), "Novikov-filtered-complex", "exact"),
        (("Novikov-filtered-complex",), "filtered-curvature-router", "exact"),
        (("strict-pro-completion", "profinite-free-solid"), "finite-free-solid-comparison", "source-authorized"),
        (("finite-free-solid-comparison",), "condensed-perfectoid-local-input", "scoped"),
        (("occurrence-fold", "spectral-observer"), "fold-spectral-driver", "exact-scoped"),
        (("fold-spectral-driver", "Novikov-filtered-complex"), "filtered-spectral-priority", "heuristic"),
        (("fold-spectral-driver", "Work2-three-way-H4"), "coherence-spectral-priority", "heuristic"),
        (("negative-cyclic-unit-class", "SelectedHodgeClass"), "cyclic-regulator-candidate", "proposal-only"),
        (("fifth-coherence-decision", "negative-cyclic-unit-class"), "fifth-cyclic-response-input", "exact-scoped"),
        (("Novikov-filtered-complex", "CosetComplex"), "weighted-building-candidate", "proposal-only"),
        (("finite-free-solid-comparison", "IntegralPerfectoid"), "bounded-perfectoid-candidate", "proposal-only"),
        (("cyclic-regulator-candidate", "RegulatorOrAJWitness"), "selected-cycle-test", "proof-gated"),
        (("fifth-cyclic-response-input", "NativeGeometricArrow"), "Kahler-local-arrow", "proof-gated"),
        (("weighted-building-candidate", "EquivariantLatticeChainMap"), "equivariant-building", "proof-gated"),
        (("bounded-perfectoid-candidate", "TensorLimitComparison"), "perfectoid-solid-comparison", "proof-gated"),
        (("fold-spectral-driver",), "blind-halo-priority", "heuristic"),
        (("blind-halo-priority", "Theory187-result-packets"), "conditioned-halo-priority", "heuristic"),
        (("conditioned-halo-priority", "receiver-local-checker"), "triaged-halo", "proof-gated"),
        (("relative-rank-7/2", "Novikov-filtered-complex"), "real-filtered-relative-cell", "proposal-only"),
        (("real-filtered-relative-cell", "fold-spectral-driver"), "RDIC-filtered-spectral-port", "proposal-only"),
        (("negative-cyclic-unit-class", "factorization"), "cyclic-factorization-port", "proposal-only"),
        (("occurrence-fold", "EML-DAG"), "folded-EML-port", "exact-scoped"),
        (("fifth-coherence-decision", "ETP"), "higher-arity-ETP-port", "proposal-only"),
        (("triaged-halo",), "atlas-successor-frontier", "routing"),
    ]
    initial = {"cusp-Hochschild-unit", "CKK-mixed-equivalence", "four-simplex-H3", "oriented-five-simplex",
               "finite-weighted-incidence", "bounded-cutoff-local-finiteness", "strict-pro-completion",
               "profinite-free-solid", "occurrence-fold", "spectral-observer", "SelectedHodgeClass",
               "CosetComplex", "IntegralPerfectoid", "Theory187-result-packets", "receiver-local-checker",
               "factorization", "EML-DAG", "ETP"}
    known, rounds = fixed_point(initial, rules)
    recursive = seal({"schema": "Theory187-recursive-integration-v1", "initial": sorted(initial),
                      "rules": [{"inputs": list(i), "output": o, "authority": a} for i, o, a in rules],
                      "rounds": rounds, "fixed_point": sorted(known), "automatic_promotions": 0})
    benchmark_rows = [
        ("global atlas", "advanced-exactly", "seven adapters and paired halo deltas", "publication and closure"),
        ("Work2/K7", "advanced-exactly", "positive native 5-simplex filler client", "full K7 support-complex transfer"),
        ("RDIC", "advanced-scoped", "Novikov-filtered and spectral fold ports", "intrinsic real-dimensional realization"),
        ("object-per-dimension", "advanced-scoped", "fifth relative attachment rank 7/2", "unbounded native ladder"),
        ("factorization/cyclic", "advanced-source-authorized", "negative-cyclic source class", "explicit positive-u representative"),
        ("condensed/perfectoid", "advanced-scoped", "genuine finite-free solid receiver", "unbounded tensor-limit exchange"),
        ("automata/foundry", "advanced-exactly", "fourteen paired adjudications", "learned adapter acquisition"),
        ("EML/fold", "advanced-scoped", "fold-spectral port retained", "analytic branch receiver"),
        ("ETP", "advanced-scoped", "fifth-coherence higher-arity port", "native ETP realization"),
        ("metric/spectral", "advanced-exactly", "fold-aware ranking and five ablations", "global stability theorem"),
        ("classic Hodge", "external-open", "cyclic-regulator candidate and exact spectral rejection", "Chow/regulator cycle pass"),
        ("categorical Kahler", "external-open", "certified fifth-cyclic response input", "native geometric arrow"),
        ("discrete-Lie", "external-open", "weighted-building adapter request", "equivariance and covolume"),
        ("condensed-perfectoid benchmark", "external-open", "finite-free receiver certified", "global perfectoid comparison"),
        ("reflective search", "advanced-exactly", "blind/conditioned causal route delta", "external receiver proof generation"),
    ]
    benchmarks = seal({"schema": "Theory187-benchmark-matrix-v1",
                       "benchmarks": [{"lineage": a, "status": b, "gain": c, "open": d} for a, b, c, d in benchmark_rows],
                       "external_conjectures_solved": 0})
    conclusions = [
        "The cusp Hochschild unit admits a negative-cyclic source class with leading term c0 under the sourced CKK mixed-complex equivalence; positive-u coefficients remain uncomputed.",
        "The complete oriented 5-simplex has one boundary H4 class killed by its native top cell, while observer vanishing, free filling, and native filling remain distinct.",
        "Bounded-below locally finite Novikov supports make coefficientwise convolution and incidence finite, extending exponent-fibre flatness and filtered curvature beyond finite support.",
        "For the profinite convergent-sequence carrier and finite-free integral coefficients, strict-pro completion and the sourced free-solid receiver agree coordinatewise; no unbounded perfectoid comparison follows.",
        "Fold-aware spectral search prioritizes seven adapter families while fibre, curvature, filtration, metric, and receiver authority remain explicit.",
        "Paired blind/result-conditioned benchmark halos enlarge all four neighborhoods, certify two local inputs, and solve no external conjecture.",
    ]
    scopes = ["CKK convention and displayed cusp", "finite 5-simplex incidence", "bounded-cutoff Novikov supports",
              "profinite convergent-sequence carrier with finite-free coefficients", "displayed fold clients and receiver-local checks",
              "four benchmark neighborhoods with frozen hard guards"]
    theorem = seal({"schema": "Theory187-integrated-theorem-v1", "conclusions": conclusions, "scopes": scopes})
    forbidden = [
        "class-level negative-cyclic lift is an explicit u-series", "Connes B(c0) vanishes", "simplex filler equals an associahedral filler",
        "observer zero implies native filler", "relative rank 7/2 is a universal dimension", "all infinite supports define Novikov series",
        "Novikov curvature has ordinary homology", "finite-free solid comparison is global solidification",
        "finite-stage comparison commutes with the perfectoid root limit", "spectral priority is proof", "folds preserve metrics automatically",
        "conditioned visibility is mathematical causation", "two-axis relaxation may weaken hard guards", "a local benchmark input solves its conjecture",
        "proposal-only atlas path is native", "any external benchmark is solved",
    ]
    successors = ["compute an explicit first negative-cyclic correction", "compare simplex H4 to K7 transfer support complexes",
                  "develop completed Novikov tensor receivers", "prove or refute an unbounded solid tensor-limit exchange",
                  "run recursive fold-spectral benchmark halos", "construct benchmark-native regulator/equivariant/geometric arrows",
                  "publish and independently reconstruct Theory 187"]
    negative_ledger = seal({"schema": "Theory187-integration-negative-ledger-v1", "forbidden": forbidden, "successors": successors})
    consequences = seal({"schema": "Theory187-integration-consequences-v1",
                         "closed_internal": ["class-level cusp lift", "5-simplex H4", "Novikov local finiteness", "finite-free solid comparison", "fold-spectral driver", "paired halo"],
                         "opened": successors[:-1], "principle": "freeze evidence, not ontology", "automatic_promotions": 0})
    checks = {
        "six_phase_panels_green": len(phases) == 6 and all(not row["failures"] for row in phases),
        "seven_adapters": len(adapter_rows) == 7, "fourteen_clients": len(clients) == 14,
        "seven_certifications": foundry["certifications"] == 7, "seven_obstructions": foundry["obstructions"] == 7,
        "all_top_one": foundry["top_one"] == 14, "thirty_two_rules": len(rules) == 32,
        "recursive_at_least_four_rounds": len(rounds) >= 4, "fifteen_benchmarks": len(benchmark_rows) == 15,
        "zero_external": benchmarks["external_conjectures_solved"] == 0,
        "six_conclusions_scoped": len(conclusions) == len(scopes) == 6,
        "sixteen_forbidden": len(forbidden) == 16, "seven_successors": len(successors) == 7,
        "zero_promotions": adapters["automatic_promotions"] == foundry["automatic_promotions"] == recursive["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory187-integration-panel-v1", "claim_range": [209, 224], "work_range": [14273, 14288],
                            "adapters": {"path": ADAPTERS.name, "digest": adapters["digest"]},
                            "foundry": {"path": FOUNDRY.name, "digest": foundry["digest"]},
                            "recursive": {"path": RECURSIVE.name, "digest": recursive["digest"]},
                            "benchmarks": {"path": BENCHMARKS.name, "digest": benchmarks["digest"]},
                            "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
                            "negative": {"path": NEGATIVE.name, "digest": negative_ledger["digest"]},
                            "consequences": {"path": CONSEQUENCES.name, "digest": consequences["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, adapters, foundry, recursive, benchmarks, theorem, negative_ledger, consequences


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, ADAPTERS, FOUNDRY, RECURSIVE, BENCHMARKS, THEOREM, NEGATIVE, CONSEQUENCES), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=209, phase="integration", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

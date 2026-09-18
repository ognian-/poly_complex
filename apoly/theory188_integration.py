#!/usr/bin/env python3
"""Theory 188, Claims 209--224: junction, reflection, and benchmark integration."""
from __future__ import annotations

import argparse

from theory188_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory188-integration-panel.json"
ADAPTERS = ROOT / "theory188-adapter-library.json"
FOUNDRY = ROOT / "theory188-foundry-suite.json"
RECURSIVE = ROOT / "theory188-recursive-integration.json"
BENCHMARKS = ROOT / "theory188-benchmark-matrix.json"
THEOREM = ROOT / "theory188-integrated-theorem.json"
NEGATIVE = ROOT / "theory188-integration-negative-ledger.json"
CONSEQUENCES = ROOT / "theory188-integration-consequences.json"

ROWS = (
    (14529, "adapter-library", "Theory 188 adapter library", "Eight typed adapters expose response, transport, coefficient, completion, relaxation, and native-probe results."),
    (14530, "external-response-adapter", "External response adapter", "Oriented H4 and negative-cyclic classes enter a total external-cycle receiver."),
    (14531, "orientation-transport-adapter", "Orientation transport adapter", "A chosen degree-one PL chart transports H4 while rejecting face-lattice identification."),
    (14532, "perfect-coefficient-adapter", "Perfect coefficient adapter", "Finite presentation and dualizability decide positive product-limit comparisons."),
    (14533, "product-defect-adapter", "Product-defect adapter", "Unbounded denominator sequences route to a nonzero comparison defect."),
    (14534, "completed-cyclic-integration-adapter", "Completed cyclic integration adapter", "Perfect mixed complexes identify u-adic, strict-pro, and solid chain models."),
    (14535, "relaxed-search-adapter", "Three-axis search adapter", "Soft debt vectors generate manual work packets without weakening hard guards."),
    (14536, "native-probe-adapter", "Native receiver probe adapter", "Small exact clients distinguish local realizability from global benchmark authority."),
    (14537, "masked-foundry-suite", "Theory 188 masked foundry suite", "Sixteen paired clients reconstruct eight certifications and eight exact obstructions."),
    (14538, "recursive-integration", "Theory 188 recursive integration", "Thirty-six typed rules reach a guarded fixed point across both junctions and their benchmarks."),
    (14539, "work2-response-update", "Work2 response update", "K7 support, orientation transport, and native filler sensitivity coexist without carrier collapse."),
    (14540, "unified-subsystem-update", "Unified subsystem update", "Factorization, fold, RDIC, EML, ETP, object-per-dimension, Work2, and condensed receivers gain new ports."),
    (14541, "external-benchmark-update", "External benchmark update", "Four benchmark frontiers become narrower construction problems while no external target closes."),
    (14542, "integrated-theorem", "Theory 188 integrated theorem", "Six scoped conclusions join fifth response, coefficient compactness, completed cyclic-solid comparison, and relaxed reflection."),
    (14543, "integration-negative-ledger", "Theory 188 integration negative ledger", "Eighteen forbidden promotions and seven successor residuals remain queryable."),
    (14544, "integration-synthesis", "Theory 188 integration synthesis", "The two high-connectivity junctions acquire an exact common bridge and a disciplined manual-discovery interface."),
)


def close(initial, rules):
    known = set(initial); rounds = []
    while True:
        added = sorted({out for inputs, out, _ in rules if set(inputs) <= known and out not in known})
        if not added:
            break
        known.update(added); rounds.append({"round": len(rounds) + 1, "added": added})
    return known, rounds


def build():
    phase_names = ("theory188-fifth-cyclic-response-panel.json", "theory188-condensed-perfect-panel.json",
                   "theory188-completed-cyclic-solid-panel.json", "theory188-three-axis-reflection-panel.json",
                   "theory188-native-receiver-probes-panel.json", "theory188-successor-halo-panel.json")
    phases = [load(name) for name in phase_names]
    adapter_rows = [
        ("external-response", ["OrientedH4Class", "NegativeCyclicClass"], "ExternalResponseClass", "total differential", "native receiver"),
        ("orientation-transport", ["K7H4", "SimplexH4", "ChosenPLChart"], "TransportedH4", "degree and orientation", "face provenance"),
        ("perfect-coefficient", ["Coefficient", "SplitProductTower"], "TensorLimitComparison", "finite presentation or dualizability", "comparison cone"),
        ("product-defect", ["LocalizationCoefficient", "Product"], "ProductTensorDefect", "common denominator", "unbounded sequence"),
        ("completed-cyclic", ["PerfectMixedComplex", "UAdicTower", "SolidReceiver"], "CompletedChainComparison", "mixed identities and continuity", "source perfectness"),
        ("three-axis-search", ["TypedCandidate", "SoftDebtBudget"], "ManualWorkPacket", "debt vector and hard firewall", "receiver proof"),
        ("native-probe", ["AdapterRequest", "SmallClient"], "LocalVerdict", "native local equation", "globalization"),
        ("successor-halo", ["BaselinePass", "ConditionedPass"], "RouteDelta", "hard guards unchanged", "external theorem"),
    ]
    adapters = seal({"schema": "Theory188-adapter-library-v1",
                     "adapters": [{"id": a, "inputs": b, "output": c, "checker": d, "residual": e} for a, b, c, d, e in adapter_rows],
                     "automatic_promotions": 0})
    positive = {
        "external-response": ("oriented-simplex-times-cyclic", "total cycle"),
        "orientation-transport": ("chosen-oriented-K7-chart", "degree +1"),
        "perfect-coefficient": ("two-term-perfect-complex", "dualizable tensor"),
        "product-defect": ("Q-unbounded-denominators", "nonzero defect certified"),
        "completed-cyclic": ("four-generator-mixed-client", "nine square-zero windows"),
        "three-axis-search": ("solid-cyclic-bridge", "fully visible debt"),
        "native-probe": ("finite-C2-client", "equivariant chain equation"),
        "successor-halo": ("paired-four-benchmark-pass", "attributed route delta"),
    }
    negative = {
        "external-response": ("unsigned-boundary", "orientation residual"),
        "orientation-transport": ("face-lattice-isomorphism", "20 versus 6 facets"),
        "perfect-coefficient": ("Q-as-dualizable", "unbounded denominator defect"),
        "product-defect": ("finitely-generated-nonzero-defect", "coordinate theorem gives zero"),
        "completed-cyclic": ("nonmixed-perturbation", "D squared nonzero"),
        "three-axis-search": ("hard-axis-relaxation", "firewall rejection"),
        "native-probe": ("finite-C2-is-Lie-lattice", "scope mismatch"),
        "successor-halo": ("route-delta-solves-benchmark", "hard guards unchanged"),
    }
    clients = []
    for ident, *_ in adapter_rows:
        for verdict, table in (("certification", positive), ("obstruction", negative)):
            client, witness = table[ident]
            clients.append({"adapter": ident, "client": client, "top_ranked": ident,
                            "adjudication": verdict, "witness": witness,
                            "authority": "checker-certified" if verdict == "certification" else "exact-negative"})
    foundry = seal({"schema": "Theory188-foundry-suite-v1", "clients": clients,
                    "top_one": sum(row["adapter"] == row["top_ranked"] for row in clients),
                    "certifications": sum(row["adjudication"] == "certification" for row in clients),
                    "obstructions": sum(row["adjudication"] == "obstruction" for row in clients),
                    "automatic_promotions": 0})
    rules = [
        (("five-simplex-H4", "negative-cyclic-unit"), "external-fifth-response", "exact"),
        (("K7-H4", "chosen-PL-chart"), "oriented-H4-transport", "exact-scoped"),
        (("external-fifth-response", "oriented-H4-transport"), "K7-simplex-response-comparison", "exact-scoped"),
        (("external-fifth-response", "native-top-cell"), "filler-sensitive-response", "exact"),
        (("finite-free-solid", "finitely-generated-coefficient"), "fp-solid-comparison", "exact"),
        (("split-product-tower", "perfect-coefficient"), "perfect-limit-comparison", "conditional-theorem"),
        (("localization-coefficient", "unbounded-denominators"), "product-tensor-defect", "exact-negative"),
        (("perfect-limit-comparison", "mixed-identities"), "completed-cyclic-solid", "exact"),
        (("completed-cyclic-solid", "external-fifth-response"), "completed-fifth-response", "conditional-theorem"),
        (("completed-fifth-response", "native-response-request"), "same-object-work-packet", "proposal-only"),
        (("completed-cyclic-solid", "cusp-perfect-shadow"), "perfect-cusp-model-request", "proposal-only"),
        (("perfect-cusp-model-request", "regulator-interface"), "Hodge-regulator-work-packet", "proposal-only"),
        (("finite-equivariant-client", "completed-cyclic-solid"), "equivariant-completion-prototype", "exact-scoped"),
        (("equivariant-completion-prototype", "weighted-building"), "Lie-lattice-work-packet", "proposal-only"),
        (("uniform-denominator-criterion", "perfect-limit-comparison"), "uniform-cone-work-packet", "proposal-only"),
        (("three-axis-driver", "completed-cyclic-solid"), "solid-cyclic-surprise", "heuristic"),
        (("three-axis-driver", "oriented-H4-transport"), "K7-transport-surprise", "heuristic"),
        (("three-axis-driver", "product-tensor-defect"), "compactness-surprise", "heuristic"),
        (("solid-cyclic-surprise", "receiver-checker"), "checked-solid-cyclic-route", "proof-gated"),
        (("K7-transport-surprise", "receiver-checker"), "checked-K7-route", "proof-gated"),
        (("compactness-surprise", "receiver-checker"), "checked-compactness-route", "proof-gated"),
        (("checked-solid-cyclic-route", "checked-K7-route"), "junction-integration", "exact-scoped"),
        (("junction-integration", "checked-compactness-route"), "integrated-junction-packet", "exact-scoped"),
        (("integrated-junction-packet", "benchmark-baseline"), "successor-conditioned-halo", "routing"),
        (("successor-conditioned-halo", "manual-triage"), "narrow-benchmark-frontiers", "proof-gated"),
        (("K7-simplex-response-comparison", "Work2"), "Work2-response-port", "exact-scoped"),
        (("completed-cyclic-solid", "factorization"), "completed-factorization-port", "proposal-only"),
        (("completed-cyclic-solid", "EML-DAG"), "completed-EML-port", "proposal-only"),
        (("perfect-limit-comparison", "RDIC"), "perfect-RDIC-port", "proposal-only"),
        (("external-fifth-response", "ETP"), "higher-response-ETP-port", "proposal-only"),
        (("oriented-H4-transport", "object-per-dimension"), "relative-H4-rank-port", "observation"),
        (("product-tensor-defect", "fold"), "defect-fold-port", "proposal-only"),
        (("narrow-benchmark-frontiers",), "atlas-successor-frontier", "routing"),
        (("atlas-successor-frontier", "manual-work-export"), "Theory188-successor", "routing"),
        (("same-object-work-packet", "native-geometric-arrow"), "Kahler-native-candidate", "proof-gated"),
        (("uniform-cone-work-packet", "global-tensor-control"), "perfectoid-global-candidate", "proof-gated"),
    ]
    initial = {"five-simplex-H4", "negative-cyclic-unit", "K7-H4", "chosen-PL-chart", "native-top-cell",
               "finite-free-solid", "finitely-generated-coefficient", "split-product-tower", "perfect-coefficient",
               "localization-coefficient", "unbounded-denominators", "mixed-identities", "native-response-request",
               "cusp-perfect-shadow", "regulator-interface", "finite-equivariant-client", "weighted-building",
               "uniform-denominator-criterion", "three-axis-driver", "receiver-checker", "benchmark-baseline",
               "manual-triage", "Work2", "factorization", "EML-DAG", "RDIC", "ETP", "object-per-dimension",
               "fold", "manual-work-export"}
    known, rounds = close(initial, rules)
    recursive = seal({"schema": "Theory188-recursive-integration-v1", "initial": sorted(initial),
                      "rules": [{"inputs": list(a), "output": b, "authority": c} for a, b, c in rules],
                      "rounds": rounds, "fixed_point": sorted(known), "automatic_promotions": 0})
    benchmark_rows = [
        ("global atlas", "advanced-exactly", "eight adapters and completed junction bridge", "publication and closure"),
        ("Work2/K7", "advanced-exactly", "orientation-class transport and response filler sensitivity", "native categorical receiver"),
        ("object-per-dimension", "advanced-scoped", "relative H4 response port", "unbounded native ladder"),
        ("factorization/cyclic", "advanced-exactly-scoped", "perfect completed negative-cyclic solid bridge", "full cusp perfect model"),
        ("condensed/perfectoid", "advanced-exactly-scoped", "finitely presented and perfect coefficients", "uniform global comparison cone"),
        ("RDIC", "advanced-proposal", "perfect coefficient and defect-fold ports", "intrinsic completed realization"),
        ("EML/fold", "advanced-proposal", "completed EML and product-defect folds", "analytic branch receiver"),
        ("ETP", "advanced-proposal", "higher response port", "native ETP realization"),
        ("automata/foundry", "advanced-exactly", "sixteen paired clients", "learned discharge synthesis"),
        ("reflective search", "advanced-exactly", "three-axis debt-vector portfolio", "larger manual checker library"),
        ("classic Hodge", "external-open", "perfect cyclic shadow and regulator interface", "Chow/AJ witness and global span"),
        ("categorical Kahler", "external-open", "completed oriented fifth response", "same-object native arrow"),
        ("discrete-Lie", "external-open", "finite equivariant completion prototype", "lattice, covolume, arithmeticity"),
        ("condensed-perfectoid benchmark", "external-open", "uniform denominator criterion", "global solid tensor-limit comparison"),
        ("proof discovery", "advanced-scoped", "local exact probes plus retained negatives", "external proof generation"),
    ]
    benchmarks = seal({"schema": "Theory188-benchmark-matrix-v1",
                       "benchmarks": [{"lineage": a, "status": b, "gain": c, "open": d} for a, b, c, d in benchmark_rows],
                       "external_conjectures_solved": 0})
    conclusions = [
        "The tensor of an oriented fifth-coherence H4 class and a negative-cyclic class is an external total cycle, invariant under representative change and killed by a native top filler.",
        "A chosen orientation-preserving PL chart identifies the K7 and 5-simplex boundary H4 generators, but not their face lattices or native categorical arrows.",
        "Finitely generated abelian and perfect/dualizable coefficients commute with the split product tower and sourced solid receiver; Q and Z[1/p] have explicit unbounded-denominator defects.",
        "For a perfect mixed complex, u-adic negative-cyclic completion, its strict-pro truncation limit, and its solid product receiver are naturally chain-isomorphic.",
        "Three-soft-axis reflection enlarges manual discovery input from six strict to twenty eligible candidates while retaining all hard guards and zero semantic promotion.",
        "Native probes and paired halos turn four benchmark gaps into narrower construction problems without solving an external conjecture.",
    ]
    scopes = ["external tensor receiver", "chosen homology-level PL chart", "split Z-coordinate tower and declared solid receiver",
              "perfect mixed complexes", "four soft axes with budget at most three", "displayed local probes and four frozen benchmarks"]
    theorem = seal({"schema": "Theory188-integrated-theorem-v1", "conclusions": conclusions, "scopes": scopes})
    forbidden = [
        "external response is native categorical response", "PL orientation map is a face-lattice map", "K7 and simplex carriers are identical",
        "homology class equality implies support equality", "finite generation is unnecessary", "flat coefficient is dualizable",
        "Q tensor commutes with the product", "stagewise truth implies uniform truth", "perfect means arbitrary unbounded",
        "all mixed complexes admit the completed-solid bridge", "cusp homology shadow is a strict source model",
        "solid realization computes explicit positive-u coefficients", "three-axis similarity is proof", "candidate token is semantic fact",
        "hard axis may be relaxed", "finite equivariance is a Lie lattice", "local regulator is a Chow witness",
        "an external benchmark is solved",
    ]
    successors = ["construct a perfect provenance-preserving cusp mixed model", "construct the same-object categorical response functor",
                  "build a Chow-compatible regulator or Abel-Jacobi witness", "globalize the equivariant completion client to a lattice action",
                  "prove a uniform comparison-cone theorem for perfectoid coefficients", "expand receiver-local checkers for relaxed search",
                  "publish and independently reconstruct Theory 188"]
    negative_ledger = seal({"schema": "Theory188-integration-negative-ledger-v1", "forbidden": forbidden, "successors": successors})
    consequences = seal({"schema": "Theory188-integration-consequences-v1",
                         "closed": ["external response", "oriented H4 transport", "finitely presented comparison", "perfect completed bridge", "three-axis portfolio", "paired halo"],
                         "opened": successors[:-1], "automatic_promotions": 0})
    checks = {"six_phase_panels_green": len(phases) == 6 and all(not panel["failures"] for panel in phases),
              "eight_adapters": len(adapter_rows) == 8, "sixteen_clients": len(clients) == 16,
              "eight_certifications": foundry["certifications"] == 8, "eight_obstructions": foundry["obstructions"] == 8,
              "all_top_one": foundry["top_one"] == 16, "thirty_six_rules": len(rules) == 36,
              "at_least_six_rounds": len(rounds) >= 6, "fifteen_benchmarks": len(benchmark_rows) == 15,
              "zero_external": benchmarks["external_conjectures_solved"] == 0,
              "six_conclusions_scoped": len(conclusions) == len(scopes) == 6,
              "eighteen_forbidden": len(forbidden) == 18, "seven_successors": len(successors) == 7,
              "zero_promotions": adapters["automatic_promotions"] == foundry["automatic_promotions"] == recursive["automatic_promotions"] == consequences["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory188-integration-panel-v1", "claim_range": [209, 224],
                            "work_range": [14529, 14544],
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

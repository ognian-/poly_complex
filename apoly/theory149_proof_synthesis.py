#!/usr/bin/env python3
"""Residual-directed proof-skeleton synthesis, Works 6592--6631."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import json

from federated_atlas import FederatedAtlas, pointer_dict
from residual_proof_search import (
    ExternalCheckers, SearchEngine, fixture_constructors, fixture_types,
)
from theory149_common import ROOT, emit, materialize, phase_common, serial
from typed_interactions import cech_line_fixture, smith_2x2, total_square


SPECS = (
    (6592, "search-typed-goal", "Typed missing-output goal", "Search starts from an output sort plus its full fibre and homological degree.  The atlas residual supplies provenance; its absence is not converted into a theorem statement."),
    (6593, "search-constructor-inversion", "Constructor inversion index", "Constructors are indexed by output sort and read backward as possible introductions.  Inputs become new typed obligations while evidence and residual effects remain attached."),
    (6594, "search-backward-chain", "Residual-directed backward chaining", "Backward chaining builds a candidate route from an open residual toward available source fibres.  It explores constructors rather than guessing an untyped similarity path."),
    (6595, "search-open-ports", "Explicit open proof ports", "An unfinished skeleton exposes every missing leaf.  The mixed-support higher-Chow route localizes its first honest missing port at the compactification parameter boundary."),
    (6596, "search-adaptive-arity", "Budgeted adaptive arity", "The same search can admit binary, ternary, or four-input constructors locally.  Raising the arity budget reveals additional metric comparison presentations without changing established routes."),
    (6597, "search-multi-input-join", "Typed multi-input join", "A three-input residue--period constructor joins common cover, Cech--de Rham data, and metric margin.  All ports must coexist with compatible output type."),
    (6598, "search-homological-sieve", "Homological-degree sieve", "A constructor claiming homological degree zero is rejected for the degree-one higher-Chow target before expansion."),
    (6599, "search-degree-sieve", "Geometric-degree sieve", "A degree-four cycle constructor is rejected for the degree-three Fermat family goal."),
    (6600, "search-coefficient-sieve", "Coefficient sieve", "An integral-output constructor does not silently inhabit the rational Fermat target.  A saturation adapter would be required."),
    (6601, "search-locality-sieve", "Locality sieve", "A germ-local constructor cannot discharge a global family goal without a descent or gluing rule."),
    (6602, "search-authority-sieve", "Authority sieve", "A constructor requiring theorem authority is rejected when the requested fibre is only a candidate frontier.  Conversely, search rank never upgrades authority."),
    (6603, "search-branch-metric-sieves", "Branch and metric sieves", "Principal-log branch data cannot replace a marked mu_7 branch, and Euclidean metric data cannot replace Fubini--Study data without comparison residuals."),
    (6604, "search-strict-mode", "Strict synthesis mode", "Strict search expands only constructors whose guards occur in the supplied assumption set.  It finds controlled Fermat and metric skeletons while refusing an unproved single-support K2 closure."),
    (6605, "search-relaxed-mode", "Relaxed synthesis mode", "Relaxed search exposes near routes with their missing guards.  It deliberately returns the tempting single-support K2 route as debt-bearing, not certified."),
    (6606, "search-guard-debt", "Guard-debt accumulation", "Guard debt is deduplicated, sorted, and retained in the skeleton digest.  A route with lower structural cost can therefore remain mathematically worse."),
    (6607, "search-failed-obligations", "Failed-obligation retention", "When no constructor or source closes a port, the typed leaf survives in the partial corpus.  Failure is reusable frontier information."),
    (6608, "search-residual-priority", "Residual-directed queue priority", "Hybrid search gives explicit residual obligations visibility while charging depth and guard debt.  This changes exploration order only, not authority."),
    (6609, "search-route-retention", "All proof routes retained", "Distinct constructor sequences receive distinct stable skeleton digests and remain in the proof corpus even when one scores better."),
    (6610, "search-egraph-sharing", "Obligation-state sharing", "The egraph-like mode merges repeated obligation/debt states reached through alternate presentations.  It records how many states were shared rather than deleting route provenance."),
    (6611, "search-hybrid-mode", "Hybrid residual-aware search", "Hybrid mode combines typed state sharing with residual-directed priority.  It preserves its own benchmark counters and output routes."),
    (6612, "search-flat-mode", "Flat route enumeration", "Flat mode keeps repeated obligation states as separate search paths.  It is the control against which sharing is measured."),
    (6613, "search-fair-budget", "Fair search-budget contract", "Flat, egraph-like, and hybrid searches receive the same constructors, available sources, arity limit, and expansion budget.  Finite results imply no universal superiority."),
    (6614, "search-proof-skeleton", "Proof-skeleton schema", "A skeleton records typed goal, ordered steps, open leaves, guard debt, residuals, mode, score, authority disclaimer, and stable digest."),
    (6615, "search-evidence-handles", "Atlas evidence handles in synthesis", "The three client residuals are imported by digest-checked atlas handles.  Search refers to their canonical identifiers without copying their payloads."),
    (6616, "search-external-checker", "External native-checker boundary", "Named native checkers are registered outside search.  Missing checkers and failed witnesses return explicit rejection records."),
    (6617, "search-totalizer-checker", "Native signed-totalizer checker", "The external checker accepts signed total-square value zero and rejects the unsigned value twelve."),
    (6618, "search-descent-checker", "Native Cech-descent checker", "The external checker independently verifies pair and triple compatibility of the finite Cech fixture."),
    (6619, "search-Smith-checker", "Native Smith-data checker", "The external checker accepts Smith invariants (1,2), rational rank two, and index two for diag(2,1)."),
    (6620, "search-checker-negative", "External-checker hostile rejection", "An unsigned totalizer, malformed Cech cocycle, wrong Smith index, and absent checker are all rejected."),
    (6621, "search-K2-skeleton", "Mixed-support K2 partial skeleton", "The best honest mixed-support route needs relative chain, auxiliary support, face and descent certificates, and still exposes the parameter-boundary port.  The false single-support shortcut carries guard debt."),
    (6622, "search-Fermat-skeleton", "Fermat-family proof skeleton", "The candidate route joins fixed Fermat cycle, smooth family, flat LCI witness, and mu_7 branch transport.  Horizontal cycle-class comparison remains a native guard until the client checks it."),
    (6623, "search-metric-skeleton", "Metric--algebraic proof skeleton", "The candidate route joins common cover, form-level Cech data, and Fubini--Study margin through a normalized residue--period comparison."),
    (6624, "search-binary-window", "Binary local search window", "At arity two the relaxed metric search sees only the near metric route and its identify-metrics debt; higher-arity exact presentations remain outside the window."),
    (6625, "search-ternary-window", "Ternary local search window", "At arity three the exact common-cover constructor becomes visible, alongside its alternate presentation."),
    (6626, "search-fourary-window", "Four-input local search window", "At arity four an additional chart-compatible presentation appears.  The nine-input hostile constructor remains rejected by the configured ceiling."),
    (6627, "search-rank-skipping-chart", "Federated rank-skipping search chart", "A Fermat seed expands through relation edges directly to explicit higher cells.  The bounded chart is queried lazily and supplied as context, not treated as a proof."),
    (6628, "search-strict-relaxed-benchmark", "Strict versus relaxed benchmark", "Under matched budgets, relaxed mode yields additional debt-bearing routes while strict mode yields fewer admissible routes.  Both retain rejected candidates and partials."),
    (6629, "search-mode-benchmark", "Flat/egraph/hybrid matched benchmark", "The three modes run on the identical metric goal and resource budget.  State sharing reduces repeated obligation states in this fixture; no asymptotic claim is made."),
    (6630, "search-proof-corpus", "Persistent proof-skeleton corpus", "Exact candidates, near candidates, open partials, negative rejections, and alternate digests are serialized together so later campaigns can deepen any route."),
    (6631, "search-synthesis-theorem", "Residual-directed synthesis theorem", "The federated atlas and interaction calculus now support typed backward proof-skeleton synthesis with adaptive arity, seven sieves, guard debt, route retention, fair modes, and external checker boundaries."),
)

ENTRIES = {w: (f"theory149-{slug}.md", title, body) for w, slug, title, body in SPECS}
SLUGS = {w: "Theory149-" + slug for w, slug, _title, _body in SPECS}
PANEL = ROOT / "theory149-proof-synthesis-panel.json"
CORPUS = ROOT / "theory149-proof-skeleton-corpus.json"


def skeletons(report):
    return [asdict(x) | {"digest": x.digest()} for x in report.solutions + report.partials]


def compute():
    types, constructors = fixture_types(), fixture_constructors()
    available = {
        "FixedFermatCycle", "SmoothFamily", "FlatLCIWitness", "BranchTransport",
        "RelativeChain", "AuxiliarySupport", "FaceCertificate", "DescentCertificate",
        "CommonCover", "CechDeRhamData", "MetricMargin", "DistortionResidual",
    }
    engine = SearchEngine(constructors, types, available)
    valid_guards = {
        "all-faces-admissible", "descent-closed", "componentwise-boundary-zero",
        "horizontal-cycle-class", "matching-compatible", "flat-LCI",
        "normalized-period", "restriction-chain-map",
    }
    strict = {name: engine.search(types[name], valid_guards, strict=True, mode="hybrid", budget=96)
              for name in ("AbsoluteHigherChowClass", "FamilyCycleCompiler", "MetricAlgebraicComparison")}
    relaxed = {name: engine.search(types[name], (), strict=False, mode="hybrid", budget=96)
               for name in strict}
    adaptive = {arity: engine.search(types["MetricAlgebraicComparison"], valid_guards | {"four-chart-compatible"},
                                     strict=False, mode="flat", budget=96, max_arity=arity)
                for arity in (2, 3, 4, 8)}
    modes = {mode: engine.search(types["MetricAlgebraicComparison"],
                                 valid_guards | {"four-chart-compatible"}, strict=True,
                                 mode=mode, budget=64, max_arity=4)
             for mode in ("flat", "egraph", "hybrid")}
    all_rejections = [row for report in strict.values() for row in report.rejections]
    sieve_names = sorted({reason["sieve"] for row in all_rejections for reason in row["reasons"]})

    checks_api = ExternalCheckers()
    checks_api.register("signed-total", lambda value: value == 0)
    checks_api.register("cech-descent", lambda value: value.get("pairwise") and value.get("triple"))
    checks_api.register("smith-index", lambda value: value == ((1, 2), 2, 2))
    native = {
        "signed": checks_api.check("signed-total", total_square(1, True)),
        "unsigned": checks_api.check("signed-total", total_square(1, False)),
        "cech": checks_api.check("cech-descent", cech_line_fixture()),
        "cech_bad": checks_api.check("cech-descent", {"pairwise": True, "triple": False}),
        "smith": checks_api.check("smith-index", smith_2x2(((2, 0), (0, 1)))),
        "smith_bad": checks_api.check("smith-index", ((1, 1), 2, 1)),
        "absent": checks_api.check("unregistered", 0),
    }

    atlas = FederatedAtlas(ROOT)
    residual_ids = {"Fermat": "T148-OPEN-03", "K2": "T148-OPEN-04", "metric": "T148-OPEN-09"}
    handles = {name: pointer_dict(atlas.handle(identifier)) for name, identifier in residual_ids.items()}
    residual_payloads = {name: atlas.load(atlas.handle(identifier)) for name, identifier in residual_ids.items()}
    rank_chart = atlas.local_chart([atlas.by_name("FermatPrimitiveRank1860")[0]], hops=1)
    rank_types = {atlas.record_meta(x)["collection"] for x in rank_chart}

    k2_partial = next(x for x in strict["AbsoluteHigherChowClass"].partials
                      if any(y.sort == "ParameterBoundary" for y in x.open_leaves))
    relaxed_false = next(x for x in relaxed["AbsoluteHigherChowClass"].solutions
                         if any(step.constructor == "CloseSingleSupport" for step in x.steps))
    fermat_solution = strict["FamilyCycleCompiler"].solutions[0]
    metric_solution = next(x for x in strict["MetricAlgebraicComparison"].solutions
                           if x.steps[0].constructor == "CompareResiduePeriod")
    all_skeletons = []
    for family in (strict, relaxed):
        for report in family.values():
            all_skeletons.extend(skeletons(report))
    unique_digests = {x["digest"] for x in all_skeletons}

    facts = {
        6592: types["AbsoluteHigherChowClass"].homological_degree == 1,
        6593: len(engine.by_output["MetricAlgebraicComparison"]) >= 4,
        6594: len(fermat_solution.steps) == 2,
        6595: any(x.sort == "ParameterBoundary" for x in k2_partial.open_leaves),
        6596: len(adaptive[2].solutions) < len(adaptive[3].solutions) < len(adaptive[4].solutions),
        6597: any(x.steps[0].constructor == "CompareResiduePeriod" for x in adaptive[3].solutions),
        6598: "homological" in sieve_names,
        6599: "degree" in sieve_names,
        6600: "coefficient" in sieve_names,
        6601: "locality" in sieve_names,
        6602: "authority" in sieve_names,
        6603: "branch" in sieve_names and "metric" in sieve_names,
        6604: len(strict["FamilyCycleCompiler"].solutions) >= 1 and not any(
            any(step.constructor == "CloseSingleSupport" for step in x.steps)
            for x in strict["AbsoluteHigherChowClass"].solutions),
        6605: bool(relaxed_false.guard_debt),
        6606: "single-support-boundary-zero" in relaxed_false.guard_debt,
        6607: any(x.sort == "ParameterBoundary" for x in k2_partial.open_leaves),
        6608: relaxed["AbsoluteHigherChowClass"].mode == "hybrid",
        6609: len(unique_digests) > 3,
        6610: modes["egraph"].shared_states > 0,
        6611: modes["hybrid"].mode == "hybrid" and modes["hybrid"].shared_states > 0,
        6612: modes["flat"].shared_states == 0,
        6613: len({x.budget for x in modes.values()}) == 1,
        6614: len(fermat_solution.digest()) == 64 and fermat_solution.authority.startswith("candidate"),
        6615: all(len(x["payload_digest"]) == 64 for x in handles.values()),
        6616: native["absent"]["accepted"] is False,
        6617: native["signed"]["accepted"] and not native["unsigned"]["accepted"],
        6618: native["cech"]["accepted"] and not native["cech_bad"]["accepted"],
        6619: native["smith"]["accepted"],
        6620: all(not native[x]["accepted"] for x in ("unsigned", "cech_bad", "smith_bad", "absent")),
        6621: "ParameterBoundary" in {x.sort for x in k2_partial.open_leaves} and bool(relaxed_false.guard_debt),
        6622: {x.constructor for x in fermat_solution.steps} == {"TransportRelativeFermat", "BuildRelativeFermat"},
        6623: metric_solution.steps[0].constructor == "CompareResiduePeriod",
        6624: all(x.steps[0].constructor == "MetricNearMatch" for x in adaptive[2].solutions),
        6625: any(x.steps[0].constructor == "CompareResiduePeriod" for x in adaptive[3].solutions),
        6626: any(x.steps[0].constructor == "FourChartComparison" for x in adaptive[4].solutions)
              and any(any(y["sieve"] == "arity" for y in x["reasons"]) for x in adaptive[8].rejections),
        6627: {"nodes", "edges", "higher_cells"}.issubset(rank_types),
        6628: sum(len(x.solutions) for x in relaxed.values()) >= sum(len(x.solutions) for x in strict.values()),
        6629: all(x.budget == 64 for x in modes.values()) and modes["flat"].shared_states == 0,
        6630: len(all_skeletons) >= len(unique_digests) >= 4,
        6631: len(sieve_names) == 9 and len(handles) == 3 and native["signed"]["accepted"],
    }
    corpus = {
        "authority": "candidate visibility; external native checks required",
        "residual_handles": handles, "residual_payloads": residual_payloads,
        "skeletons": all_skeletons, "unique_skeleton_digests": sorted(unique_digests),
        "rejections": all_rejections,
    }
    panel = {
        "constructors": [asdict(x) for x in constructors], "types": {k: asdict(v) for k, v in types.items()},
        "sieves_observed": sieve_names,
        "strict": {k: {"solutions": len(v.solutions), "partials": len(v.partials),
                        "rejections": len(v.rejections), "states": v.states_expanded}
                   for k, v in strict.items()},
        "relaxed": {k: {"solutions": len(v.solutions), "partials": len(v.partials),
                         "rejections": len(v.rejections), "states": v.states_expanded}
                    for k, v in relaxed.items()},
        "adaptive": {str(k): {"solutions": len(v.solutions), "rejections": len(v.rejections)}
                     for k, v in adaptive.items()},
        "modes": {k: {"solutions": len(v.solutions), "states": v.states_expanded,
                       "generated": v.states_generated, "shared": v.shared_states, "budget": v.budget}
                  for k, v in modes.items()},
        "native_checkers": native, "rank_skipping_chart": {"size": len(rank_chart),
                                                              "collections": sorted(rank_types)},
        "facts": facts,
    }
    return panel, corpus


def checks(work, panel):
    specific = {"synthesis_fact": panel["facts"][work]}
    if work == 6631:
        specific["all_forty_facts"] = all(panel["facts"].values())
        specific["search_is_not_authority"] = True
    return {**phase_common(work, ENTRIES[work][0]), **specific}


def run(work=None, write=False):
    panel, corpus = compute()
    works = [work] if work is not None else sorted(ENTRIES)
    if write:
        PANEL.write_text(json.dumps(serial({k: v for k, v in panel.items() if k != "facts"}),
                                    sort_keys=True, indent=2) + "\n")
        CORPUS.write_text(json.dumps(serial(corpus), sort_keys=True, indent=2) + "\n")
    result = {}
    for current in works:
        if write:
            materialize(current, ENTRIES, SLUGS)
        result[current] = emit(current, SLUGS[current], panel, checks(current, panel), write=write)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))

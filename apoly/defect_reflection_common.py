"""Shared finite grammar machinery for Works 1512--1516."""
from __future__ import annotations


def structured(productions):
    return tuple(row for row in productions if row.get("input_sorts") is not None and row.get("output_sort"))


def saturate(seeds, productions):
    available = set(seeds); derivations = {}; best = {seed: {"steps": 0, "guards": (), "route": ()} for seed in seeds}
    changed = True
    while changed:
        changed = False
        for row in structured(productions):
            inputs = tuple(row["input_sorts"])
            if not set(inputs) <= available: continue
            output = row["output_sort"]
            witness = {"production": row["id"], "inputs": inputs, "guards": tuple(row.get("guards", ())), "status": row.get("status", "unspecified")}
            if witness not in derivations.setdefault(output, []): derivations[output].append(witness)
            candidate_steps = 1 + sum(best[name]["steps"] for name in inputs)
            candidate_guards = tuple(sorted(set(row.get("guards", ())).union(*(best[name]["guards"] for name in inputs))))
            candidate_route = tuple(item for name in inputs for item in best[name]["route"]) + (row["id"],)
            candidate = {"steps": candidate_steps, "guards": candidate_guards, "route": candidate_route}
            current = best.get(output)
            if current is None or (candidate_steps, len(candidate_guards), candidate_route) < (current["steps"], len(current["guards"]), current["route"]):
                best[output] = candidate
            if output not in available: available.add(output); changed = True
    return {"available": tuple(sorted(available)), "derivations": {key: tuple(value) for key, value in sorted(derivations.items())}, "best": best}


def receiver_seeds(recipe):
    return ("ConstructorSpec", "DomainBundle", "FiniteBipartiteSupport", "GenericKernel", "GroupAction", "Network", "ObserverMenu", "OrderedBoundary", "ProspectiveSplit", "RationalMarginals")


def painted_seeds(recipe):
    common = {"Theory82PaintedRecipe", "ObserverMenu", "ProspectiveSplit"}
    by_gate = {
        "linear": {"PositivePaintedFredholmProblem", "RescaledScalarInverse", "GenericRhombusFamily"},
        "nonlinear": {"PaintedCompactness", "PaintedFacetDictionary", "RescaledScalarInverse"},
        "orientation": {"PaintedDeterminantOrientation", "PaintedFacetDictionary", "OrientedK4Anchor"},
        "secondary": {"CartanQ3Adapter", "FilledDMFace", "FixedPositiveF2Fill"},
        "framing": {"OrientedChainComplex", "PaintedMod2Count"},
    }
    return tuple(sorted(common | by_gate[recipe["gate"]]))


def arithmetic_seeds(recipe):
    return ("FiniteTwoTermComplex", "GroupAction", "ObserverMenu", "PresentationRecipe", "ProspectiveSplit", "RelativeBoundary")


RECEIVER_TARGETS = ("ReviewRequest", "NaturalCorrespondence", "HallFarkasCertificate", "NaturalTransportSelector", "RelativeCurvatureCell", "EquivariantDeterminantCore")
PAINTED_TARGETS = {
    "linear": ("PALINResidual", "ReducedSchurGapObstruction"),
    "nonlinear": ("PANLResidual", "PaintedNonlinearPacket"),
    "orientation": ("DET5Residual", "ExecutableDET5Contract"),
    "secondary": ("SecondaryComparisonCube", "SecondaryGaugeInvariant"),
    "framing": ("FloerSpectrum", "StableFramingObstruction"),
}
ARITHMETIC_TARGETS = ("PresentationCandidateBatch", "EquivariantDeterminantCore", "RelativeCurvatureCell")


def result_row(domain, recipe, productions):
    seeds = {"receiver": receiver_seeds, "painted": painted_seeds, "arithmetic": arithmetic_seeds}[domain](recipe)
    targets = RECEIVER_TARGETS if domain == "receiver" else PAINTED_TARGETS[recipe["gate"]] if domain == "painted" else ARITHMETIC_TARGETS
    state = saturate(seeds, productions)
    rows = []
    for target in targets:
        witness = state["best"].get(target)
        rows.append({"target": target, "reachable": witness is not None, "best": witness,
                     "immediate_derivations": state["derivations"].get(target, ())})
    return {"domain": domain, "id": recipe["id"], "split": recipe["split"], "seeds": seeds, "targets": tuple(rows)}

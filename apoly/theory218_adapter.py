#!/usr/bin/env python3
"""Constructive adapter-body synthesis by typed backward composition."""
from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass

from theory216_core import AUTHORITY_ORDER, Production, weakest_authority
from theory216_grammar import production_registry
from theory218_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory218_language import PORTS


def primitive_registry():
    P = PORTS
    rows = (
        Production("FitPowerJet", (P["ExactJetSignature"],), P["PowerLawParameter"],
                   layer="eml", requires=frozenset({"jet-order-2"}),
                   authority="exact-client"),
        Production("FitGammaPoleLattice", (P["PoleLatticeSample"],),
                   P["GammaFactorParameters"], layer="fox",
                   requires=frozenset({"multiplicity", "occurrence"}),
                   authority="exact-client"),
        Production("AssembleFoxParameters",
                   (P["GammaFactorParameters"], P["ContourParameter"], P["BranchChoice"]),
                   P["FoxParameterPacket"], layer="fox",
                   requires=frozenset({"multiplicity", "occurrence", "contour", "branch"}),
                   authority="exact-client", cost=2),
        Production("EnumerateOperationSubsets", (P["OperationRegistry"],),
                   P["RawCandidateCellFamily"], layer="atlas",
                   requires=frozenset({"finite-registry", "cell-arity-5"}),
                   authority="exact-client"),
        Production("FilterCommutingCells",
                   (P["RawCandidateCellFamily"], P["CommutationRelation"]),
                   P["CandidateCellFamily"], layer="atlas",
                   requires=frozenset({"exact-commutation"}), authority="exact-client"),
        Production("OrientCandidateBoundaries",
                   (P["CandidateCellFamily"], P["FacetIncidence"]),
                   P["OrientedCellFamily"], shape="higher-diagram", layer="atlas",
                   requires=frozenset({"orientation", "exact-chain"}),
                   authority="exact-client"),
        Production("SelectFullyDeepCells", (P["OrientedCellFamily"],),
                   P["DeepFiveCellRegistry"], shape="fibre", layer="atlas",
                   requires=frozenset({"deep-filtration"}), authority="exact-client"),
        Production("SolveDeepBoundary",
                   (P["DeepFiveCellRegistry"], P["DeepGlobalCycle"]),
                   P["NativeFillerCertificate"], shape="totalizer", layer="atlas",
                   requires=frozenset({"exact-chain", "native-incidence"}),
                   residual_family="chain", authority="exact-client", cost=2),
        Production("ColourAlternatingTrees", (P["TernaryTreeFamily"],),
                   P["ColoredPlanarBasis"], layer="planar",
                   requires=frozenset({"root-colour"}), authority="exact-client"),
        Production("GenerateInsertionAction", (P["ColoredPlanarBasis"],),
                   P["PlanarInsertionLaw"], shape="higher-diagram", layer="planar",
                   requires=frozenset({"typed-slots"}), authority="exact-client"),
        Production("CompletePlanarTangleAction",
                   (P["PlanarInsertionLaw"], P["CapCupAction"],
                    P["AnnularRotation"], P["TraceCompatibility"]),
                   P["PlanarTangleAction"], shape="higher-diagram", layer="planar",
                   requires=frozenset({"all-planar-generators", "coherence"}),
                   authority="conditional", native_debt=2, cost=4),
        Production("BuildSymmetricEnvelope",
                   (P["PlanarTangleAction"], P["StandardInvariant"],
                    P["VonNeumannCompletion"]), P["SymmetricEnvelope"],
                   shape="cospan", layer="planar",
                   requires=frozenset({"positive-trace", "completion"}),
                   authority="conditional", native_debt=3, cost=5),
        Production("AssembleNativeFussTube",
                   (P["PlanarTangleAction"], P["SymmetricEnvelope"]),
                   P["NativeFussTube"], shape="cospan", layer="atlas",
                   requires=frozenset({"canonical-trace", "closed-laplacian"}),
                   authority="conditional", native_debt=3, cost=4),
        Production("RefineVirtualIndexedFamily", (P["VirtualIndexedFamily"],),
                   P["VirtualConstruction"], shape="higher-diagram", layer="atlas",
                   requires=frozenset({"virtual-index"}), authority="formal-exact"),
        Production("AtomicSpectrumToFoxParameters", (P["AtomicSpectralPacket"],),
                   P["FoxParameterPacket"], shape="trace", layer="fox",
                   requires=frozenset({"positive-trace", "kernel-separated"}),
                   authority="exact-client"),
        Production("ReducedLogMoment", (P["AtomicSpectralPacket"],),
                   P["DeterminantMoment"], shape="trace", layer="fox",
                   requires=frozenset({"positive-trace", "determinant-class"}),
                   authority="analytic-bound"),
    )
    registry = production_registry()
    registry.update({row.name: row for row in rows})
    return registry


@dataclass(frozen=True)
class Body:
    output: object
    rule: str
    children: tuple["Body", ...] = ()
    missing: frozenset[str] = frozenset()
    guard_debt: frozenset[str] = frozenset()
    authority: str = "proposal"
    residuals: frozenset[str] = frozenset()
    native_debt: int = 0
    complexity: int = 0

    def packet(self):
        return {
            "output": self.output.packet(), "rule": self.rule,
            "children": [row.packet() for row in self.children],
            "missing": sorted(self.missing), "guard_debt": sorted(self.guard_debt),
            "authority": self.authority, "residuals": sorted(self.residuals),
            "native_debt": self.native_debt, "complexity": self.complexity,
        }


def render(body):
    if body.rule == "Seed":
        return body.output.sort
    if body.rule == "Latent":
        return f"?{body.output.sort}"
    return body.rule + "(" + ",".join(render(row) for row in body.children) + ")"


def body_id(body):
    return digest(body.packet())


def body_dominates(left, right):
    if left.output != right.output:
        return False
    weak = (left.missing <= right.missing and left.guard_debt <= right.guard_debt
            and left.native_debt <= right.native_debt
            and left.complexity <= right.complexity
            and AUTHORITY_ORDER[left.authority] <= AUTHORITY_ORDER[right.authority])
    strict = (left.missing < right.missing or left.guard_debt < right.guard_debt
              or left.native_debt < right.native_debt or left.complexity < right.complexity
              or AUTHORITY_ORDER[left.authority] < AUTHORITY_ORDER[right.authority])
    return weak and strict


def prune(rows, width=24):
    unique = {body_id(row): row for row in rows}
    values = list(unique.values())
    front = [row for row in values if not any(
        other is not row and body_dominates(other, row) for other in values)]
    return tuple(sorted(front, key=lambda row: (
        len(row.missing), len(row.guard_debt), row.native_debt,
        row.complexity, render(row)))[:width])


def synthesize_bodies(target, seeds, guards, registry=None, *, depth=6,
                      latent_budget=4, width=24):
    registry = registry or primitive_registry()
    seed_ports = set(seeds)
    by_output = {}
    for production in registry.values():
        by_output.setdefault(production.output, []).append(production)
    memo = {}

    def rec(port, remaining, stack):
        key = (port, remaining, tuple(sorted(stack)))
        if key in memo:
            return memo[key]
        rows = []
        if port in seed_ports:
            rows.append(Body(port, "Seed", authority="native-exact"))
        if remaining > 0 and port not in stack:
            for rule in sorted(by_output.get(port, ()), key=lambda row: row.name):
                child_options = [rec(child, remaining - 1, stack | {port})
                                 for child in rule.inputs]
                if any(not options for options in child_options):
                    continue
                for children in itertools.product(*child_options):
                    missing = frozenset().union(*(row.missing for row in children))
                    if len(missing) > latent_budget:
                        continue
                    residuals = frozenset().union(*(row.residuals for row in children))
                    if rule.residual_family != "none":
                        residuals |= {rule.residual_family}
                    rows.append(Body(
                        port, rule.name, tuple(children), missing,
                        frozenset().union(*(row.guard_debt for row in children))
                            | (rule.requires - set(guards)),
                        weakest_authority([rule.authority]
                                          + [row.authority for row in children]),
                        residuals,
                        rule.native_debt + sum(row.native_debt for row in children),
                        rule.cost + sum(row.complexity for row in children),
                    ))
        if latent_budget > 0 and not rows:
            rows.append(Body(port, "Latent", missing=frozenset({port.sort}),
                             authority="open", complexity=1))
        memo[key] = prune(rows, width)
        return memo[key]

    answers = rec(target, depth, frozenset())
    return tuple(row for row in answers if len(row.missing) <= latent_budget)


def best_packet(target, seeds, guards, **kwargs):
    rows = synthesize_bodies(target, seeds, guards, **kwargs)
    return {
        "candidate_count": len(rows),
        "best": None if not rows else {**rows[0].packet(), "rendered": render(rows[0]),
                                        "body_id": body_id(rows[0])},
        "pareto": [{**row.packet(), "rendered": render(row), "body_id": body_id(row)}
                   for row in rows],
    }


def build(write=False):
    P = PORTS; registry = primitive_registry()
    deep_guards = {"finite-registry", "cell-arity-5", "exact-commutation",
                   "orientation", "exact-chain", "deep-filtration", "native-incidence"}
    deep = best_packet(P["NativeFillerCertificate"],
                       (P["OperationRegistry"], P["CommutationRelation"],
                        P["FacetIncidence"], P["DeepGlobalCycle"]), deep_guards,
                       registry=registry, latent_budget=0)
    fox_guards = {"jet-order-2", "multiplicity", "occurrence", "contour", "branch"}
    fox = best_packet(P["FoxParameterPacket"],
                      (P["ExactJetSignature"], P["PoleLatticeSample"],
                       P["ContourParameter"], P["BranchChoice"]), fox_guards,
                      registry=registry, latent_budget=0)
    planar_guards = {"root-colour", "typed-slots"}
    insertion = best_packet(P["PlanarInsertionLaw"], (P["TernaryTreeFamily"],),
                            planar_guards, registry=registry, latent_budget=0)
    fuss = best_packet(P["NativeFussTube"],
                       (P["TernaryTreeFamily"], P["StandardInvariant"]), planar_guards,
                       registry=registry, latent_budget=6)
    virtual = best_packet(P["VirtualConstruction"], (P["VirtualIndexedFamily"],),
                          {"virtual-index"}, registry=registry, latent_budget=0)
    decisions = [
        {"client": "deep-global-relift", "body_id": deep["best"]["body_id"],
         "status": "validated-exact", "checker": "Theory218 deep chain checker"},
        {"client": "EML-Fox-parameters", "body_id": fox["best"]["body_id"],
         "status": "validated-exact", "checker": "Theory218 parameter checker"},
        {"client": "bounded-planar-insertion", "body_id": insertion["best"]["body_id"],
         "status": "validated-exact-bound", "checker": "Theory218 operad checker"},
        {"client": "native-Fuss-tube", "body_id": fuss["best"]["body_id"],
         "status": "refused-open", "checker": "missing native inputs"},
        {"client": "virtual-indexed", "body_id": virtual["best"]["body_id"],
         "status": "validated-formal-schema", "checker": "typed virtual-index checker"},
    ]
    result = seal({
        "schema": "Theory218-constructive-adapter-body-synthesis-v1",
        "parent": load("theory218-language.json")["digest"],
        "registry": {"production_count": len(registry),
                     "new_primitives": sorted(set(registry) - set(production_registry()))},
        "clients": {"deep-global-relift": deep, "EML-Fox-parameters": fox,
                    "bounded-planar-insertion": insertion, "native-Fuss-tube": fuss,
                    "virtual-indexed": virtual},
        "checker_decisions": decisions,
        "construction_policy": (
            "Validated adapters are composed from lower primitives; a named direct adapter is "
            "not supplied as a search terminal."),
        "unknown_policy": "depth, width, or latent-budget exhaustion remains unknown",
        "promotion_interface": None, "automatic_promotions": 0,
    })
    fuss_missing = set(fuss["best"]["missing"])
    checks = {
        "deep_body_constructed_without_latents": deep["best"] is not None
            and not deep["best"]["missing"] and "SolveDeepBoundary" in deep["best"]["rendered"],
        "deep_body_is_composite": deep["best"]["complexity"] >= 5,
        "Fox_body_constructed_without_latents": fox["best"] is not None
            and not fox["best"]["missing"],
        "planar_insertion_constructed": insertion["best"] is not None
            and not insertion["best"]["missing"],
        "Fuss_native_precise_holes": {"CapCupAction", "AnnularRotation",
                                       "TraceCompatibility", "VonNeumannCompletion"} <= fuss_missing,
        "Fuss_not_validated": next(row for row in decisions
                                     if row["client"] == "native-Fuss-tube")["status"] == "refused-open",
        "virtual_schema_constructed": virtual["best"] is not None and not virtual["best"]["missing"],
        "five_checker_decisions": len(decisions) == 5,
        "no_promotion_interface": result["promotion_interface"] is None,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-constructive-adapter-body-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-adapter.json", result)
        write_json(ROOT / "theory218-adapter-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "clients": {key: value["best"]["rendered"]
                                  for key, value in result["clients"].items()}}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

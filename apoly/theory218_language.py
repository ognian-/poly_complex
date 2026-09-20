#!/usr/bin/env python3
"""Complete bounded construction language for Theory218.

The language is deliberately finite and extensible.  It represents maps, latent
spans/cospans, residual corrections, cones, fibres, and higher diagrams while
keeping exact parameter domains separate from heuristic scores.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as Q

from theory216_core import Port
from theory216_grammar import PORTS as PARENT_PORTS, p
from theory218_common import ROOT, finalize_panel, load, seal, write_json


DIAGRAM_KINDS = (
    "map", "span", "cospan", "residual-map", "cone", "fibre",
    "fold", "trace", "totalizer", "commuting-square", "higher-diagram",
)

PARAMETER_KINDS = (
    "finite-enum", "integer-interval", "rational-grid", "algebraic-choice",
    "branch-sheet", "contour-chamber", "gamma-factor-multiset",
)


@dataclass(frozen=True)
class ParameterDomain:
    name: str
    kind: str
    values: tuple
    authority: str = "exact-enumeration"

    def __post_init__(self):
        if self.kind not in PARAMETER_KINDS:
            raise ValueError(f"unknown parameter domain {self.kind}")
        if not self.values:
            raise ValueError("empty parameter domain")

    def packet(self):
        return {"name": self.name, "kind": self.kind,
                "values": list(self.values), "authority": self.authority}


@dataclass(frozen=True)
class DiagramSketch:
    name: str
    kind: str
    inputs: tuple[Port, ...]
    outputs: tuple[Port, ...]
    latent: tuple[Port, ...] = ()
    residual_family: str = "none"

    def __post_init__(self):
        if self.kind not in DIAGRAM_KINDS:
            raise ValueError(f"unknown diagram kind {self.kind}")
        if not self.inputs or not self.outputs:
            raise ValueError("a construction sketch needs exposed input and output")

    def packet(self):
        return {
            "name": self.name, "kind": self.kind,
            "inputs": [row.packet() for row in self.inputs],
            "outputs": [row.packet() for row in self.outputs],
            "latent": [row.packet() for row in self.latent],
            "residual_family": self.residual_family,
        }


NEW_SORTS = (
    "ExactJetSignature", "PowerLawParameter", "PoleLatticeSample",
    "GammaFactorParameters", "ContourParameter", "ParameterCertificate",
    "OperationRegistry", "CommutationRelation", "RawCandidateCellFamily", "CandidateCellFamily",
    "OrientedCellFamily", "DeepGlobalCycle", "DeepFiveCellRegistry",
    "NativeFillerCertificate", "TernaryTreeFamily", "ColoredPlanarBasis",
    "PlanarInsertionLaw", "CapCupAction", "AnnularRotation",
    "TraceCompatibility", "VonNeumannCompletion", "PlanarTangleAction", "SymmetricEnvelope",
    "NativeFussTube", "ConstructionSketch", "CheckerRequest",
    "CounterexamplePacket", "ValidatedAdapterBody", "MetaRuleProposal",
    "AtlasTypedInterface", "DisconnectedAtlasPair", "LatentObject",
    "ParetoPortfolio", "AtomicSpectralPacket", "DeterminantMoment",
    "FoxParameterPacket", "VirtualIndexedFamily", "VirtualConstruction",
)

PORTS = dict(PARENT_PORTS)
PORTS.update({name: p(name) for name in NEW_SORTS})


def canonical_sketches():
    P = PORTS
    return (
        DiagramSketch("direct", "map", (P["EMLTerm"],), (P["FoxIntegrand"],)),
        DiagramSketch("latent-span", "span", (P["PrincipalGraph"],),
                      (P["TubeTrace"],), (P["StandardInvariant"],)),
        DiagramSketch("latent-cospan", "cospan", (P["PrincipalGraph"],),
                      (P["TubeTrace"],), (P["StandardInvariant"],)),
        DiagramSketch("residual-corrected", "residual-map", (P["DeepGlobalCycle"],),
                      (P["NativeFillerCertificate"],), residual_family="chain"),
        DiagramSketch("cone", "cone", (P["Boundary"],), (P["NativeFiller"],),
                      residual_family="native-realization"),
        DiagramSketch("spectral-fibre", "fibre", (P["TraceSpectralMeasure"],),
                      (P["PositiveSpectrum"],)),
        DiagramSketch("occurrence-fold", "fold", (P["RepeatedGammaFamily"],),
                      (P["OccurrenceRegistry"],), residual_family="fold"),
        DiagramSketch("trace", "trace", (P["NativeFussTube"],), (P["TubeTrace"],)),
        DiagramSketch("deep-totalizer", "totalizer",
                      (P["DeepGlobalCycle"], P["OrientedCellFamily"]),
                      (P["NativeFillerCertificate"],), residual_family="chain"),
        DiagramSketch("checker-square", "commuting-square",
                      (P["ConstructionSketch"], P["CheckerRequest"]),
                      (P["ValidatedAdapterBody"], P["CounterexamplePacket"])),
        DiagramSketch("higher-feedback", "higher-diagram",
                      (P["ParetoPortfolio"], P["CounterexamplePacket"]),
                      (P["MetaRuleProposal"],)),
    )


def parameter_domains():
    return (
        ParameterDomain("power", "rational-grid", tuple(Q(n, d)
                        for d in (1, 2, 3) for n in range(-3 * d, 3 * d + 1))),
        ParameterDomain("branch", "branch-sheet", tuple(range(-2, 3))),
        ParameterDomain("contour", "contour-chamber",
                        (Q(-3, 2), Q(-1, 2), Q(1, 2), Q(3, 2))),
        ParameterDomain("multiplicity", "integer-interval", tuple(range(1, 5))),
        ParameterDomain("gamma-slope", "rational-grid", (Q(1, 3), Q(1, 2), Q(1), Q(2))),
        ParameterDomain("algebraic-trace", "algebraic-choice",
                        ("Q", "Q(sqrt(5))", "finite-von-Neumann-trace")),
    )


def build(write=False):
    sketches = canonical_sketches()
    domains = parameter_domains()
    result = seal({
        "schema": "Theory218-complete-bounded-language-v1",
        "parent": load("theory217-recursive.json")["digest"],
        "ports": {name: port.packet() for name, port in sorted(PORTS.items())},
        "new_sorts": list(NEW_SORTS),
        "diagram_sketches": [row.packet() for row in sketches],
        "parameter_domains": [row.packet() for row in domains],
        "three_levels": ["expression-synthesis", "adapter-synthesis", "meta-rule-synthesis"],
        "pareto_axes": ["type-defect", "guard-debt", "boundary-defect",
                        "observer-residual", "native-realization-debt", "complexity"],
        "hard_gates": ["port equality", "coefficient compatibility", "interface compatibility",
                       "grading compatibility", "receiver compatibility"],
        "unknown_policy": "finite bound exhaustion is unknown, never false",
        "authority_policy": "candidate visibility cannot promote mathematical authority",
        "automatic_promotions": 0,
    })
    checks = {
        "eleven_diagram_sketches": len(sketches) == 11,
        "all_diagram_kinds_represented": set(DIAGRAM_KINDS) == {row.kind for row in sketches},
        "six_parameter_domains": len(domains) == 6,
        "domains_nonempty": all(row.values for row in domains),
        "three_synthesis_levels": len(result["three_levels"]) == 3,
        "six_pareto_axes": len(result["pareto_axes"]) == 6,
        "receiver_is_hard_gate": "receiver compatibility" in result["hard_gates"],
        "parent_pinned": len(result["parent"]) == 64,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-complete-bounded-language-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-language.json", result)
        write_json(ROOT / "theory218-language-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "ports": len(result["ports"]),
                      "sketches": len(result["diagram_sketches"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

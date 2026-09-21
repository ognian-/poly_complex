#!/usr/bin/env python3
"""Common ConstructionSketch IR and lossless import of Theory216--221 portfolios."""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass, field
from typing import Any

from theory222_common import ROOT, canonical, digest, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class InterfaceContract:
    sort: str
    parameters: tuple[tuple[str, str], ...] = ()
    variance: str = "unspecified"
    state: str = "provisional"
    authority: str = "proposal"

    def packet(self):
        return asdict(self)


@dataclass(frozen=True)
class TechniqueSignature:
    name: str
    inputs: tuple[InterfaceContract, ...]
    outputs: tuple[InterfaceContract, ...]
    shape: str = "map"
    guards: tuple[str, ...] = ()
    residual_family: str = "none"
    authority: str = "proposal"
    evidence: tuple[str, ...] = ()

    def packet(self):
        return asdict(self)


@dataclass
class ConstructionSketch:
    identifier: str
    registry_version: str
    sources: list[str]
    targets: list[str]
    explicit_objects: list[dict[str, Any]]
    latent_objects: list[dict[str, Any]]
    diagram_shape: str
    incidence: list[dict[str, Any]]
    operation_hyperedges: list[dict[str, Any]]
    occurrences: list[str] = field(default_factory=list)
    substitutions: dict[str, Any] = field(default_factory=dict)
    guards: list[str] = field(default_factory=list)
    missing_hypotheses: list[str] = field(default_factory=list)
    local_residuals: list[dict[str, Any]] = field(default_factory=list)
    composite_residual: dict[str, Any] = field(default_factory=dict)
    native_realization_debt: list[str] = field(default_factory=list)
    authority_by_step: list[dict[str, str]] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    pareto_alternatives: list[str] = field(default_factory=list)
    hostile_controls: list[str] = field(default_factory=list)
    checker_requests: list[str] = field(default_factory=list)
    novelty_seams: list[dict[str, str]] = field(default_factory=list)
    status: str = "proposal"
    legacy_payload: dict[str, Any] | None = None

    def packet(self):
        return asdict(self)

    @classmethod
    def from_packet(cls, value):
        return cls(**value)


CURATED = (
    ("theory216-synthesis.json", ("targets",)),
    ("theory217-discovery.json", ("candidate_adjudications",)),
    ("theory218-discovery.json", ("findings",)),
    ("theory219-adjudication.json", ("findings",)),
    ("theory220-adjudication.json", ("findings",)),
    ("theory221-adjudication.json", ("findings",)),
)


def _rows(path, keys):
    value = load(path)
    for key in keys:
        value = value[key]
    if isinstance(value, dict):
        out = []
        for name, packet in sorted(value.items()):
            candidates = packet if isinstance(packet, list) else packet.get("pareto", [])
            for index, row in enumerate(candidates):
                out.append((f"{name}-{index}", row))
        return out
    return [(str(index), row) for index, row in enumerate(value)]


def import_legacy(path, label, payload):
    cid = payload.get("id") or payload.get("candidate") or payload.get("name") or label
    output = payload.get("output_sort") or payload.get("output") or payload.get("target") or "UnknownTarget"
    shape = payload.get("shape") or payload.get("diagram_shape") or "legacy-shape"
    source_rows = payload.get("inputs") or payload.get("sources") or []
    if isinstance(source_rows, str):
        source_rows = [source_rows]
    sources = []
    for source in source_rows:
        sources.append(source.get("id", canonical(source)) if isinstance(source, dict) else str(source))
    return ConstructionSketch(
        identifier=f"legacy-{path.removesuffix('.json')}-{label}-{digest(payload)[:12]}",
        registry_version="Theory222-v1",
        sources=sources,
        targets=[str(output)],
        explicit_objects=[], latent_objects=[], diagram_shape=str(shape), incidence=[],
        operation_hyperedges=[{"legacy_operation": payload.get("rule") or payload.get("construction") or cid}],
        guards=list(payload.get("guards", payload.get("guard_debt", []))),
        missing_hypotheses=list(payload.get("missing", payload.get("missing_inputs", []))),
        native_realization_debt=[str(payload.get("native_debt"))] if payload.get("native_debt") else [],
        evidence=[path], status=str(payload.get("outcome") or payload.get("status") or "legacy-import"),
        legacy_payload=payload,
    )


def native_examples():
    common = dict(registry_version="Theory222-v1", explicit_objects=[], incidence=[],
                  occurrences=[], substitutions={}, guards=[], missing_hypotheses=[],
                  local_residuals=[], composite_residual={}, native_realization_debt=[],
                  authority_by_step=[], evidence=["theory221-receiver.json"],
                  pareto_alternatives=[], hostile_controls=[],
                  novelty_seams=[], status="candidate")
    specs = (
        ("T222-CS-MarkovGauge", ["PositiveFiniteReceiver", "FussCapCupAction"],
         ["PositiveMarkovTrace"], "residual-corrected-map", ["BasisGauge"],
         ["solve cap-adjoint exponent cocycle", "test all planar generator relations"]),
        ("T222-CS-ShadedCospan", ["EvenNoncrossingFussCarrier", "CapAdjointObstruction"],
         ["StandardInvariant"], "cospan", ["ShadedBoxSpace"],
         ["construct multi-input shading", "trace-preserving comparison"]),
        ("T222-CS-PlanarBar", ["FussCapCupAction", "DerivationHistory"],
         ["HilbertChainComplex"], "cone", ["HistoryBarComplex"],
         ["square-zero differential", "closed trace-class completion"]),
        ("T222-CS-TraceMellinPole", ["TraceSpectralMeasure", "FoxParameterPacket"],
         ["PoleIncidence"], "span", ["MellinTransform"],
         ["determinant class", "contour chamber"]),
        ("T222-CS-WallBenchmark", ["GramDiscriminant5", "BenchmarkHalo"],
         ["ConditionalBridge"], "higher-diagram", ["PositivityWall"],
         ["receiver-specific realization"]),
    )
    rows = []
    for identifier, sources, targets, shape, latent, requests in specs:
        row = ConstructionSketch(identifier=identifier, sources=sources, targets=targets,
            latent_objects=[{"id": f"?{name}", "inferred_interface": name} for name in latent],
            diagram_shape=shape,
            operation_hyperedges=[{"operation": name, "inputs": sources, "outputs": targets}
                                  for name in latent], checker_requests=requests, **common)
        rows.append(row)
    return rows


def build(write=False):
    imports = []
    source_counts = {}
    for path, keys in CURATED:
        entries = _rows(path, keys)
        source_counts[path] = len(entries)
        imports.extend(import_legacy(path, label, payload) for label, payload in entries)
    natives = native_examples()
    packets = [row.packet() for row in imports + natives]
    roundtrips = [ConstructionSketch.from_packet(packet).packet() == packet for packet in packets]
    legacy_exact = [digest(row.legacy_payload) == digest(row.packet()["legacy_payload"])
                    for row in imports]
    result = seal({
        "schema": "Theory222-ConstructionSketch-registry-v1",
        "registry_version": "Theory222-v1",
        "legacy_sources": source_counts,
        "legacy_import_count": len(imports),
        "native_example_count": len(natives),
        "shape_histogram": {shape: sum(row.diagram_shape == shape for row in imports + natives)
                            for shape in sorted({row.diagram_shape for row in imports + natives})},
        "sketches": packets,
        "policy": "legacy payloads remain byte-semantically lossless; normalized fields add no authority",
        "automatic_promotions": 0,
    })
    checks = {
        "six_curated_sources": len(CURATED) == 6,
        "substantial_legacy_import": len(imports) >= 220,
        "all_legacy_payloads_lossless": all(legacy_exact),
        "all_packets_roundtrip": all(roundtrips),
        "five_native_shapes": len(natives) == 5 and len({x.diagram_shape for x in natives}) == 5,
        "markov_primary_client_present": any(x.identifier == "T222-CS-MarkovGauge" for x in natives),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-ConstructionSketch-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-construction-sketch.json", result)
        write_json(ROOT / "theory222-construction-sketch-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "legacy": result["legacy_import_count"],
                      "native": result["native_example_count"],
                      "shapes": result["shape_histogram"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

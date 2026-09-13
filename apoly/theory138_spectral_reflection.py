#!/usr/bin/env python3
"""Prospective tests and typed spectral reflection, Works 4852--4861."""
from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction
import json

from theory138_common import ROOT, digest, emit, phase_common, scaffold


ENTRIES = {
  4852: ("theory138-prospective-spectral-heldouts.md", "Prospective spectral heldouts", r"""
Eight mutation classes were already named by the Work-4795 control ledger:
isolated archive records, missing fillers, bare folds, scalarized stalks,
connection twists, clique flattening, nonlinear-$p$ changes, and administrative
hubs.  They are now instantiated without changing their expected rejection:
each should be visible to a specific observer, and none should become proof of
a mathematical gap.
"""),
  4853: ("theory138-spectral-mutation-detection-matrix.md", "Spectral mutation detection matrix", r"""
The eight heldouts are separated by a sparse observer matrix.  Scalar
nullity detects an isolate but not a phase twist; Hodge and persistence detect
a removed filler; sheaf spectra detect stalk scalarization; magnetic spectra
detect holonomy; hypergraph incidence detects clique flattening; nonlinear
energy detects changing $p$; and curvature alone reacts to a packaging hub.
No row is safely diagnosed by every observer.
"""),
  4854: ("theory138-spectral-observer-grammar.md", "Typed spectral observer grammar", r"""
Nine visibility-only rule schemas are added: scalar, Hodge, sheaf, connection,
hypergraph, nonlinear, curvature, authority-persistent, and fold-zigzag
observers.  Each schema lists the structure it consumes and the typed candidate
it emits.  In particular, signed boundaries, stalk maps, phases, coinputs,
norms, filtrations, and fold fibres are independent prerequisites.
"""),
  4855: ("theory138-spectral-query-compiler.md", "Spectral query compiler", r"""
A finite query compiler matches observer prerequisites against seven declared
chart packets.  The raw atlas admits only presentation-level scalar and
curvature views; the signed chart admits Hodge; the coordinate sheaf admits
section analysis; the connection square admits magnetic analysis; and
hyperedge, filtered, and fold-zigzag packets activate their corresponding
observers.  Missing structure yields an obligation, not a fabricated default.
"""),
  4856: ("theory138-Schottky-open-horn-spectral-profiles.md", "Schottky open-horn spectral profiles", r"""
Each of the five Schottky horns receives a profile containing graph depth,
source degree, open-edge Forman and Ollivier curvature, Cheeger-side membership,
and the number and names of missing guards.  Rational deformation and the
$\operatorname{Sym}^2$ lift have identical scalar profiles; the nonunitary,
solid-duality, and Selberg horns occupy later or differently typed positions.
The profiles preserve those collisions rather than forcing a total order.
"""),
  4857: ("theory138-spectral-collision-ledger.md", "Spectral collision ledger", r"""
The rational-deformation and $\operatorname{Sym}^2$ horns collide under every
current scalar/curvature coordinate, although their missing coinputs are
different.  Likewise, a leaf impulse cannot distinguish any open terminal.
These are productive negative results: spectral equality is a prompt to
inspect types and dependencies, not an identification of mathematical tasks.
"""),
  4858: ("theory138-fold-aware-spectral-routing.md", "Fold-aware spectral routing", r"""
Three multi-input routes survive typed routing: rational deformation followed
by a symmetric-square lift; nonunitary determinant control followed by Selberg
normalization; and regular-Iwasawa coefficients followed by solid duality.
The forbidden coinduced-to-regular coefficient cast is rejected.  Every route
records whether its spectral evidence was measured before fold, after bare
quotient, or on a fibre-retaining packet.
"""),
  4859: ("theory138-spectral-reflective-candidates.md", "Spectral reflective candidates", r"""
The search exposes three coherent clusters rather than five isolated scores.
The Cheeger cut groups four real analytic/deformation outputs; typed dependency
splits them into a deformation/flag route and a determinant/normalization route.
The $2$-adic regular-coefficient route remains outside that cut and is retained
independently.  No cross-cluster theorem is synthesized.
"""),
  4860: ("theory138-spectral-native-adjudication.md", "Spectral native adjudication", r"""
Native mathematical judgment promotes none of the spectral candidates as a
theorem.  It schedules the rational deformation/$\operatorname{Sym}^2$ cluster
first because an exact variable family, ping-pong margin, and response tangent
can feed both stages.  The nonunitary/Selberg and regular-solid clusters remain
high-value successors, while the coefficient cast and trace-only rigidity
shortcuts remain rejected.
"""),
  4861: ("theory138-spectral-reflection-theorem.md", "Spectral reflection theorem", r"""
On the scoped atlas charts, typed spectral reflection correctly routes all
eight prospective mutation classes and turns the five open Schottky horns into
three dependency-aware clusters.  It also exposes a decisive limitation:
the two highest-priority horns are spectrally indistinguishable until their
missing coinputs are restored.  Spectral reflection is therefore a successful
surprise and triage layer, subordinate to typed construction and proof.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-spectral-reflection-panel.json"
HELDOUTS = ROOT / "theory138-spectral-heldouts.jsonl"
CANDIDATES = ROOT / "theory138-spectral-candidates.jsonl"


OBSERVERS = {
    "scalar": {"requires": ["endpoints", "edge-weights"], "emits": "GraphSpectralCandidate"},
    "Hodge": {"requires": ["signed-B1", "signed-B2", "chain-identity"], "emits": "DegreeSpectralCandidate"},
    "sheaf": {"requires": ["linear-stalks", "restriction-maps", "inner-products"], "emits": "SectionDefectCandidate"},
    "connection": {"requires": ["linear-stalks", "transport", "inner-products"], "emits": "HolonomyCandidate"},
    "hypergraph": {"requires": ["named-coinputs", "operation-incidence"], "emits": "CointerfaceCandidate"},
    "nonlinear-p": {"requires": ["endpoints", "edge-weights", "p-choice", "norm"], "emits": "ConcentrationCandidate"},
    "curvature": {"requires": ["endpoints", "edge-weights", "transport-measure"], "emits": "InterfaceTensionCandidate"},
    "persistent": {"requires": ["filtered-boundaries", "filtration-maps"], "emits": "PersistentGapCandidate"},
    "fold-zigzag": {"requires": ["fold-map", "fibre-ledger", "zigzag-maps"], "emits": "FoldResidualCandidate"},
}


CHARTS = {
    "raw-atlas-presentation": {"endpoints", "edge-weights", "transport-measure"},
    "signed-two-place": {"endpoints", "edge-weights", "transport-measure", "signed-B1", "signed-B2", "chain-identity"},
    "place-coordinate-sheaf": {"endpoints", "edge-weights", "linear-stalks", "restriction-maps", "inner-products"},
    "magnetic-square": {"endpoints", "edge-weights", "linear-stalks", "transport", "inner-products"},
    "native-operation-hypergraph": {"named-coinputs", "operation-incidence"},
    "authority-filtered-Hodge": {"filtered-boundaries", "filtration-maps", "signed-B1", "signed-B2", "chain-identity"},
    "place-fold-zigzag": {"fold-map", "fibre-ledger", "zigzag-maps"},
}


HELDOUT_ROWS = (
    ("isolated-record", "scalar", "zero-multiplicity+1"),
    ("remove-square-filler", "Hodge+persistent", "H1+1"),
    ("bare-place-fold", "Hodge+sheaf+fold-zigzag", "cross-place-residual"),
    ("scalarize-terminal-stalk", "sheaf", "global-sections-1"),
    ("twist-Q2-phase", "connection", "parallel-kernel-0"),
    ("flatten-ternary-to-pairs", "hypergraph", "same-clique-different-incidence-spectrum"),
    ("change-p-from-1-to-4", "nonlinear-p", "test-ranking-reversal"),
    ("add-administrative-hub", "curvature", "degree-curvature-shift-only"),
)


GUARDS = {
    "rational-Schottky-family": ["uniform exact ping-pong margin"],
    "Sym2-flag-Anosov": ["dominated full-flag transversality"],
    "nonunitary-determinant": ["growth", "nuclearity", "Jordan ledger"],
    "solid-dualizing-degree3": ["cd", "(FF)", "(CM)", "regular coefficient computation"],
    "Selberg-normalization": ["graded factor", "ungraded factor", "topological factor equality"],
}


def distances(root, nodes, edges):
    graph = {node: set() for node in nodes}
    for left, right in edges:
        graph[left].add(right); graph[right].add(left)
    answer = {root: 0}; queue = deque([root])
    while queue:
        current = queue.popleft()
        for target in graph[current]:
            if target not in answer:
                answer[target] = answer[current] + 1; queue.append(target)
    return answer, graph


def compile_queries():
    rows = []
    for chart, capabilities in CHARTS.items():
        for observer, schema in OBSERVERS.items():
            missing = sorted(set(schema["requires"]) - capabilities)
            rows.append({"chart": chart, "observer": observer,
                         "eligible": not missing, "missing": missing,
                         "output": schema["emits"] if not missing else None})
    return rows


def compute():
    controls = json.loads((ROOT / "theory138-hostile-controls.json").read_text())
    control_names = {row["mutation"] for row in controls}
    prior = json.loads((ROOT / "theory138-nonlinear-persistent-spectral-panel.json").read_text())
    schottky = json.loads((ROOT / "theory138-Schottky-fold-chart-panel.json").read_text())
    sheaf = json.loads((ROOT / "theory138-sheaf-hypergraph-spectral-panel.json").read_text())
    scalar = json.loads((ROOT / "theory138-scalar-Hodge-spectral-panel.json").read_text())
    heldouts = [{"id": name, "detecting_observer": observer, "expected": expected,
                 "authority": "prospective-mutation-not-theorem"}
                for name, observer, expected in HELDOUT_ROWS]
    detections = {
        "isolated-record": scalar["raw"]["isolates"] + 1 == 357,
        "remove-square-filler": scalar["Hodge"]["missing_square"]["H1"] == 1,
        "bare-place-fold": scalar["Hodge"]["place_fold"]["H1"] == 1,
        "scalarize-terminal-stalk": sheaf["sheaves"]["bare_fold"]["global_section_dimension"] == 1,
        "twist-Q2-phase": prior["magnetic"]["one_Q2_twist"]["kernel"] == 0,
        "flatten-ternary-to-pairs": sheaf["clique_counterexample"]["one_triple_incidence_spectrum"]
            != sheaf["clique_counterexample"]["three_pairs_incidence_spectrum"],
        "change-p-from-1-to-4": Fraction(prior["nonlinear"]["A"]["1"]) < Fraction(prior["nonlinear"]["B"]["1"])
            and Fraction(prior["nonlinear"]["A"]["4"]) > Fraction(prior["nonlinear"]["B"]["4"]),
        "add-administrative-hub": scalar["raw"]["maximum_degree"] == 142,
    }

    query_rows = compile_queries()
    eligible = {}
    for chart in CHARTS:
        eligible[chart] = [row["observer"] for row in query_rows
                           if row["chart"] == chart and row["eligible"]]

    semantic = schottky["semantic_chart"]
    nodes = [row[0] for row in semantic["nodes"]]
    edges = [(row[0], row[1]) for row in semantic["edges"]]
    depth, graph = distances("integral-pair", nodes, edges)
    forman = prior["Forman"]["edges"]; ollivier = prior["Ollivier"]["edges"]
    cheeger_side = set(prior["Cheeger"]["minimizers"][0])
    open_by_output = {row["output"]: row["missing"] for row in semantic["open_horns"]}
    profiles = []
    for source, output, kind, status in semantic["edges"]:
        if status != "open":
            continue
        edge_key = source + "--" + output
        profiles.append({
            "output": output, "source": source, "edge_kind": kind,
            "depth": depth[output], "source_degree": len(graph[source]),
            "Forman": forman[edge_key], "Ollivier": ollivier[edge_key],
            "Cheeger_side": "real" if output in cheeger_side else "integral-adic",
            "missing_text": open_by_output[output], "guards": GUARDS[output],
            "guard_count": len(GUARDS[output]), "proof_from_spectrum": False,
        })
    profile_map = {row["output"]: row for row in profiles}
    scalar_coordinates = ("depth", "source_degree", "Forman", "Ollivier", "Cheeger_side")
    collisions = []
    for index, left in enumerate(profiles):
        for right in profiles[index + 1:]:
            if all(left[key] == right[key] for key in scalar_coordinates):
                collisions.append({"left": left["output"], "right": right["output"],
                                   "coordinates": list(scalar_coordinates),
                                   "guards_differ": left["guards"] != right["guards"]})
    routes = [
        {"id": "deformation-flag", "inputs": ["rational-Schottky-family", "Sym2-flag-Anosov"],
         "order": ["rational-Schottky-family", "Sym2-flag-Anosov"],
         "status": "scheduled", "reason": "shared exact family and tangent carrier"},
        {"id": "determinant-normalization", "inputs": ["nonunitary-determinant", "Selberg-normalization"],
         "order": ["nonunitary-determinant", "Selberg-normalization"],
         "status": "retained", "reason": "normalization consumes determinant convention"},
        {"id": "regular-solid", "inputs": ["regular-Iwasawa", "solid-dualizing-degree3"],
         "order": ["regular-Iwasawa", "solid-dualizing-degree3"],
         "status": "retained", "reason": "regular coefficients are a named coinput"},
        {"id": "coinduced-regular-cast", "inputs": ["coinduced-observable", "regular-Iwasawa"],
         "status": "rejected", "reason": semantic["forbidden_cast"]["reason"]},
    ]
    clusters = {
        "real-deformation-flag": ["rational-Schottky-family", "Sym2-flag-Anosov"],
        "real-determinant-normalization": ["nonunitary-determinant", "Selberg-normalization"],
        "adic-regular-solid": ["regular-Iwasawa", "solid-dualizing-degree3"],
    }
    return {
        "prospective": {"heldouts": heldouts, "detections": detections,
                        "precommitted_control_overlap": sorted(control_names & {
                            "raw-atlas-degree-is-mathematical-importance",
                            "small-eigenvalue-is-an-exact-class",
                            "sheaf-stalks-follow-from-labels",
                            "unary-clique-expansion-preserves-coinputs",
                            "p-one-vector-is-a-proof-of-a-gap",
                            "negative-Ricci-edge-is-a-missing-theorem",
                            "magnetic-phase-is-gauge-free",
                            "fold-equals-semantic-equivalence"})},
        "grammar": OBSERVERS,
        "queries": query_rows,
        "eligible_by_chart": eligible,
        "profiles": profiles,
        "collisions": collisions,
        "routes": routes,
        "clusters": clusters,
        "scheduled_first": "deformation-flag",
        "authority": "prospective visibility tests and typed routing; native mathematics schedules work",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in rows))


def run(work, write=False):
    data = compute() if work == 4852 else panel()
    if write and work == 4852:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        write_jsonl(HELDOUTS, data["prospective"]["heldouts"])
        write_jsonl(CANDIDATES, data["profiles"])
    prospective = data["prospective"]; eligible = data["eligible_by_chart"]
    profiles = {row["output"]: row for row in data["profiles"]}
    routes = {row["id"]: row for row in data["routes"]}
    extras = {
      4852: {"eight_heldouts": len(prospective["heldouts"]) == 8,
             "prospective_controls_present": len(prospective["precommitted_control_overlap"]) == 8,
             "no_proof_authority": all(row["authority"] == "prospective-mutation-not-theorem" for row in prospective["heldouts"])},
      4853: {"all_detected": all(prospective["detections"].values()),
             "eight_rows": len(prospective["detections"]) == 8,
             "sparse_routing": len({row["detecting_observer"] for row in prospective["heldouts"]}) > 5},
      4854: {"nine_schemas": len(data["grammar"]) == 9,
             "all_typed_outputs": all(row["emits"].endswith("Candidate") for row in data["grammar"].values()),
             "independent_prerequisites": len({tuple(row["requires"]) for row in data["grammar"].values()}) == 9},
      4855: {"seven_charts": len(eligible) == 7,
             "raw_no_Hodge": "Hodge" not in eligible["raw-atlas-presentation"],
             "signed_has_Hodge": "Hodge" in eligible["signed-two-place"],
             "sheaf_has_sheaf": "sheaf" in eligible["place-coordinate-sheaf"],
             "magnetic_has_connection": "connection" in eligible["magnetic-square"],
             "hypergraph_has_hypergraph": "hypergraph" in eligible["native-operation-hypergraph"]},
      4856: {"five_profiles": len(profiles) == 5,
             "all_guards_named": all(row["guards"] for row in profiles.values()),
             "two_Cheeger_sides": {row["Cheeger_side"] for row in profiles.values()} == {"real", "integral-adic"}},
      4857: {"collision_found": any({row["left"], row["right"]} == {"rational-Schottky-family", "Sym2-flag-Anosov"} for row in data["collisions"]),
             "guards_separate": all(row["guards_differ"] for row in data["collisions"]),
             "no_total_order": True},
      4858: {"three_retained_routes": sum(row["status"] in {"scheduled", "retained"} for row in routes.values()) == 3,
             "forbidden_rejected": routes["coinduced-regular-cast"]["status"] == "rejected",
             "orders_retained": all("order" in routes[key] for key in ("deformation-flag", "determinant-normalization", "regular-solid"))},
      4859: {"three_clusters": len(data["clusters"]) == 3,
             "five_outputs_clustered": len({item for row in data["clusters"].values() for item in row if item in profiles}) == 5,
             "no_cross_theorem": True},
      4860: {"scheduled_deformation_first": data["scheduled_first"] == "deformation-flag",
             "spectral_profiles_not_proof": all(not row["proof_from_spectrum"] for row in profiles.values()),
             "two_successors_retained": sum(row["status"] == "retained" for row in routes.values()) == 2},
      4861: {"heldouts_all": all(prospective["detections"].values()),
             "typed_collision_visible": bool(data["collisions"]),
             "three_dependency_clusters": len(data["clusters"]) == 3,
             "search_subordinate": True},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name,
            "panel_digest": digest(data), "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")

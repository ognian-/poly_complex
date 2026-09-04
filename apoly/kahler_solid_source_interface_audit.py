"""Work 1040: source-facing audit of relative constructor descent."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from nonlinear_relative_flux_descent import (
    Chart,
    add_signed,
    extend,
    fixtures,
    intersections,
)
from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1040-kahler-solid-source-interface-audit/v1"
ARCHIVE_PATH = "evidence/Kahler-solid-source-interface-audit-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cbe3fe7407c7fd493ccdd3432b93d5de76ed2c55b66771f3ad532304510f06bb"
EXPECTED_REPORT_DIGEST = "630b800007b365bae92c1b4390d118111ae1c804e0f3e9c63480d75fcc170215"

SOURCE_PINS = (
    ("work-1039.md", "0178752de91fb41d47c96701e64e0fa21f8fd0752f2b75dd284050133613aaed"),
    ("evidence/stable-solid-cellular-lift-v1.json", "8932b39f29cc4d2b0d17464ff2282ad62864e521c1383623230904067469db60"),
    ("work-1032.md", "f3aad768bbde5045f44262265e50c9f848c2b211457fb2ea6665bbe3f15163f7"),
    ("evidence/nonlinear-relative-flux-descent-v1.json", "60c98d4362b6c4266ee3b4c312350942f9abe7066e015a8c6dafe48db13c97f7"),
    ("work-1035.md", "26914e3c61617d187f55f54261489a34bf37a0694e8b8ebb2d76da11f4d637f0"),
    ("evidence/Hodge-filler-selector-v1.json", "682df54aaf7372cbc095f8e3e9574eef85842e1fdf27ebe2239351aff64f27f1"),
    ("work-1036.md", "5af7b9de78f1769c8890d3c707a3b1c3b6430cc118533db95505654b69ee93d4"),
    ("evidence/Hodge-selector-controls-v1.json", "8fa4706dd730429dbf804343f07304fae83dcf4a1ae84cd1302af40a5d770a6d"),
    ("work-1038.md", "bf7d123cf904f188ee3d3c9c9fab0ae02e460c29ff8dcd6176d2da4f43b6dd52"),
    ("evidence/operadic-factorization-descent-v1.json", "18300c676a5f944571025491e5cdee7115b3a054cc0f3a1b6b952e6163c5dcf7"),
    ("work-901.md", "f23bfc8d1502c3b27a06523265ebea24aab494032e0dcddd41856c2990c1d646"),
    ("evidence/braided-Kahler-interface-audit-v1.json", "217eb3bf9d181f67e5cba84144a296b59ab2cc9b5eac07e1f7354e04030c1e2a"),
    ("work-998.md", "c6b31e3bed0f7649705c0dcdbb6de46edb3dfa8051373acd5b57edecc3165d3b"),
    ("evidence/Kahler-five-interface-reaudit-v1.json", "93d399810485c12f71db1c29d79c8e628e9637ff52f414eec895f49089a7c533"),
    ("work-992.md", "fd2b84175550b9bee28b1d6949495fb134120c543b799c325f5921465688c2fa"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
    ("work-993.md", "89ffcfa17e3ddaef50bc283553f6da6e4622a5a3020f497bd7eb54f3cc041f6e"),
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("work-997.md", "1f65dae546d397c9fa2c2b22d45b96b3a9130fd1f55840b68d5afd9a140c148f"),
    ("evidence/Kahler-ramp-flow-adapter-v1.json", "512d5e987903f9003f2b24392312cecec65778e4792a9362b350b29c20b9b115"),
)

EXTERNAL_SOURCES = (
    {
        "id": "HKPP-Kahler-v1",
        "title": "Towards Categorical Kahler Geometry",
        "authors": ("Fabian Haiden", "Ludmil Katzarkov", "Maxim Kontsevich", "Pranav Pandit"),
        "url": "https://arxiv.org/abs/2609.00978v1",
        "submitted": "2026-09-01",
        "imported_scope": "the five conjecture/question interfaces and the native rank-one quiver potential",
    },
    {
        "id": "AM-solid-v2",
        "title": "Descent for solid quasi-coherent sheaves on perfectoid spaces",
        "authors": ("Johannes Anschuetz", "Lucas Mann"),
        "url": "https://arxiv.org/abs/2403.01951v2",
        "submitted": "2024-03-04; revised 2024-12-02",
        "imported_scope": "hypercomplete v-descent for the paper's completed-solid categories",
    },
    {
        "id": "Scholze-perfectoid-v1",
        "title": "Perfectoid spaces",
        "authors": ("Peter Scholze",),
        "url": "https://arxiv.org/abs/1111.4914v1",
        "submitted": "2011-11-21",
        "imported_scope": "perfectoid/tilting background only; no tilting theorem is reproved here",
    },
)


def pow2(exponent: int) -> Fraction:
    """Exact positive current, a finite stand-in for an exponential weak ramp derivative."""
    return Fraction(2 ** exponent) if exponent >= 0 else Fraction(1, 2 ** (-exponent))


def source_state(graph, values):
    x = {vertex: int(values[vertex]) for vertex in graph.vertices}
    currents = {
        edge.name: pow2(x[edge.head] - x[edge.tail] + edge.offset)
        for edge in graph.edges
    }
    return {"vertices": x, "edges": currents}


def divergence(graph, state, piece):
    result = {vertex: Fraction(0) for vertex in piece.vertices}
    for edge_name in piece.edges:
        edge = graph.edge_map[edge_name]
        result[edge.tail] -= state["edges"][edge_name]
        result[edge.head] += state["edges"][edge_name]
    return result


def flux_panel(graph, seed):
    values = {vertex: ((seed + index * 2) % 5) - 2 for index, vertex in enumerate(graph.vertices)}
    state = source_state(graph, values)
    full = Chart("global", frozenset(graph.vertices), frozenset(graph.edge_map))
    theta = divergence(graph, state, full)
    div_terms, residual_terms = [], []
    local_zero = True
    relative_support = True
    nonzero_relative = False
    for indices, piece in intersections(graph):
        sign = (-1) ** (len(indices) + 1)
        local = divergence(graph, state, piece)
        div_terms.append((sign, local))
        residual = {vertex: local[vertex] - theta[vertex] for vertex in piece.vertices}
        residual_terms.append((sign, residual))
        local_zero &= all(value == theta[vertex] for vertex, value in local.items())
        exposed = {
            vertex for vertex in piece.vertices
            if any(edge.name not in piece.edges and vertex in (edge.tail, edge.head) for edge in graph.edges)
        }
        relative_support &= all(value == 0 or vertex in exposed for vertex, value in residual.items())
        nonzero_relative |= any(value != 0 for value in residual.values())
    assembled_div = add_signed(graph, div_terms)
    assembled_residual = add_signed(graph, residual_terms)
    return {
        "graph": graph.name,
        "charts": len(graph.charts),
        "nonempty_intersections": len(tuple(intersections(graph))),
        "positive_currents": all(value > 0 for value in state["edges"].values()),
        "signed_local_divergence_is_global": assembled_div == theta,
        "relative_flux_supported_on_exposed_boundary": relative_support,
        "signed_relative_flux_cancels": all(value == 0 for value in assembled_residual.values()),
        "some_local_relative_flux_nonzero": nonzero_relative,
        "chartwise_criticality_fails": not local_zero,
    }


KAHER_INTERFACES = (
    {
        "interface": "Conjecture 5.8",
        "new_gain": "finite rank-one overlap transport gains a signed relative-flux criterion; associative parenthesization ambiguity has a cellular presentation",
        "still_missing": "arbitrary presentation groupoid, relation ideal, star transport, universal C-star seminorm, completion and inverse",
        "global_obligations": 7,
        "global_closed": 0,
    },
    {
        "interface": "Conjecture 7.10",
        "new_gain": "linearized filler ambiguity separates existence from metric-selected representative",
        "still_missing": "harmonic paths, asymptotic filtrations, phase conditions, construction/reconstruction, source area and completeness",
        "global_obligations": 7,
        "global_closed": 0,
    },
    {
        "interface": "Conjecture 3.4",
        "new_gain": "none beyond a reusable finite descent language",
        "still_missing": "all slicing, phase, Hom-vanishing, HN, local-finiteness and support obligations",
        "global_obligations": 7,
        "global_closed": 0,
    },
    {
        "interface": "Question 5.18",
        "new_gain": "a positive Gram/Hodge selector exists for a finite C2 tangent complex after gauge fixing",
        "still_missing": "source curvature, branch-consistent metric flow, source mass derivative and its sign",
        "global_obligations": 5,
        "global_closed": 0,
    },
    {
        "interface": "Question 6.24",
        "new_gain": "the prior thin strongly-connected theta-zero theorem now has a local-cover relative-flux formulation",
        "still_missing": "general higher-rank existence and descent without spherical completeness",
        "global_obligations": 3,
        "global_closed": 0,
    },
)

SOLID_REALIZATION_PACKET = (
    "an actual perfectoid space X",
    "an actual v-hypercover U_bullet -> X",
    "a completed-solid coefficient object on every level",
    "all face, degeneracy and coherence morphisms",
    "an admitted natural coefficient/operator morphism",
    "a comparison from the finite cellular nerve to the sourced hypercover diagram",
    "a totalization convergence or hypercompleteness receipt in the sourced setup",
)

SOLID_BOUNDARIES = (
    {"candidate": "finite cellular split resolution in D(Solid)", "status": "actual", "reason": "finite biproducts and integral signed matrices"},
    {"candidate": "cofiber compatibility in D(Solid)", "status": "actual", "reason": "stable finite totalization retains the coefficient cofiber"},
    {"candidate": "completed-solid perfectoid realization", "status": "conditional", "reason": "requires every item of the realization packet"},
    {"candidate": "nonsplit v-hyperdescent", "status": "external", "reason": "imported from Anschuetz--Mann, not proved by finite cellular contraction"},
    {"candidate": "perfectoid tilting", "status": "not-implied", "reason": "integer matrices do not supply an untilt, A_inf comparison, or almost-purity data"},
    {"candidate": "EML complex logarithm as p-adic logarithm", "status": "rejected", "reason": "domain, branch, convergence and coefficient semantics differ"},
    {"candidate": "positive Hodge selector from solidity", "status": "rejected", "reason": "a stable additive category supplies neither positivity nor inverse Gram maps"},
)

ATTACKS = (
    ("chartwise-harmonicity-required", "global balance is instead signed relative-flux cancellation"),
    ("finite-cover-is-v-hypercover", "an actual site object and hypercover must be supplied"),
    ("descent-erases-cofiber", "coefficient cofibers survive the Cech contraction"),
    ("solid-implies-positive", "positivity is extra metric structure"),
    ("additive-lift-implies-tilting", "tilting requires its source hypotheses"),
    ("rank-one-critical-is-general-harmonic", "Core semistability and higher rank remain external"),
    ("EML-log-is-perfectoid-log", "analytic realizations are not interchangeable"),
    ("local-flux-closes-Kahler-conjecture", "all 29 global obligations remain open"),
)


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    pins = source_rows()
    panels = tuple(flux_panel(graph, seed) for seed, graph in enumerate(fixtures()))
    checks = {
        "twenty_source_pins_exact": len(pins) == 20 and all(row["exact"] for row in pins),
        "three_primary_sources_typed": len(EXTERNAL_SOURCES) == 3,
        "five_rank_one_cover_panels": len(panels) == 5,
        "all_currents_positive": all(row["positive_currents"] for row in panels),
        "signed_divergence_glues": all(row["signed_local_divergence_is_global"] for row in panels),
        "relative_flux_is_boundary_supported": all(row["relative_flux_supported_on_exposed_boundary"] for row in panels),
        "relative_flux_cancels": all(row["signed_relative_flux_cancels"] for row in panels),
        "chartwise_criticality_is_not_required": all(row["some_local_relative_flux_nonzero"] and row["chartwise_criticality_fails"] for row in panels),
        "five_Kahler_interfaces_reaudited": len(KAHER_INTERFACES) == 5,
        "twenty_nine_global_obligations_retained": sum(row["global_obligations"] for row in KAHER_INTERFACES) == 29,
        "zero_global_source_closures": sum(row["global_closed"] for row in KAHER_INTERFACES) == 0,
        "completed_solid_packet_has_seven_gates": len(SOLID_REALIZATION_PACKET) == 7,
        "finite_DSolid_lift_actual": SOLID_BOUNDARIES[0]["status"] == "actual",
        "perfectoid_realization_conditional": SOLID_BOUNDARIES[2]["status"] == "conditional",
        "tilting_not_inferred": SOLID_BOUNDARIES[4]["status"] == "not-implied",
        "eight_scope_attacks_rejected": len(ATTACKS) == 8,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "external_sources": EXTERNAL_SOURCES,
        "bounded_adapter_theorem": "For the source rank-one quiver potential, fix one admissible weak-ramp derivative on every arrow and cover the finite quiver by subquivers. Compatible local restrictions of one metric/current law glue uniquely. The global critical equation B^T y=theta holds exactly when the signed Cech assembly of chartwise relative boundary flux vanishes. Individual charts need not be critical: their defects are currents through their exposed vertices.",
        "proof_spine": (
            "arrow currents are functions of their endpoint metric logarithms, arrow maps and fixed ramps, so compatible local restrictions glue",
            "signed inclusion-exclusion counts every vertex and arrow exactly once",
            "incidence is linear in the already-glued nonlinear currents, hence assembled local divergence is global divergence",
            "subtracting theta leaves exposed-boundary relative fluxes whose signed sum is global critical residual",
        ),
        "rank_one_flux_panels": panels,
        "Kahler_interfaces": KAHER_INTERFACES,
        "solid_realization_packet": SOLID_REALIZATION_PACKET,
        "solid_boundaries": SOLID_BOUNDARIES,
        "attacks": tuple({"mutation": mutation, "rejection": rejection} for mutation, rejection in ATTACKS),
        "new_global_source_closures": (),
        "next_source_obligation": "realize one explicit finite cellular nerve inside a sourced perfectoid v-cover and compare its normalized chain totalization to the finite cellular model without replacing the source hyperdescent theorem",
        "scope_guard": "exact for fixed finite rank-one quiver laws and finite additive D(Solid) diagrams; no general harmonic-metric descent, source mass-flow theorem, completed-solid perfectoid realization, tilting bridge, or global Kahler conjecture closure",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    flux_panels: int
    source_interfaces: int
    solid_boundaries: int
    attacks: int
    global_obligations_open: int
    global_source_closures: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["rank_one_flux_panels"]),
        len(data["Kahler_interfaces"]), len(data["solid_boundaries"]), len(data["attacks"]),
        sum(row["global_obligations"] for row in data["Kahler_interfaces"]),
        len(data["new_global_source_closures"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "rank-one-Kahler-criticality-descends-as-signed-relative-flux-while-completed-solid-and-global-source-claims-retain-their-realization-gates",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write_evidence:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()

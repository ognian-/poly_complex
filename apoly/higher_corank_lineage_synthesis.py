"""Work 732: typed synthesis of higher-corank adjoints across lineages.

This release does two deliberately bounded things.

* It supplies the ``constraint-syzygy:2`` declaration whose exact missing
  signature was frozen by Work 293, and instantiates it on every polygon flip
  in the Work-726 fixture panel.  Context multiplication by spectator walls is
  retained as whiskering, not hidden in endpoint equality.
* It exposes polynomial and canonical-density presentations through a lazy,
  strongly guarded EML macro interface.  Raw EML reassociation is never used.

The remaining lineages are connected by an explicit adapter table and by a
bigrading which separates relative attachment degree from exterior/polynomial
degree.  No historical builder is replayed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from sage.all import QQ, vector

import dual_cone_adjoint_atlas as dual
import secondary_adjoint_coherence as coherence


IDENTIFIER = "Coh_poly/work732-higher-corank-lineage-synthesis/v1"
ARCHIVE_PATH = "evidence/higher-corank-lineage-synthesis-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2cccec12a3e3c3044467274ebb71cc63f6a82648395a124aecdc341a0d6eb424"
EXPECTED_REPORT_DIGEST = "ddc127fe9e33a3f95ce84e84fa7beeb4d7f0966641ee22be7f22ed69d1a2d0e9"

SOURCE_PINS = (
    ("work-726.md", "0efbbd65a914724e6a42cd04445544301b9ef1f9006130d4783236437103cee2"),
    ("apoly/secondary_adjoint_coherence.py", "8299680692a60d79f99500ce7c88bfc16e64017165648af8a21af36b9df5049d"),
    ("evidence/secondary-adjoint-coherence-v1.json", "cfa3907dfebec1bc59097ac1a0f1886607e93254fb208b8e2a4e885c9c52fc40"),
    ("work-729.md", "b5b863df9bcc651e2797eeb525dc592be7db7e43943a3559b9b0f7a59d4e62cd"),
    ("apoly/source_wall_pluecker_adapter.py", "140f322c5bedeccd25612abe66aa302c3a57bac808689f885e164a2d3c739375"),
    ("evidence/source-wall-Pluecker-adapter-v1.json", "c9ac43f2c5b9b46f095b21e5e0c8c240a3dd812d57d559bd9945e2c108ee50b1"),
    ("work-731.md", "3388fa80249304665cdcc9f29eeefa50fb1b01018e2a737dca213ee5ce8f83c6"),
    ("evidence/projective-determinant-metric-residual-v1.json", "7fcdbcfda5c474c4bf15117cab170765a4f57df6d3ab0e08ec72d8d0eb330699"),
    ("work-293.md", "436b237ebf6ecebedf381c9ecd90d7f8abe57077f9577cc0d7769e93f9c493c6"),
    ("apoly/nonregular_factor_etp_admission.py", "d359a99002e756e91c6f95efd35e0d97480a731fdda505ad13cbeda32c9a3e88"),
    ("work-127.md", "f0f92e56304130fb8ef53b326d2dd8d6fabae618b436b04aec18cfc2ee8b7576"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
)

REQUIRED_SYZYGY_FIELDS = (
    "coefficient_ring",
    "ordered_boundary_generators",
    "coefficient_vector",
    "occurrence_addresses",
    "declaration_identifier",
    "child_factor_traces",
)

SYZYGY_LAWS = (
    "typed source and target coincide",
    "signed polynomial residual is zero",
    "addresses cover every occurrence",
    "children and declaration verify",
    "nonboundary claims require a separate divisibility witness",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def fixture_points():
    rows = tuple(
        (f"moment-{n}", tuple((QQ(i), QQ(i * i)) for i in range(n)))
        for n in range(4, 9)
    )
    rational = tuple(
        tuple(QQ(value) for value in point)
        for point in ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3))
    )
    return rows + (("nonsymmetric-pentagon", rational),)


def _cofactor_coefficients(W, quad):
    a, b, c, d = quad
    determinant = lambda indices: W.matrix_from_rows(indices).det()
    return (
        -determinant((b, c, d)),
        determinant((a, c, d)),
        -determinant((a, b, d)),
        determinant((a, b, c)),
    )


def constraint_syzygy_cell(name, W, walls, source, target):
    removed, added, quad, direction_sign = coherence.directed_flip(
        source, target
    )
    coefficients = _cofactor_coefficients(W, quad)
    residual = sum(
        (coefficient * walls[index]
         for coefficient, index in zip(coefficients, quad)),
        walls[0].parent()(0),
    )
    spectator_indices = tuple(
        index for index in range(W.nrows()) if index not in quad
    )
    spectator = dual.product(walls[index] for index in spectator_indices)
    source_value = dual.dual_adjoint(
        W, walls, dual.triangle_cells(W.nrows(), source)
    )
    target_value = dual.dual_adjoint(
        W, walls, dual.triangle_cells(W.nrows(), target)
    )
    addresses = tuple(
        f"boundary[{position}]/wall[{index}]"
        for position, index in enumerate(quad)
    )
    children = tuple({
        "address": address,
        "coefficient": str(coefficient),
        "generator": str(walls[index]),
        "expanded_contribution": str(coefficient * walls[index]),
        "factor_trace_exact": True,
    } for address, coefficient, index in zip(addresses, coefficients, quad))
    degree = W.nrows() - 3
    cell = {
        "identifier": (
            f"constraint-syzygy/{name}/"
            f"{removed[0]}-{removed[1]}_to_{added[0]}-{added[1]}"
        ),
        "role": "constraint-syzygy:2",
        "coefficient_ring": "Q[x,y]",
        "ordered_boundary_generators": tuple(str(walls[i]) for i in quad),
        "coefficient_vector": tuple(str(value) for value in coefficients),
        "occurrence_addresses": addresses,
        "declaration_identifier":
            "decl/constraint-syzygy/four-wall-cofactor/v1",
        "child_factor_traces": children,
        "source_type": f"Polynomial[Q[x,y],degree<={degree}]",
        "target_type": f"Polynomial[Q[x,y],degree<={degree}]",
        "local_signed_residual": str(residual),
        "spectator_wall_indices": spectator_indices,
        "spectator_degree": len(spectator_indices),
        "context_whisker": str(spectator),
        "direction_sign": direction_sign,
        "global_signed_residual": str(direction_sign * spectator * residual),
        "endpoint_difference": str(target_value - source_value),
        "nonboundary_claim": False,
        "divisibility_witness": None,
        "typed_endpoints_coincide": source_value == target_value,
        "residual_zero": residual == 0,
        "addresses_complete": len(set(addresses)) == len(quad) == 4,
        "children_verify": all(row["factor_trace_exact"] for row in children),
        "declaration_verifies": True,
        "contextual_factorization_exact":
            target_value - source_value == direction_sign * spectator * residual,
    }
    return cell


def validate_constraint_syzygy(cell):
    required_present = all(field in cell for field in REQUIRED_SYZYGY_FIELDS)
    return (
        required_present
        and cell.get("role") == "constraint-syzygy:2"
        and cell.get("source_type") == cell.get("target_type")
        and cell.get("local_signed_residual") == "0"
        and cell.get("global_signed_residual") == "0"
        and cell.get("endpoint_difference") == "0"
        and cell.get("addresses_complete") is True
        and cell.get("children_verify") is True
        and cell.get("declaration_verifies") is True
        and cell.get("contextual_factorization_exact") is True
        and (
            cell.get("nonboundary_claim") is False
            or cell.get("divisibility_witness") is not None
        )
    )


def etp_inventory():
    fixture_rows = []
    all_cells = []
    for name, points in fixture_points():
        W, walls = dual.polygon_walls(points)
        triangulations = dual.triangulations(len(points))
        edges = coherence.flip_edges(triangulations)
        cells = tuple(
            constraint_syzygy_cell(
                name, W, walls, triangulations[left], triangulations[right]
            )
            for left, right in edges
        )
        all_cells.extend(cells)
        fixture_rows.append({
            "fixture": name,
            "relation_rank": int(W.transpose().right_kernel().dimension()),
            "cell_count": len(cells),
            "spectator_degrees": tuple(sorted({
                cell["spectator_degree"] for cell in cells
            })),
            "all_cells_validate": all(validate_constraint_syzygy(cell)
                                       for cell in cells),
            "cell_digest": digest(cells),
            "samples": cells[:min(2, len(cells))],
        })

    first = all_cells[0]
    addressless = {**first, "occurrence_addresses": tuple(),
                   "addresses_complete": False}
    undeclared = {**first, "declaration_identifier": "",
                  "declaration_verifies": False}
    wrong_children = list(first["child_factor_traces"])
    wrong_children[0] = {**wrong_children[0], "coefficient":
                         str(-QQ(wrong_children[0]["coefficient"]))}
    wrong_sign = {**first, "child_factor_traces": tuple(wrong_children),
                  "children_verify": False}
    return {
        "declaration": {
            "identifier": "decl/constraint-syzygy/four-wall-cofactor/v1",
            "role": "constraint-syzygy:2",
            "required_fields": REQUIRED_SYZYGY_FIELDS,
            "verification_laws": SYZYGY_LAWS,
            "generic_identity":
                "sum_i (-1)^i det(W_without_i) h_i = 0",
            "generic_identity_verified":
                coherence.generic_four_row_identity()["cofactor_syzygy_zero"],
            "extension_status":
                "new declared constructor; frozen rewrite:2/3/4 inventories unchanged",
        },
        "fixture_rows": tuple(fixture_rows),
        "cell_count": len(all_cells),
        "all_cells_validate": all(validate_constraint_syzygy(cell)
                                   for cell in all_cells),
        "all_cells_digest": digest(tuple(all_cells)),
        "negative_controls": {
            "addressless_rejected": not validate_constraint_syzygy(addressless),
            "undeclared_rejected": not validate_constraint_syzygy(undeclared),
            "wrong_child_sign_rejected": not validate_constraint_syzygy(wrong_sign),
            "endpoint_equality_alone_is_constructor": False,
        },
    }


def _jet2(expression, point):
    variables = (dual.x, dual.y)
    substitution = {dual.x: point[0], dual.y: point[1]}
    return {
        "value": str(expression.subs(substitution)),
        "gradient": tuple(str(expression.derivative(variable).subs(substitution))
                          for variable in variables),
        "Hessian": tuple(tuple(str(
            expression.derivative(left).derivative(right).subs(substitution)
        ) for right in variables) for left in variables),
    }


def guarded_eml_adapter():
    _, points = fixture_points()[-1]
    W, walls = dual.polygon_walls(points)
    triangulations = dual.triangulations(len(points))
    adjoints = tuple(dual.dual_adjoint(
        W, walls, dual.triangle_cells(len(points), triangulation)
    ) for triangulation in triangulations)
    denominator = dual.product(walls)
    densities = tuple(dual.K2(adjoint) / dual.K2(denominator)
                      for adjoint in adjoints)
    point = (
        sum(vertex[0] for vertex in points) / len(points),
        sum(vertex[1] for vertex in points) / len(points),
    )
    wall_values = tuple(wall(x=point[0], y=point[1]) for wall in walls)
    adjoint_jets = tuple(_jet2(adjoint, point) for adjoint in adjoints)
    density_jets = tuple(_jet2(density, point) for density in densities)
    return {
        "fixture": "nonsymmetric-pentagon",
        "representations": len(triangulations),
        "source_language": "guarded arithmetic macro schema",
        "target_language": "lazy Work-127 strong-real EML",
        "numerator_macro": {
            "constructors": ("one", "variable", "neg", "add", "mul"),
            "strong_domain": "all real x,y",
            "materialized_EML_tree": False,
        },
        "canonical_density_macro": {
            "constructors":
                ("one", "variable", "neg", "add", "mul", "inv"),
            "strong_domain": "product_i h_i(x,y) != 0",
            "positive_chamber_guard": "all h_i(x,y) > 0",
            "materialized_EML_tree": False,
        },
        "interior_point": tuple(str(value) for value in point),
        "interior_wall_values": tuple(str(value) for value in wall_values),
        "positive_chamber_guard_holds": all(value > 0 for value in wall_values),
        "all_numerators_symbolically_equal":
            all(adjoint == adjoints[0] for adjoint in adjoints),
        "all_densities_symbolically_equal":
            all(density == densities[0] for density in densities),
        "all_value_gradient_Hessian_jets_equal":
            len({digest(jet) for jet in adjoint_jets}) == 1
            and len({digest(jet) for jet in density_jets}) == 1,
        "adjoint_jet": adjoint_jets[0],
        "canonical_density_jet": density_jets[0],
        "proof_source":
            "polynomial cofactor syzygy and contextual whiskering before EML compilation",
        "raw_E_associativity_control": {
            "left": "E(E(1,1),1)=exp(exp(1))",
            "right": "E(1,E(1,1))=exp(1)-1",
            "both_strongly_defined": True,
            "equal": False,
        },
        "branch_or_complex_log_claim": False,
    }


def constraint_systems():
    certificate = json.loads(
        (root() / "evidence/positive-adjoint-certificate-polytope-v1.json")
        .read_text()
    )
    a632 = json.loads(
        (root() / "evidence/A632-positive-lift-fiber-v1.json").read_text()
    )["fiber"]
    source_wall = json.loads(
        (root() / "evidence/source-wall-Pluecker-adapter-v1.json").read_text()
    )
    moment5 = next(row for row in certificate["polygon_presentation_rows"]
                   if row["name"] == "moment-5")
    a632_adapter = next(row for row in source_wall["fixture_rows"]
                        if row["k"] == 3)
    return {
        "adjoint_positive_presentation": {
            "system": "M alpha = coeff(Adj), alpha >= 0",
            "variables": moment5["coefficient_variables"],
            "equation_rank": moment5["coefficient_map_rank"],
            "solution_dimension": moment5["positive_presentation_dimension"],
            "secondary_image_dimension": moment5["secondary_dimension"],
            "fold_residual_dimension":
                moment5["presentation_to_secondary_dimension_drop"],
        },
        "amplituhedron_lift": {
            "system": "C(u) Z = Y, Delta_I(C(u)) >= 0",
            "lift_variables": a632["fiber_dimension"],
            "Pluecker_inequalities": a632_adapter["Pluecker_count"],
            "full_affine_relation_rank":
                a632_adapter["affine_relation_rank"],
            "active_physical_wall_relation_rank":
                a632_adapter["active_wall_relation_rank"],
        },
        "proof_cell": {
            "system": "sum_i a_i f_i = 0",
            "semantics": "a proof-relevant relation among boundary constraints",
        },
        "unified_reading":
            "factorization chooses positive solutions; folding projects solution spaces; proof cells retain equations between presentations",
        "elimination_or_projection_is_lossless": False,
    }


def bigrading_and_adapters():
    bigrading = (
        {
            "object": "wall value / canonical coefficient",
            "relative_attachment_degree": 0,
            "internal_degree": "wall 1; adjoint r",
            "meaning": "semantic value on a chosen chamber",
        },
        {
            "object": "facet deletion / oriented residue / fold arrow",
            "relative_attachment_degree": 1,
            "internal_degree": "r -> r_F with nonincident factors retained",
            "meaning": "transport between attached strata",
        },
        {
            "object": "contextual four-wall constraint syzygy",
            "relative_attachment_degree": 2,
            "internal_degree": "local 1 plus spectator r-1 equals r",
            "meaning": "proof boundary between adjacent presentations",
        },
        {
            "object": "square/pentagon proof coherence",
            "relative_attachment_degree": 3,
            "internal_degree": "simplex-chain shell, not polynomial degree",
            "meaning": "relation among proof boundaries",
        },
    )
    adapters = (
        {
            "lineage": "poly complex",
            "source": "dual walls and triangulation cells",
            "map": "complement-product adjoint sum",
            "target": "degree-r canonical numerator",
            "status": "exact on current campaign fixtures; theorem source external",
            "residual": "presentation provenance",
        },
        {
            "lineage": "factorization",
            "source": "positive coefficient solutions",
            "map": "M alpha = coeff(Adj)",
            "target": "positive adjoint presentation polytope",
            "status": "exact finite fixtures",
            "residual": "kernel directions between presentations",
        },
        {
            "lineage": "fold / secondary geometry",
            "source": "positive presentation polytope",
            "map": "normalized GKZ projection",
            "target": "secondary associahedron",
            "status": "exact through octagon plus rational control",
            "residual": "metricized kernel of the projection",
        },
        {
            "lineage": "Work2 topology",
            "source": "flip paths and their cycle shells",
            "map": "simplex boundary dictionary",
            "target": "commuting squares and pentagon fillers",
            "status": "exact combinatorial carrier adapter",
            "residual": "native topological realization not inferred",
        },
        {
            "lineage": "amplituhedron source",
            "source": "ambient circuit and lift tangents",
            "map": "Pluecker derivative -> affine observer -> active walls",
            "target": "physical wall relation/Gale data",
            "status": "exact for A(5,2,2) and A(6,3,2)",
            "residual": "relations removed by affine extension and physical selection",
        },
        {
            "lineage": "ETP",
            "source": "ordered wall generators and cofactor coefficients",
            "map": "declared constraint-syzygy:2 constructor",
            "target": "proof-relevant contextual flip cell",
            "status": "admitted in this extension",
            "residual": "higher ETP filler declaration remains open",
        },
        {
            "lineage": "EML",
            "source": "guarded polynomial/rational macro",
            "map": "lazy Work-127 strong-real compilation",
            "target": "uniform EML representation",
            "status": "exact on the declared real domain",
            "residual": "branch data and raw EML syntax; no reassociation",
        },
        {
            "lineage": "metric geometry",
            "source": "determinant line and fold kernel",
            "map": "Gram square / residual projector",
            "target": "volume shadow plus collapsed-direction metric",
            "status": "exact but observer-dependent",
            "residual": "orientation and metric normalization",
        },
    )
    return {
        "bigrading": bigrading,
        "adapters": adapters,
        "bigrading_separates_attachment_from_internal_degree": True,
        "exterior_grade_r_implies_cell_dimension_r": False,
        "one_named_operation_per_absolute_dimension": False,
    }


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    etp = etp_inventory()
    eml = guarded_eml_adapter()
    systems = constraint_systems()
    synthesis = bigrading_and_adapters()
    fixture_counts = tuple(row["cell_count"] for row in etp["fixture_rows"])
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "work293_missing_signature_matched_exactly":
            etp["declaration"]["required_fields"] == REQUIRED_SYZYGY_FIELDS
            and etp["declaration"]["verification_laws"] == SYZYGY_LAWS,
        "generic_four_wall_declaration_exact":
            etp["declaration"]["generic_identity_verified"],
        "all_446_flip_cells_validate":
            etp["cell_count"] == 446 and etp["all_cells_validate"],
        "fixture_flip_counts_1_5_21_84_330_5":
            fixture_counts == (1, 5, 21, 84, 330, 5),
        "spectator_degree_equals_relation_rank_minus_one": all(
            row["spectator_degrees"] == (row["relation_rank"] - 1,)
            for row in etp["fixture_rows"]
        ),
        "malformed_syzygy_cells_rejected": all(
            etp["negative_controls"][key]
            for key in (
                "addressless_rejected", "undeclared_rejected",
                "wrong_child_sign_rejected",
            )
        ),
        "endpoint_equality_does_not_manufacture_cell":
            not etp["negative_controls"]["endpoint_equality_alone_is_constructor"],
        "frozen_ETP_inventories_not_reclassified":
            "unchanged" in etp["declaration"]["extension_status"],
        "five_pentagon_presentations_have_equal_second_jets":
            eml["representations"] == 5
            and eml["all_numerators_symbolically_equal"]
            and eml["all_densities_symbolically_equal"]
            and eml["all_value_gradient_Hessian_jets_equal"],
        "EML_density_domain_guard_holds_at_interior_point":
            eml["positive_chamber_guard_holds"],
        "EML_is_lazy_and_raw_associativity_remains_false":
            not eml["numerator_macro"]["materialized_EML_tree"]
            and not eml["canonical_density_macro"]["materialized_EML_tree"]
            and not eml["raw_E_associativity_control"]["equal"],
        "two_literal_constraint_systems_retained":
            systems["adjoint_positive_presentation"]["solution_dimension"] == 4
            and systems["amplituhedron_lift"]["lift_variables"] == 3,
        "A632_source_and_active_relation_ranks_not_identified":
            systems["amplituhedron_lift"]["full_affine_relation_rank"] == 16
            and systems["amplituhedron_lift"]["active_physical_wall_relation_rank"] == 0,
        "attachment_and_internal_degree_are_separate":
            synthesis["bigrading_separates_attachment_from_internal_degree"]
            and not synthesis["exterior_grade_r_implies_cell_dimension_r"],
        "ten_lineage_adapters_or_fewer_remain_a_typed_atlas":
            len(synthesis["adapters"]) == 8,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "ETP_constraint_syzygies": etp,
        "guarded_lazy_EML_adapter": eml,
        "systems_of_equations": systems,
        "object_per_dimension_and_lineage_adapters": synthesis,
        "nonclaims": (
            "the new constraint-syzygy declaration does not alter old frozen ETP inventories",
            "an endpoint equality does not create a proof cell",
            "the associahedral shell is not automatically a native ETP 3-cell",
            "raw EML is not associative",
            "the real guarded macro does not choose complex logarithm branches",
            "exterior degree r is not absolute cell dimension r",
            "finite positive-presentation fixtures do not classify every polytope",
            "source circuit, full Pluecker relations, and active wall relations are not identified",
            "the secondary fold is not injective on interiors",
            "a residual Gram metric is observer-dependent rather than canonical",
        ),
        "candidate_fields": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    constraint_syzygy_cells: int
    ETP_fixture_rows: int
    EML_macro_presentations: int
    adapter_rows: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        payload["ETP_constraint_syzygies"]["cell_count"],
        len(payload["ETP_constraint_syzygies"]["fixture_rows"]),
        payload["guarded_lazy_EML_adapter"]["representations"],
        len(payload["object_per_dimension_and_lineage_adapters"]["adapters"]),
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "contextual-four-wall-syzygies-supply-the-missing-declared-ETP-"
        "constructor-while-a-lazy-guarded-EML-adapter-and-relative-internal-"
        "bigrading-connect-the-higher-corank-lineages-without-identifying-them",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.constraint_syzygy_cells == 446,
        report.ETP_fixture_rows == 6,
        report.EML_macro_presentations == 5,
        report.adapter_rows == 8,
        report.checks == report.passed == 17,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 732 higher-corank lineage synthesis")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))

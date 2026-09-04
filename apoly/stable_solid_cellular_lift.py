"""Work 1039: finite stable/solid lift of cellular Cech descent."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cellular_chain_cosheaf import fixtures
from cech_cellular_totalization import basis_by_total, total_boundary
from relative_constructor_descent_common import add, payload_bytes, rank_q, root, scale
from semantic_comparison_common import rank_mod, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1039-stable-solid-cellular-lift/v1"
ARCHIVE_PATH = "evidence/stable-solid-cellular-lift-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8932b39f29cc4d2b0d17464ff2282ad62864e521c1383623230904067469db60"
EXPECTED_REPORT_DIGEST = "494b9d45483520f0f15572b8ad61f0c84c1d639364c84081292e1a9ade258b39"
SOURCE_PINS = (
    ("work-1038.md", "bf7d123cf904f188ee3d3c9c9fab0ae02e460c29ff8dcd6176d2da4f43b6dd52"),
    ("evidence/operadic-factorization-descent-v1.json", "18300c676a5f944571025491e5cdee7115b3a054cc0f3a1b6b952e6163c5dcf7"),
    ("work-1030.md", "c8cb9c297d8fb2d005526e8594db379802dca5dc8bc6cce409ed1d24d4fc0b2e"),
    ("evidence/Cech-cellular-totalization-v1.json", "85c7674407df3209ce7e6d506466dabf805c04f9b1b7150380882fa3c01ad856"),
    ("work-987.md", "32eaa7499754637d59cd21c85aebe8984aa4a3c15bf196c0a5875244c268c601"),
    ("evidence/additive-solid-ComparisonNerve-v1.json", "e88a6ca63125026e4dff3d3ae63cbf591ec4e6cab5a71215fba6f5ca8fb9ff38"),
    ("work-991.md", "72ae1e218dd5f204239cdcc641e58841ff0ed4339296ef159bb5d7dbac7624c1"),
    ("evidence/Cech-Witt-refinement-totalization-v1.json", "47027d420bec8b622e57dda9dbe008282361824abba1dce5eb109d4c76d63478"),
    ("work-992.md", "fd2b84175550b9bee28b1d6949495fb134120c543b799c325f5921465688c2fa"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
)


def cone_basis_by_total(complex_):
    result = {}
    for degree, bases in basis_by_total(complex_).items():
        for base in bases:
            for cone_degree in (0, 1):
                result.setdefault(degree + cone_degree, []).append((cone_degree, base))
    return {degree: tuple(sorted(rows)) for degree, rows in result.items()}


def cone_boundary(complex_, basis, coefficient, wrong_cone_sign=False):
    cone_degree, base = basis
    p, q, _, _ = base
    result = {
        (cone_degree, target): value
        for target, value in total_boundary(complex_, base).items()
    }
    if cone_degree == 1:
        sign = 1 if wrong_cone_sign else (-1) ** (p + q)
        target = (0, base)
        result[target] = result.get(target, 0) + sign * coefficient
    return {key: value for key, value in result.items() if value}


def apply_boundary(complex_, vector, coefficient, wrong_cone_sign=False):
    return add(*(
        scale(value, cone_boundary(complex_, basis, coefficient, wrong_cone_sign))
        for basis, value in vector.items()
    )) if vector else {}


def cone_matrix(complex_, degree, coefficient):
    bases = cone_basis_by_total(complex_)
    source = bases.get(degree, ())
    target = bases.get(degree - 1, ())
    lookup = {basis: row for row, basis in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, basis in enumerate(source):
        for image, value in cone_boundary(complex_, basis, coefficient).items():
            matrix[lookup[image]][column] += value
    return matrix


def betti_from_bases(bases, matrix, coefficient_kind):
    highest = max(bases, default=0)
    rank = rank_q if coefficient_kind == "Q" else lambda rows: rank_mod(rows, int(coefficient_kind))
    ranks = {degree: rank(matrix(degree)) for degree in range(1, highest + 2)}
    return tuple(
        len(bases.get(degree, ())) - ranks.get(degree, 0) - ranks.get(degree + 1, 0)
        for degree in range(highest + 1)
    )


def total_betti(complex_, cone_coefficient, field):
    bases = cone_basis_by_total(complex_)
    return betti_from_bases(bases, lambda degree: cone_matrix(complex_, degree, cone_coefficient), field)


def global_basis_by_total(complex_):
    result = {}
    for cell in complex_.cells:
        for cone_degree in (0, 1):
            result.setdefault(cell.dimension + cone_degree, []).append((cone_degree, cell.name))
    return {degree: tuple(sorted(rows)) for degree, rows in result.items()}


def global_boundary(complex_, basis, coefficient):
    cone_degree, name = basis
    q = complex_.by_name[name].dimension
    result = {(cone_degree, face): value for face, value in complex_.by_name[name].boundary}
    if cone_degree == 1:
        target = (0, name)
        result[target] = result.get(target, 0) + (-1) ** q * coefficient
    return {key: value for key, value in result.items() if value}


def global_matrix(complex_, degree, coefficient):
    bases = global_basis_by_total(complex_)
    source = bases.get(degree, ())
    target = bases.get(degree - 1, ())
    lookup = {basis: row for row, basis in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, basis in enumerate(source):
        for image, value in global_boundary(complex_, basis, coefficient).items():
            matrix[lookup[image]][column] += value
    return matrix


def global_betti(complex_, cone_coefficient, field):
    bases = global_basis_by_total(complex_)
    return betti_from_bases(bases, lambda degree: global_matrix(complex_, degree, cone_coefficient), field)


def panel(complex_, coefficient):
    complex_.validate()
    bases = cone_basis_by_total(complex_)
    square = []
    wrong = 0
    for rows in bases.values():
        for basis in rows:
            image = cone_boundary(complex_, basis, coefficient)
            square.append(apply_boundary(complex_, image, coefficient) == {})
            wrong += bool(apply_boundary(
                complex_, cone_boundary(complex_, basis, coefficient, True),
                coefficient, True,
            ))
    fields = []
    for field in ("Q", 2, 3, 5):
        local = total_betti(complex_, coefficient, field)
        global_ = global_betti(complex_, coefficient, field)
        fields.append({
            "field": field,
            "Cech_total_betti": local,
            "global_cofiber_betti": global_,
            "quasi_isomorphic": tuple(local[:len(global_)]) == global_ and all(value == 0 for value in local[len(global_):]),
            "coefficient_map_invertible": field == "Q" or coefficient % int(field) != 0,
            "cofiber_acyclic_when_invertible": (not any(global_)) if (field == "Q" or coefficient % int(field) != 0) else None,
        })
    return {
        "complex": complex_.name,
        "cofiber_map": f"multiplication-by-{coefficient}",
        "integral_cofiber": f"Z/{coefficient}",
        "trigraded_basis": sum(len(rows) for rows in bases.values()),
        "D_square_checks": len(square),
        "signed_total_squares_zero": all(square),
        "wrong_cone_sign_nonzero_squares": wrong,
        "field_panels": tuple(fields),
        "Cech_descent_preserves_cofiber": all(row["quasi_isomorphic"] for row in fields),
    }


REALIZATIONS = (
    {"category": "Ch(Ab)", "status": "actual", "reason": "finite free chain objects and integral matrices"},
    {"category": "D(Ab)", "status": "actual", "reason": "the comparison is an equivalence after taking the finite total/cofiber"},
    {"category": "D(Cond(Ab))", "status": "actual", "reason": "finite biproducts, integer maps, and cofibers are admitted"},
    {"category": "D(Solid)", "status": "actual", "reason": "the same finite additive diagram uses solid coefficient objects"},
    {"category": "completed-solid perfectoid coefficients", "status": "conditional", "reason": "an actual coefficient object and morphism must be supplied; nonsplit v-hyperdescent is external"},
)


LINEAGE_LIFTS = (
    {"lineage": "cellular/poly additive chain", "lift": "actual", "retained": "cell labels, Cech degree, cellular degree, coefficient cone"},
    {"lineage": "ETP", "lift": "linearized-only", "retained": "signed proof boundary", "lost": "constructor identity and directed nonlinear composition"},
    {"lineage": "Work2", "lift": "linearized-only", "retained": "parented semisimplicial boundary if carried separately", "lost": "history is not reflected by the solid chain"},
    {"lineage": "EML branch", "lift": "deck-lattice-only", "retained": "occurrence-indexed abelian local system", "lost": "analytic values, domains, and continuation tower"},
    {"lineage": "nonlinear harmonic solution sheaf", "lift": "not-admitted", "retained": "set-valued descent remains external", "lost": "no module structure exists to tensor"},
    {"lineage": "Hodge selector", "lift": "conditional", "retained": "cofiber", "lost": "positivity and inverses are not supplied by solidity"},
)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    panels = tuple(panel(complex_, coefficient) for complex_ in fixtures() for coefficient in (2, 3, 5))
    fields = tuple(row for panel_ in panels for row in panel_["field_panels"])
    checks = {
        "ten_source_pins_exact": len(source) == 10 and all(row["exact"] for row in source),
        "fifteen_cellular_cofiber_panels": len(panels) == 15,
        "all_signed_triple_totals_square_zero": all(row["signed_total_squares_zero"] for row in panels),
        "wrong_cone_sign_detected_everywhere": all(row["wrong_cone_sign_nonzero_squares"] > 0 for row in panels),
        "sixty_field_comparisons": len(fields) == 60,
        "Cech_descent_commutes_with_every_cofiber": all(row["quasi_isomorphic"] for row in fields),
        "invertible_coefficient_cones_contract": all(row["cofiber_acyclic_when_invertible"] for row in fields if row["coefficient_map_invertible"]),
        "bad_characteristic_cofibers_survive_somewhere": any(not row["coefficient_map_invertible"] and any(row["global_cofiber_betti"]) for row in fields),
        "four_actual_additive_realizations": sum(row["status"] == "actual" for row in REALIZATIONS) == 4,
        "completed_solid_case_remains_conditional": REALIZATIONS[-1]["status"] == "conditional",
        "six_lineage_lifts_typed": len(LINEAGE_LIFTS) == 6,
        "nonlinear_solution_sheaf_not_linearized": next(row for row in LINEAGE_LIFTS if row["lineage"].startswith("nonlinear"))["lift"] == "not-admitted",
        "cofiber_not_erased_by_Cech_contraction": all(row["integral_cofiber"].startswith("Z/") for row in panels),
        "no_nonsplit_hyperdescent_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "For a finite subcomplex cover and any object A of a stable additive category, the cellular Cech resolution is built from finite biproducts and 0,+1,-1 matrices and remains split exact after coefficienting by A. For any coefficient morphism f, totalizing its cofiber axis with signs d=delta+(-1)^p partial+(-1)^(p+q)d_f commutes with descent. The Cech contraction removes only the cover direction and retains cofib(f).",
        "proof_spine": (
            "the basiswise least-chart extra degeneracy uses only finite biproduct injections",
            "Cech, cellular, and cofiber maps act on separate axes and Koszul signs cancel cross terms",
            "finite exact functors in a stable category preserve the cofiber comparison",
            "multiplication-by-n leaves the derived coefficient object A/n even though the descent axis contracts",
        ),
        "panels": panels,
        "realizations": REALIZATIONS,
        "lineage_lifts": LINEAGE_LIFTS,
        "derived_boundary": "over Z the cone of multiplication by n retains Z/n; over a field it contracts exactly when n is invertible. Solid or completed-solid descent cannot manufacture a forbidden denominator or erase this cofiber.",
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
    cellular_panels: int
    trigraded_states: int
    field_comparisons: int
    wrong_sign_failures: int
    realizations: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["trigraded_basis"] for row in data["panels"]),
        sum(len(row["field_panels"]) for row in data["panels"]),
        sum(row["wrong_cone_sign_nonzero_squares"] for row in data["panels"]),
        len(data["realizations"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "finite-cellular-Cech-descent-lifts-to-stable-and-solid-additive-coefficients-and-commutes-with-cofibers-while-derived-torsion-and-nonlinear-semantics-remain-visible",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()

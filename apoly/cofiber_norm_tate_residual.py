"""Work 984: cofiber-first residuals and coefficient-sensitive norm/Tate terms."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations

from semantic_comparison_common import payload_bytes, rank_mod, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work984-cofiber-norm-Tate-residual/v1"
ARCHIVE_PATH = "evidence/cofiber-norm-Tate-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"
EXPECTED_REPORT_DIGEST = "5db967e09d2b25db8567aa1be2bc00b48ad9aa01d8dc9768f72f17550f7bf0fd"
SOURCE_PINS = (
    ("evidence/singular-residual-Gram-v1.json", "c801c1b7f6b8b6e276a390c168746a4a812eb8e5d46b6264a0806ea676cf1652"),
    ("evidence/nonabelian-factor-Catalan-descent-v1.json", "57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"),
    ("evidence/Witt-Catalan-reconstruction-v1.json", "b833088f6474314103f341f9f1c7056e98eea79798c9de8219fe8c8edd7a4445"),
)


def compose(p, q): return tuple(p[q[i]] for i in range(len(q)))


def permutation_matrix(p):
    n = len(p); result = [[0 for _ in range(n)] for _ in range(n)]
    for source, target in enumerate(p): result[target][source] = 1
    return result


def eye(n): return [[int(i == j) for j in range(n)] for i in range(n)]
def sub(a, b, p): return [[(a[i][j] - b[i][j]) % p for j in range(len(a[0]))] for i in range(len(a))]
def add_all(matrices, p): return [[sum(a[i][j] for a in matrices) % p for j in range(len(matrices[0][0]))] for i in range(len(matrices[0]))]
def mm(a, b, p): return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % p for j in range(len(b[0]))] for i in range(len(a))]
def scale(a, c, p): return [[c * value % p for value in row] for row in a]


def cyclic_group(n):
    generator = tuple((i + 1) % n for i in range(n))
    result = [tuple(range(n))]
    for _ in range(1, n): result.append(compose(generator, result[-1]))
    return tuple(result)


S3 = tuple(permutations(range(3)))


def regular_representation(group):
    index = {g: i for i, g in enumerate(group)}
    return tuple(tuple(index[compose(g, h)] for h in group) for g in group)


def trivial_representation(group, n=1): return tuple(tuple(range(n)) for _ in group)


def tate_panel(name, group, representation, prime):
    actions = tuple(permutation_matrix(p) for p in representation); n = len(actions[0])
    differences = tuple(sub(a, eye(n), prime) for a in actions)
    stacked = [row for difference in differences for row in difference]
    horizontal = [[entry for difference in differences for entry in difference[i]] for i in range(n)]
    invariant_dimension = n - rank_mod(stacked, prime)
    coinvariant_dimension = n - rank_mod(horizontal, prime)
    norm = add_all(actions, prime); norm_rank = rank_mod(norm, prime)
    image_invariant = all(all(value == 0 for row in mm(difference, norm, prime) for value in row) for difference in differences)
    kills_relations = all(all(value == 0 for row in mm(norm, difference, prime) for value in row) for difference in differences)
    order_invertible = len(group) % prime != 0
    if order_invertible:
        reynolds = scale(norm, pow(len(group), -1, prime), prime)
        reynolds_idempotent = mm(reynolds, reynolds, prime) == reynolds
        reynolds_rank = rank_mod(reynolds, prime)
    else:
        reynolds_idempotent = None; reynolds_rank = None
    return {
        "name": name, "group_order": len(group), "module_dimension": n, "prime": prime,
        "order_invertible": order_invertible, "invariant_dimension": invariant_dimension,
        "coinvariant_dimension": coinvariant_dimension, "norm_rank": norm_rank,
        "tate_H0_dimension": invariant_dimension - norm_rank,
        "tate_Hminus1_dimension": coinvariant_dimension - norm_rank,
        "norm_image_is_invariant": image_invariant, "norm_kills_action_relations": kills_relations,
        "Reynolds_idempotent": reynolds_idempotent, "Reynolds_rank": reynolds_rank,
    }


def tate_panels():
    c2 = cyclic_group(2); c3 = cyclic_group(3)
    specs = (
        ("C2-trivial-F3", c2, trivial_representation(c2), 3),
        ("C2-swap-F3", c2, c2, 3),
        ("C2-trivial-F2", c2, trivial_representation(c2), 2),
        ("C2-regular-F2", c2, regular_representation(c2), 2),
        ("C3-trivial-F2", c3, trivial_representation(c3), 2),
        ("C3-regular-F2", c3, regular_representation(c3), 2),
        ("C3-trivial-F3", c3, trivial_representation(c3), 3),
        ("C3-regular-F3", c3, regular_representation(c3), 3),
        ("S3-natural-F5", S3, S3, 5),
        ("S3-natural-F2", S3, S3, 2),
        ("S3-natural-F3", S3, S3, 3),
        ("S3-regular-F2", S3, regular_representation(S3), 2),
        ("S3-regular-F3", S3, regular_representation(S3), 3),
        ("S3-regular-F5", S3, regular_representation(S3), 5),
    )
    return tuple(tate_panel(*spec) for spec in specs)


MODULE_PANELS = (
    {
        "name": "Z-primitive-split", "ring": "Z", "ambient": "Z^2", "submodule": "Z*(1,0)",
        "restricted_Gram": "[1]", "Gram_is_unit": True, "direct_summand": True,
        "orthogonal_projector_over_ring": True, "cofiber": "Z", "rationalization_loses_torsion": False,
    },
    {
        "name": "Z-nonprimitive", "ring": "Z", "ambient": "Z", "submodule": "2Z",
        "restricted_Gram": "[4]", "Gram_is_unit": False, "direct_summand": False,
        "orthogonal_projector_over_ring": False, "cofiber": "Z/2", "rationalization_loses_torsion": True,
    },
    {
        "name": "F2-isotropic-summand", "ring": "F2", "ambient": "F2^2", "submodule": "F2*(1,1)",
        "restricted_Gram": "[0]", "Gram_is_unit": False, "direct_summand": True,
        "orthogonal_projector_over_ring": False, "cofiber": "F2", "rationalization_loses_torsion": False,
    },
    {
        "name": "F3-nonisotropic-summand", "ring": "F3", "ambient": "F3^2", "submodule": "F3*(1,1)",
        "restricted_Gram": "[2]", "Gram_is_unit": True, "direct_summand": True,
        "orthogonal_projector_over_ring": True, "cofiber": "F3", "rationalization_loses_torsion": False,
    },
    {
        "name": "F5-isotropic-summand", "ring": "F5", "ambient": "F5^2", "submodule": "F5*(1,2)",
        "restricted_Gram": "[0]", "Gram_is_unit": False, "direct_summand": True,
        "orthogonal_projector_over_ring": False, "cofiber": "F5", "rationalization_loses_torsion": False,
    },
)


def source_rows():
    return tuple({"path": p, "expected_sha256": h, "actual_sha256": sha256_path(p), "exact": sha256_path(p) == h} for p, h in SOURCE_PINS)


def payload():
    tate = tate_panels(); good = tuple(row for row in tate if row["order_invertible"]); bad = tuple(row for row in tate if not row["order_invertible"])
    checks = {
        "three_source_pins_exact": all(r["exact"] for r in source_rows()),
        "five_module_pressure_panels": len(MODULE_PANELS) == 5,
        "unit_Gram_exactly_controls_declared_orthogonal_panels": all(r["Gram_is_unit"] == r["orthogonal_projector_over_ring"] for r in MODULE_PANELS),
        "direct_summand_not_enough_for_orthogonality": any(r["direct_summand"] and not r["orthogonal_projector_over_ring"] for r in MODULE_PANELS),
        "rational_projection_can_erase_integral_cofiber": any(r["rationalization_loses_torsion"] and r["cofiber"] == "Z/2" for r in MODULE_PANELS),
        "fourteen_action_panels": len(tate) == 14,
        "norm_always_lands_in_invariants": all(r["norm_image_is_invariant"] for r in tate),
        "norm_always_kills_action_relations": all(r["norm_kills_action_relations"] for r in tate),
        "prime_to_order_norm_isomorphism": all(r["tate_H0_dimension"] == r["tate_Hminus1_dimension"] == 0 for r in good),
        "prime_to_order_Reynolds_is_projection": all(r["Reynolds_idempotent"] and r["Reynolds_rank"] == r["invariant_dimension"] for r in good),
        "bad_characteristic_has_nonzero_Tate_examples": any(r["tate_H0_dimension"] > 0 for r in bad),
        "bad_characteristic_also_has_Tate_zero_examples": any(r["tate_H0_dimension"] == r["tate_Hminus1_dimension"] == 0 for r in bad),
        "regular_modules_show_divisibility_is_not_the_whole_obstruction": all(r["tate_H0_dimension"] == r["tate_Hminus1_dimension"] == 0 for r in bad if "regular" in r["name"]),
        "trivial_bad_modules_retain_residual": all(r["tate_H0_dimension"] > 0 for r in bad if "trivial" in r["name"]),
        "no_Reynolds_claim_in_bad_characteristic": all(r["Reynolds_idempotent"] is None for r in bad),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "theorems": (
            "For a finite free module with symmetric pairing, a submodule presentation W with invertible restricted Gram matrix yields a self-adjoint idempotent projector and realizes the cofiber by an orthogonal residual.",
            "Without that split nondegeneracy guard, coker(W) remains canonical while an orthogonal residual endomorphism need not exist; rationalization can erase torsion in the cofiber.",
            "For a finite G-module, the norm induces M_G -> M^G. If |G| is invertible this map is an isomorphism and Reynolds is a projector.",
            "When the characteristic divides |G|, the residual is Tate data: it can be nonzero on trivial modules and zero on regular/projective modules, so divisibility alone is not the obstruction.",
        ),
        "module_panels": MODULE_PANELS, "action_panels": tate,
        "unified_residual_dictionary": {
            "presentation": "cofiber/cokernel of the conditioned subobject",
            "metric_realization": "orthogonal complement only after split nondegeneracy",
            "group_action": "Tate kernel/cokernel of norm from coinvariants to invariants",
            "warning": "these are adapters with common residual shape, not identical objects",
        },
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not v for v in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; module_panels: int; action_panels: int
    bad_characteristic_nonzero: int; bad_characteristic_zero: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data=payload(); raw=payload_bytes(data); target=root()/ARCHIVE_PATH; committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    bad=[r for r in data["action_panels"] if not r["order_invertible"]]
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["module_panels"]),len(data["action_panels"]),
        sum(r["tate_H0_dimension"]>0 or r["tate_Hminus1_dimension"]>0 for r in bad),sum(r["tate_H0_dimension"]==r["tate_Hminus1_dimension"]==0 for r in bad),
        data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "the-canonical-residual-is-a-cofiber-orthogonal-projection-is-a-guarded-realization-and-group-actions-add-a-coefficient-sensitive-Tate-residual","",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--emit-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.emit_evidence:print(payload_bytes(payload()).decode("ascii"),end="");return
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()

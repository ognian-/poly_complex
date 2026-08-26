#!/usr/bin/env python3
"""Work-130 release gate for the bounded representation atlas."""

from __future__ import annotations

import ast
from collections import Counter
from dataclasses import fields, is_dataclass, replace
import hashlib
import itertools
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp145 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP145_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP145_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import face_word_reentry as fw  # noqa: E402
from apoly import alternative_binary_bases as ab  # noqa: E402
from apoly import eml_safe_compiler as eml  # noqa: E402
from apoly import representation_atlas as ra  # noqa: E402
from apoly import dimensional_equational as w124  # noqa: E402
from apoly.dimensional_equational import RankKind, RankRef  # noqa: E402


WORK129_COMMIT = "02297a35528cdd600c90353d9f848c29456e2dbc"
ATLAS_SHA256 = "bc4a66d9403ad8084bb6833970baf309ef674ffaf9f4e67663cda9a4b3f4465f"
ATLAS_CHILD_DIGESTS = (
    "0f41cc301046190b2a876e291a7742eb98a9bcc63658cd22ee97402135a6d182",
    "9f15f68787a244bc1b26ca97bfc9ca564b7041dcbd07f4616f2af6eaade642a5",
    "2f30421af31e71927aa2037a4b1e5db394b33f32872b1217a4418408585a278f",
    "3012aba73843384c7fe2d4ccd72c64c430db9aeb10c744fa54abbab6f971017f",
    "16948b7e5feee8d0898ea6e6ec9babed5ae99633af4cc23506699757d6612471",
    "ccb7164671733fe5792f55402d38f9a90f26223371ae52d48f913e6fa30b4e7e",
    "a5114909f6a8c69de2573b2a9f5ffa543b1e549a168932e96c7272ef140f6bb1",
)
ATLAS_REPORT_DIGEST = "f26b5430c0ee73163bc51e4d3a1da41b421b261ff89180fb8aa53c37af8ccd92"
UPSTREAM_REPORT_DIGESTS = (
    "cd77ae63671f7ef36add4024371fff0a7b648105865e3a055c6d3701e5a47105",
    "cb98af8061cd366d7036e75bb923341b3013f8e21dc0ea1c13dd6ad0048f56f3",
    "43ba4f0267f2ba5d0c707d29a3a5cfb9f5b6809977bc1cc4f57e107eb3b6f50d",
    "429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581",
    "86a6b3db1e2ba95dbe3dcb6f84ff62ce74209d15ca48d65824e6a387f2cf8aa6",
    "5800ba30f1edea8fd07014d72e771f0958d5e940edef04774e4229b22ad3514b",
    "c5611a9d568ff3db54a4e66ca67bdd5da9db66a60ba293a7f7a28305724840dc",
)
FACE_WORD_SHA256 = "086a3f052e6b26b688ceae20e14a75f9a42548c0711889825ddb869ab05f56c2"
FACE_WORD_REPORT_DIGEST = "c5611a9d568ff3db54a4e66ca67bdd5da9db66a60ba293a7f7a28305724840dc"
FACE_WORD_CHILD_DIGESTS = (
    "fae847af828fc600aecd07d3f0f19deefd61e30e85ea26adf66539fcd12a08f4",
    "40061485f6d9368d28dae75453a086c32e258f9445f95f3b2757b328392e5019",
    "375ca5e3da160a7c17fdf522f3db98f9927b7bfc8c53615b2bece57085a382d8",
    "3c3f8f4c8268243c611836c62ba1d4b6530e9e7b730dd8d88496657b498fbc79",
    "008784a3f6d2076675462cc946255cd9b2384528dac05a4accb92f9c5b30b141",
    "f7bc81d55d9ae639a4eaf836e959913e19acb605da0e738a13621a25b1f32ad6",
    "95b8b2951d9e4ba15503757bd560953d844408da32fe4e50204fef011497b828",
)
LEAN_SHA256 = "b1fde71bca7f413955ed9ba096249e05991477d8fbededef827557e96b53b87c"

face_source = ROOT / "apoly/face_word_reentry.py"
atlas_source = ROOT / "apoly/representation_atlas.py"
lean_source = ROOT / "env-lean/EnvLean/RepresentationAtlas.lean"
work_source = ROOT / "work-130.md"

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS, FAIL
    if condition:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        print(f"  [FAIL] {label} -- {detail}", flush=True)


def attack(label: str, condition: bool, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition:
        ATTACK_PASS += 1


def mm(
    left: tuple[tuple[int, ...], ...],
    right: tuple[tuple[int, ...], ...],
    modulus: int | None = None,
) -> tuple[tuple[int, ...], ...]:
    middle = len(right)
    columns = len(right[0]) if right else 0
    rows = tuple(
        tuple(sum(left[row][index] * right[index][column]
                  for index in range(middle))
              for column in range(columns))
        for row in range(len(left))
    )
    if modulus is None:
        return rows
    return tuple(tuple(value % modulus for value in row) for row in rows)


def madd(
    left: tuple[tuple[int, ...], ...],
    right: tuple[tuple[int, ...], ...],
    modulus: int | None = None,
) -> tuple[tuple[int, ...], ...]:
    rows = tuple(
        tuple(a + b for a, b in zip(lrow, rrow, strict=True))
        for lrow, rrow in zip(left, right, strict=True)
    )
    if modulus is None:
        return rows
    return tuple(tuple(value % modulus for value in row) for row in rows)


def one_forward(anchor: int, first: int, second: int, modulus: int) -> tuple[int, int, int]:
    return (anchor % modulus, (anchor - first + second) % modulus, first % modulus)


def one_inverse(source: int, target: int, parameter: int, modulus: int) -> tuple[int, int, int]:
    return (source % modulus, parameter % modulus, (target - source + parameter) % modulus)


def two_forward(
    anchor: int, first: int, second: int, filler: int, modulus: int,
) -> tuple[int, int, int, int]:
    return (
        anchor % modulus,
        (anchor - first + second) % modulus,
        first % modulus,
        (first + filler) % modulus,
    )


def two_inverse(
    source: int, target: int, lower: int, upper: int, modulus: int,
) -> tuple[int, int, int, int]:
    return (
        source % modulus,
        lower % modulus,
        (target - source + lower) % modulus,
        (upper - lower) % modulus,
    )


def all_coordinate_checks(modulus: int) -> bool:
    values = range(modulus)
    one_ok = all(
        one_inverse(*one_forward(a, u, v, modulus), modulus) == (a, u, v)
        for a, u, v in itertools.product(values, repeat=3)
    ) and all(
        one_forward(*one_inverse(a, b, p, modulus), modulus) == (a, b, p)
        for a, b, p in itertools.product(values, repeat=3)
    )
    two_ok = all(
        two_inverse(*two_forward(a, u, v, c, modulus), modulus) == (a, u, v, c)
        for a, u, v, c in itertools.product(values, repeat=4)
    ) and all(
        two_forward(*two_inverse(a, b, p, q, modulus), modulus) == (a, b, p, q)
        for a, b, p, q in itertools.product(values, repeat=4)
    )
    projections_ok = all(
        one_forward(a, u, v, modulus)
        == two_forward(a, u, v, c, modulus)[:3]
        and one_forward(a, u + c, v + c, modulus)
        == (
            two_forward(a, u, v, c, modulus)[0],
            two_forward(a, u, v, c, modulus)[1],
            two_forward(a, u, v, c, modulus)[3],
        )
        for a, u, v, c in itertools.product(values, repeat=4)
    )
    return one_ok and two_ok and projections_ok


def bits(value: int, width: int) -> tuple[int, ...]:
    return tuple((value >> shift) & 1 for shift in reversed(range(width)))


def bits_to_int(value: tuple[int, ...]) -> int:
    return sum(bit << (len(value) - index - 1) for index, bit in enumerate(value))


def map_images(mapping: w124.FiniteAlgebraMap) -> tuple[int, ...]:
    rows = tuple(sorted(
        (row for row in mapping.rows if row.sort == "U"),
        key=lambda row: row.source_index,
    ))
    return tuple(row.target_index for row in rows)


def work124_globular_adapter_checks() -> bool:
    tower = w124.build_bit_tower()
    source_one = tuple(bits(value, 3)[0] for value in range(8))
    target_one = tuple(bits(value, 3)[1] for value in range(8))
    source_two = tuple(bits_to_int(bits(value, 4)[:3]) for value in range(16))
    target_two = tuple(bits_to_int((
        bits(value, 4)[0], bits(value, 4)[1], bits(value, 4)[3],
    )) for value in range(16))
    boundaries_match = (
        map_images(tower.source_one) == source_one
        and map_images(tower.target_one) == target_one
        and map_images(tower.source_two) == source_two
        and map_images(tower.target_two) == target_two
    )
    one_linear = all(
        one_inverse(*(tuple((a + b) % 2 for a, b in zip(bits(left, 3), bits(right, 3), strict=True))), 2)
        == tuple((a + b) % 2 for a, b in zip(
            one_inverse(*bits(left, 3), 2),
            one_inverse(*bits(right, 3), 2), strict=True,
        ))
        for left, right in itertools.product(range(8), repeat=2)
    )
    two_linear = all(
        two_inverse(*(tuple((a + b) % 2 for a, b in zip(bits(left, 4), bits(right, 4), strict=True))), 2)
        == tuple((a + b) % 2 for a, b in zip(
            two_inverse(*bits(left, 4), 2),
            two_inverse(*bits(right, 4), 2), strict=True,
        ))
        for left, right in itertools.product(range(16), repeat=2)
    )
    return boundaries_match and one_linear and two_linear


Perm = tuple[int, int, int]


def pmul(left: Perm, right: Perm) -> Perm:
    return tuple(left[right[index]] for index in range(3))  # type: ignore[return-value]


def pinv(value: Perm) -> Perm:
    return tuple(value.index(index) for index in range(3))  # type: ignore[return-value]


def pointed_division_spine_holds() -> bool:
    values: tuple[Perm, ...] = tuple(itertools.permutations(range(3)))  # type: ignore[assignment]
    identity: Perm = (0, 1, 2)
    divide = lambda left, right: pmul(left, pinv(right))
    inverse = lambda value: divide(identity, value)
    product = lambda left, right: divide(left, divide(identity, right))
    heap = lambda center, pivot, target: product(divide(center, pivot), target)
    return all(
        inverse(x) == pinv(x)
        and product(x, y) == pmul(x, y)
        and product(x, inverse(y)) == divide(x, y)
        and heap(x, y, y) == x
        and heap(x, x, y) == y
        for x, y in itertools.product(values, repeat=2)
    ) and all(
        heap(heap(a, b, c), d, e) == heap(a, b, heap(c, d, e))
        for a, b, c, d, e in itertools.product(values, repeat=5)
    )


def no_unital_f3_to_f2_ring_hom() -> bool:
    def valid(values: tuple[int, int, int]) -> bool:
        return (
            values[0] == 0
            and values[1] == 1
            and all(
                values[(x + y) % 3] == (values[x] + values[y]) % 2
                and values[(x * y) % 3] == (values[x] * values[y]) % 2
                for x, y in itertools.product(range(3), repeat=2)
            )
        )

    return not any(valid(values) for values in itertools.product(range(2), repeat=3))


def no_unital_f2_to_f3_ring_hom() -> bool:
    def valid(values: tuple[int, int]) -> bool:
        return (
            values[0] == 0
            and values[1] == 1
            and all(
                values[(x + y) % 2] == (values[x] + values[y]) % 3
                and values[(x * y) % 2] == (values[x] * values[y]) % 3
                for x, y in itertools.product(range(2), repeat=2)
            )
        )

    return not any(valid(values) for values in itertools.product(range(3), repeat=2))


def zero_nonunital_f3_to_f2_map_exists() -> bool:
    values = (0, 0, 0)
    return (
        values[0] == 0
        and values[1] != 1
        and all(
            values[(x + y) % 3] == (values[x] + values[y]) % 2
            and values[(x * y) % 3] == (values[x] * values[y]) % 2
            for x, y in itertools.product(range(3), repeat=2)
        )
    )


def independent_face_coefficients(
    element: fw.FaceWordGroupElement,
) -> tuple[tuple[tuple[tuple[int, int], ...], int], ...]:
    output: Counter[tuple[tuple[int, int], ...]] = Counter()
    for word, multiplicity in element.coefficients:
        if any(label.kind.value == "zero" for label in word.labels):
            continue
        sign = -1 if sum(label.kind.value == "neg-one" for label in word.labels) % 2 else 1
        atoms = Counter(
            int(label.atom_code)
            for label in word.labels
            if label.kind.value == "atom" and label.atom_code is not None
        )
        output[tuple(sorted(atoms.items()))] += multiplicity * sign
    return tuple(sorted((monomial, coefficient) for monomial, coefficient in output.items() if coefficient))


def production_face_coefficients(
    polynomial: fw.ProjectPolynomial,
) -> tuple[tuple[tuple[tuple[int, int], ...], int], ...]:
    return tuple((monomial.exponents, coefficient) for monomial, coefficient in polynomial.coefficients)


class StringAlias(str):
    """Exact-type adversary for identifiers and policy strings."""


def rejects(action: object) -> bool:
    try:
        assert callable(action)
        action()
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, TypeError, ValueError, ZeroDivisionError,
    ):
        return True
    return False


def imported_roots(source: str) -> set[str]:
    output: set[str] = set()
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            output.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            output.add(node.module.split(".")[0])
    return output


print("Experiment 145 -- Work-130 representation atlas", flush=True)

section("A. Independently reconstructed algebraic spine")
d2 = ((1,), (1,))
d1 = ((-1, 1),)
h0 = ((0,), (1,))
h1 = ((1, 0),)
check("A1 integral boundary square vanishes", mm(d1, d2) == ((0,),))
check("A2 integral contraction degree zero", mm(d1, h0) == ((1,),))
check("A3 integral contraction degree two", mm(h1, d2) == ((1,),))
check("A4 integral contraction degree one", madd(mm(d2, h1), mm(h0, d1)) == ((1, 0), (0, 1)))
check("A5 exact F2 coordinate bijections and projections", all_coordinate_checks(2))
check("A6 exact F3 coordinate bijections and projections", all_coordinate_checks(3))
check("A7 pointed division reconstructs the S3 group spine", pointed_division_spine_holds())
check("A8 no unital F3-to-F2 ring hom exists", no_unital_f3_to_f2_ring_hom())
check("A9 a nonunital zero map remains and is not over-rejected", zero_nonunital_f3_to_f2_map_exists())
check("A10 no unital F2-to-F3 ring hom exists", no_unital_f2_to_f3_ring_hom())
check("A11 Work124 raw bits are globular and conversion preserves XOR", work124_globular_adapter_checks())

section("B. Independently reconstructed face-word/collect kernel panel")
face_report = fw.build_face_word_reentry_report()
check("B1 exact face-word production SHA retained", hashlib.sha256(face_source.read_bytes()).hexdigest() == FACE_WORD_SHA256)
check("B2 face-word aggregate verifies", fw.verify_face_word_reentry_report(face_report))
check("B3 face-word report and seven children are exact", face_report.digest == FACE_WORD_REPORT_DIGEST and face_report.child_digests == FACE_WORD_CHILD_DIGESTS)
endpoints = face_report.endpoints
check("B4 exact endpoint face counts retained", (endpoints.k0.face_count, endpoints.g_empty.face_count) == (4, 4))
check("B5 endpoint kappa values differ", endpoints.k0.group_element != endpoints.g_empty.group_element and endpoints.delta_nonzero is True)
check("B6 endpoint collection values agree at zero", endpoints.k0.collected == endpoints.g_empty.collected == fw.ProjectPolynomial.zero())
check("B7 independent collection sends delta to zero", independent_face_coefficients(endpoints.delta) == ())
check("B8 production collection matches independent collection", production_face_coefficients(fw.collect(endpoints.delta)) == independent_face_coefficients(endpoints.delta))
check("B9 frozen full-profile component is preserved but incomplete", face_report.frozen_presentation.kappa_component_preserved is True and face_report.frozen_presentation.component_alone_complete is False and face_report.frozen_presentation.generator_or_path_inferred is False)
check("B10 additive heap laws and affine collection square retained", all((face_report.additive_heap.malcev_left, face_report.additive_heap.malcev_right, face_report.additive_heap.para_associative, face_report.additive_heap.collect_homomorphism, face_report.additive_heap.collect_affine_square, face_report.additive_heap.equality_iff_kernel)))
scope = face_report.scope_boundary
check("B11 positive monoid and formal group completion stay distinct", scope.kappa_endpoint_inventories_are_realized is True and scope.arbitrary_positive_inventory_is_realized is False and scope.group_completion_is_formal is True)
check("B12 orientation is rotation-only", scope.rotation_is_quotiented is True and scope.reversal_is_quotiented is False and scope.asymmetric_reversal_control is True)
check("B13 no geometric or Work97 conclusion is smuggled in", scope.generator is scope.move is scope.path is scope.geometric_inverse is scope.lift is scope.geometric_rank is scope.phi_witness_beyond_adapter is None and scope.work97_status_changed is False)
formal_heap_source = endpoints.g_empty.group_element
formal_heap_target = fw.additive_heap(
    endpoints.g_empty.group_element,
    endpoints.g_empty.group_element,
    endpoints.k0.group_element,
)
check("B14 exact endpoint heap is the formal G(empty)-to-K0 cell", formal_heap_target == endpoints.k0.group_element and endpoints.k0.group_element - endpoints.g_empty.group_element == endpoints.delta)
check("B15 endpoint heap collection square is exactly the sealed kernel equation", fw.collect(formal_heap_source) == fw.collect(formal_heap_target) and fw.collect(endpoints.delta) == fw.ProjectPolynomial.zero() and fw.collect_equal_iff_difference_in_kernel(formal_heap_target, formal_heap_source))
check("B16 formal reverse exists only in group completion, not as geometry", fw.additive_heap(endpoints.k0.group_element, endpoints.k0.group_element, endpoints.g_empty.group_element) == endpoints.g_empty.group_element and scope.geometric_inverse is scope.path is scope.move is None)

section("C. Exact typed inventory and additive production bridge")
expected_node_kinds = (
    "chain-object", "chain-presentation", "globular-presentation",
    "finite-coefficient-instance", "simplicial-presentation",
    "equational-atlas", "rewrite-atlas", "pointed-presentation",
    "derived-operation", "analytic-presentation", "source-language",
    "target-language", "semantic-target", "endpoint-witness",
    "positive-inventory", "group-completion",
)
expected_arrow_kinds = (
    "differential", "contraction", "zero-map", "identity",
    "coordinate-equivalence", "projection", "coefficient-instance",
    "simplicial-construction", "normalization", "rewrite-enrichment",
    "derived-operation", "analytic-conjugacy", "source-compilation",
    "semantic-evaluation", "endpoint-selection", "group-completion",
    "collection-homomorphism",
)
expected_domain_kinds = (
    "arbitrary-additive-commutative-group", "F2", "F3", "arbitrary-group",
    "pointed-additive-commutative-group", "nonzero-real",
    "maximal-strong-real-domain", "bounded-finite-magma-panel",
    "selected-proof-relevant-panel", "singleton-endpoint-witness",
    "positive-face-inventory-monoid", "formal-Z-face-word-completion",
    "additive-polynomial-group",
)
expected_theory_kinds = (
    "contractible-three-term-chain", "globular-cell-coordinates",
    "work124-XOR-globular-tower", "work125-bounded-ETP-atlas",
    "work126-proof-relevant-derivations", "work129-F3-chain",
    "work129-Dold-Kan-Gamma", "pointed-right-division",
    "group-product-and-inverse", "additive-right-difference",
    "additive-heap", "sign-log-nonzero-real",
    "XOR-times-additive-difference", "seven-operation-elementary-source",
    "guarded-EML-target", "direct-five-target",
    "strong-real-source-semantics", "K0-versus-G-empty-endpoint",
    "positive-oriented-face-words", "oriented-face-word-group-completion",
    "collected-polynomial-semantics",
)
check("C1 exact NodeKind enum retained", tuple(value.value for value in ra.NodeKind) == expected_node_kinds)
check("C2 exact ArrowKind enum retained", tuple(value.value for value in ra.ArrowKind) == expected_arrow_kinds)
check("C3 exact DomainKind enum retained", tuple(value.value for value in ra.DomainKind) == expected_domain_kinds)
check("C4 exact TheoryKind enum retained", tuple(value.value for value in ra.TheoryKind) == expected_theory_kinds)
check("C5 exact comparison enums retained", tuple(value.value for value in ra.ComparisonKind) == ("chain-identity", "coordinate-roundtrip", "globular-projection-square", "coefficient-instance", "presentation-agreement", "source-mediated-strong-semantic-cospan", "formal-kernel-equality", "unital-coefficient-transfer-obstruction", "unregistered-target-representation-boundary") and tuple(value.value for value in ra.ComparisonVerdict) == ("equal", "source-mediated-agreement", "equal-with-distinct-intermediates", "obstructed", "deliberately-incomparable"))
check("C6 exact absence enum retained", tuple(value.value for value in ra.AbsenceKind) == ("unital-cross-field-coefficient-ring-transfer", "no-registered-semantics-preserving-target-representation-arrow", "positive-realizability-inverse", "geometric-carrier", "geometric-morphism", "rank-transfer", "Phi-lift", "Work97-status-change"))
check("C6a exact additive certificate schemas retained", tuple(field.name for field in fields(ra.ZLinearMap)) == ("identifier", "source_dimension", "target_dimension", "matrix") and tuple(field.name for field in fields(ra.CoefficientInstance)) == ("identifier", "domain", "modulus", "d2", "d1", "h0", "h1", "one_coordinates_match", "two_coordinates_match", "source_projection_match", "target_projection_match", "upstream_identifier", "upstream_digest", "opposite_field_unital_coefficient_transfer", "geometric_rank", "phi_lift", "digest") and tuple(field.name for field in fields(ra.AdditiveBridgeCertificate)) == ("identifier", "coefficient_scope", "universal_reason", "c2_dimension", "c1_dimension", "c0_dimension", "d2", "d1", "h0", "h1", "one_forward", "one_inverse", "two_forward", "two_inverse", "chain_two_source", "chain_two_target", "globular_two_lower", "globular_two_upper", "identity_names", "identity_results", "f2_instance", "f3_instance", "nonunital_zero_f3_to_f2_map_exists", "unital_f3_to_f2_ring_hom", "required_unital_f3_to_f2_coefficient_transfer", "representation_rank", "geometric_rank", "phi_lift", "digest"))
check("C6b exact graph and comparison schemas retained", tuple(field.name for field in fields(ra.AtlasNode)) == ("identifier", "kind", "domain", "theory", "coefficient_label", "plain_grade", "literal_rank", "rank_absence_reason", "historically_certified_carrier", "registered_collect_map_available", "realized_endpoint_phi_agreement", "new_geometric_carrier_from_atlas", "phi_lift_beyond_registered_adapter", "digest") and tuple(field.name for field in fields(ra.AtlasArrow)) == ("identifier", "kind", "source", "target", "source_domain", "target_domain", "source_theory", "target_theory", "literal_rank", "rank_absence_reason", "evidence", "invertible", "inverse_identifier", "is_semantics_preserving", "is_target_to_target_representation_arrow", "is_unital_coefficient_ring_transfer", "geometric_morphism_realizing_arrow", "phi_lift_beyond_registered_adapter", "digest") and tuple(field.name for field in fields(ra.AtlasAbsence)) == ("identifier", "kind", "source", "target", "exact_scope", "evidence", "digest") and tuple(field.name for field in fields(ra.AtlasPath)) == ("identifier", "source", "target", "arrow_identifiers") and tuple(field.name for field in fields(ra.PathExpression)) == ("source", "target", "coefficients", "paths") and tuple(field.name for field in fields(ra.PathComparison)) == ("identifier", "kind", "source", "target", "left", "right", "verdict", "exact_witness", "verified", "digest") and tuple(field.name for field in fields(ra.TypedRepresentationAtlas)) == ("identifier", "nodes", "arrows", "absences", "node_identifiers_unique", "arrow_identifiers_unique", "all_arrows_typed", "registered_cross_field_unital_transfers", "registered_eml_direct5_target_arrows", "geometric_morphism_count", "phi_lift_count", "child_digests", "digest") and tuple(field.name for field in fields(ra.ComparisonPanel)) == ("identifier", "comparisons", "exact_count", "equality_count", "source_mediated_count", "obstruction_count", "deliberate_incomparability_count", "all_paths_typed", "all_verified", "child_digests", "digest"))
check("C6c exact aggregate certificate schemas retained", tuple(field.name for field in fields(ra.UpstreamRelease)) == ("work_identifier", "artifact_path", "artifact_sha256", "report_digest", "report_verified_live", "predecessor_commit", "release_state", "digest") and tuple(field.name for field in fields(ra.UpstreamBundle)) == ("identifier", "releases", "work_numbers", "all_reports_verified_live", "exact_report_digests", "source_pins_verified_live", "child_digests", "digest") and tuple(field.name for field in fields(ra.CompilerCospanCertificate)) == ("identifier", "source_operations", "source_node", "eml_target_node", "direct5_target_node", "semantic_target_node", "eml_domains_exact", "eml_evaluators_exact", "direct5_domains_exact", "direct5_evaluators_exact", "common_maximal_domain", "common_evaluator", "target_syntax_arrow_evidence", "target_representation_arrow_evidence", "representation_rank", "geometric_rank", "digest") and tuple(field.name for field in fields(ra.FaceWordKernelAtlasCertificate)) == ("identifier", "k0_inventory", "g_empty_inventory", "k0_positive_face_count", "g_empty_positive_face_count", "delta_coefficients", "delta_nonzero", "delta_collects_to_zero", "endpoint_collections_equal", "heap_endpoint_identity", "kernel_iff_collected_source_target_equal", "formal_completion_is_not_positive_realizability", "historically_certified_endpoint_carriers_retained", "new_carrier_or_move_from_kernel", "work97_status_changed", "source_report_digest", "digest") and tuple(field.name for field in fields(ra.ScopeBoundaryCertificate)) == ("identifier", "universal_scope", "f2_f3_policy", "eml_direct5_policy", "face_completion_policy", "new_geometric_carrier", "primary_line_cell_morphism", "geometric_rank_transfer", "phi_lift_beyond_registered_adapter", "quotient_or_chain_homotopy_equivalence", "global_theory_claimed", "work97_status_changed", "retained_nonclaims", "digest") and tuple(field.name for field in fields(ra.Work130RepresentationAtlasReport)) == ("identifier", "immutable_campaign_root", "predecessor_commit", "source_pins", "upstream", "additive_bridge", "atlas", "comparison_panel", "compiler_cospan", "face_word_kernel", "scope_boundary", "child_digests", "release_status", "release_ready", "digest"))
bridge = ra.build_additive_bridge_certificate()
check("C7 production additive bridge verifies", ra._verify_bridge(bridge))
check("C8 production integral maps match independent reconstruction", bridge.d2.matrix == d2 and bridge.d1.matrix == d1 and bridge.h0.matrix == h0 and bridge.h1.matrix == h1)
check("C9 all ten universal identities are exact", len(bridge.identity_names) == 10 and bridge.identity_results == (True,) * 10)
check("C10 exact one-cell coordinate matrices retained", bridge.one_forward.matrix == ((1, 0, 0), (1, -1, 1), (0, 1, 0)) and bridge.one_inverse.matrix == ((1, 0, 0), (0, 0, 1), (-1, 1, 1)))
check("C11 exact two-cell coordinate matrices retained", bridge.two_forward.matrix == ((1, 0, 0, 0), (1, -1, 1, 0), (0, 1, 0, 0), (0, 1, 0, 1)) and bridge.two_inverse.matrix == ((1, 0, 0, 0), (0, 0, 1, 0), (-1, 1, 1, 0), (0, 0, -1, 1)))
check("C12 F2 and F3 are separately verified instances", bridge.f2_instance.modulus == 2 and bridge.f3_instance.modulus == 3 and all((bridge.f2_instance.one_coordinates_match, bridge.f2_instance.two_coordinates_match, bridge.f2_instance.source_projection_match, bridge.f2_instance.target_projection_match, bridge.f3_instance.one_coordinates_match, bridge.f3_instance.two_coordinates_match, bridge.f3_instance.source_projection_match, bridge.f3_instance.target_projection_match)))
check("C13 XOR is independently addition in F2", all((left ^ right) == (left + right) % 2 for left, right in itertools.product(range(2), repeat=2)))
check("C14 exact cross-field scope is retained", bridge.nonunital_zero_f3_to_f2_map_exists is True and bridge.unital_f3_to_f2_ring_hom is None and bridge.required_unital_f3_to_f2_coefficient_transfer is None)
check("C15 bridge rank and geometric/Phi absences are literal", bridge.representation_rank == RankRef(RankKind.REPRESENTATION, 1) and bridge.geometric_rank is None and bridge.phi_lift is None)

section("D. Typed atlas graph and explicit absence boundaries")
expected_node_identifiers = (
    "A.C2", "A.C1", "A.C0", "A.chain1", "A.glob1", "A.chain2",
    "A.glob2", "F2.chain-coordinates", "F2.work124-globular",
    "F3.schema", "F3.work129-chain", "F3.Gamma", "ETP.selected",
    "ETP.rewrite", "Q.pointed-group", "Q.group-operations", "Q.additive",
    "Q.additive-group-operations", "D.additive", "H.additive",
    "R*.sign-log", "C2xR.xor-difference",
    "source.elementary7", "target.EML", "target.direct5", "semantic.real",
    "face.endpoint-pair", "face.K0-positive", "face.G-empty-positive",
    "face.K0-Z", "face.G-empty-Z", "face.heap-cell-Z", "collect.polynomial",
)
expected_arrow_identifiers = (
    "chain.d2", "chain.d1", "chain.zero20", "chain.h0", "chain.h1",
    "id:A.C0", "id:A.C1", "id:A.C2", "id:A.chain1", "id:A.glob1",
    "id:A.chain2", "id:A.glob2", "id:F3.work129-chain",
    "id:Q.pointed-group", "id:R*.sign-log", "coord.one.forward",
    "coord.one.inverse", "coord.one.heap", "coord.two.forward",
    "coord.two.inverse", "chain.two.source", "chain.two.target",
    "glob.two.lower", "glob.two.upper", "F2.universal-coordinate-instance",
    "F2.work124-XOR-adapter", "F3.universal-chain-instance",
    "F3.work129-chain-fixture", "F3.Gamma", "F3.normalize",
    "ETP.proof-relevant-enrichment", "Q.reconstruct-group", "Q.group-reduct",
    "Q.additive-reconstruct", "Q.additive-reduct", "Q.to-difference", "D.to-heap",
    "sign.work128-bridge", "sign.work128-inverse", "sign.four-case-split",
    "compile.EML", "compile.direct5", "evaluate.EML", "evaluate.direct5",
    "face.select-K0", "face.select-G-empty", "face.complete-K0",
    "face.complete-G-empty", "face.collect-K0", "face.collect-G-empty",
    "face.heap-instance", "face.build-heap-kernel-cell", "face.heap-collect",
)
expected_absence_identifiers = (
    "absence.unital-F3-to-F2", "absence.unital-F2-to-F3",
    "absence.EML-to-direct5", "absence.direct5-to-EML",
    "absence.positive-completion-inverse", "absence.new-carrier",
    "absence.geometric-morphism", "absence.rank-transfer", "absence.Phi-lift",
    "absence.Work97-change",
)
atlas = ra.build_typed_representation_atlas()
nodes_by_id = {row.identifier: row for row in atlas.nodes}
arrows_by_id = {row.identifier: row for row in atlas.arrows}
check("D1 production typed atlas verifies", ra._verify_atlas(atlas))
check("D2 exact graph cardinalities and child count retained", (len(atlas.nodes), len(atlas.arrows), len(atlas.absences), len(atlas.child_digests)) == (33, 53, 10, 96))
check("D3 exact ordered node inventory retained", tuple(row.identifier for row in atlas.nodes) == expected_node_identifiers)
check("D4 exact ordered arrow inventory retained", tuple(row.identifier for row in atlas.arrows) == expected_arrow_identifiers)
check("D5 exact ordered absence inventory retained", tuple(row.identifier for row in atlas.absences) == expected_absence_identifiers)
check("D6 graph uniqueness, typing, and zero promoted structures are literal", atlas.node_identifiers_unique is atlas.arrow_identifiers_unique is atlas.all_arrows_typed is True and (atlas.registered_cross_field_unital_transfers, atlas.registered_eml_direct5_target_arrows, atlas.geometric_morphism_count, atlas.phi_lift_count) == (0, 0, 0, 0))
check("D7 exact arrow-kind multiplicities retained", tuple(sum(row.kind is kind for row in atlas.arrows) for kind in ra.ArrowKind) == (2, 2, 1, 10, 4, 4, 5, 1, 1, 1, 8, 3, 2, 2, 2, 2, 3))
check("D8 endpoints carry the independently reconstructed node types", all(row.source in nodes_by_id and row.target in nodes_by_id and row.source_domain is nodes_by_id[row.source].domain and row.target_domain is nodes_by_id[row.target].domain and row.source_theory is nodes_by_id[row.source].theory and row.target_theory is nodes_by_id[row.target].theory for row in atlas.arrows))
check("D9 coordinate and pointed reconstructions name exact two-sided inverses", all(arrows_by_id[left].invertible is True and arrows_by_id[left].inverse_identifier == right and arrows_by_id[right].inverse_identifier == left for left, right in (("coord.one.forward", "coord.one.inverse"), ("coord.two.forward", "coord.two.inverse"), ("Q.reconstruct-group", "Q.group-reduct"), ("Q.additive-reconstruct", "Q.additive-reduct"), ("sign.work128-bridge", "sign.work128-inverse"))))
check("D10 literal ranks remain constructor-separated from plain grading", nodes_by_id["A.C1"].literal_rank == RankRef(RankKind.CHAIN_LINEARIZATION, 1) and nodes_by_id["A.chain1"].literal_rank == RankRef(RankKind.REPRESENTATION, 1) and nodes_by_id["ETP.rewrite"].literal_rank == RankRef(RankKind.REWRITE, 1) and all(nodes_by_id[identifier].literal_rank is None for identifier in ("F2.work124-globular", "F3.schema", "F3.work129-chain", "F3.Gamma", "semantic.real")))
check("D11 cross-field non-arrow is scoped to unital coefficient transfer", not any(row.is_unital_coefficient_ring_transfer and {row.source_domain, row.target_domain} == {ra.DomainKind.F2, ra.DomainKind.F3} for row in atlas.arrows) and tuple(row.kind for row in atlas.absences[:2]) == (ra.AbsenceKind.UNITAL_CROSS_FIELD_COEFFICIENT_TRANSFER,) * 2)
check("D12 EML/direct-five remains exactly a common-source semantic cospan", {(row.identifier, row.source, row.target) for row in atlas.arrows if row.identifier in ("compile.EML", "compile.direct5", "evaluate.EML", "evaluate.direct5")} == {("compile.EML", "source.elementary7", "target.EML"), ("compile.direct5", "source.elementary7", "target.direct5"), ("evaluate.EML", "target.EML", "semantic.real"), ("evaluate.direct5", "target.direct5", "semantic.real")} and not any(row.is_target_to_target_representation_arrow for row in atlas.arrows))
check("D13 positive inventories, formal completion, and collection stay typed apart", nodes_by_id["face.K0-positive"].domain is ra.DomainKind.POSITIVE_FACE_MONOID and nodes_by_id["face.K0-Z"].domain is ra.DomainKind.FORMAL_Z_COMPLETION and nodes_by_id["collect.polynomial"].domain is ra.DomainKind.POLYNOMIAL_GROUP and arrows_by_id["face.complete-K0"].kind is ra.ArrowKind.GROUP_COMPLETION and arrows_by_id["face.collect-K0"].kind is ra.ArrowKind.COLLECTION_HOMOMORPHISM)
check("D14 historical carrier, endpoint Phi, and generic collect scopes stay separate", tuple(row.identifier for row in atlas.nodes if row.historically_certified_carrier) == ("face.endpoint-pair",) and tuple(row.identifier for row in atlas.nodes if row.registered_collect_map_available) == ("face.K0-Z", "face.G-empty-Z", "face.heap-cell-Z") and tuple(row.identifier for row in atlas.nodes if row.realized_endpoint_phi_agreement) == ("face.endpoint-pair", "face.K0-positive", "face.G-empty-positive", "face.K0-Z", "face.G-empty-Z") and all(row.new_geometric_carrier_from_atlas is None and row.phi_lift_beyond_registered_adapter is None for row in atlas.nodes) and all(row.geometric_morphism_realizing_arrow is None and row.phi_lift_beyond_registered_adapter is None for row in atlas.arrows))
check("D15 exact absence-kind multiplicities retain every boundary", tuple(sum(row.kind is kind for row in atlas.absences) for kind in ra.AbsenceKind) == (2, 2, 1, 1, 1, 1, 1, 1))
check("D16 analytic representation homeomorphisms remain distinct from carrier geometry", arrows_by_id["sign.work128-bridge"].invertible is True and arrows_by_id["sign.work128-inverse"].invertible is True and arrows_by_id["sign.work128-bridge"].kind is ra.ArrowKind.ANALYTIC_CONJUGACY and arrows_by_id["sign.work128-bridge"].geometric_morphism_realizing_arrow is None and next(row for row in atlas.absences if row.kind is ra.AbsenceKind.GEOMETRIC_MORPHISM).evidence is None)


def atlas_reachable(start: str) -> set[str]:
    reached = {start}
    changed = True
    while changed:
        changed = False
        for row in atlas.arrows:
            if row.source in reached and row.target not in reached:
                reached.add(row.target)
                changed = True
    return reached


primary_chain_group_lane = {
    "A.C2", "A.C1", "A.C0", "A.chain1", "A.glob1", "A.chain2", "A.glob2",
    "F2.chain-coordinates", "F2.work124-globular", "F3.schema",
    "F3.work129-chain", "F3.Gamma", "Q.pointed-group", "Q.group-operations",
    "Q.additive", "Q.additive-group-operations",
}
f2_lane = {"F2.chain-coordinates", "F2.work124-globular"}
f3_lane = {"F3.schema", "F3.work129-chain", "F3.Gamma"}
check("D17a no transitive atlas path crosses between F2 and F3", all(not atlas_reachable(source).intersection(f3_lane) for source in f2_lane) and all(not atlas_reachable(source).intersection(f2_lane) for source in f3_lane))
check("D17b EML and direct-five targets have no path to each other", "target.direct5" not in atlas_reachable("target.EML") and "target.EML" not in atlas_reachable("target.direct5"))
check("D17c compiler targets reach exactly themselves and common real semantics", atlas_reachable("target.EML") == {"target.EML", "semantic.real"} and atlas_reachable("target.direct5") == {"target.direct5", "semantic.real"} and all(not atlas_reachable(target).intersection(primary_chain_group_lane) for target in ("target.EML", "target.direct5")))
positive_inverse_absence = next(row for row in atlas.absences if row.kind is ra.AbsenceKind.POSITIVE_INVERSE)
check("D18 positive-realizability inverse absence is global, not false at endpoints", positive_inverse_absence.source is positive_inverse_absence.target is None and "global inverse/retraction" in positive_inverse_absence.exact_scope and "does not deny inversion" in positive_inverse_absence.exact_scope)
check("D19 the formal endpoint heap cell is oriented G(empty) to K0", arrows_by_id["face.build-heap-kernel-cell"].source == "face.endpoint-pair" and arrows_by_id["face.build-heap-kernel-cell"].target == "face.heap-cell-Z" and "center=G(empty)" in arrows_by_id["face.build-heap-kernel-cell"].evidence and "previous=G(empty)" in arrows_by_id["face.build-heap-kernel-cell"].evidence and "next=K0" in arrows_by_id["face.build-heap-kernel-cell"].evidence and arrows_by_id["face.heap-collect"].target == "collect.polynomial")

with patch.object(ra.face, "build_face_word_reentry_report", return_value=face_report):
    comparison_panel = ra.build_comparison_panel(atlas, bridge)
    comparison_panel_verifies = ra._verify_comparison_panel(
        comparison_panel, atlas, bridge,
    )
comparisons_by_id = {row.identifier: row for row in comparison_panel.comparisons}
expected_comparison_identifiers = (
    "C01.boundary-square", "C02.contraction-degree-zero",
    "C03.contraction-degree-one", "C04.contraction-degree-two",
    "C05.one-coordinate-roundtrip", "C06.two-coordinate-roundtrip",
    "C07.source-projection-square", "C08.target-projection-square",
    "C09.globular-target-is-heap", "C10.F2-XOR-instance",
    "C11.F3-chain-instance", "C12.sign-XOR-difference",
    "C13.no-unital-F3-to-F2-transfer", "C14.EML-direct5-source-cospan",
    "C15.EML-direct5-target-boundary", "C16.face-word-heap-kernel-bridge",
)
expected_comparison_kinds = (
    (ra.ComparisonKind.CHAIN_IDENTITY,) * 4
    + (ra.ComparisonKind.COORDINATE_ROUNDTRIP,) * 2
    + (ra.ComparisonKind.GLOBULAR_SQUARE,) * 3
    + (ra.ComparisonKind.COEFFICIENT_INSTANCE,) * 2
    + (ra.ComparisonKind.PRESENTATION_AGREEMENT,
       ra.ComparisonKind.COEFFICIENT_OBSTRUCTION,
       ra.ComparisonKind.SOURCE_MEDIATED_COSPAN,
       ra.ComparisonKind.REPRESENTATION_BOUNDARY,
       ra.ComparisonKind.KERNEL_EQUALITY)
)
expected_comparison_verdicts = (
    (ra.ComparisonVerdict.EQUAL,) * 12
    + (ra.ComparisonVerdict.OBSTRUCTED,
       ra.ComparisonVerdict.SOURCE_MEDIATED_AGREEMENT,
       ra.ComparisonVerdict.DELIBERATELY_INCOMPARABLE,
       ra.ComparisonVerdict.EQUAL_WITH_DISTINCT_INTERMEDIATES)
)
check("D20 exact sixteen-comparison panel verifies", comparison_panel_verifies)
check("D21 exact comparison partition is 13 equality / 1 cospan / 1 obstruction / 1 boundary", (comparison_panel.exact_count, comparison_panel.equality_count, comparison_panel.source_mediated_count, comparison_panel.obstruction_count, comparison_panel.deliberate_incomparability_count) == (16, 13, 1, 1, 1) and comparison_panel.all_paths_typed is comparison_panel.all_verified is True)
check("D22 exact ordered comparison identifiers retained", tuple(row.identifier for row in comparison_panel.comparisons) == expected_comparison_identifiers)
check("D23 exact ordered comparison kinds retained", tuple(row.kind for row in comparison_panel.comparisons) == expected_comparison_kinds)
check("D24 exact ordered comparison verdicts retained", tuple(row.verdict for row in comparison_panel.comparisons) == expected_comparison_verdicts)
check("D25 every asserted path expression independently typechecks", all((row.left is None and row.right is None) if row.verdict in (ra.ComparisonVerdict.OBSTRUCTED, ra.ComparisonVerdict.DELIBERATELY_INCOMPARABLE) else row.left is not None and row.right is not None and ra._verify_expression(row.left, atlas, row.source, row.target) and ra._verify_expression(row.right, atlas, row.source, row.target) for row in comparison_panel.comparisons))
check("D26 degree-one contraction is a literal sum of two paths", comparisons_by_id["C03.contraction-degree-one"].left.coefficients == (1, 1) and tuple(path.arrow_identifiers for path in comparisons_by_id["C03.contraction-degree-one"].left.paths) == (("chain.h1", "chain.d2"), ("chain.d1", "chain.h0")))
check("D27 compiler agreement is exactly source-mediated", tuple(path.arrow_identifiers for path in comparisons_by_id["C14.EML-direct5-source-cospan"].left.paths) == (("compile.EML", "evaluate.EML"),) and tuple(path.arrow_identifiers for path in comparisons_by_id["C14.EML-direct5-source-cospan"].right.paths) == (("compile.direct5", "evaluate.direct5"),) and comparisons_by_id["C15.EML-direct5-target-boundary"].left is comparisons_by_id["C15.EML-direct5-target-boundary"].right is None)
check("D28 coefficient obstruction creates no path while retaining the zero-map control", comparisons_by_id["C13.no-unital-F3-to-F2-transfer"].left is comparisons_by_id["C13.no-unital-F3-to-F2-transfer"].right is None and "nonunital zero map remains" in comparisons_by_id["C13.no-unital-F3-to-F2-transfer"].exact_witness)
check("D29 exact endpoint and heap routes meet only at generic collection", tuple(path.arrow_identifiers for path in comparisons_by_id["C16.face-word-heap-kernel-bridge"].left.paths) == (("face.select-G-empty", "face.complete-G-empty", "face.collect-G-empty"),) and tuple(path.arrow_identifiers for path in comparisons_by_id["C16.face-word-heap-kernel-bridge"].right.paths) == (("face.build-heap-kernel-cell", "face.heap-collect"),) and comparisons_by_id["C16.face-word-heap-kernel-bridge"].source == "face.endpoint-pair" and comparisons_by_id["C16.face-word-heap-kernel-bridge"].target == "collect.polynomial")

live_reports = (
    w124.build_dimensional_equational_report(),
    ra.w125.build_equational_micro_atlas_report(),
    ra.w126.build_proof_relevant_derivation_report(),
    eml.build_safe_eml_compiler_report(),
    ab.build_alternative_binary_basis_report(),
    ra.w129.build_group_rank_factorization_report(),
    face_report,
)
live_report_digests = (
    live_reports[0].report_digest,
    live_reports[1].digest,
    live_reports[2].digest,
    live_reports[3].digest,
    live_reports[4].digest,
    live_reports[5].digest,
    live_reports[6].digest,
)
check("D30 all seven upstream reports independently verify live", live_reports[0].verifies() and live_reports[1].verifies() and live_reports[2].verifies() and eml.verify_safe_eml_compiler_report(live_reports[3]) and ab.verify_alternative_binary_basis_report(live_reports[4]) and ra.w129.verify_group_rank_factorization_report(live_reports[5]) and fw.verify_face_word_reentry_report(live_reports[6]))
check("D31 exact ordered upstream report digests retained", live_report_digests == UPSTREAM_REPORT_DIGESTS)

ra._live_reports.cache_clear()
ra.build_upstream_bundle.cache_clear()
live_reports_patch = patch.object(ra, "_live_reports", return_value=live_reports)
face_builder_patch = patch.object(
    ra.face, "build_face_word_reentry_report", return_value=face_report,
)
live_reports_patch.start()
face_builder_patch.start()
upstream_bundle = ra.build_upstream_bundle()
compiler_cospan = ra.build_compiler_cospan_certificate()
face_kernel = ra.build_face_word_kernel_atlas_certificate()
scope_boundary = ra.build_scope_boundary_certificate()
atlas_report = ra.build_representation_atlas_report()
check("D32 exact upstream bundle verifies", ra._verify_upstream(upstream_bundle))
check("D33 exact upstream work and artifact order retained", upstream_bundle.work_numbers == (124, 125, 126, 127, 128, 129, 130) and tuple(row.artifact_path for row in upstream_bundle.releases) == ("apoly/dimensional_equational.py", "apoly/equational_micro_atlas.py", "apoly/proof_relevant_derivations.py", "apoly/eml_safe_compiler.py", "apoly/alternative_binary_bases.py", "apoly/group_rank_factorization.py", "apoly/face_word_reentry.py") and upstream_bundle.exact_report_digests == UPSTREAM_REPORT_DIGESTS and upstream_bundle.all_reports_verified_live is upstream_bundle.source_pins_verified_live is True)
frozen_pin_map = dict(ra.FROZEN_SOURCE_PINS)
check("D34 every upstream artifact SHA is pinned to its live source", all(row.artifact_sha256 == frozen_pin_map[row.artifact_path] and row.report_verified_live is True and row.release_state == "verified-live" for row in upstream_bundle.releases))
check("D35 exact compiler cospan certificate verifies", ra._verify_cospan(compiler_cospan) and compiler_cospan.source_operations == ("id", "exp", "log", "neg", "add", "mul", "inv") and compiler_cospan.source_node == "source.elementary7" and compiler_cospan.eml_target_node == "target.EML" and compiler_cospan.direct5_target_node == "target.direct5" and compiler_cospan.semantic_target_node == "semantic.real" and all((compiler_cospan.eml_domains_exact, compiler_cospan.eml_evaluators_exact, compiler_cospan.direct5_domains_exact, compiler_cospan.direct5_evaluators_exact, compiler_cospan.common_maximal_domain, compiler_cospan.common_evaluator)) and compiler_cospan.target_syntax_arrow_evidence is compiler_cospan.target_representation_arrow_evidence is compiler_cospan.geometric_rank is None)
check("D36 exact face-word kernel atlas certificate verifies", ra._verify_face_kernel(face_kernel) and face_kernel.k0_inventory == tuple((word.key, count) for word, count in endpoints.k0.inventory.entries) and face_kernel.g_empty_inventory == tuple((word.key, count) for word, count in endpoints.g_empty.inventory.entries) and face_kernel.delta_coefficients == tuple((word.key, count) for word, count in endpoints.delta.coefficients) and all((face_kernel.delta_nonzero, face_kernel.delta_collects_to_zero, face_kernel.endpoint_collections_equal, face_kernel.heap_endpoint_identity, face_kernel.kernel_iff_collected_source_target_equal, face_kernel.formal_completion_is_not_positive_realizability, face_kernel.historically_certified_endpoint_carriers_retained)) and face_kernel.new_carrier_or_move_from_kernel is None and face_kernel.work97_status_changed is False and face_kernel.source_report_digest == FACE_WORD_REPORT_DIGEST)
check("D37 exact global scope boundary verifies", ra._verify_scope(scope_boundary) and scope_boundary.universal_scope == "integer-linear identities valid in every additive commutative group" and "no unital cross-field transfer" in scope_boundary.f2_f3_policy and "common source" in scope_boundary.eml_direct5_policy and "different types" in scope_boundary.face_completion_policy and scope_boundary.new_geometric_carrier is scope_boundary.primary_line_cell_morphism is scope_boundary.geometric_rank_transfer is scope_boundary.phi_lift_beyond_registered_adapter is scope_boundary.quotient_or_chain_homotopy_equivalence is None and scope_boundary.global_theory_claimed is scope_boundary.work97_status_changed is False and len(scope_boundary.retained_nonclaims) == 9)
check("D38 exact aggregate report verifies and self-checks", ra.verify_representation_atlas_report(atlas_report) and ra.self_check())
check("D39 aggregate identity, root, predecessor, and release state are exact", atlas_report.identifier == ra.WORK130_IDENTIFIER == "Coh_poly/work130-representation-atlas/v1" and atlas_report.immutable_campaign_root == ra.IMMUTABLE_CAMPAIGN_ROOT == "94f3f619047176746d0155f31ec6dce429e13dbd" and atlas_report.predecessor_commit == ra.WORK129_PREDECESSOR_COMMIT == WORK129_COMMIT and atlas_report.release_status == "released" and atlas_report.release_ready is True)
check("D40 exact seven aggregate child digests and report digest retained", atlas_report.child_digests == ra.EXPECTED_CHILD_DIGESTS == ATLAS_CHILD_DIGESTS and atlas_report.digest == ra.EXPECTED_REPORT_DIGEST == ATLAS_REPORT_DIGEST)
check("D41 aggregate children are the exact independently verified objects", atlas_report.upstream == upstream_bundle and atlas_report.additive_bridge == bridge and atlas_report.atlas == atlas and atlas_report.comparison_panel == comparison_panel and atlas_report.compiler_cospan == compiler_cospan and atlas_report.face_word_kernel == face_kernel and atlas_report.scope_boundary == scope_boundary)
check("D42 exact twenty source pins include final Lean and all frozen predecessors", type(atlas_report.source_pins) is tuple and len(atlas_report.source_pins) == 20 and atlas_report.source_pins == ra.FROZEN_SOURCE_PINS and frozen_pin_map["env-lean/EnvLean/RepresentationAtlas.lean"] == LEAN_SHA256 and all(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest for path, digest in atlas_report.source_pins))
check("D43 exact production source SHA retained", hashlib.sha256(atlas_source.read_bytes()).hexdigest() == ATLAS_SHA256)

section("E. Face-word and environmental fail-closed controls")


def face_sealed_bad(value: object, **changes: object) -> object:
    return fw._seal(replace(value, digest="", **changes))


bad_scope = face_sealed_bad(scope, arbitrary_positive_inventory_is_realized=True)
attack("E1 arbitrary positive-inventory realizability is rejected after reseal", not fw._verify_scope(bad_scope))
bad_scope2 = face_sealed_bad(scope, group_completion_is_formal=False)
attack("E2 formal group completion cannot impersonate a positive carrier", not fw._verify_scope(bad_scope2))
bad_scope3 = face_sealed_bad(scope, path="invented-equal-Phi-path")
attack("E3 invented endpoint path is rejected", not fw._verify_scope(bad_scope3))
bad_scope4 = face_sealed_bad(scope, geometric_inverse="invented-inverse")
attack("E4 invented geometric inverse is rejected", not fw._verify_scope(bad_scope4))
bad_scope5 = face_sealed_bad(scope, geometric_rank=0)
attack("E5 geometric-rank zero is evidence and is rejected", not fw._verify_scope(bad_scope5))
bad_scope6 = face_sealed_bad(scope, phi_witness_beyond_adapter=True)
attack("E6 invented Phi lift beyond the adapter is rejected", not fw._verify_scope(bad_scope6))
bad_scope7 = face_sealed_bad(scope, work97_status_changed=True)
attack("E7 invented Work97 status change is rejected", not fw._verify_scope(bad_scope7))
bad_scope8 = face_sealed_bad(scope, external_negative_coefficient_is_neg_one_label=True)
attack("E8 external negative coefficients cannot become NEG_ONE faces", not fw._verify_scope(bad_scope8))
bad_scope9 = face_sealed_bad(scope, reversal_is_quotiented=True)
attack("E9 reversal quotient drift is rejected", not fw._verify_scope(bad_scope9))
bad_frozen = face_sealed_bad(face_report.frozen_presentation, component_alone_complete=True)
attack("E10 frozen component cannot become a complete invariant", not fw._verify_frozen_evidence(bad_frozen))
bad_frozen2 = face_sealed_bad(face_report.frozen_presentation, generator_or_path_inferred=True)
attack("E11 frozen invariant cannot invent a generator or path", not fw._verify_frozen_evidence(bad_frozen2))
attack("E12 positive/group-completion exact-type conflation is rejected", rejects(lambda: fw.group_complete(endpoints.delta)))
attack("E13 bool cannot impersonate a positive inventory multiplicity", rejects(lambda: fw.PositiveFaceInventory(((endpoints.k0.inventory.entries[0][0], True),))))
with patch.object(fw, "FROZEN_SOURCE_PINS", list(fw.FROZEN_SOURCE_PINS)):
    attack("E14 list cannot impersonate the source-pin tuple", not fw._pins_verify())
with patch.object(Path, "read_bytes", side_effect=OSError("injected source I/O failure")):
    attack("E15 source-pin I/O failure closes", not fw._pins_verify())
with patch.object(fw, "_root", return_value=ROOT / ".nonexistent-work130-cache"):
    attack("E16 absent cache/root state closes", not fw._pins_verify())
attack("E17 a synthetic network import is detected", bool(imported_roots("import requests\n").intersection({"requests", "urllib", "http", "socket", "ftplib"})))


def atlas_sealed_bad(value: object, **changes: object) -> object:
    return ra._seal(replace(value, digest="", **changes))


bad_instance = atlas_sealed_bad(bridge.f2_instance, opposite_field_unital_coefficient_transfer="invented-F2-to-F3")
bad_bridge = atlas_sealed_bad(bridge, f2_instance=bad_instance)
attack("E18 nested resealing cannot invent a cross-field arrow", not ra._verify_bridge(bad_bridge))
bad_bridge2 = atlas_sealed_bad(bridge, nonunital_zero_f3_to_f2_map_exists=False)
attack("E19 deleting the nonunital zero-map control is rejected", not ra._verify_bridge(bad_bridge2))
bad_bridge3 = atlas_sealed_bad(bridge, unital_f3_to_f2_ring_hom="invented")
attack("E20 invented unital F3-to-F2 ring hom is rejected", not ra._verify_bridge(bad_bridge3))
bad_bridge4 = atlas_sealed_bad(bridge, required_unital_f3_to_f2_coefficient_transfer="invented")
attack("E21 invented cross-field coefficient transfer is rejected", not ra._verify_bridge(bad_bridge4))
bad_bridge5 = atlas_sealed_bad(bridge, representation_rank=RankRef(RankKind.REPRESENTATION, 2))
attack("E22 representation-rank drift is rejected", not ra._verify_bridge(bad_bridge5))
bad_bridge6 = atlas_sealed_bad(bridge, geometric_rank=RankRef(RankKind.GEOMETRIC, 0))
attack("E23 algebraic bridge cannot impersonate geometry", not ra._verify_bridge(bad_bridge6))
bad_bridge7 = atlas_sealed_bad(bridge, phi_lift=True)
attack("E24 invented Phi lift is rejected", not ra._verify_bridge(bad_bridge7))
bad_instance2 = atlas_sealed_bad(bridge.f2_instance, domain=ra.DomainKind.F3)
bad_bridge8 = atlas_sealed_bad(bridge, f2_instance=bad_instance2)
attack("E25 F2/F3 instance-type conflation is rejected", not ra._verify_bridge(bad_bridge8))
bad_bridge9 = atlas_sealed_bad(bridge, c1_dimension=True)
attack("E26 bool cannot impersonate the middle dimension", not ra._verify_bridge(bad_bridge9))


def atlas_with_node(base: object, identifier: str, **changes: object) -> object:
    assert isinstance(base, ra.TypedRepresentationAtlas)
    rows = tuple(
        atlas_sealed_bad(row, **changes) if row.identifier == identifier else row
        for row in base.nodes
    )
    children = tuple(row.digest for row in rows + base.arrows) + tuple(
        row.digest for row in base.absences
    )
    return atlas_sealed_bad(base, nodes=rows, child_digests=children)


def atlas_with_arrow(base: object, identifier: str, **changes: object) -> object:
    assert isinstance(base, ra.TypedRepresentationAtlas)
    rows = tuple(
        atlas_sealed_bad(row, **changes) if row.identifier == identifier else row
        for row in base.arrows
    )
    children = tuple(row.digest for row in base.nodes + rows) + tuple(
        row.digest for row in base.absences
    )
    return atlas_sealed_bad(base, arrows=rows, child_digests=children)


def atlas_with_absence(base: object, identifier: str, **changes: object) -> object:
    assert isinstance(base, ra.TypedRepresentationAtlas)
    rows = tuple(
        atlas_sealed_bad(row, **changes) if row.identifier == identifier else row
        for row in base.absences
    )
    children = tuple(row.digest for row in base.nodes + base.arrows) + tuple(
        row.digest for row in rows
    )
    return atlas_sealed_bad(base, absences=rows, child_digests=children)


attack("E27 identifier aliases cannot pass canonical sealing", rejects(lambda: ra._seal(replace(atlas.nodes[0], identifier=StringAlias(atlas.nodes[0].identifier), digest=""))))
bad_atlas = atlas_with_node(atlas, "F2.chain-coordinates", domain=ra.DomainKind.F2.value)
attack("E28 a plain string cannot impersonate a domain enum", not ra._verify_atlas(bad_atlas))
bad_atlas2 = atlas_with_arrow(atlas, "coord.one.forward", source_domain=ra.DomainKind.F3)
attack("E29 arrow endpoint-domain drift is rejected after nested reseal", not ra._verify_atlas(bad_atlas2))
bad_atlas3 = atlas_with_node(atlas, "F2.work124-globular", literal_rank=RankRef(RankKind.REPRESENTATION, 1))
attack("E30 a plain-graded node cannot silently acquire a literal rank", not ra._verify_atlas(bad_atlas3))
bad_atlas4 = atlas_with_arrow(
    atlas, "F3.universal-chain-instance",
    target="F2.chain-coordinates", target_domain=ra.DomainKind.F2,
    target_theory=ra.TheoryKind.CONTRACTIBLE_CHAIN,
    is_unital_coefficient_ring_transfer=True,
)
attack("E31 a promoted unital cross-field transfer is rejected", not ra._verify_atlas(bad_atlas4))
bad_atlas5 = atlas_with_arrow(
    atlas, "compile.EML", source="target.EML", target="target.direct5",
    source_domain=ra.DomainKind.STRONG_REAL,
    target_domain=ra.DomainKind.STRONG_REAL,
    source_theory=ra.TheoryKind.GUARDED_EML,
    target_theory=ra.TheoryKind.DIRECT5,
    is_target_to_target_representation_arrow=True,
)
attack("E32 a cospan leg cannot become an EML/direct-five target arrow", not ra._verify_atlas(bad_atlas5))
bad_atlas6 = atlas_with_arrow(atlas, "coord.one.forward", geometric_morphism_realizing_arrow="invented-carrier-map")
attack("E33 an algebraic coordinate arrow cannot invent geometry", not ra._verify_atlas(bad_atlas6))
bad_atlas7 = atlas_with_arrow(atlas, "face.heap-collect", phi_lift_beyond_registered_adapter=True)
attack("E34 a generic collect map cannot be promoted to a Phi lift", not ra._verify_atlas(bad_atlas7))
bad_atlas8 = atlas_with_node(atlas, "face.K0-positive", domain=ra.DomainKind.FORMAL_Z_COMPLETION)
attack("E35 positive inventory cannot impersonate its group completion", not ra._verify_atlas(bad_atlas8))
bad_atlas9 = atlas_with_absence(atlas, "absence.geometric-morphism", evidence="invented evidence")
attack("E36 an explicit absence record cannot carry invented evidence", not ra._verify_atlas(bad_atlas9))
short_absences = atlas.absences[:-1]
short_children = tuple(row.digest for row in atlas.nodes + atlas.arrows) + tuple(row.digest for row in short_absences)
bad_atlas10 = atlas_sealed_bad(atlas, absences=short_absences, child_digests=short_children)
attack("E37 deleting the Work97 boundary is rejected after full reseal", not ra._verify_atlas(bad_atlas10))
bad_atlas11 = atlas_sealed_bad(atlas, child_digests=("0" * 64,) + atlas.child_digests[1:])
attack("E38 parent resealing cannot hide a child-digest substitution", not ra._verify_atlas(bad_atlas11))
with patch.object(ra, "FROZEN_SOURCE_PINS", list(ra.FROZEN_SOURCE_PINS)):
    attack("E39 list cannot impersonate the atlas source-pin tuple", not ra._pins_verify())
with patch.object(Path, "read_bytes", side_effect=OSError("injected atlas source I/O failure")):
    attack("E40 atlas source-pin I/O failure closes", not ra._pins_verify())
with patch.object(ra, "_root", return_value=ROOT / ".nonexistent-work130-atlas-cache"):
    attack("E41 absent atlas cache/root state closes", not ra._pins_verify())
bad_atlas12 = atlas_with_arrow(atlas, "F3.Gamma", kind=ra.ArrowKind.COORDINATE_EQUIVALENCE)
attack("E42 bounded Gamma construction cannot impersonate a coordinate equivalence", not ra._verify_atlas(bad_atlas12))
bad_atlas13 = atlas_with_node(atlas, "Q.additive-group-operations", domain=ra.DomainKind.ADDITIVE_COMMUTATIVE_GROUP)
attack("E43 additive reconstruction cannot erase its charged zero point", not ra._verify_atlas(bad_atlas13))
bad_atlas14 = atlas_with_arrow(atlas, "face.build-heap-kernel-cell", evidence="center=K0, previous=K0, next=G(empty)")
attack("E44 reversing the realized endpoint heap orientation is rejected", not ra._verify_atlas(bad_atlas14))
bad_atlas15 = atlas_with_node(atlas, "face.heap-cell-Z", realized_endpoint_phi_agreement=True)
attack("E45 a generic formal heap cell cannot inherit endpoint Phi agreement", not ra._verify_atlas(bad_atlas15))
bad_atlas16 = atlas_with_arrow(atlas, "sign.work128-bridge", geometric_morphism_realizing_arrow="invented-primary-carrier-map")
attack("E46 an analytic representation homeomorphism is not primary carrier geometry", not ra._verify_atlas(bad_atlas16))
bad_atlas17 = atlas_with_arrow(
    atlas, "evaluate.EML", target="A.C1",
    target_domain=ra.DomainKind.ADDITIVE_COMMUTATIVE_GROUP,
    target_theory=ra.TheoryKind.CONTRACTIBLE_CHAIN,
)
attack("E47 a compiler target cannot invent a path into the chain lane", not ra._verify_atlas(bad_atlas17))
bad_atlas18 = atlas_with_absence(
    atlas, "absence.positive-completion-inverse",
    source="face.K0-Z", target="face.K0-positive",
)
attack("E48 the global positive-realizability boundary cannot be falsely narrowed to K0", not ra._verify_atlas(bad_atlas18))


def panel_with_comparison(base: object, identifier: str, **changes: object) -> object:
    assert isinstance(base, ra.ComparisonPanel)
    rows = tuple(
        atlas_sealed_bad(row, **changes) if row.identifier == identifier else row
        for row in base.comparisons
    )
    return atlas_sealed_bad(
        base, comparisons=rows,
        child_digests=tuple(row.digest for row in rows),
    )


def panel_rejected(value: object) -> bool:
    with patch.object(ra.face, "build_face_word_reentry_report", return_value=face_report):
        return not ra._verify_comparison_panel(value, atlas, bridge)


bad_panel = panel_with_comparison(
    comparison_panel, "C13.no-unital-F3-to-F2-transfer",
    verdict=ra.ComparisonVerdict.EQUAL,
)
attack("E49 an obstruction cannot be relabelled as path equality", panel_rejected(bad_panel))
bad_panel2 = panel_with_comparison(
    comparison_panel, "C15.EML-direct5-target-boundary",
    verdict=ra.ComparisonVerdict.SOURCE_MEDIATED_AGREEMENT,
)
attack("E50 the absent target arrow cannot impersonate source-mediated agreement", panel_rejected(bad_panel2))
bad_panel3 = panel_with_comparison(
    comparison_panel, "C16.face-word-heap-kernel-bridge",
    target="semantic.real",
)
attack("E51 the formal collection comparison cannot drift to real semantics", panel_rejected(bad_panel3))
bad_panel4 = panel_with_comparison(
    comparison_panel, "C16.face-word-heap-kernel-bridge",
    exact_witness="equal Phi globally, hence a geometric path exists",
)
attack("E52 nested resealing cannot turn the kernel equality into geometry", panel_rejected(bad_panel4))
attack("E53 a noncomposable registered-arrow sequence cannot form a path", rejects(lambda: ra._path(atlas, "bad-path", ("compile.EML", "chain.d1"))))
attack("E54 bool cannot impersonate an integer path coefficient", rejects(lambda: ra._expression((comparisons_by_id["C01.boundary-square"].left.paths[0],), (True,))))
alias_path = ra._path(atlas, StringAlias("alias-path"), ("chain.d2", "chain.d1"))
attack("E55 an identifier alias cannot pass exact path verification", not ra._verify_path(alias_path, atlas))
bad_panel5 = atlas_sealed_bad(
    comparison_panel,
    child_digests=("0" * 64,) + comparison_panel.child_digests[1:],
)
attack("E56 parent resealing cannot hide a comparison-child substitution", panel_rejected(bad_panel5))


def report_with_child(base: object, field: str, child: object) -> object:
    assert isinstance(base, ra.Work130RepresentationAtlasReport)
    values = {
        "upstream": base.upstream,
        "additive_bridge": base.additive_bridge,
        "atlas": base.atlas,
        "comparison_panel": base.comparison_panel,
        "compiler_cospan": base.compiler_cospan,
        "face_word_kernel": base.face_word_kernel,
        "scope_boundary": base.scope_boundary,
    }
    values[field] = child
    children = tuple(values[name].digest for name in (
        "upstream", "additive_bridge", "atlas", "comparison_panel",
        "compiler_cospan", "face_word_kernel", "scope_boundary",
    ))
    return atlas_sealed_bad(base, **{field: child}, child_digests=children)


bad_report = atlas_sealed_bad(atlas_report, release_ready=1)
attack("E57 int cannot impersonate the aggregate release-ready boolean", not ra.verify_representation_atlas_report(bad_report))
bad_report2 = atlas_sealed_bad(atlas_report, release_status="provisional")
attack("E58 a resealed provisional aggregate cannot pass as released", not ra.verify_representation_atlas_report(bad_report2))
bad_report3 = atlas_sealed_bad(atlas_report, predecessor_commit="0" * 40)
attack("E59 predecessor-commit drift is rejected", not ra.verify_representation_atlas_report(bad_report3))
bad_report4 = atlas_sealed_bad(atlas_report, source_pins=list(atlas_report.source_pins))
attack("E60 list cannot impersonate the aggregate source-pin tuple", not ra.verify_representation_atlas_report(bad_report4))
bad_report5 = atlas_sealed_bad(atlas_report, child_digests=("0" * 64,) + atlas_report.child_digests[1:])
attack("E61 aggregate resealing cannot hide a top-level child substitution", not ra.verify_representation_atlas_report(bad_report5))
bad_release = atlas_sealed_bad(
    upstream_bundle.releases[0], report_verified_live=False,
    release_state="verification-failed",
)
bad_releases = (bad_release,) + upstream_bundle.releases[1:]
bad_upstream = atlas_sealed_bad(
    upstream_bundle, releases=bad_releases,
    all_reports_verified_live=False,
    child_digests=tuple(row.digest for row in bad_releases),
)
attack("E62 nested upstream resealing cannot hide a failed live report", not ra._verify_upstream(bad_upstream) and not ra.verify_representation_atlas_report(report_with_child(atlas_report, "upstream", bad_upstream)))
bad_cospan = atlas_sealed_bad(compiler_cospan, target_syntax_arrow_evidence="invented syntax compiler")
attack("E63 invented EML/direct-five syntax arrow is rejected", not ra._verify_cospan(bad_cospan))
bad_cospan2 = atlas_sealed_bad(compiler_cospan, target_representation_arrow_evidence="invented representation arrow")
attack("E64 invented EML/direct-five representation arrow is rejected", not ra._verify_cospan(bad_cospan2) and not ra.verify_representation_atlas_report(report_with_child(atlas_report, "compiler_cospan", bad_cospan2)))
bad_kernel = atlas_sealed_bad(face_kernel, new_carrier_or_move_from_kernel="invented geometric move")
attack("E65 a formal kernel element cannot invent a carrier move", not ra._verify_face_kernel(bad_kernel) and not ra.verify_representation_atlas_report(report_with_child(atlas_report, "face_word_kernel", bad_kernel)))
bad_kernel2 = atlas_sealed_bad(face_kernel, formal_completion_is_not_positive_realizability=False)
attack("E66 formal completion cannot be promoted to positive realizability", not ra._verify_face_kernel(bad_kernel2))
bad_kernel3 = atlas_sealed_bad(face_kernel, work97_status_changed=True)
attack("E67 the endpoint kernel cannot alter historical Work97 status", not ra._verify_face_kernel(bad_kernel3))
bad_scope = atlas_sealed_bad(scope_boundary, new_geometric_carrier="invented carrier")
attack("E68 the scope boundary rejects an invented geometric carrier", not ra._verify_scope(bad_scope))
bad_scope2 = atlas_sealed_bad(scope_boundary, primary_line_cell_morphism="invented cell map")
attack("E69 the scope boundary rejects an invented primary-line morphism", not ra._verify_scope(bad_scope2))
bad_scope3 = atlas_sealed_bad(scope_boundary, phi_lift_beyond_registered_adapter=True)
attack("E70 the scope boundary rejects an invented Phi lift", not ra._verify_scope(bad_scope3))
bad_scope4 = atlas_sealed_bad(scope_boundary, quotient_or_chain_homotopy_equivalence=True)
attack("E71 no rank-skip quotient or chain-homotopy equivalence may be invented", not ra._verify_scope(bad_scope4))
bad_scope5 = atlas_sealed_bad(scope_boundary, global_theory_claimed=True)
attack("E72 the bounded atlas cannot proclaim a global theory", not ra._verify_scope(bad_scope5) and not ra.verify_representation_atlas_report(report_with_child(atlas_report, "scope_boundary", bad_scope5)))
bad_f2_top = atlas_sealed_bad(bridge.f2_instance, one_coordinates_match=False)
bad_bridge_top = atlas_sealed_bad(bridge, f2_instance=bad_f2_top)
attack("E73 full aggregate resealing cannot hide a nested coefficient failure", not ra.verify_representation_atlas_report(report_with_child(atlas_report, "additive_bridge", bad_bridge_top)))
with patch.object(ra, "EXPECTED_CHILD_DIGESTS", list(ra.EXPECTED_CHILD_DIGESTS)):
    attack("E74 list cannot impersonate the expected-child tuple", not ra.verify_representation_atlas_report(atlas_report))
with patch.object(ra, "EXPECTED_REPORT_DIGEST", "0" * 64):
    attack("E75 an all-zero expected report digest fails closed", not ra.verify_representation_atlas_report(atlas_report))
attack("E76 aggregate identifier aliases cannot pass canonical sealing", rejects(lambda: ra._seal(replace(atlas_report, identifier=StringAlias(atlas_report.identifier), digest=""))))
ra.build_upstream_bundle.cache_clear()
with patch.object(ra, "_live_reports", return_value=(object(),) * 7):
    attack("E77 malformed cached upstream report types fail closed", rejects(ra.build_upstream_bundle))
ra.build_upstream_bundle.cache_clear()

face_builder_patch.stop()
live_reports_patch.stop()

section("F. Hygiene, documentation, and isolated formal replay")
atlas_text = atlas_source.read_text()
face_text = face_source.read_text()
lean_text = lean_source.read_text()
work_text = work_source.read_text()
imports = imported_roots(atlas_text) | imported_roots(face_text)
check("F1 production imports no network client", not imports.intersection({"requests", "urllib", "http", "socket", "ftplib"}))
check("F2 production performs no runtime URL fetch", all(token not in atlas_text + face_text for token in ("urlopen(", "requests.get(", "httpx.", "socket.socket(")))
check("F3 exact production, face-word, and formal hashes retained", hashlib.sha256(atlas_source.read_bytes()).hexdigest() == ATLAS_SHA256 and hashlib.sha256(face_source.read_bytes()).hexdigest() == FACE_WORD_SHA256 and hashlib.sha256(lean_source.read_bytes()).hexdigest() == LEAN_SHA256)
check("F4 work note records the additive/globular common spine", "coefficient-parametric" in work_text and "(a,u,v)" in work_text and "(a,b,p)" in work_text)
check("F5 work note records the exact cross-field boundary", "unital" in work_text and "F3" in work_text and "F2" in work_text and "zero map" in work_text)
check("F6 work note records the source-mediated cospan boundary", "common seven-operation source" in work_text and "EML" in work_text and "direct-five" in work_text and "target-to-target" in work_text)
check("F7 work note separates positive monoid and group completion", "nonnegative inventory" in work_text and "group completion" in work_text and "Work-97" in work_text)
check("F8 work note separates generic collect from endpoint Phi and records heap orientation", "same collected polynomial value" in work_text and "On the realized endpoint adapters" in work_text and "H(G(empty), G(empty), K0) = K0" in work_text and "formal `G(empty) -> K0`" in work_text and "not a geometric inverse or path" in work_text)
check(
    "F9 work note retains the Experiment 145 release seam",
    "Experiment 145 ordinary and genuinely fresh executions each report" in work_text,
)
check("F10 formal imports exactly final Work129", tuple(re.findall(r"^import ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE)) == ("EnvLean.GroupRankFactorization",))
escape_pattern = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx", re.MULTILINE)
check("F11 no formal proof escape occurs", escape_pattern.search(lean_text) is None)
expected_queries = (
    "atlas_boundary_square_zero",
    "atlas_contraction_degree_one",
    "globularOneToChain_chainOneToGlobular",
    "chainOneToGlobular_globularOneToChain",
    "chainOne_target_becomes_globular_projection",
    "globularTwoToChain_chainTwoToGlobular",
    "chainTwoToGlobular_globularTwoToChain",
    "chainTwo_source_becomes_globular_projection",
    "chainTwo_target_becomes_globular_projection",
    "boolToF2_f2ToBool",
    "boolToF2_xor_add",
    "sign_multiplication_f2_add",
    "no_f3_to_f2_ring_hom",
    "additiveHeap_para_associative",
    "additiveHeap_collect",
    "additiveHeap_collect_preserved_iff_difference_mem_kernel",
    "chainOneTarget_eq_additiveHeap",
    "chainOneTarget_collect_iff_difference_mem_kernel",
    "compilerStrongSemanticCospan",
    "compiler_targets_maximal_domains_iff",
    "compiler_targets_evaluators_agree",
    "emlToDirect5SyntaxArrowEvidence_is_absent",
    "pointedDivision_arities_are_zero_and_two",
    "PointedRightDivisionData.ofGroup_reconstructedInverse",
    "PointedRightDivisionData.ofGroup_reconstructedProduct",
    "PointedRightDivisionData.ofGroup_rightDivision_roundtrip",
    "atlas_rank_kinds_are_literal_and_separate",
    "coefficientTransferEvidence_is_absent",
    "rankTransferEvidence_is_absent",
    "geometricCarrierEvidence_is_absent",
    "geometricMorphismEvidence_is_absent",
    "phiLiftingEvidence_is_absent",
)
check("F12 exactly 32 ordered axiom queries retained", tuple(re.findall(r"^#print axioms ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE)) == expected_queries)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work130-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    isolated_module.mkdir()
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in (isolated_root, lean_root / "lib/lean", *package_paths)),
    }
    common = [
        str(loader), "--library-path",
        ":".join((str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"), str(lean_root / "lib/lean"))),
        str(lean_bin / "lean"), "-DwarningAsError=true",
    ]
    build_rows = (
        ("Work124", ROOT / "env-lean/EnvLean/DimensionalEquational.lean", isolated_module / "DimensionalEquational.olean"),
        ("Work127", ROOT / "env-lean/EnvLean/SafeEMLCompiler.lean", isolated_module / "SafeEMLCompiler.olean"),
        ("Work128", ROOT / "env-lean/EnvLean/AlternativeBinaryBases.lean", isolated_module / "AlternativeBinaryBases.olean"),
        ("Work129", ROOT / "env-lean/EnvLean/GroupRankFactorization.lean", isolated_module / "GroupRankFactorization.olean"),
        ("Work130", lean_source, isolated_module / "RepresentationAtlas.olean"),
    )
    check("F13 Work124/127/128/129/130 outputs begin initially absent", all(not output.exists() for _, _, output in build_rows))
    outputs: list[str] = []
    for name, source, output in build_rows:
        completed = subprocess.run(
            [*common, "-o", str(output), str(source)], cwd=ROOT,
            env=environment, text=True, capture_output=True, check=False,
        )
        formal_output = completed.stdout + completed.stderr
        outputs.append(formal_output)
        check(f"F{13 + len(outputs)} {name} rebuilds with warnings as errors", completed.returncode == 0 and output.is_file(), formal_output)
    final_output = outputs[-1]
    check("F19 isolated output contains no proof escape", "sorryAx" not in "".join(outputs) and "native_decide" not in "".join(outputs), "".join(outputs))
    normalized = re.sub(r"'[^']+' does not depend on any axioms", "depends on axioms: []", final_output)
    axiom_sets = tuple(
        tuple(item.strip() for item in block.split(",")) if block.strip() else ()
        for block in re.findall(r"depends on axioms:\s*\[([^]]*)\]", normalized)
    )
    full = ("propext", "Classical.choice", "Quot.sound")
    propext = ("propext",)
    expected_sets = (propext,) * 7 + ((),) + (propext,) + (full,) * 4 + (propext,) + (full,) * 2 + (propext,) + (full,) * 4 + ((),) * 2 + (propext,) * 4 + ((),) * 5
    check("F20 exact 32 ordered axiom sets retained", axiom_sets == expected_sets, final_output)

if FAIL:
    print(f"Experiment 145 failed: {PASS} PASS, {FAIL} FAIL ({ATTACK_PASS} adversarial checks)", flush=True)
    raise SystemExit(1)
print(f"Experiment 145 complete: {PASS} PASS, 0 FAIL ({ATTACK_PASS} adversarial checks)", flush=True)

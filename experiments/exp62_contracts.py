"""exp62 -- exact contract, trust-boundary, and Audit-3 ledger regressions.

This experiment preserves the Work-47 entry contracts and freezes their final
Audit-3 ledger disposition.  It checks three deliberately separate contracts:

* the broad weighted-macroface calculus reaches the requested *structural*
  endpoint by typed reversible certificates, including empty zero objects,
  repeated weights, order, names, labels, and triangulations;
* Newton hulls and dimensions use exact integral/rational arithmetic, keep
  affine and ambient dimensions distinct, and fail closed without Sage's
  exact polyhedral backend; and
* the theorem ledger, Lean compatibility markers, occurrence labels, and
  reproducibility manifest expose no hidden theorem or numerical fallback.

All controls are deterministic.  This is not evidence for unrestricted
rewrite connectivity, geometric carrier connectivity, or global coherence.
"""

from __future__ import annotations

import builtins
import hashlib
import json
from numbers import Number
from pathlib import Path
import re
import sys

import sympy as sp

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from apoly.core import ArithComplex, Mono
from apoly.macro import (
    AddZeroFaceCertificate,
    MacroMoveCertificate,
    MergeFacesCertificate,
    PermuteFacesCertificate,
    RedecorateFaceCertificate,
    RemoveZeroFaceCertificate,
    RenameComplexCertificate,
    SemanticFace,
    SplitFaceCertificate,
    WeightedComplex,
    certified_connectivity_sequence,
    connectivity_sequence,
    invert_certificates,
    replay_certificate_trace,
    replay_certificates,
    structural_endpoint_equivalent,
    verify_connectivity_certificate,
)
from apoly.newton import (
    ExactPolyhedronBackendUnavailable,
    _convex_hull,
    _sage_polyhedron,
    check_minkowski_multiplication,
    newton_vertices,
    polytope_dimensions,
    polytope_report,
    support_points,
    var_order,
)
from apoly.polygraph import OccurrenceRedex, X, ZERO, add, find_redexes


_PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global _PASS
    if not condition:
        raise AssertionError(label + (f": {detail}" if detail else ""))
    _PASS += 1
    print(f"  [PASS] {label}" + (f"  -- {detail}" if detail else ""))


def rejects(label: str, exception_type, thunk) -> None:
    try:
        thunk()
    except exception_type:
        check(label, True)
        return
    except Exception as exc:  # pragma: no cover - diagnostic on a regression
        check(label, False, f"raised {type(exc).__name__}, expected {exception_type}")
        return
    check(label, False, "malformed input was accepted")


def face(labels, weight, triangulation=()) -> SemanticFace:
    return SemanticFace(
        vertex_labels=tuple(labels),
        weight=sp.expand(weight),
        triangulation=[tuple(triangle) for triangle in triangulation],
    )


def macro_contracts() -> None:
    section("§A  literal macro endpoints and reversible certificates")
    x, y = sp.symbols("x y")

    source = WeightedComplex(
        name="source presentation",
        faces=[
            face(("a", "b", "c"), x, (("a", "b", "c"),)),
            face(("middle",), y),
            face(("u", "v", "w", "z"), x,
                 (("u", "v", "w"), ("u", "w", "z"))),
        ],
    )
    target = WeightedComplex(
        name="target presentation",
        faces=[
            face(("first",), x, (("first", "p", "q"),)),
            face(("second", "decorated"), x),
            face(("last",), y, (("last", "r", "s"),)),
        ],
    )
    certificates = certified_connectivity_sequence(source, target)
    trace = replay_certificate_trace(source, certificates)
    endpoint = trace[-1][1]

    check("A1 equal Phi does not itself identify differently decorated endpoints",
          source.value() == target.value()
          and not structural_endpoint_equivalent(source, target))
    check("A2 every generated move is a typed macro certificate",
          certificates and all(isinstance(item, MacroMoveCertificate)
                               for item in certificates))
    check("A3 repeated weights induce an explicit face permutation",
          any(isinstance(item, PermuteFacesCertificate)
              for item in certificates))
    check("A4 changed labels and triangulations induce redecoration moves",
          sum(isinstance(item, RedecorateFaceCertificate)
              for item in certificates) == 3)
    check("A5 the complex-name change is an explicit rename move",
          isinstance(certificates[-1], RenameComplexCertificate))
    check("A6 replay reaches the literal requested endpoint",
          structural_endpoint_equivalent(endpoint, target))
    check("A7 every forward state preserves exact Phi",
          all(sp.expand(state.value() - source.value()) == 0
              for _, state in trace))
    returned = replay_certificates(endpoint, invert_certificates(certificates))
    check("A8 inverse replay returns every source decoration and its name",
          structural_endpoint_equivalent(returned, source))
    check("A9 the complete two-way certificate verifies",
          verify_connectivity_certificate(source, target, certificates))

    compatibility_trace = connectivity_sequence(source, target)
    check("A10 the legacy state-trace API also ends at the structural target",
          compatibility_trace[-1][0] == "end"
          and structural_endpoint_equivalent(compatibility_trace[-1][1], target))

    expanded = WeightedComplex(
        name="polynomial equality",
        faces=[face((1,), (x + 1) ** 2)],
    )
    collected = WeightedComplex(
        name="polynomial equality",
        faces=[face((1,), x**2 + 2*x + 1)],
    )
    check("A11 corresponding weights use exact expanded-polynomial equality",
          structural_endpoint_equivalent(expanded, collected))

    empty = WeightedComplex(name="empty zero")
    decorated_zero = WeightedComplex(
        name="one decorated zero",
        faces=[face((0, "port", 1), 0,
                    ((0, "port", 1), (0, 1, "cap")))],
    )
    empty_to_zero = certified_connectivity_sequence(empty, decorated_zero)
    check("A12 empty zero and one decorated zero face have a certified path",
          any(isinstance(item, AddZeroFaceCertificate)
              for item in empty_to_zero)
          and verify_connectivity_certificate(empty, decorated_zero,
                                               empty_to_zero))
    check("A13 inverse empty/zero replay returns the literally empty endpoint",
          structural_endpoint_equivalent(
              replay_certificates(
                  decorated_zero, invert_certificates(empty_to_zero)
              ),
              empty,
          ))

    zero_sum_target = WeightedComplex(
        name="ordered zero sum",
        faces=[
            face(("positive",), x),
            face(("negative",), -x),
            face(("scaffold",), 0),
        ],
    )
    empty_to_sum = certified_connectivity_sequence(empty, zero_sum_target)
    check("A14 an empty source can split through an explicit zero accumulator",
          any(isinstance(item, AddZeroFaceCertificate)
              for item in empty_to_sum)
          and any(isinstance(item, SplitFaceCertificate)
                  for item in empty_to_sum)
          and verify_connectivity_certificate(empty, zero_sum_target,
                                               empty_to_sum))

    cancelling = WeightedComplex(
        name="cancelling pair",
        faces=[face(("plus",), x), face(("minus",), -x)],
    )
    empty_named = WeightedComplex(name="empty endpoint")
    cancellation_path = certified_connectivity_sequence(cancelling, empty_named)
    check("A15 cancellation to empty records merge and zero-face removal",
          any(isinstance(item, MergeFacesCertificate)
              for item in cancellation_path)
          and any(isinstance(item, RemoveZeroFaceCertificate)
                  for item in cancellation_path)
          and verify_connectivity_certificate(cancelling, empty_named,
                                               cancellation_path))

    rejects(
        "A16 unequal values are rejected rather than value-connected",
        ValueError,
        lambda: certified_connectivity_sequence(
            WeightedComplex(faces=[face((1,), x)]),
            WeightedComplex(faces=[face((1,), y)]),
        ),
    )
    tampered = source.copy()
    tampered.faces[0].weight += 1
    check("A17 source tampering invalidates the stored certificate",
          not verify_connectivity_certificate(tampered, target, certificates))
    check("A18 a non-certificate item is rejected without partial acceptance",
          not verify_connectivity_certificate(source, target,
                                               tuple(certificates) + ("fake",)))
    rejects(
        "A19 nonzero scaffolding cannot masquerade as a zero insertion",
        ValueError,
        lambda: AddZeroFaceCertificate(
            0,
            # A snapshot is produced by a valid path, then altered only for
            # this malformed-certificate negative control.
            type(empty_to_zero[0].face)(weight=sp.Integer(1)),
        ).apply(empty),
    )

    external_label = ["port"]
    detached = face((external_label,), x, ((external_label, "rim", 1),))
    external_label.append("caller mutation")
    check("A20 nested list decorations are copied to immutable tuples on entry",
          detached.vertex_labels == (("port",),)
          and detached.triangulation == [(('port',), "rim", 1)])

    mutable_source = WeightedComplex(
        name="mutable source",
        faces=[face((["left"],), x), face(("minus",), -x)],
    )
    mutable_target = WeightedComplex(
        name="mutable target",
        faces=[face((["zero"],), 0, ((["zero"], "rim", 1),))],
    )
    source_before = mutable_source.copy()
    target_before = mutable_target.copy()
    immutable_path = certified_connectivity_sequence(
        mutable_source, mutable_target
    )
    mutable_source.faces[0].vertex_labels = (["changed source"],)
    mutable_target.faces[0].triangulation = [(["changed target"], "rim", 1)]
    preserved_endpoint = replay_certificates(source_before, immutable_path)
    preserved_source = replay_certificates(
        preserved_endpoint, invert_certificates(immutable_path)
    )
    check("A21 post-issuance endpoint mutation cannot alter inverse witnesses",
          structural_endpoint_equivalent(preserved_endpoint, target_before)
          and structural_endpoint_equivalent(preserved_source, source_before)
          and not verify_connectivity_certificate(
              mutable_source, target_before, immutable_path
          )
          and not verify_connectivity_certificate(
              source_before, mutable_target, immutable_path
          ))
    check("A22 malformed typed certificate fields fail closed in the verifier",
          not verify_connectivity_certificate(
              empty,
              decorated_zero,
              (AddZeroFaceCertificate(0, object()),),
          ))

    class MutableNumber(Number):
        def __init__(self, value):
            self.value = value

        def __eq__(self, other):
            return isinstance(other, MutableNumber) and self.value == other.value

    rejects(
        "A23 a mutable custom Number cannot alias into frozen decoration data",
        TypeError,
        lambda: SemanticFace(vertex_labels=(MutableNumber(1),), weight=x),
    )
    check("A24 a noniterable certificate collection fails closed",
          not verify_connectivity_certificate(empty, empty, None))


def newton_contracts() -> None:
    section("§B  exact Newton hulls, dimensions, and backend failure")
    x, y, z = sp.symbols("x y z")
    huge = 2**53 + 111
    polynomial = 1 + x**huge + y

    support = support_points(polynomial, (x, y))
    vertices = newton_vertices(polynomial, (x, y))
    check("B1 sparse support retains an exponent strictly above 2^53",
          (huge, 0) in support and huge > 2**53)
    check("B2 the exact hull returns the large integral triangle literally",
          vertices == [(0, 0), (0, 1), (huge, 0)])
    check("B3 permuting exponent coordinates permutes the exact hull",
          newton_vertices(polynomial, (y, x))
          == [(0, 0), (0, huge), (1, 0)])

    check("B4 an embedded empty hull has affine dimension -1",
          polytope_dimensions([], ambient_dim=3) == (-1, 3))
    check("B5 a point has affine dimension 0 in its ambient lattice",
          polytope_dimensions([(7, 11, 13)], ambient_dim=3) == (0, 3))
    check("B6 duplicate collinear points have exact affine dimension 1",
          polytope_dimensions(
              [(0, 0, 0), (1, 2, 3), (2, 4, 6), (1, 2, 3)],
              ambient_dim=3,
          ) == (1, 3))
    check("B7 a lower-dimensional plane stays embedded in dimension three",
          polytope_dimensions(
              [(0, 0, 4), (1, 0, 4), (0, 1, 4), (1, 1, 4)],
              ambient_dim=3,
          ) == (2, 3))

    rejects(
        "B8 floating coordinates are rejected instead of rounded",
        TypeError,
        lambda: _convex_hull([(0.0, 0), (1, 0)], ambient_dim=2),
    )
    rejects(
        "B9 inconsistent coordinate dimensions are rejected",
        ValueError,
        lambda: polytope_dimensions([(0, 0), (1,)], ambient_dim=2),
    )
    rejects(
        "B10 an ambient-dimension mismatch is rejected",
        ValueError,
        lambda: polytope_dimensions([(0, 0)], ambient_dim=3),
    )

    original_import = builtins.__import__

    def missing_sage(name, globals=None, locals=None, fromlist=(), level=0):
        if name == "sage.all":
            raise ModuleNotFoundError("simulated absent exact Sage backend")
        return original_import(name, globals, locals, fromlist, level)

    builtins.__import__ = missing_sage
    try:
        try:
            _sage_polyhedron(((0, 0), (1, 0)))
        except ExactPolyhedronBackendUnavailable:
            failed_closed = True
        else:
            failed_closed = False
    finally:
        builtins.__import__ = original_import
    check("B11 absence of the exact backend raises the named fail-closed error",
          failed_closed)

    constant = ArithComplex(name="one")
    vertex = constant.add_vertex(1)
    constant.add_face((vertex,))
    product_check = check_minkowski_multiplication(constant, constant)
    check("B12 the ambient-zero multiplication API always returns four fields",
          len(product_check) == 4)
    check("B13 a nonzero constant has the singleton Newton polytope [()]",
          product_check == (True, [()], [()], ()))
    report = polytope_report(constant)
    check("B14 reports separate affine and ambient dimensions for a point",
          report["dim"] == report["affine_dim"] == 0
          and report["ambient_dim"] == 0)

    source = (_REPO_ROOT / "apoly/newton.py").read_text()
    forbidden = ("scipy", "numpy", "ConvexHull", "linprog", "round(")
    check("B15 the Newton implementation contains no numerical hull fallback",
          all(token not in source for token in forbidden))
    check("B16 sparse exponent extraction does not instantiate dense SymPy Poly",
          "sp.Poly(" not in source)

    bad_exponents = (1.75, sp.Rational(3, 2), True, -2)
    exponent_rejections = []
    for bad in bad_exponents:
        try:
            support_points({Mono(((x, bad),)): 1}, (x,))
        except (TypeError, ValueError):
            exponent_rejections.append(True)
        else:
            exponent_rejections.append(False)
    check("B17 signature exponents reject float, rational, bool, and negative data",
          all(exponent_rejections))
    rejects(
        "B18 a partial explicit coordinate order is rejected",
        ValueError,
        lambda: support_points(x*y + x*z, (x,)),
    )
    plain_x = sp.Symbol("x")
    positive_x = sp.Symbol("x", positive=True)
    rejects(
        "B19 distinct same-name symbols are rejected as an ambiguous order",
        ValueError,
        lambda: var_order(plain_x + positive_x),
    )
    rejects(
        "B20 a repeated coordinate is rejected rather than silently overwritten",
        ValueError,
        lambda: newton_vertices(x + 1, (x, x)),
    )


def trust_and_ledger_contracts() -> None:
    section("§C  occurrence identity, trust inventory, and Audit-3 ledger")
    term = add(ZERO, ZERO, X)
    labels = [redex.label for redex in find_redexes(term)
              if redex.rule == "add-zero"]
    check("C1 repeated redex occurrences have distinct stable labels",
          labels == ["add-zero@root[0]", "add-zero@root[1]"])
    check("C2 nested occurrence labels expose constructor path and operand slot",
          OccurrenceRedex("mul-one", (2, 0), 1).label
          == "mul-one@2.0[1]")

    certs = (_REPO_ROOT / "env-lean/EnvLean/Certs.lean").read_text()
    squier3 = (_REPO_ROOT / "env-lean/EnvLean/Squier3.lean").read_text()
    check("C3 the historical Prop-4.1 True axiom is absent",
          not re.search(
              r"^\s*(?:axiom|theorem)\s+prop4p1_lower_bound\b",
              certs,
              flags=re.MULTILINE,
          )
          and "def prop4p1_lower_bound : Unit := ()" in certs)
    check("C4 the historical tower True theorem is quarantined as data",
          not re.search(
              r"^\s*(?:axiom|theorem)\s+squiertower_contractible\b",
              squier3,
              flags=re.MULTILINE,
          )
          and "def squiertower_contractible : Unit := ()" in squier3)

    exp07 = (_REPO_ROOT / "experiments/exp07_local_moves.py").read_text()
    exp46 = (_REPO_ROOT / "experiments/exp46_completeness.py").read_text()
    check("C5 inert legacy experiment branches remain removed",
          "# placeholder" not in exp07 and "and False" not in exp46)

    ledger = json.loads((_REPO_ROOT / "theorem-ledger.json").read_text())
    coverage = (_REPO_ROOT / "audit-3-coverage.md").read_text()
    records = ledger["records"]
    by_id = {record["id"]: record for record in records}
    parity_block = coverage.split("## Machine-record parity", 1)[1].split(
        "## Live headline theorem ledger", 1
    )[0]
    audit3_ids = {
        line.split("|")[1].strip().strip("`")
        for line in parity_block.splitlines() if line.startswith("| `")
    }
    audit3_statuses = {
        "macro.literal-endpoint-replay": "proved",
        "newton.exact-affine-hull": "proved",
        "rewrite.unrestricted-evaluation-connectivity": "open",
        "rewrite.persistent-higher-cells": "computed",
        "rewrite.four-rule-ac-convergence": "open",
        "rewrite.four-rule-fdt": "open",
        "defect.hexagon-syzygies": "computed",
        "incidence.orlik-terao-closure": "computed",
        "toric.geometric-lifts": "computed",
        "polytope.hexagon-persistence": "computed",
        "category.unital-lawvere": "proved",
        "category.rank-two-ribbon-fixed": "computed",
        "category.rank-two-ribbon-modular": "computed",
        "categorification.filtered-geometric": "computed",
        "deformation.quantum-plane-hochschild": "computed",
        "realization.u24-pgl-monodromy": "computed",
        "complexity.minimal-geometry-circuit": "computed",
        "category.uapoly-universality": "conditional",
        "ball-search.bounded-universe-classification": "computed",
    }
    check("C6 the live ledger retains the exact 70-record Audit-3 snapshot",
          ledger.get("audit3_completed_after_work") == 67
          and ledger.get("updated_after_work", 0) >= 67
          and len(audit3_ids) == 70
          and audit3_ids <= set(by_id)
          and len(records) == len(by_id))
    check("C7 all 19 Audit-3 records have frozen final statuses",
          all(by_id.get(item, {}).get("status") == status
              for item, status in audit3_statuses.items()))
    check("C8 global artifacts match the live ledger and Audit-3 human IDs stay exact",
          set(ledger["artifact_index"]) == set(by_id)
          and audit3_ids == {
              item for item in by_id if coverage.count(f"`{item}`") == 1
          })
    boundary_payload = {
        "records": {item: by_id[item] for item in sorted(audit3_statuses)},
        "artifact_index": {
            item: ledger["artifact_index"][item]
            for item in sorted(audit3_statuses)
        },
    }
    boundary_digest = hashlib.sha256(
        json.dumps(
            boundary_payload,
            sort_keys=True,
            separators=(",", ":"),
        ).encode()
    ).hexdigest()
    expected_boundary_digest = (
        "8d1d5c84fdb351a89481378e0f096a3f"
        "4d47042d6ac561a8f9027cb620330eac"
    )
    check("C9 all final Audit-3 theorem-boundary fields match the frozen exact digest",
          boundary_digest == expected_boundary_digest,
          f"sha256={boundary_digest}")
    check("C10 indexed Audit-3 artifacts exist and are named as evidence",
          all(
              (_REPO_ROOT / path).is_file()
              and path in " ".join(by_id[item]["evidence"])
              for item in audit3_statuses
              for path in ledger["artifact_index"][item]
          ))

    environment = (_REPO_ROOT / "environment-apoly.yml").read_text()
    pins = {
        "python=3.11.15", "sage=10.7", "singular=4.4.1",
        "gap-core=4.14.0", "gfan=0.6.2", "sympy=1.14.0",
        "numpy=2.4.6", "scipy=1.17.1", "networkx=3.6.1",
        "gudhi=3.13.0", "quimb==1.15.0",
    }
    check("C11 the reproducibility manifest pins every core trusted package",
          all(pin in environment for pin in pins))
    setup = (_REPO_ROOT / "SETUP.md").read_text()
    check("C12 setup instructions use the repository environment manifest",
          "conda env create -f environment-apoly.yml" in setup)


def main() -> int:
    print("=" * 78)
    print("exp62 -- exact Work-47 contracts and Audit-3 trust gate")
    print("=" * 78)
    macro_contracts()
    newton_contracts()
    trust_and_ledger_contracts()
    print()
    print("=" * 78)
    print(f"exp62 summary: {_PASS} PASS, 0 FAIL ({_PASS} checks, fail-fast)")
    print("Exact contracts passed; broader connectivity and coherence remain open.")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Experiment 106 -- circuit-to-geometry boundary and the PIT shadow.

Run in Environment A with its Sage-enabled Python.  The gate is deterministic,
exact, fail-closed, and accepts no command-line arguments.  It independently
recounts the Work-66/74 cube family, materializes small genuine Work-80
macroballs, attacks the typed size maps, and keeps every succinct/PIT result
behind its declared conditional boundary.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
import re
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as AM  # noqa: E402
from apoly import circuit_geometry as CG  # noqa: E402
from apoly import circuit_polyhedra as CP  # noqa: E402
from apoly import complexity as CX  # noqa: E402
from apoly.circuit import Circuit, Const, Op, Var, add, const, neg, var  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp106 accepts no arguments")


FROZEN_PRODUCTION_SHA256 = "aeb8a55e6c220710b5387fff05b3522b680fbdc99cebb321de78d588787cef5f"
FROZEN_LEAN_SHA256 = "1094e9e50c7168ca5cf2cd9984d13d8a981bd45a278d89624156580de79f0354"


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def canonical_data(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, sp.Basic):
        return {"sympy-srepr": sp.srepr(value)}
    if is_dataclass(value) and not isinstance(value, type):
        return {
            field.name: canonical_data(getattr(value, field.name))
            for field in fields(value)
        }
    if type(value) is tuple:
        return [canonical_data(item) for item in value]
    if type(value) is dict:
        return {
            str(key): canonical_data(item)
            for key, item in sorted(value.items(), key=lambda row: repr(row[0]))
        }
    if value is None or type(value) in (bool, int, str):
        return value
    raise TypeError(f"independent encoder refuses {type(value).__name__}")


def independent_digest(value: object) -> str:
    payload = json.dumps(
        canonical_data(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def all_frozen(value: object, seen: set[int] | None = None) -> bool:
    visited = set() if seen is None else seen
    marker = id(value)
    if marker in visited:
        return True
    visited.add(marker)
    if type(value) in (list, dict, set, bytearray):
        return False
    if type(value) in (tuple, frozenset):
        return all(all_frozen(item, visited) for item in value)
    if is_dataclass(value) and not isinstance(value, type):
        params = getattr(type(value), "__dataclass_params__", None)
        return bool(params and params.frozen) and all(
            all_frozen(getattr(value, field.name), visited) for field in fields(value)
        )
    return True


def independent_operation_count(dag: CG.SharedCircuitDAG) -> int:
    return sum(row.kind in {"add", "mul", "neg"} for row in dag.nodes)


def independent_occurrence_phi(
    occurrences: tuple[AM.SignedOccurrence, ...],
) -> sp.Expr:
    total: sp.Expr = sp.Integer(0)
    for occurrence in occurrences:
        term: sp.Expr = sp.Integer(occurrence.sign)
        for atom in occurrence.atoms:
            term *= sp.Symbol(f"x_{atom + 1}", integer=True)
        total += term
    return sp.expand(total)


def independent_macroball_active(value: AM.Macroball) -> int:
    labels = value.semantic.label_map
    return sum(
        all(labels[vertex].kind is not AM.LabelKind.ZERO for vertex in face.cycle)
        for face in value.semantic.faces
    )


def independent_cube_expression(n: int) -> sp.Expr:
    answer: sp.Expr = sp.Integer(1)
    for index in range(n):
        answer *= 1 + sp.Symbol(f"x_{index + 1}", integer=True)
    return sp.expand(answer)


def source_family_panel() -> tuple[CG.CubeEncodingRow, ...]:
    section("A. Exact Work-66/74 source reuse and typed size maps")
    rows = tuple(CG.cube_encoding_row(n) for n in range(9))
    for row in rows:
        n = row.n
        expected_operations = 0 if n == 0 else 2 * n - 1
        expected_nodes = 1 if n == 0 else 3 * n
        check(f"A{n}a p_{n} reuses the exact Work-66 coefficient support",
              row.source_work66_replayed
              and row.flat_active_faces.value == 2 ** n
              and row.expanded.active_faces == 2 ** n)
        check(f"A{n}b p_{n} reuses Work-74's exact reachable circuit counts",
              row.source_work74_replayed
              and row.circuit_operations.value == expected_operations
              and row.circuit_node_records.value == expected_nodes
              and independent_operation_count(row.circuit_macroball.semantic_dag)
              == expected_operations)
        check(f"A{n}c evaluator commutation crosses the explicit atom map",
              row.evaluator_commutes
              and independent_occurrence_phi(row.expanded.occurrences)
              == independent_cube_expression(n)
              == row.circuit_macroball.semantic_polynomial)
        check(f"A{n}d Work-74 EF counts retain both conventions",
              row.direct_ef_inequalities.value
              == row.recursive_ef_inequalities.value == 2 * n
              and row.recursive_ef_equations.value == 4 * n * n)
        check(f"A{n}e strict flat/circuit operation gap has the exact n>=3 scope",
              row.strict_flat_gap is (n >= 3)
              and (not row.strict_flat_gap
                   or row.circuit_operations.value < row.flat_active_faces.value))

    check("A46 boundary rows carry distinct object types and named measures",
          rows[3].circuit_operations.object_type == CG.CIRCUIT_SOURCE_TYPE
          and rows[3].flat_active_faces.object_type == CG.FLAT_TARGET_TYPE
          and rows[3].circuit_operations.measure == CG.CIRCUIT_OPERATION_MEASURE
          and rows[3].circuit_node_records.measure == CG.CIRCUIT_ENCODING_MEASURE
          and rows[3].flat_active_faces.measure == CG.FLAT_SIZE_MEASURE)
    check("A47 complete row replay catches an unrelated count splice",
          rows[0].verify() and rows[3].verify()
          and not replace(
              rows[3], flat_active_faces=CG.SizeMapValue(
                  CG.FLAT_TARGET_TYPE, CG.FLAT_SIZE_MEASURE, 7
              )
          ).verify())
    check("A48 operation count and active-face count are joined by one actual map",
          rows[4].expanded == CG.expand_circuit_occurrences(
              rows[4].circuit_macroball
          )
          and rows[4].circuit_operations.value == 7
          and rows[4].flat_active_faces.value == 16)
    return rows


def typed_dag_panel(rows: tuple[CG.CubeEncodingRow, ...]) -> dict[str, object]:
    section("B. Shared-DAG types, positivity, and payload/reference controls")
    source = rows[3].circuit_macroball
    check("B1 the immutable shared DAG replays to the Work-74 source type",
          source.verifies() and source.semantic_dag.verifies()
          and source.semantic_dag.domain is CG.CircuitDomain.POSITIVE)
    check("B2 node identifiers are dense, topological, and have one final output",
          tuple(row.identifier for row in source.semantic_dag.nodes)
          == tuple(range(source.encoded_size))
          and source.semantic_dag.output == source.encoded_size - 1
          and all(child < row.identifier
                  for row in source.semantic_dag.nodes for child in row.inputs))
    check("B3 variable payloads and input references occupy disjoint fields",
          all((row.variable is not None) is (row.kind == "var")
              for row in source.semantic_dag.nodes)
          and all(not row.inputs for row in source.semantic_dag.nodes
                  if row.kind in {"var", "const"}))
    check("B4 Boolean, float, and forward-reference node data fail closed",
          rejects(lambda: CG.SharedNodeRecord(True, "const", (), None, 1),
                  TypeError, "exact")
          and rejects(lambda: CG.SharedNodeRecord(0, "const", (), None, 1.0),
                      ValueError, "exact integer")
          and rejects(lambda: CG.SharedNodeRecord(1, "add", (0, 1)),
                      ValueError, "topologically earlier"))
    check("B5 malformed arities and payload/reference conflation fail closed",
          rejects(lambda: CG.SharedNodeRecord(1, "add", (0,)),
                  ValueError, "exactly two")
          and rejects(lambda: CG.SharedNodeRecord(0, "var", (), "x", 2),
                      ValueError, "only")
          and rejects(lambda: CG.SharedNodeRecord(0, "neg", ()),
                      ValueError, "exactly one"))

    cancellation = add(var("x"), neg(var("x")))
    check("B6 cancellation syntax is rejected by the positive encoder domain",
          rejects(lambda: CG.circuit_macroball(
              cancellation, ("x",), (0,), CG.CircuitDomain.POSITIVE
          ), ValueError, "unsupported operation"))
    signed = CG.circuit_macroball(
        cancellation, ("x",), (0,), CG.CircuitDomain.INTEGER_PIT
    )
    check("B7 the same syntax belongs only to the separately typed PIT domain",
          signed.verifies()
          and signed.semantic_dag.domain is CG.CircuitDomain.INTEGER_PIT
          and signed.semantic_polynomial == 0)
    check("B8 zero and negative constants cannot enter the positive family",
          rejects(lambda: CG.circuit_macroball(
              const(0), (), (), CG.CircuitDomain.POSITIVE
          ), ValueError, "zero/negative")
          and rejects(lambda: CG.circuit_macroball(
              const(-1), (), (), CG.CircuitDomain.POSITIVE
          ), ValueError, "zero/negative"))
    check("B9 atom maps are total, ordered, and injective",
          source.atom_map == (("x0", 0), ("x1", 1), ("x2", 2))
          and rejects(lambda: CG.CircuitMacroball(
              source.semantic_dag, (("x0", 0), ("x1", 0), ("x2", 2))
          ), ValueError, "different")
          and rejects(lambda: CG.CircuitMacroball(
              source.semantic_dag, (("x1", 1), ("x0", 0), ("x2", 2))
          ), ValueError, "order"))

    with_unused = Circuit()
    one = with_unused.add_node(Const(1))
    with_unused.add_node(Const(-7))
    with_unused.outputs = [one]
    compact = CG.circuit_macroball(
        with_unused, (), (), CG.CircuitDomain.POSITIVE
    )
    check("B10 the declared source measure charges reachable records only",
          compact.encoded_size == 1 and compact.operation_size == 0
          and compact.semantic_dag.nodes == (
              CG.SharedNodeRecord(0, "const", (), None, 1),
          ))
    check("B11 multiple outputs and malformed binary gates are rejected",
          rejects(lambda: CG.circuit_macroball(
              Circuit(nodes={0: Const(1), 1: Const(2)}, outputs=[0, 1]), (), (),
              CG.CircuitDomain.POSITIVE,
          ), ValueError, "exactly one")
          and rejects(lambda: CG.circuit_macroball(
              Circuit(nodes={0: Const(1), 1: Op("add", (0, 0, 0))}, outputs=[1]),
              (), (), CG.CircuitDomain.POSITIVE,
          ), ValueError, "binary"))
    check("B12 every public shared semantic payload is recursively immutable",
          all_frozen(source)
          and rejects(lambda: setattr(source, "semantic_type", "mutated"),
                      FrozenInstanceError))
    return {
        "positive_digest": CG.canonical_digest(source),
        "signed_digest": CG.canonical_digest(signed),
    }


def expansion_panel(rows: tuple[CG.CubeEncodingRow, ...]) -> dict[str, object]:
    section("C. Exact forgetful expansion to genuine Work-80 macroballs")
    for n in range(4):
        certificate = CG.forget_to_macroball(rows[n].circuit_macroball)
        target = certificate.target
        check(f"C{n}a p_{n} forgetful expansion materializes and replays",
              certificate.verify()
              and certificate.map_identifier == CG.FORGETFUL_MAP_ID)
        check(f"C{n}b expansion size is charged as the exact active-face count",
              certificate.expansion_active_faces == 2 ** n
              == certificate.target_size.active_semantic_faces
              == independent_macroball_active(target))
        check(f"C{n}c the genuine Work-80 Phi square commutes independently",
              certificate.evaluator_commutes
              and sp.expand(AM.phi_semantic(target)
                            - independent_cube_expression(n)) == 0)
        lower = CG.certify_flat_cube_lower_bound(target, n)
        check(f"C{n}d the per-object flat lower-bound certificate replays",
              lower.verify() and lower.coefficient_l1 == lower.required_lower_bound
              == 2 ** n and lower.active_faces >= 2 ** n)

    cancellation = add(var("x"), neg(var("x")))
    signed = CG.circuit_macroball(
        cancellation, ("x",), (0,), CG.CircuitDomain.INTEGER_PIT
    )
    zero = CG.forget_to_macroball(signed)
    check("C17 signed cancellation expands to zero occurrences, not a positive fixture",
          zero.expanded.occurrences == ()
          and zero.expansion_active_faces == 0
          and AM.phi_semantic(zero.target) == 0)

    doubled = Circuit()
    x = doubled.add_node(Var("x"))
    out = doubled.add_node(Op("add", (x, x)))
    doubled.outputs = [out]
    doubled_cm = CG.circuit_macroball(
        doubled, ("x",), (4,), CG.CircuitDomain.INTEGER_PIT
    )
    doubled_expansion = CG.expand_circuit_occurrences(doubled_cm)
    check("C18 coefficient two becomes two literal occurrences",
          doubled_expansion.active_faces == 2
          and doubled_expansion.occurrences
          == (AM.SignedOccurrence(1, (4,)), AM.SignedOccurrence(1, (4,)))
          and doubled_expansion.polynomial
          == 2 * sp.Symbol("x_5", integer=True))
    negative = CG.circuit_macroball(
        neg(var("x")), ("x",), (2,), CG.CircuitDomain.INTEGER_PIT
    )
    check("C19 a negative coefficient remains one signed literal occurrence",
          CG.expand_circuit_occurrences(negative).occurrences
          == (AM.SignedOccurrence(-1, (2,)),))

    base = rows[2].expanded.occurrences
    cancellers = (
        AM.SignedOccurrence(1, (9,)), AM.SignedOccurrence(-1, (9,)),
    )
    redundant = AM.G(base + cancellers)
    redundant_lower = CG.certify_flat_cube_lower_bound(redundant, 2)
    check("C20 the lower bound permits redundant cancelling semantic faces",
          redundant_lower.verify()
          and redundant_lower.active_faces == 6
          and redundant_lower.required_lower_bound == 4)
    check("C21 a wrong evaluator target cannot obtain a cube lower certificate",
          rejects(lambda: CG.certify_flat_cube_lower_bound(AM.G(()), 1),
                  ValueError, "does not evaluate"))

    certificate = CG.forget_to_macroball(rows[2].circuit_macroball)
    check("C22 forged size, evaluator, occurrence, and map fields all fail replay",
          not replace(certificate, expansion_active_faces=3).verify()
          and not replace(certificate, evaluator_commutes=False).verify()
          and not replace(certificate, occurrence_section_commutes=False).verify()
          and not replace(certificate, map_identifier="untyped").verify())
    lower = CG.certify_flat_cube_lower_bound(certificate.target, 2)
    check("C23 a dimension splice and digest splice fail lower-bound replay",
          not replace(lower, n=1).verify()
          and not replace(lower, macroball_digest="0" * 64).verify())
    check("C24 CircuitMacroball is not silently accepted as an ordinary Macroball",
          not isinstance(rows[3].circuit_macroball, AM.Macroball)
          and rejects(lambda: CG.flat_macroball_size(rows[3].circuit_macroball),
                      TypeError, "Work-80"))
    return {
        "p3_target": CG.forget_to_macroball(rows[3].circuit_macroball).target.canonical_digest(),
        "redundant": redundant.canonical_digest(),
    }


def polynomial_boundary_panel() -> dict[str, object]:
    section("D. Universal no-polynomial-output boundary")
    boundary = CG.flat_encoder_boundary()
    specs = CG.encoder_requirement_specs()
    check("D1 the encoder boundary has five separately typed obligations",
          boundary.verify() and len(specs) == 5
          and tuple(item.identifier for item in specs) == (
              "typed-totality", "polynomial-construction-time",
              "polynomial-output-size", "evaluator-commutation",
              "move-compatibility",
          ))
    check("D2 only size obligations carry their exact source/target measures",
          specs[1].source_measure == CG.CIRCUIT_ENCODING_MEASURE
          and specs[1].target_measure is None
          and specs[2].source_measure == CG.CIRCUIT_ENCODING_MEASURE
          and specs[2].target_measure == CG.FLAT_SIZE_MEASURE
          and all(item.source_type == CG.CIRCUIT_SOURCE_TYPE
                  and item.target_type == CG.FLAT_TARGET_TYPE for item in specs))
    check("D3 the contradiction uses evaluator+output size, not missing move data",
          not boundary.polynomial_output_encoder_exists
          and not boundary.construction_time_used_in_contradiction
          and not boundary.move_compatibility_used_in_contradiction
          and boundary.asymptotic_theorem == CG.LEAN_NO_ENCODER_THEOREM)

    contracts = (
        CG.PolynomialSizeContract(1, 1),
        CG.PolynomialSizeContract(2, 2),
        CG.PolynomialSizeContract(10, 3),
    )
    witnesses = tuple(CG.search_growth_witness(contract, 120)
                      for contract in contracts)
    for index, witness in enumerate(witnesses, 1):
        check(f"D{index + 3} finite diagnostic {index} finds an exact strict witness",
              type(witness) is CG.GrowthWitness
              and witness.n > 0
              and witness.source_nodes == 3 * witness.n
              and witness.claimed_polynomial_bound
              == witness.contract.coefficient
                 * witness.source_nodes ** witness.contract.degree
              and witness.claimed_polynomial_bound < 2 ** witness.n
              == witness.flat_lower_bound)

    unknown = CG.search_growth_witness(CG.PolynomialSizeContract(100, 5), 4)
    check("D7 a finite cutoff returns UNKNOWN rather than a false asymptotic verdict",
          type(unknown) is CG.GrowthSearchUnknown
          and unknown.searched_through == 4
          and "not a polynomial bound" in unknown.reason)
    check("D8 zero, Boolean, float, and undeclared size conventions fail closed",
          rejects(lambda: CG.PolynomialSizeContract(0, 1), ValueError, "positive")
          and rejects(lambda: CG.PolynomialSizeContract(True, 1), TypeError, "exact")
          and rejects(lambda: CG.PolynomialSizeContract(1, 1.0), TypeError, "exact")
          and rejects(lambda: CG.PolynomialSizeContract(
              1, 1, source_measure="operation nodes"
          ), ValueError, "unknown"))
    check("D9 requirement records reject an untyped codomain or measure splice",
          rejects(lambda: CG.EncoderRequirementSpec(
              "bad", CG.CIRCUIT_SOURCE_TYPE, "some geometry", "claim"
          ), ValueError, "type boundary")
          and rejects(lambda: CG.EncoderRequirementSpec(
              "bad", CG.CIRCUIT_SOURCE_TYPE, CG.FLAT_TARGET_TYPE, "claim",
              source_measure="bytes",
          ), ValueError, "source measure"))

    lean = (ROOT / "env-lean/EnvLean/CircuitGeometryBoundary.lean").read_text(
        encoding="utf-8"
    )
    code_lines = tuple(
        line.strip() for line in lean.splitlines()
        if line.strip() and not line.lstrip().startswith(("--", "/-", "*"))
    )
    check("D10 Lean contains the arbitrary-C,d dominance and no-encoder theorems",
          "theorem exists_two_pow_gt_cubeNodePolynomial (C d : ℕ)" in lean
          and "theorem no_polynomial_output_encoder" in lean
          and "isLittleO_pow_const_const_pow_of_one_lt" in lean)
    check("D11 the Lean proof surface has no sorry or custom axiom declaration",
          not any(re.search(r"\b(sorry|admit)\b", line) for line in code_lines)
          and not any(line.startswith("axiom ") for line in code_lines))
    check("D12 no finite row or search cutoff is cited as the universal proof",
          boundary.asymptotic_theorem.startswith("EnvLean.")
          and all("finite" not in item.obligation for item in specs)
          and type(unknown) is CG.GrowthSearchUnknown)
    return {
        "requirements": tuple(item.identifier for item in specs),
        "witnesses": tuple((item.n, item.claimed_polynomial_bound,
                             item.flat_lower_bound) for item in witnesses),
    }


def sharing_panel(rows: tuple[CG.CubeEncodingRow, ...]) -> dict[str, object]:
    section("E. Sharing comparisons only across implemented size maps")
    comparison = CG.sharing_map_boundary(3)
    control = CP.fanout_sharing_control()
    check("E1 the circuit-to-flat comparison names the exact forgetful map",
          comparison.verify()
          and comparison.circuit_to_flat_map == CG.FORGETFUL_MAP_ID
          and comparison.circuit_operations == 5
          and comparison.expanded_active_faces == 8)
    check("E2 the circuit-to-EF comparison names Work-74's unrolled map",
          comparison.positive_circuit_to_recursive_ef_map
          == "Work74.unrolled-positive-circuit-EF"
          and comparison.recursive_ef_inequalities == 6
          and comparison.recursive_ef_equations == 36)
    check("E3 proof-DAG sharing is unavailable without an implemented map",
          not comparison.proof_dag_map_constructed
          and not comparison.proof_dag_size_comparison_available)
    check("E4 the genuine Work-74 Minkowski sharing control loses four vertices",
          not comparison.naive_shared_minkowski_projection_exact
          and comparison.lost_newton_vertices == 4
          and control.failure_true_vertices
          == ((0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
              (1, 0, 1), (1, 1, 0), (2, 0, 0))
          and control.failure_shared_vertices
          == ((0, 0, 0), (0, 1, 1), (2, 0, 0)))
    check("E5 the shared DAG's forgetful expansion is never charged as constant",
          tuple(row.flat_active_faces.value for row in rows)
          == tuple(2 ** n for n in range(9))
          and rows[8].flat_active_faces.value == 256
          and rows[8].circuit_operations.value == 15)
    check("E6 equation charging remains visible and destroys a size identity",
          rows[3].recursive_ef_inequalities.value == 6
          and rows[3].recursive_ef_equations.value == 36
          and rows[3].recursive_ef_inequalities.value
             + rows[3].recursive_ef_equations.value == 42
          and rows[3].circuit_operations.value == 5)
    check("E7 no general circuit/face/EF/proof-DAG size identification is claimed",
          not comparison.general_size_identification_claimed
          and "no proof-DAG size map" in CG.NONCLAIMS[4]
          and "not identified" in CG.NONCLAIMS[3])
    check("E8 a forged exact-projection or proof-DAG map claim fails replay",
          not replace(comparison,
                      naive_shared_minkowski_projection_exact=True).verify()
          and not replace(comparison, proof_dag_map_constructed=True,
                          proof_dag_size_comparison_available=True).verify())
    return {
        "comparison": comparison,
        "control_vertices": (len(control.failure_true_vertices),
                             len(control.failure_shared_vertices)),
    }


def conditional_panel() -> dict[str, object]:
    section("F. Enriched syntax, PIT, connectivity, and exact nonclaims")
    enriched = CG.enriched_syntax_boundary()
    default = CG.pit_connectivity_boundary()
    check("F1 CircuitMacroball has exact evaluation and charged forgetful expansion",
          enriched.verify() and enriched.exact_evaluator
          and enriched.exact_forgetful_expansion and enriched.expansion_size_charged)
    check("F2 no circuit move or sound geometric lift is smuggled into the prototype",
          enriched.declared_local_circuit_moves == ()
          and enriched.sound_geometric_lifts == ())
    check("F3 enriched connectivity, carrier moves, and UAPoly stay unavailable",
          enriched.connectivity_status == "conditional/unavailable"
          and enriched.carrier_move_status == "conditional/unavailable"
          and enriched.uapoly_status == "conditional/unavailable")
    check("F4 the default PIT/geometric implication is inactive",
          default.verify() and default.scalar_pit_equivalence_reused
          and not default.implication_active
          and not default.unconditional_reduction_claimed)
    check("F5 the conditional has exactly encoder/evaluator/soundness/completeness/bounds",
          len(default.premises) == 6
          and all(fragment in " ".join(default.premises) for fragment in (
              "encoder", "evaluator", "sound", "completeness", "object",
              "certificate",
          )))

    for missing in range(6):
        values = [True] * 6
        values[missing] = False
        evidence = CG.PITConnectivityEvidence(*values)
        result = CG.pit_connectivity_boundary(evidence)
        check(f"F{missing + 6} missing premise {missing + 1} keeps implication inactive",
              result.verify() and not result.implication_active)
    assumed = CG.PITConnectivityEvidence(True, True, True, True, True, True)
    active = CG.pit_connectivity_boundary(assumed)
    check("F12 the implication activates only under all six explicit hypotheses",
          active.verify() and active.implication_active
          and "if all premises hold" in active.consequence)
    check("F13 implication-active and unconditional flags cannot be forged",
          not replace(default, implication_active=True).verify()
          and not replace(default, unconditional_reduction_claimed=True).verify())
    check("F14 premise evidence rejects truthy integers in Boolean fields",
          rejects(lambda: CG.PITConnectivityEvidence(1, False, False, False,
                                                     False, False),
                  TypeError, "Booleans"))
    check("F15 all nine required nonclaims are exact, distinct, and closed",
          len(CG.NONCLAIMS) == len(set(CG.NONCLAIMS)) == 9
          and all(fragment in " ".join(CG.NONCLAIMS) for fragment in (
              "general arithmetic circuits", "operation-minimal",
              "extension-complexity", "proof-DAG", "UAPoly", "PIT",
              "hardness",
          )))
    return {
        "default": default,
        "active_under_assumptions": active,
        "nonclaims": CG.NONCLAIMS,
    }


def repository_panel() -> dict[str, object]:
    section("G. Repository parity, exports, source discipline, and hashes")
    required = (
        "apoly/circuit_geometry.py",
        "env-lean/EnvLean/CircuitGeometryBoundary.lean",
        "experiments/exp106_circuit_geometry.py",
        "work-91.md",
    )
    check("G1 all four Work-91 artifacts exist",
          all((ROOT / path).is_file() for path in required))
    audit = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("G2 Audit-4 names the exact production, Lean, gate, and work artifacts",
          all(path in audit for path in required)
          and "Work 91" in audit and "PIT shadow" in audit)
    work = " ".join((ROOT / "work-91.md").read_text(
        encoding="utf-8"
    ).split()).replace("`", "")
    check("G3 the work log states the flat theorem and enriched conditional boundary",
          all(fragment in work for fragment in (
              "2^n", "2n-1", "3n", "no polynomial-output encoder",
              "CircuitMacroball", "conditional/unavailable",
          )))
    check("G4 the work log preserves the three headline nonclaims",
          all(fragment in work for fragment in (
              "not a general circuit lower bound",
              "not an extension-complexity lower bound",
              "not an unconditional PIT",
          )))
    root_lean = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("G5 the root Lean aggregator imports the Work-91 proof surface exactly once",
          root_lean.count("import EnvLean.CircuitGeometryBoundary") == 1)
    source = (ROOT / required[0]).read_text(encoding="utf-8")
    check("G6 production uses no random, floating, numerical, or timed fallback",
          all(token not in source for token in (
              "import random", "from random", "numpy", "float(",
              "time.time", "lambdify", ".subs({sample",
          )))
    check("G7 every public export is unique and resolved",
          len(CG.__all__) == len(set(CG.__all__))
          and all(hasattr(CG, name) for name in CG.__all__))
    check("G8 production source explicitly reuses Work-66 and Work-74 APIs",
          all(fragment in source for fragment in (
              "CX.factored_cube_dag", "CX.cube_family_report",
              "CP.validate_monotone_circuit", "CP.cube_circuit_ef_report",
              "CP.fanout_sharing_control", "AM.G",
          )))
    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required
    }
    check("G9 all primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", digest) for digest in digests.values())
          and len(set(digests.values())) == 4
          and digests[required[0]] == FROZEN_PRODUCTION_SHA256
          and digests[required[1]] == FROZEN_LEAN_SHA256)
    check("G10 the complete boundary records are recursively immutable",
          all_frozen(CG.flat_encoder_boundary())
          and all_frozen(CG.sharing_map_boundary())
          and all_frozen(CG.enriched_syntax_boundary())
          and all_frozen(CG.pit_connectivity_boundary()))
    return {"artifact_digests": digests, "exports": tuple(CG.__all__)}


print("Experiment 106 -- circuit-to-geometry boundary and the PIT shadow", flush=True)
_rows = source_family_panel()
_typed = typed_dag_panel(_rows)
_expansion = expansion_panel(_rows)
_polynomial = polynomial_boundary_panel()
_sharing = sharing_panel(_rows)
_conditional = conditional_panel()
_repository = repository_panel()


EXPECTED_CHECKS = 129
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
_manifest = {
    "rows": tuple((row.n, row.circuit_operations.value,
                   row.circuit_node_records.value, row.flat_active_faces.value,
                   row.recursive_ef_inequalities.value,
                   row.recursive_ef_equations.value) for row in _rows),
    "typed": _typed,
    "expansion": _expansion,
    "polynomial": _polynomial,
    "sharing": _sharing,
    "conditional": _conditional,
    "repository": _repository,
}
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 106 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)

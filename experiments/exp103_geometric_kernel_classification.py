"""Experiment 103 -- exact Work-88 geometric-kernel branch.

This no-argument gate independently rebuilds the decisive endpoint arithmetic,
checks the all-degree supporting family outside its base cases, and attacks the
scope boundaries of the selected ``negative_for_M_total`` verdict.  In
particular, it rejects promotion to all finite local presentations and keeps
the inherited unrestricted-connectivity record open when pack/erase coverage
or path transport is missing.
"""

from __future__ import annotations

from collections import Counter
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

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import geometric_kernel_classification as gk  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp103 accepts no arguments")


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
    if type(value) is frozenset:
        return sorted(
            (canonical_data(item) for item in value),
            key=lambda item: json.dumps(item, sort_keys=True),
        )
    if type(value) is dict:
        return {
            str(key): canonical_data(item)
            for key, item in sorted(value.items(), key=lambda row: repr(row[0]))
        }
    if value is None or type(value) in (bool, int, str):
        return value
    raise TypeError(f"independent encoder refuses {type(value).__name__}")


def independent_digest(value: object) -> str:
    encoded = json.dumps(
        canonical_data(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


def production_style_digest(value: object) -> str:
    """Independent implementation of the production repr/SHA-256 seal."""

    return hashlib.sha256(repr(value).encode("utf-8")).hexdigest()


def reseal(record, digest_field: str):
    provisional = replace(record, **{digest_field: ""})
    return replace(
        provisional,
        **{digest_field: production_style_digest(provisional.canonical_payload)},
    )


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


def independent_label_polynomial(label: am.AtomicLabel) -> sp.Expr:
    if label.kind is am.LabelKind.ZERO:
        return sp.Integer(0)
    if label.kind is am.LabelKind.ONE:
        return sp.Integer(1)
    if label.kind is am.LabelKind.NEG_ONE:
        return sp.Integer(-1)
    if label.kind is am.LabelKind.ATOM and type(label.atom_code) is int:
        return sp.Symbol(f"x_{label.atom_code + 1}", integer=True)
    raise ValueError("malformed label in independent evaluator")


def independent_phi(sphere: am.SemanticSphere) -> sp.Expr:
    labels = sphere.label_map
    result: sp.Expr = sp.Integer(0)
    for face in sphere.faces:
        term: sp.Expr = sp.Integer(1)
        for vertex in face.cycle:
            term *= independent_label_polynomial(labels[vertex])
        result += term
    return sp.expand(result)


def independent_u(
    sphere: am.SemanticSphere,
) -> tuple[tuple[int, tuple[int, ...]], ...]:
    labels = sphere.label_map
    result = []
    for face in sphere.faces:
        face_labels = tuple(labels[vertex] for vertex in face.cycle)
        if any(label.kind is am.LabelKind.ZERO for label in face_labels):
            continue
        sign = -1 if sum(
            label.kind is am.LabelKind.NEG_ONE for label in face_labels
        ) % 2 else 1
        atoms = tuple(sorted(
            int(label.atom_code) for label in face_labels
            if label.kind is am.LabelKind.ATOM
            and label.atom_code is not None
        ))
        result.append((sign, atoms))
    return tuple(sorted(result))


def independent_profile(sphere: am.SemanticSphere) -> tuple[object, ...]:
    labels = sphere.label_map
    vertices = Counter((label.kind.value, label.atom_code)
                       for label in labels.values())
    incidences = Counter(
        (labels[vertex].kind.value, labels[vertex].atom_code)
        for face in sphere.faces for vertex in face.cycle
    )
    edges = {
        tuple(sorted((face.cycle[index],
                      face.cycle[(index + 1) % len(face.cycle)])))
        for face in sphere.faces for index in range(len(face.cycle))
    }
    return (
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in vertices.items())),
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in incidences.items())),
        len(labels), len(edges), len(sphere.faces),
    )


def verdict_panel(probe: gk.GeometricKernelClassification) -> dict[str, object]:
    section("A. Exact branch union and decisive verdict")
    decision = probe.decision
    negative = decision.negative_for_m_total
    check("A1 the complete public classification replays", probe.verifies())
    check("A2 the verdict enumeration has exactly the preregistered three branches",
          tuple(row.value for row in gk.GeometricKernelVerdict) == (
              "positive", "negative_for_M_total", "open",
          ))
    check("A3 exactly the negative-for-M_total branch is selected",
          decision.verdict is gk.GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL
          and decision.positive is None and negative is not None
          and decision.open is None)
    check("A4 the explicit branch union has one and only one payload",
          decision.branch_union.payload_presence == (False, True, False)
          and decision.branch_union.selected_payload_count == 1
          and decision.branch_union.verifies())
    check("A5 the final presentation is the Work-85 digest, not the candidate",
          probe.scope.presentation_digest == gk.FROZEN_WORK85_TOTAL_DIGEST
          and probe.scope.presentation_digest
          != gk.FROZEN_WORK84_CANDIDATE_DIGEST)
    check("A6 all four vertical schemas and both structural directions are bound",
          probe.scope.vertical_schema_ids == gk.FROZEN_VERTICAL_IDS
          and probe.scope.structural_equation_ids == gk.FROZEN_STRUCTURAL_IDS)
    check("A7 the horizontal family is literally empty",
          probe.scope.horizontal_schema_ids == ())
    check("A8 path length and intermediate size are both unbounded",
          probe.scope.arbitrary_finite_path_length is True
          and probe.scope.arbitrary_intermediate_size is True)
    check("A9 the theorem uses all schema occurrences rather than a tested panel",
          probe.scope.admitted_step_scope.value == "all-schema-occurrences"
          and "tested" not in probe.scope.object_class.lower())
    check("A10 K0/G(empty), not the all-n family, is the decisive witness",
          negative.counterfamily_required_for_decisive_branch is False
          and negative.decisive_witness.no_frozen_total_path is True)
    check("A11 the selected negative branch publishes no positive path compiler",
          negative.positive_path_compiler is None)
    check("A12 the ledger conclusion names only the exact frozen presentation",
          "exact frozen Work-85 M_total" in decision.permitted_conclusion)
    return {
        "verdict": decision.verdict.value,
        "decision_digest": decision.decision_digest,
        "scope_digest": probe.scope.scope_digest,
        "branch_union_digest": decision.branch_union.union_digest,
    }


def witness_panel(probe: gk.GeometricKernelClassification) -> dict[str, object]:
    section("B. Independent endpoint and counterfamily replay")
    negative = probe.decision.negative_for_m_total
    witness = negative.decisive_witness
    source = witness.source.gball.semantic_macroball.rebuild().semantic
    target = witness.target.gball.semantic_macroball.rebuild().semantic
    source_profile = independent_profile(source)
    target_profile = independent_profile(target)
    check("B1 both certified endpoint adapters replay", witness.source.verifies()
          and witness.target.verifies())
    check("B2 an independent evaluator gives Phi(K0)=Phi(G(empty))=0",
          independent_phi(source) == independent_phi(target) == 0)
    check("B3 an independent occurrence extractor gives U(K0)=U(G(empty))=empty",
          independent_u(source) == independent_u(target) == ())
    check("B4 an independent profile reconstruction separates the endpoints",
          source_profile != target_profile)
    check("B5 the exact constant vertex counts are 4 zero versus 2 zero/2 one",
          source_profile[0] == (("zero", None, 4),)
          and target_profile[0]
          == (("one", None, 2), ("zero", None, 2)))
    check("B6 the exact incidence counts are 12 zero versus 6 zero/6 one",
          source_profile[1] == (("zero", None, 12),)
          and target_profile[1]
          == (("one", None, 6), ("zero", None, 6)))
    check("B7 both decisive endpoint shapes are tetrahedral 4/6/4",
          source_profile[2:] == target_profile[2:] == (4, 6, 4))
    check("B8 the all-schema/path invariant replays independently of finite search",
          negative.invariant.verifies()
          and negative.invariant.scope.value == "all-schema-occurrences"
          and "every arbitrary finite path" in negative.invariant.statement)

    degrees = (0, 1, 7, 19, 43)
    replays = tuple(gk.replay_counterfamily(degree,
        negative.supporting_counterfamily) for degree in degrees)
    check("B9 all five counterfamily instances replay", all(
        row.verifies(negative.supporting_counterfamily) for row in replays
    ))
    check("B10 every supporting source has the exact signed x0^n pair",
          all(row.source_u == ((-1, (0,) * row.degree),
                               (1, (0,) * row.degree))
              for row in replays))
    check("B11 every supporting target has empty U and common Phi zero",
          all(row.target_u == ()
              and row.common_phi_srepr == sp.srepr(sp.Integer(0))
              for row in replays))
    check("B12 unseen degrees have pairwise distinct source detector values",
          all(left.member.source.gball.profile
              != right.member.source.gball.profile
              for index, left in enumerate(replays)
              for right in replays[index + 1:]))
    check("B13 the universal recurrence, rather than finitely many samples, carries support",
          negative.supporting_counterfamily.universal_compiler is True
          and negative.supporting_counterfamily.infinite_zero_phi_components is True)
    check("B14 Boolean and negative degrees fail closed",
          rejects(lambda: gk.replay_counterfamily(True), TypeError)
          and rejects(lambda: gk.replay_counterfamily(-1), TypeError))
    return {
        "witness_digest": witness.certificate_digest,
        "invariant_digest": negative.invariant.certificate_digest,
        "family_digest": negative.supporting_counterfamily.certificate_digest,
        "degree_replays": tuple((row.degree, row.replay_digest) for row in replays),
    }


def scope_panel(probe: gk.GeometricKernelClassification) -> dict[str, object]:
    section("C. Premise matrix and nonpromotion boundary")
    negative = probe.decision.negative_for_m_total
    rows = {row.identifier: row for row in probe.premise_matrix.rows}
    check("C1 the exact eleven-row premise matrix replays",
          len(rows) == 11 and probe.premise_matrix.verifies(
              probe.source_binding, negative, probe.pack_erase))
    check("C2 seven decisive premises are established",
          sum(row.role is gk.PremiseRole.DECISIVE
              and row.status is gk.PremiseStatus.ESTABLISHED
              for row in rows.values()) == 7)
    check("C3 the all-n family is supporting rather than branch-critical",
          rows["all-n-cancellation-family"].role is gk.PremiseRole.SUPPORTING
          and rows["all-n-cancellation-family"].status
          is gk.PremiseStatus.SUPPORTING)
    check("C4 all-finite locality diagonalization is explicitly unavailable",
          rows["all-finite-locality-diagonal"].status
          is gk.PremiseStatus.UNAVAILABLE
          and rows["all-finite-locality-diagonal"].evidence_digest is None)
    check("C5 the all-finite negative flag is literally false with no certificate",
          negative.negative_for_all_finite_locality is False
          and negative.all_finite_locality_diagonal_certificate is None)
    check("C6 the scope quantifies over neither all presentations nor inherited syntax",
          probe.scope.all_finite_presentations_quantified is False
          and probe.scope.inherited_section1_syntax_quantified is False)
    check("C7 the artifact claims no additional positive-connectivity, coherence, or complexity corollary",
          probe.no_additional_connectivity_claim is True
          and probe.no_coherence_claim is True
          and probe.no_path_complexity_claim is True)
    check("C8 every premise identifier is unique",
          len(rows) == len(probe.premise_matrix.rows))
    check("C9 every decisive row carries a real digest",
          all(row.evidence_digest is not None
              and re.fullmatch(r"[0-9a-f]{64}", row.evidence_digest)
              for row in rows.values()
              if row.role is gk.PremiseRole.DECISIVE))
    return {
        "premise_matrix_digest": probe.premise_matrix.matrix_digest,
        "premise_statuses": tuple(
            (row.identifier, row.status.value, row.role.value)
            for row in probe.premise_matrix.rows
        ),
        "negative_for_all_finite_locality":
            negative.negative_for_all_finite_locality,
    }


def bridge_panel(probe: gk.GeometricKernelClassification) -> dict[str, object]:
    section("D. Pack/erase comparison and inherited open record")
    comparison = probe.pack_erase
    inherited = probe.inherited_connectivity
    witness = probe.decision.negative_for_m_total.decisive_witness
    check("D1 the exact Work-80 coverage object is retained",
          comparison.coverage == am.PACK_ERASE_COVERAGE
          and comparison.exact_common_domain
          == am.PACK_ERASE_COVERAGE.exact_domain)
    check("D2 endpoint and Phi squares replay on both canonical-cone endpoints",
          comparison.canonical_cone_endpoint_square is True
          and comparison.canonical_cone_phi_square is True
          and comparison.verifies(witness))
    check("D3 arbitrary Section-1 coverage is not available",
          comparison.arbitrary_section1_object_coverage_available is False)
    check("D4 inherited path transport and reflection are both unavailable",
          comparison.inherited_path_transport_theorem_available is False
          and comparison.inherited_path_reflection_theorem_available is False)
    check("D5 no coextensive or noncoverage theorem is manufactured",
          comparison.coextensive_claim is False
          and comparison.noncoverage_theorem_claimed is False)
    check("D6 the inherited stable identifier remains open",
          inherited.identifier == "rewrite.unrestricted-evaluation-connectivity"
          and inherited.status is gk.InheritedConnectivityStatus.OPEN)
    check("D7 unknown is not silently treated as false",
          inherited.unknown_treated_as_false is False
          and inherited.frozen_classification_changes_status is False)
    check("D8 all three missing bridges are named exactly",
          len(inherited.missing_bridges) == 3
          and "coverage" in inherited.missing_bridges[0]
          and "transport" in inherited.missing_bridges[1]
          and "reflection" in inherited.missing_bridges[2])

    for endpoint in (witness.source, witness.target):
        macroball = endpoint.gball.semantic_macroball.rebuild()
        erased = am.erase(macroball)
        repacked = am.pack(erased)
        check("D9/D10 independent canonical-cone endpoint roundtrip",
              am.erase(repacked) == erased
              and repacked.semantic == macroball.semantic
              and repacked.carrier == macroball.carrier)
        check("D11/D12 independent Phi-square replay",
              sp.expand(am.phi_section1(erased)
                        - am.phi_semantic(macroball)) == 0
              and sp.expand(am.phi_semantic(repacked)
                            - am.phi_section1(erased)) == 0)
    return {
        "comparison_digest": comparison.comparison_digest,
        "inherited_digest": inherited.record_digest,
        "inherited_status": inherited.status.value,
    }


def attack_panel(probe: gk.GeometricKernelClassification) -> dict[str, object]:
    section("E. Fail-closed branch, source, and scope attacks")
    decision = probe.decision
    negative = decision.negative_for_m_total

    changed = replace(decision, verdict=gk.GeometricKernelVerdict.POSITIVE)
    changed = reseal(changed, "decision_digest")
    check("E1 a negative payload cannot be relabelled positive", not changed.verifies())

    fake_positive = gk.PositiveBranchPayload("fake", "0" * 64, True)
    changed = replace(decision, positive=fake_positive)
    changed = reseal(changed, "decision_digest")
    check("E2 two simultaneous branch payloads are rejected", not changed.verifies())

    fake_open = gk.OpenBranchPayload(("missing",), ("bounded",), False)
    changed = replace(decision, open=fake_open)
    changed = reseal(changed, "decision_digest")
    check("E3 a negative verdict cannot also carry an open payload", not changed.verifies())

    union = replace(decision.branch_union, payload_presence=(True, False, False))
    union = reseal(union, "union_digest")
    check("E4 a forged branch-union selection is rejected", not union.verifies())

    changed_negative = replace(negative, negative_for_all_finite_locality=True)
    changed_negative = reseal(changed_negative, "payload_digest")
    check("E5 all-finite-locality promotion fails even after resealing",
          not changed_negative.verifies())

    changed_negative = replace(negative,
        all_finite_locality_diagonal_certificate="bounded-panel")
    changed_negative = reseal(changed_negative, "payload_digest")
    check("E6 a bounded panel cannot substitute for a diagonal certificate",
          not changed_negative.verifies())

    changed_negative = replace(negative, no_frozen_total_path=False)
    changed_negative = reseal(changed_negative, "payload_digest")
    check("E7 the decisive no-path conclusion cannot be deleted",
          not changed_negative.verifies())

    scope = replace(probe.scope,
        presentation_digest=gk.FROZEN_WORK84_CANDIDATE_DIGEST)
    scope = reseal(scope, "scope_digest")
    check("E8 the stale Work-84 presentation digest is rejected", not scope.verifies())

    scope = replace(probe.scope,
        object_class="the 36 tested tetrahedral labelings")
    scope = reseal(scope, "scope_digest")
    check("E9 a tested-panel substitution is rejected", not scope.verifies())

    scope = replace(probe.scope, arbitrary_intermediate_size=False)
    scope = reseal(scope, "scope_digest")
    check("E10 dropping arbitrary intermediate size is rejected", not scope.verifies())

    scope = replace(probe.scope, horizontal_schema_ids=("wallet",))
    scope = reseal(scope, "scope_digest")
    check("E11 inserting a conditional wallet into M_total is rejected", not scope.verifies())

    comparison = replace(probe.pack_erase,
        arbitrary_section1_object_coverage_available=True,
        inherited_path_transport_theorem_available=True,
        inherited_path_reflection_theorem_available=True,
        coextensive_claim=True)
    comparison = reseal(comparison, "comparison_digest")
    check("E12 pack/erase overpromotion fails after a fresh digest",
          not comparison.verifies(negative.decisive_witness))

    comparison = replace(probe.pack_erase, noncoverage_theorem_claimed=True)
    comparison = reseal(comparison, "comparison_digest")
    check("E13 missing coverage is not turned into a noncoverage theorem",
          not comparison.verifies(negative.decisive_witness))

    inherited = replace(probe.inherited_connectivity,
        status=gk.InheritedConnectivityStatus.REFUTED)
    inherited = reseal(inherited, "record_digest")
    check("E14 the inherited unknown cannot be relabelled false",
          not inherited.verifies(probe.pack_erase))

    inherited = replace(probe.inherited_connectivity,
        unknown_treated_as_false=True)
    inherited = reseal(inherited, "record_digest")
    check("E15 an explicit unknown-as-false attack is rejected",
          not inherited.verifies(probe.pack_erase))

    binding = replace(probe.source_binding, source_sha256="0" * 64)
    binding = reseal(binding, "binding_digest")
    check("E16 stale Work-87 source bytes are rejected", not binding.verifies(
        negative.invariant, negative.decisive_witness,
        negative.supporting_counterfamily))

    binding = replace(probe.source_binding,
        required_exports=probe.source_binding.required_exports[:-1])
    binding = reseal(binding, "binding_digest")
    check("E17 a dropped Work-87 theorem export is rejected", not binding.verifies(
        negative.invariant, negative.decisive_witness,
        negative.supporting_counterfamily))

    family = replace(negative.supporting_counterfamily,
                     infinite_zero_phi_components=False)
    check("E18 deleting the all-n consequence invalidates the support theorem",
          not family.verifies())

    replay = gk.replay_counterfamily(11, negative.supporting_counterfamily)
    replay = replace(replay, source_u=((1, (0,)),))
    replay = reseal(replay, "replay_digest")
    check("E19 a mutated counterfamily source fails independent replay",
          not replay.verifies(negative.supporting_counterfamily))

    probe_changed = replace(probe, no_coherence_claim=False)
    probe_changed = reseal(probe_changed, "classification_digest")
    check("E20 an inferred coherence conclusion is rejected", not probe_changed.verifies())

    check("E21 frozen records reject direct mutation",
          rejects(lambda: setattr(probe, "classification_digest", "0" * 64),
                  FrozenInstanceError))
    return {
        "attack_count": 21,
        "source_binding_digest": probe.source_binding.binding_digest,
    }


def repository_panel(probe: gk.GeometricKernelClassification) -> dict[str, object]:
    section("F. Repository, Lean, and manifest parity")
    required = (
        "apoly/geometric_kernel_classification.py",
        "env-lean/EnvLean/GeometricKernel.lean",
        "experiments/exp103_geometric_kernel_classification.py",
        "work-88.md",
    )
    check("F1 all four primary artifacts exist",
          all((ROOT / path).is_file() for path in required))
    root_lean = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("F2 the aggregate Lean root imports Work 88 exactly once",
          root_lean.count("import EnvLean.GeometricKernel\n") == 1)
    lean = (ROOT / required[1]).read_text(encoding="utf-8")
    check("F3 Lean defines aggregate steps and arbitrary finite paths",
          all(fragment in lean for fragment in (
              "inductive FrozenAggregateStep", "abbrev FrozenAggregatePath",
              "frozenAggregatePath_profile",
              "reorderedRotated_structural_regression",
          )))
    check("F4 Lean states the conditional certified K0 no-path theorem",
          "no_frozenAggregatePath_K0_to_GEmpty" in lean
          and "FrozenAggregateAdapter" in lean)
    check("F5 Lean keeps all-finite locality definitionally false",
          "def negativeForAllFiniteLocality : Bool := false" in lean)
    check("F6 the formal artifact contains no sorry or admitted placeholder",
          re.search(r"\b(?:sorry|admit)\b", lean.lower()) is None)
    source_hash = hashlib.sha256(
        (ROOT / "apoly/kernel_falsifier.py").read_bytes()).hexdigest()
    check("F7 the Work-87 dependency source is independently hash-bound",
          source_hash == gk.FROZEN_WORK87_SOURCE_SHA256
          == probe.source_binding.source_sha256)
    check("F8 every declared Work-87 import remains public and unique",
          len(gk.REQUIRED_WORK87_EXPORTS)
          == len(set(gk.REQUIRED_WORK87_EXPORTS))
          and all(name in gk._work87.__all__
                  for name in gk.REQUIRED_WORK87_EXPORTS))
    check("F9 the Work-88 public export list is unique and resolved",
          len(gk.__all__) == len(set(gk.__all__))
          and all(hasattr(gk, name) for name in gk.__all__))
    check("F10 the no-argument builder is deterministic and cached",
          gk.build_geometric_kernel_classification() is probe
          and probe.verifies())
    check("F11 every public probe payload is recursively immutable",
          all_frozen(probe))
    production = (ROOT / required[0]).read_text(encoding="utf-8")
    check("F12 production uses no random, numerical, or timed fallback",
          all(token not in production for token in (
              "import random", "from random", "numpy", "float(",
              "time.time", "lambdify", ".subs({sample",
          )))

    work = " ".join((ROOT / required[3]).read_text(encoding="utf-8").split())
    plain_work = work.replace("`", "")
    check("F13 the Work log records the exact selected branch and fixed scope",
          all(fragment in plain_work for fragment in (
              "negative_for_M_total", "K0", "G(empty)",
              "final Work-85 M_total",
          )))
    check("F14 the Work log retains all three central nonpromotions",
          all(fragment in plain_work for fragment in (
              "negative_for_all_finite_locality = false",
              "rewrite.unrestricted-evaluation-connectivity remains open",
              "no coherence or path-complexity",
          )))

    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    row = next(item for item in ledger["records"]
               if item["id"] == "geometry.kernel-finite-generation")
    inherited = next(item for item in ledger["records"]
                     if item["id"] == "rewrite.unrestricted-evaluation-connectivity")
    implementation = set(required)
    planned = ledger["updated_after_work"] <= 87 and row["status"] == "open"
    promoted = (
        ledger["updated_after_work"] >= 88
        and row["status"] == "refuted"
        and implementation <= set(row["evidence"])
        and implementation <= set(ledger["artifact_index"][row["id"]])
    )
    check("F15 the machine ledger permits only planned or scoped-refuted phase",
          planned or promoted)
    check("F16 the inherited unrestricted record remains machine-open",
          inherited["status"] == "open")
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage = next(line for line in coverage.splitlines()
                 if line.startswith("| 88 | `exp103` |"))
    check("F17 cumulative coverage retains one phase-aware Work-88 row",
          coverage.count("| 88 | `exp103` |") == 1
          and any(word in stage for word in ("planned", "live", "complete")))

    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required
    }
    check("F18 all four primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", value)
              for value in digests.values())
          and len(set(digests.values())) == 4)
    return {
        "artifact_digests": digests,
        "work87_source_sha256": source_hash,
        "classification_digest": probe.classification_digest,
        "ledger_phase": (ledger["updated_after_work"], row["status"]),
    }


print("Experiment 103 -- frozen geometric-kernel classification", flush=True)
_probe = gk.build_geometric_kernel_classification()
_verdict = verdict_panel(_probe)
_witness = witness_panel(_probe)
_scope = scope_panel(_probe)
_bridge = bridge_panel(_probe)
_attacks = attack_panel(_probe)
_repository = repository_panel(_probe)


EXPECTED_CHECKS = 86
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
_manifest = {
    "verdict": _verdict,
    "witness": _witness,
    "scope": _scope,
    "bridge": _bridge,
    "attacks": _attacks,
    "repository": _repository,
}
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 103 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)

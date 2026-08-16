"""Experiment 101 -- occurrence normal forms and geometric obstruction.

This no-argument Work-86 gate reconstructs the coefficient normal form without
using the production collector, replays every local occurrence step, and then
independently rebuilds the smallest failed geometric induction obligation.
The positive result is deliberately split: occurrence words are classified
exactly and Work-82 still reduces carriers inside one literal boundary fibre,
but the frozen Work-85 ``M_total`` cannot change a semantic label-incidence
profile.  Thus an all-zero tetrahedron cannot reach its requested ``G(U(B))``
endpoint even though both ``U`` and ``Phi`` are zero.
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
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import geometric_polygraph as gp  # noqa: E402
from apoly import kernel_gadgets as kg  # noqa: E402
from apoly.proof_recognition import MacroballSnapshot  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp101 accepts no arguments")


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
    payload = json.dumps(
        canonical_data(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True,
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


def independent_table(word: gn.OccurrenceWord) -> tuple[tuple[tuple[int, ...], int], ...]:
    counts: Counter[tuple[int, ...]] = Counter()
    for occurrence in word.occurrences:
        counts[tuple(sorted(occurrence.atoms))] += occurrence.sign
    return tuple(sorted((atoms, value) for atoms, value in counts.items() if value))


def independent_normal(
    table: tuple[tuple[tuple[int, ...], int], ...]
) -> tuple[tuple[int, tuple[int, ...]], ...]:
    result = []
    for atoms, coefficient in table:
        sign = 1 if coefficient > 0 else -1
        result.extend((sign, atoms) for _ in range(abs(coefficient)))
    return tuple(result)


def word_tokens(word: gn.OccurrenceWord) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((item.sign, item.atoms) for item in word.occurrences)


def independent_phi(macroball: am.Macroball) -> sp.Expr:
    labels = macroball.semantic.label_map
    total: sp.Expr = sp.Integer(0)
    for face in macroball.semantic.faces:
        product: sp.Expr = sp.Integer(1)
        for vertex in face.cycle:
            product *= labels[vertex].polynomial()
        total += product
    return sp.expand(total)


def independent_u(macroball: am.Macroball) -> tuple[tuple[int, tuple[int, ...]], ...]:
    labels = macroball.semantic.label_map
    result = []
    for face in macroball.semantic.faces:
        row = tuple(labels[vertex] for vertex in face.cycle)
        if any(label.kind is am.LabelKind.ZERO for label in row):
            continue
        sign = -1 if sum(label.kind is am.LabelKind.NEG_ONE for label in row) % 2 else 1
        atoms = tuple(sorted(
            int(label.atom_code) for label in row if label.kind is am.LabelKind.ATOM
        ))
        result.append((sign, atoms))
    return tuple(result)


def independent_incidence_profile(
    macroball: am.Macroball,
) -> tuple[tuple[str, int | None, int], ...]:
    labels = macroball.semantic.label_map
    counts: Counter[tuple[str, int | None]] = Counter()
    for face in macroball.semantic.faces:
        for vertex in face.cycle:
            label = labels[vertex]
            counts[(label.kind.value, label.atom_code)] += 1
    return tuple(sorted((kind, atom, count) for (kind, atom), count in counts.items()))


def independent_ground_incidence_profile(
    patch: gp.GroundSemanticPatch,
) -> tuple[tuple[str, int | None, int], ...]:
    labels = patch.label_map
    counts: Counter[tuple[str, int | None]] = Counter()
    for face in patch.faces:
        for vertex in face.cycle:
            label = labels[vertex]
            counts[(label.kind.value, label.atom_code)] += 1
    return tuple(sorted((kind, atom, count) for (kind, atom), count in counts.items()))


def independent_shape(macroball: am.Macroball) -> tuple[int, int, int, int, int]:
    return (
        len(macroball.semantic.vertices),
        macroball.semantic.edge_count,
        len(macroball.semantic.faces),
        len(am.tau(macroball.semantic).triangles),
        len(macroball.carrier.tetrahedra),
    )


def literal_all_zero_tetra() -> am.Macroball:
    zero = am.AtomicLabel.zero()
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(index, zero) for index in range(4)),
        (
            am.SemanticFace(0, (1, 2, 3)),
            am.SemanticFace(1, (0, 3, 2)),
            am.SemanticFace(2, (0, 1, 3)),
            am.SemanticFace(3, (0, 2, 1)),
        ),
        "all-zero-tetrahedron",
    )
    return am.canonical_macroball(sphere, am.ConeOrigin.DIRECT)


def occurrence_panel() -> dict[str, object]:
    section("A. Complete finite occurrence normalization")
    rules = tuple(gn.OccurrenceRuleKind)
    check("A1 the rule manifest has exactly four local schemas",
          tuple(row.value for row in rules) == (
              "adjacent-factor-swap", "adjacent-occurrence-swap",
              "opposite-pair-cancellation", "opposite-pair-birth",
          ))
    source = gn.OccurrenceWord((
        gn.OrderedSignedOccurrence(1, (5, 1, 5, 0)),
        gn.OrderedSignedOccurrence(-1, (0, 5, 1, 5)),
        gn.OrderedSignedOccurrence(1, ()),
        gn.OrderedSignedOccurrence(1, (3, 3)),
        gn.OrderedSignedOccurrence(-1, ()),
    ))
    certificate = gn.normalize_occurrences(source)
    table = independent_table(source)
    check("A2 the production normal-form certificate replays", certificate.verifies())
    check("A3 an independent collector matches the exact coefficient table",
          certificate.coefficient_table.entries == table)
    check("A4 an independent expansion matches the canonical word",
          word_tokens(certificate.normal_form) == independent_normal(table))
    check("A5 every displayed local step replays and preserves the independent table",
          all(step.verifies()
              and independent_table(step.source) == independent_table(step.target) == table
              for step in certificate.path.steps))
    check("A6 factor sorting, occurrence sorting, and cancellation all occur",
          {step.kind for step in certificate.path.steps} == {
              gn.OccurrenceRuleKind.ADJACENT_FACTOR_SWAP,
              gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP,
              gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION,
          })
    idempotent = gn.normalize_occurrences(certificate.normal_form)
    check("A7 normalization is literally idempotent with an empty second path",
          idempotent.normal_form == certificate.normal_form
          and idempotent.path.steps == ())
    connected = gn.connect_equal_collections(certificate.normal_form, source)
    check("A8 completeness constructs the reverse path including pair birth",
          connected.verifies()
          and gn.OccurrenceRuleKind.OPPOSITE_PAIR_BIRTH
          in {step.kind for step in connected.connecting_path.steps})
    check("A9 the connecting path retains the requested endpoint, not just its value",
          connected.connecting_path.source == certificate.normal_form
          and connected.connecting_path.target == source)
    unequal = gn.classify_occurrence_connectivity(
        (gn.OrderedSignedOccurrence(1, (2,)),),
        (gn.OrderedSignedOccurrence(-1, (2,)),),
    )
    check("A10 unequal tables return a typed invariant separation", unequal.verifies()
          and not unequal.connected and unequal.separation is not None)
    check("A11 unequal tables are rejected by the constructive connector",
          rejects(lambda: gn.connect_equal_collections(unequal.left, unequal.right),
                  ValueError, "unequal coefficient tables"))
    repeated = gn.OccurrenceWord(tuple(
        [gn.OrderedSignedOccurrence(1, (7, 7, 7))] * 41
        + [gn.OrderedSignedOccurrence(-1, (7, 7, 7))] * 17
    ))
    repeated_nf = gn.normalize_occurrences(repeated)
    check("A12 large exact coefficients retain multiplicity rather than Boolean support",
          repeated_nf.coefficient_table.entries == (((7, 7, 7), 24),)
          and len(repeated_nf.normal_form.occurrences) == 24)
    degree37 = gn.OccurrenceWord((
        gn.OrderedSignedOccurrence(1, tuple(reversed(range(37)))),
    ))
    degree37_nf = gn.normalize_occurrences(degree37)
    check("A13 degree 37 is normalized parametrically beyond any catalogue degree",
          degree37_nf.verifies()
          and degree37_nf.normal_form.occurrences[0].atoms == tuple(range(37)))
    constants = gn.connect_equal_collections(
        (
            gn.OrderedSignedOccurrence(1, ()),
            gn.OrderedSignedOccurrence(-1, ()),
        ),
        (),
    )
    check("A14 constant opposite pairs normalize to the empty zero word",
          constants.verifies() and constants.coefficient_table.entries == ())
    forged_target = replace(
        certificate.path.steps[0], target=certificate.path.steps[0].source,
    )
    check("A15 a no-op forged as an adjacent factor swap fails closed",
          not forged_target.verifies())
    swap_source = gn.OccurrenceWord((
        gn.OrderedSignedOccurrence(1, (0,)),
        gn.OrderedSignedOccurrence(1, (1,)),
        gn.OrderedSignedOccurrence(1, (2,)),
    ))
    forged_nonadjacent = gn.OccurrenceStep(
        gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP,
        swap_source,
        gn.OccurrenceWord((swap_source.occurrences[2], swap_source.occurrences[1],
                           swap_source.occurrences[0])),
        0,
    )
    check("A16 a nonadjacent whole-list permutation is not a local swap",
          not forged_nonadjacent.verifies())
    same_sign = gn.OccurrenceStep(
        gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION,
        gn.OccurrenceWord((
            gn.OrderedSignedOccurrence(1, (0,)),
            gn.OrderedSignedOccurrence(1, (0,)),
        )),
        gn.OccurrenceWord(()),
        0,
    )
    check("A17 same-sign cancellation is rejected", not same_sign.verifies())
    forged_classification = replace(unequal, connected=True, separation=None)
    check("A18 SymPy-visible inequality/equality never replaces typed path evidence",
          not forged_classification.verifies())
    check("A19 rule names contain no target-aware or whole-input macro",
          all("target" not in row.value and "whole" not in row.value
              for row in rules))
    check("A20 a malformed nested connectivity certificate returns False, not an exception",
          not replace(connected, left_normalization=object()).verifies())
    return {
        "rule_ids": tuple(row.value for row in rules),
        "normal_steps": len(certificate.path.steps),
        "degree37_steps": len(degree37_nf.path.steps),
        "large_coefficient": repeated_nf.coefficient_table.entries,
    }


def frozen_presentation_panel(probe: gn.GeometricNormalizationProbe) -> None:
    section("B. Frozen Work-85 move theory and invariant")
    theorem = probe.invariant_theorem
    total = kg.build_total_move_presentation()
    work85 = kg.build_kernel_gadget_probe()
    check("B1 the exact Work-85 final digest is accepted",
          theorem.total_digest == total.total_digest
          == gn.FROZEN_WORK85_TOTAL_DIGEST)
    check("B2 the earlier candidate digest remains distinct and rejected",
          theorem.candidate_digest == gn.FROZEN_WORK84_CANDIDATE_DIGEST
          and theorem.candidate_digest != theorem.total_digest
          and total.work87_guard.rejects_candidate())
    check("B3 the final horizontal family is literally empty",
          theorem.horizontal_schema_ids == total.horizontal.selected_schemas == ())
    check("B4 all four and only four Work-82 vertical schemas are retained",
          theorem.vertical_schema_ids == tuple(row.identifier for row in bf.M_V)
          and len(theorem.vertical_schema_ids) == 4)
    check("B5 E_geom has exactly the two oriented structural reindexings",
          theorem.structural_equation_ids == (
              "struct.orientation-preserving-reindex.forward",
              "struct.orientation-preserving-reindex.reverse",
          ))
    check("B6 each structural equation explicitly preserves every ground label",
          all(row.verifies() and all(
              row.source.label_map[left] == row.target.label_map[right]
              for left, right in row.vertex_bijection
          ) for row in total.structural_theory.equations))
    independent_structural_profiles = tuple(
        (row.identifier,
         independent_ground_incidence_profile(row.source),
         independent_ground_incidence_profile(row.target))
        for row in total.structural_theory.equations
    )
    check("B7 every E_geom row independently preserves face-label incidences",
          theorem.structural_face_incidence_profiles
          == independent_structural_profiles
          and all(source == target
                  for _, source, target in independent_structural_profiles))
    census = theorem.census
    check("B8 the exact 18-row 16/2 disposition is retained",
          (census.candidate_count, census.obstructed_count,
           census.conditional_structural_count) == (18, 16, 2))
    check("B9 syntactic, orientation-refuted, horizontal, and vertical counts are exact",
          (census.syntactic_reindexing_count, census.orientation_refuted_count,
           census.horizontal_generator_count, census.vertical_schema_count)
          == (4, 2, 0, 4))
    check("B10 an independent Work-85 probe reproduces every census count",
          work85.verifies()
          and (work85.candidate_count, work85.obstructed_count,
               work85.conditional_structural_template_count,
               work85.syntactic_reindexing_count,
               work85.orientation_refuted_reindexing_count,
               work85.horizontal_generator_count, work85.vertical_schema_count)
          == (18, 16, 2, 4, 2, 0, 4))
    check("B11 the invariant theorem replays against the whole final payload",
          theorem.verifies())
    check("B12 a candidate-digest substitution invalidates the theorem",
          not replace(theorem, total_digest=theorem.candidate_digest).verifies())
    missing_structural = replace(
        theorem, structural_equation_ids=theorem.structural_equation_ids[:-1],
    )
    check("B13 omitting either E_geom direction invalidates the theorem",
          not missing_structural.verifies())
    forged_profile = replace(
        theorem,
        structural_face_incidence_profiles=(
            theorem.structural_face_incidence_profiles[0],
            theorem.structural_face_incidence_profiles[0],
        ),
    )
    check("B14 a stale or duplicated incidence-profile row fails closed",
          not forged_profile.verifies())
    check("B15 the two conditional wallets remain outside M_h and E_geom",
          census.conditional_structural_count == 2
          and len(total.horizontal.selected_schemas) == 0
          and len(total.structural_theory.equations) == 2)
    check("B16 a malformed theorem census returns False before dependent calls",
          not replace(theorem, census=object()).verifies())
    malformed_profiles = (
        (theorem.structural_equation_ids[0], [], []),
    )
    check("B17 an unhashable nested profile fails before entering the theorem cache",
          not replace(
              theorem, structural_face_incidence_profiles=malformed_profiles,
          ).verifies())
    check("B18 every E_geom row preserves literal U and Phi as well as incidences",
          all(row.source.occurrence_bag == row.target.occurrence_bag
              and sp.expand(row.source.polynomial - row.target.polynomial) == 0
              for row in total.structural_theory.equations))


def obstruction_panel(probe: gn.GeometricNormalizationProbe) -> dict[str, object]:
    section("C. Exact empty-occurrence geometric obstruction")
    certificate = probe.obstruction
    source = literal_all_zero_tetra()
    target = am.G(())
    check("C1 the public obstruction replays before derived assertions",
          certificate.verifies())
    check("C2 independent source construction matches the exact primitive snapshot",
          certificate.source == MacroballSnapshot.from_macroball(source))
    check("C3 the requested endpoint is literally G(U(source))",
          independent_u(source) == ()
          and certificate.target == MacroballSnapshot.from_macroball(am.G(am.U(source)))
          == MacroballSnapshot.from_macroball(target))
    check("C4 independent macroface evaluation gives Phi=0 at both endpoints",
          independent_phi(source) == independent_phi(target) == 0)
    check("C5 production Phi and U agree with independent reconstruction",
          am.U(source) == am.U(target) == ()
          and am.phi_semantic(source) == am.phi_semantic(target) == 0)
    source_profile = independent_incidence_profile(source)
    target_profile = independent_incidence_profile(target)
    check("C6 the independent constant incidence profiles are 12/0/0 and 6/6/0",
          source_profile == (("zero", None, 12),)
          and target_profile == (("one", None, 6), ("zero", None, 6)))
    check("C7 production invariant records match independent profiles",
          certificate.source_invariant.face_incidence_profile == source_profile
          and certificate.target_invariant.face_incidence_profile == target_profile)
    check("C8 equal V/E/F data cannot erase the label-incidence separation",
          independent_shape(source) == independent_shape(target) == (4, 6, 4, 12, 12)
          and certificate.source_invariant != certificate.target_invariant)
    check("C9 canonical oriented-map comparison independently rejects an isomorphism",
          source.semantic.canonical_key() != target.semantic.canonical_key()
          and not am.oriented_isomorphic(source, target))
    check("C10 both endpoints carry exact Work-80 cone evidence",
          source.carrier == am.canonical_carrier(source.semantic)
          and target.carrier == am.canonical_carrier(target.semantic)
          and source.evidence.semantic_digest == source.semantic.canonical_digest()
          and target.evidence.semantic_digest == target.semantic.canonical_digest())
    check("C11 both endpoints have independently replayable Work-82 fibre certificates",
          certificate.source_fibre.verifies()
          and certificate.target_fibre.verifies()
          and certificate.source_fibre.current.boundary_chain
          == certificate.source_fibre.base.oriented_tau_chain
          and certificate.target_fibre.current.boundary_chain
          == certificate.target_fibre.base.oriented_tau_chain)
    check("C12 the obstruction is the first typed empty-occurrence induction base",
          certificate.obligation is gn.NormalizationObligationKind.EMPTY_OCCURRENCE_BASE
          and "EMPTY_OCCURRENCE_BASE" in certificate.failed_stage)
    check("C13 its digest binds both snapshots, fibres, final move digest, and invariant",
          re.fullmatch(r"[0-9a-f]{64}", certificate.witness_digest) is not None
          and certificate.invariant_theorem.total_digest
          == gn.FROZEN_WORK85_TOTAL_DIGEST)
    wrong_target = replace(certificate, target=certificate.source)
    check("C14 replacing G(U(B)) by a convenient equal-Phi endpoint fails closed",
          not wrong_target.verifies())
    mutated_vertices = list(certificate.source.semantic_vertices)
    mutated_vertices[0] = (mutated_vertices[0][0], "one", None)
    forged_snapshot = replace(certificate.source, semantic_vertices=tuple(mutated_vertices))
    check("C15 a zero-to-one semantic mutation cannot retain the certificate",
          not replace(certificate, source=forged_snapshot).verifies())
    wrong_digest = replace(
        certificate,
        invariant_theorem=replace(
            certificate.invariant_theorem,
            total_digest=gn.FROZEN_WORK84_CANDIDATE_DIGEST,
        ),
    )
    check("C16 Work-84 candidate evidence cannot be passed off as final M_total evidence",
          not wrong_digest.verifies())
    check("C17 source and target names are irrelevant to the actual profile separator",
          source.semantic.name != target.semantic.name
          and source_profile != target_profile)
    check("C18 all retained obstruction data are recursively immutable",
          all_frozen(certificate))
    check("C19 a malformed primitive source returns False, not AttributeError",
          not replace(certificate, source=object()).verifies())
    return {
        "source_snapshot": certificate.source.digest,
        "target_snapshot": certificate.target.digest,
        "source_semantic": source.semantic.canonical_digest(),
        "target_semantic": target.semantic.canonical_digest(),
        "obstruction": certificate.witness_digest,
        "profiles": (source_profile, target_profile),
    }


def relative_and_family_panel(probe: gn.GeometricNormalizationProbe) -> dict[str, object]:
    section("D. Relative positive theorem and parametric cancellation family")
    relative = probe.same_fibre
    check("D1 the Work-82 same-fibre wrapper replays", relative.verifies())
    check("D2 its source and canonical target share one literal fibre base",
          relative.source.base == relative.canonical.base
          and relative.source.current.boundary_chain
          == relative.canonical.current.boundary_chain
          == relative.source.base.oriented_tau_chain)
    check("D3 the wrapper retains a RelativePachnerAdapter, not an invented path",
          type(relative.adapter) is bf.RelativePachnerAdapter
          and not hasattr(relative, "path"))
    check("D4 all nine source-specific adapter obligations replay",
          len(relative.adapter.replays) == len(bf.ALL_ADAPTER_PREDICATES) == 9
          and tuple(row.predicate_id for row in relative.adapter.replays)
          == bf.ALL_ADAPTER_PREDICATES)
    check("D5 the Casali/Pachner conclusion remains visibly imported",
          relative.adapter.casali_imported_conclusion == bf.CASALI_FIXED_BOUNDARY_IMPORT
          and relative.adapter.pachner_preservation_import == bf.PACHNER_MOVE_IMPORT)
    panel = probe.cancellation_panel
    check("D6 the cancellation panel covers small, repeated, and degree-37 cases",
          panel.degrees == (0, 1, 2, 4, 10, 37)
          and panel.invariant_theorem == probe.invariant_theorem
          and panel.invariant_theorem.total_digest == gn.FROZEN_WORK85_TOTAL_DIGEST
          and panel.verifies())
    for member in panel.members:
        source, target = member.source.rebuild(), member.target.rebuild()
        degree = member.degree
        check(f"D7.{degree} degree-{degree} source shape follows the closed formula",
              independent_shape(source)
              == (2 * degree + 7, 4 * degree + 13, 2 * degree + 8,
                  8 * degree + 26, 8 * degree + 26))
        check(f"D8.{degree} degree-{degree} pair has equal zero Phi",
              independent_phi(source) == independent_phi(target) == 0)
        check(f"D9.{degree} degree-{degree} pair is separated geometrically",
              independent_incidence_profile(source) != independent_incidence_profile(target)
              and not am.oriented_isomorphic(source, target))
        check(f"D9u.{degree} degree-{degree} pair has distinct literal U",
              independent_u(source) != independent_u(target)
              and member.source_u == am.U(source)
              and member.target_u == am.U(target) == ())
    wrong_degree = replace(panel.members[2], degree=3)
    check("D10 a stale family witness cannot be relabelled with another degree",
          not wrong_degree.verifies())
    reordered = replace(panel, members=tuple(reversed(panel.members)))
    check("D11 family permutation is rejected even though every member is valid",
          not reordered.verifies())
    stale_family_theorem = replace(
        panel,
        invariant_theorem=replace(
            panel.invariant_theorem,
            total_digest=gn.FROZEN_WORK84_CANDIDATE_DIGEST,
        ),
    )
    check("D12 the family cannot detach itself from the final M_total invariant theorem",
          not stale_family_theorem.verifies())
    check("D13 the family is Work-87 input, not a claim about every finite presentation",
          "frozen-M_total" in panel.statement
          and any("only the frozen Work-85 M_total" in row
                  for row in probe.nonclaims))
    check("D14 an unhashable family member list returns False before caching",
          not replace(panel, members=[]).verifies())
    check("D15 a foreign member object returns False before dependent access",
          not replace(panel, members=(object(),)).verifies())
    check("D16 a malformed member snapshot returns False, not AttributeError",
          not replace(panel.members[0], source=object()).verifies())
    return {
        "family": tuple((row.degree, row.digest) for row in panel.members),
        "adapter_predicates": tuple(row.predicate_id for row in relative.adapter.replays),
    }


def repository_panel(probe: gn.GeometricNormalizationProbe) -> dict[str, object]:
    section("E. Repository parity, phase gates, and nonclaims")
    required = (
        "apoly/geometric_normalization.py",
        "env-lean/EnvLean/GeometricKernelReduction.lean",
        "experiments/exp101_geometric_normalization.py",
        "work-86.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
    )
    check("E1 every Work-86 implementation, gate, log, and parity surface exists",
          all((ROOT / path).is_file() for path in required))
    audit = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("E2 Audit-4 names the production and independent Work-86 artifacts",
          all(path in audit for path in required[:3])
          and "Work 86" in audit and "occurrence normal form" in audit)
    work = " ".join((ROOT / "work-86.md").read_text(encoding="utf-8").split())
    plain_work = work.replace("`", "")
    check("E3 the Work log records both the positive algebraic theorem and negative exit",
          all(fragment in plain_work for fragment in (
              "OccurrenceConnected(a,b) iff collect(a) = collect(b)",
              "EMPTY_OCCURRENCE_BASE", "M_total = M_v", "counterexample",
          )))
    check("E4 the Work log keeps every required boundary nonclaim",
          all(fragment in plain_work for fragment in (
              "does not refute every finite local presentation",
              "occurrence connectivity is not geometric connectivity",
              "does not promote", "no path-length", "new presentation digest",
          )))
    source = (ROOT / required[0]).read_text(encoding="utf-8")
    check("E5 production uses no random, numerical, floating, or timed fallback",
          all(token not in source for token in (
              "import random", "from random", "numpy", "float(",
              "time.time", "lambdify", ".subs({sample",
          )))
    check("E6 production publishes unique fully resolved public exports",
          len(gn.__all__) == len(set(gn.__all__))
          and all(hasattr(gn, name) for name in gn.__all__))
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    row = next(item for item in ledger["records"]
               if item["id"] == "geometry.kernel-reduction")
    implementation = set(required[:4])
    planned = ledger["updated_after_work"] <= 85 and row["status"] == "open"
    promoted = (
        ledger["updated_after_work"] >= 86
        and row["status"] == "refuted"
        and implementation <= set(row["evidence"])
        and implementation <= set(ledger["artifact_index"][row["id"]])
    )
    check("E7 machine ledger permits only planned or correctly refuted Work-86 phase",
          planned or promoted)
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage = next(line for line in coverage.splitlines()
                 if line.startswith("| 86 | `exp101` |"))
    check("E8 cumulative coverage retains one phase-aware Work-86 row",
          coverage.count("| 86 | `exp101` |") == 1
          and any(word in stage for word in ("planned", "live", "complete")))
    check("E9 the public no-argument probe is deterministic, cached, and replayable",
          gn.build_geometric_normalization_probe() is probe and probe.verifies())
    check("E10 the exact nonclaims prevent horizontal, path, and universal promotion",
          probe.nonclaims == (
              "occurrence connectivity is not geometric connectivity",
              "the obstruction concerns only the frozen Work-85 M_total",
              "no conditional correction-wallet template is promoted",
              "no explicit Casali path or complexity bound is claimed",
              "repaired collars require a new presentation digest",
          ))
    check("E11 all public probe payloads are recursively immutable", all_frozen(probe))
    check("E12 frozen dataclass fields reject direct mutation",
          rejects(lambda: setattr(probe.obstruction, "witness_digest", "0" * 64),
                  FrozenInstanceError))
    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required[:4]
    }
    check("E13 all four primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", value) for value in digests.values())
          and len(set(digests.values())) == 4)
    return {
        "artifact_digests": digests,
        "total_digest": probe.invariant_theorem.total_digest,
        "obstruction_digest": probe.obstruction.witness_digest,
        "probe_digest": probe.probe_digest,
        "ledger_phase": (ledger["updated_after_work"], row["status"]),
    }


print("Experiment 101 -- occurrence normal forms and geometric obstruction", flush=True)
_occurrence = occurrence_panel()
_probe = gn.build_geometric_normalization_probe()
check("P1 the complete public Work-86 probe replays", _probe.verifies())
frozen_presentation_panel(_probe)
_obstruction = obstruction_panel(_probe)
_family = relative_and_family_panel(_probe)
_repository = repository_panel(_probe)


EXPECTED_CHECKS = 108
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
_manifest = {
    "occurrence": _occurrence,
    "obstruction": _obstruction,
    "relative_and_family": _family,
    "repository": _repository,
}
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 101 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)

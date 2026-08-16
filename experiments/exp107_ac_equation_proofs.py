"""Experiment 107 -- proof-producing AC-modulo presentation.

This no-argument gate rebuilds the independent raw overlap inventories, the
complete 814/190 legacy transport, and the exact hypothesis ledger for
``P_AC=(R,E,S)``.  Its negative controls keep groupoidal AC paths separate
from the nonterminating displayed orientation and endpoint joins separate from
coherence cells.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import ac_completion as completion  # noqa: E402
from apoly import ac_equation_proofs as proofs  # noqa: E402
from apoly import ac_rewrite as legacy  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp107 accepts no arguments")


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


def production_digest(value: object) -> str:
    return hashlib.sha256(repr(value).encode("utf-8")).hexdigest()


def reseal(record, field: str):
    provisional = replace(record, **{field: ""})
    return replace(
        provisional,
        **{field: production_digest(provisional.canonical_payload)},
    )


def manifest_digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


# Independent raw-overlap oracle.  It deliberately does not call production
# address traversal, renaming, or first_order_unifier.
def local_variables(term: legacy.Term) -> frozenset[str]:
    if isinstance(term, legacy.Var):
        return frozenset((term.name,))
    if isinstance(term, (legacy.Zero, legacy.One)):
        return frozenset()
    return local_variables(term.left) | local_variables(term.right)


def local_substitute(term: legacy.Term, mapping: dict[str, legacy.Term]):
    if isinstance(term, legacy.Var):
        return mapping.get(term.name, term)
    if isinstance(term, (legacy.Zero, legacy.One)):
        return term
    constructor = legacy.Add if isinstance(term, legacy.Add) else legacy.Mul
    return constructor(local_substitute(term.left, mapping),
                       local_substitute(term.right, mapping))


def local_rename(term: legacy.Term, prefix: str) -> legacy.Term:
    return local_substitute(
        term, {name: legacy.Var(prefix + name) for name in local_variables(term)}
    )


def local_addresses(term: legacy.Term) -> tuple[tuple[str, ...], ...]:
    found: list[tuple[str, ...]] = []

    def visit(current: legacy.Term, address: tuple[str, ...]) -> None:
        if isinstance(current, legacy.Var):
            return
        found.append(address)
        if isinstance(current, (legacy.Add, legacy.Mul)):
            visit(current.left, address + ("left",))
            visit(current.right, address + ("right",))

    visit(term, ())
    return tuple(found)


def local_subterm(term: legacy.Term, address: tuple[str, ...]) -> legacy.Term:
    current = term
    for slot in address:
        if not isinstance(current, (legacy.Add, legacy.Mul)):
            raise ValueError("local address left the raw tree")
        current = current.left if slot == "left" else current.right
    return current


def local_resolve(
    term: legacy.Term,
    bindings: dict[str, legacy.Term],
    active: frozenset[str] = frozenset(),
) -> legacy.Term:
    if isinstance(term, legacy.Var) and term.name in bindings:
        if term.name in active:
            raise ValueError("cycle in independent unifier")
        return local_resolve(bindings[term.name], bindings,
                             active | {term.name})
    if isinstance(term, (legacy.Var, legacy.Zero, legacy.One)):
        return term
    constructor = legacy.Add if isinstance(term, legacy.Add) else legacy.Mul
    return constructor(local_resolve(term.left, bindings, active),
                       local_resolve(term.right, bindings, active))


def local_unifier(left: legacy.Term, right: legacy.Term):
    domain = tuple(sorted(local_variables(left) | local_variables(right)))
    bindings: dict[str, legacy.Term] = {}
    equations = [(left, right)]
    while equations:
        first, second = equations.pop()
        first, second = local_resolve(first, bindings), local_resolve(second, bindings)
        if first == second:
            continue
        if isinstance(first, legacy.Var):
            if first.name in local_variables(second):
                return None
            bindings[first.name] = second
            continue
        if isinstance(second, legacy.Var):
            if second.name in local_variables(first):
                return None
            bindings[second.name] = first
            continue
        if type(first) is not type(second) or isinstance(
            first, (legacy.Zero, legacy.One)
        ):
            return None
        equations.extend(((first.left, second.left),
                          (first.right, second.right)))
    solved = tuple(
        (name, local_resolve(legacy.Var(name), bindings)) for name in domain
    )
    common = local_substitute(left, dict(solved))
    if common != local_substitute(right, dict(solved)):
        raise AssertionError("independent first-order unifier did not close")
    return solved, common


def local_unifier_key(unifier) -> tuple[object, ...]:
    solved, common = unifier
    return (
        tuple((name, legacy.term_key(value)) for name, value in solved),
        legacy.term_key(common),
    )


def local_strict_keys() -> frozenset[tuple[object, ...]]:
    rows = set()
    for outer_index, outer in enumerate(proofs.R_SCHEMAS):
        outer_lhs = local_rename(outer.lhs, f"rr_o{outer_index}_")
        for inner_index, inner in enumerate(proofs.R_SCHEMAS):
            inner_lhs = local_rename(inner.lhs, f"rr_i{inner_index}_")
            for address in local_addresses(outer_lhs):
                unifier = local_unifier(local_subterm(outer_lhs, address), inner_lhs)
                if unifier is not None:
                    rows.add((outer.rule.value, inner.rule.value, address,
                              local_unifier_key(unifier)))
    return frozenset(rows)


def production_strict_keys(
    rows: tuple[proofs.RawStrictBranching, ...],
) -> frozenset[tuple[object, ...]]:
    return frozenset((
        row.outer_rule.value, row.inner_rule.value,
        tuple(slot.value for slot in row.overlap_address.slots),
        (
            tuple((name, legacy.term_key(value))
                  for name, value in row.unifier.substitution.bindings),
            legacy.term_key(row.unifier.common_instance),
        ),
    ) for row in rows)


def local_mixed_keys() -> frozenset[tuple[object, ...]]:
    rows = set()
    for rule_index, rule in enumerate(proofs.R_SCHEMAS):
        rule_lhs = local_rename(rule.lhs, f"mix_r{rule_index}_")
        for equation_index, equation in enumerate(proofs.E_SCHEMAS):
            equation_lhs = local_rename(
                equation.lhs, f"mix_e{equation_index}_"
            )
            for address in local_addresses(rule_lhs):
                unifier = local_unifier(
                    local_subterm(rule_lhs, address), equation_lhs
                )
                if unifier is not None:
                    rows.add((
                        proofs.MixedBranchKind.S_OUTER_E_INNER.value,
                        rule.rule.value, equation.generator.value, address,
                        local_unifier_key(unifier),
                    ))
            for address in local_addresses(equation_lhs):
                unifier = local_unifier(
                    local_subterm(equation_lhs, address), rule_lhs
                )
                if unifier is not None:
                    rows.add((
                        proofs.MixedBranchKind.E_OUTER_S_INNER.value,
                        rule.rule.value, equation.generator.value, address,
                        local_unifier_key(unifier),
                    ))
    return frozenset(rows)


def production_mixed_keys(
    rows: tuple[proofs.RawMixedBranching, ...],
) -> frozenset[tuple[object, ...]]:
    return frozenset((
        row.kind.value, row.rewrite_rule.value, row.equation_generator.value,
        tuple(slot.value for slot in row.overlap_address.slots),
        (
            tuple((name, legacy.term_key(value))
                  for name, value in row.unifier.substitution.bindings),
            legacy.term_key(row.unifier.common_instance),
        ),
    ) for row in rows)


def presentation_panel(presentation: proofs.PACPresentation) -> dict[str, object]:
    section("A. Typed P_AC presentation")
    check("A1 the aggregate proof presentation replays", presentation.verifies())
    check("A2 P_AC names the three separately typed families",
          presentation.name == "P_AC=(R,E,S)")
    check("A3 R has exactly the four requested primary schemas",
          tuple(row.rule.value for row in presentation.r_generators)
          == ("AZ", "MO", "MZ", "D")
          and all(row.verifies() for row in presentation.r_generators))
    check("A4 E has exactly the four displayed forward schemas",
          tuple(row.generator.value for row in presentation.e_generators) == (
              "add-assoc-right", "add-comm",
              "mul-assoc-right", "mul-comm",
          ))
    check("A5 E generators retain the four legacy equation strings exactly",
          tuple(row.legacy_equation for row in presentation.e_generators)
          == tuple(legacy.AC_EQUATIONS))

    x, y, z = legacy.Var("x"), legacy.Var("y"), legacy.Var("z")
    raw = legacy.Mul(legacy.Add(x, y), z)
    address = proofs.OccurrenceAddress((proofs.AddressSlot.LEFT,))
    context = proofs.context_at(raw, address)
    check("A6 occurrence extraction retains the literal binary address",
          context.address == address
          and proofs.subterm_at(raw, address) == legacy.Add(x, y)
          and context.fill(legacy.Add(x, y)) == raw)
    changed = proofs.replace_at(raw, address, legacy.Add(y, x))
    check("A7 replacement changes only the selected raw occurrence",
          changed == legacy.Mul(legacy.Add(y, x), z)
          and changed != raw and legacy.ac_equivalent(changed, raw))
    simultaneous = proofs.raw_substitute(
        legacy.Add(legacy.Var("x"), legacy.Var("y")),
        {"x": legacy.Var("y"), "y": legacy.Var("z")},
    )
    check("A8 substitution is simultaneous rather than transitively chased",
          simultaneous == legacy.Add(legacy.Var("y"), legacy.Var("z")))
    check("A9 all four literal primary rules embed in S with empty E paths",
          len(presentation.s_certificate.primary_inclusions) == 4
          and all(row.inclusion_kind == "R-in-S-empty-E"
                  for row in presentation.s_certificate.primary_inclusions))
    check("A10 S also contains a genuine nonempty E-R-E conjugate",
          presentation.s_certificate.proper_ere_witness.inclusion_kind
          == "proper-E-R-E-conjugate"
          and len(presentation.s_certificate.proper_ere_witness
                  .pre_equations.steps) == 1)
    check("A11 every displayed S witness carries a checked legacy bridge",
          all(row.legacy_bridge.verifies()
              for row in presentation.s_certificate.primary_inclusions
              + (presentation.s_certificate.proper_ere_witness,)))
    check("A12 all three frozen Work-51/52/72 source hashes replay",
          presentation.source_pins.verifies()
          and presentation.source_pins.all_pins_match)
    return {
        "presentation_digest": presentation.presentation_digest,
        "r_count": len(presentation.r_generators),
        "e_count": len(presentation.e_generators),
    }


def equation_panel(presentation: proofs.PACPresentation) -> dict[str, object]:
    section("B. E^top compiler and failed forward orientation")
    certificate = presentation.e_certificate
    cycle = presentation.e_two_cycle
    check("B1 the groupoidal equation-presentation certificate replays",
          certificate.verifies() and certificate.groupoidal_closure_exact)
    a, b, c = legacy.Var("a"), legacy.Var("b"), legacy.Var("c")
    panels = (
        (legacy.Add(legacy.Add(a, b), c), legacy.Add(c, legacy.Add(b, a))),
        (legacy.Mul(a, legacy.Mul(c, b)), legacy.Mul(legacy.Mul(b, a), c)),
        (legacy.Add(legacy.Mul(b, a), c), legacy.Add(c, legacy.Mul(a, b))),
    )
    paths = tuple(proofs.compile_equality(left, right) for left, right in panels)
    check("B2 recursive E^top compilation handles nested ADD and MUL panels",
          all(path.verifies() and path.source == left and path.target == right
              for path, (left, right) in zip(paths, panels)))
    check("B3 E^top compilation refuses a non-AC equation",
          rejects(lambda: proofs.compile_equality(a, legacy.Add(a, b)),
                  ValueError, "exactly legacy AC"))
    inverse = paths[0].inverse()
    round_trip = proofs.compose_e_paths(paths[0], inverse)
    check("B4 typed inversion and path composition preserve literal endpoints",
          inverse.source == paths[0].target
          and round_trip.source == round_trip.target == paths[0].source
          and round_trip.verifies())
    check("B5 the selected commutativity witness is a nontrivial two-cycle",
          cycle.verifies() and cycle.source != cycle.middle
          and cycle.cycle_path.target == cycle.source)
    check("B6 both cycle edges use the displayed forward orientation",
          cycle.all_edges_forward
          and all(step.direction is proofs.EquationDirection.FORWARD
                  for step in cycle.cycle_path.steps))
    identity = proofs.e_top_path(cycle.source, ())
    check("B7 equal endpoints do not identify distinct proof paths",
          identity.source == cycle.cycle_path.source
          and identity.target == cycle.cycle_path.target
          and identity.steps != cycle.cycle_path.steps
          and identity.path_digest != cycle.cycle_path.path_digest)
    statuses = {row.identifier: row.status for row in presentation.dispositions}
    check("B8 literal oriented-E termination is failed by witness",
          statuses["literal-oriented-E-termination"]
          is proofs.HypothesisStatus.FAILED)
    check("B9 literal oriented-E convergence fails with the same exact boundary",
          statuses["literal-oriented-E-convergence"]
          is proofs.HypothesisStatus.FAILED
          and certificate.oriented_convergence_claim is False)
    check("B10 only groupoidal E^top canonicalization is reported proved",
          statuses["Etop-canonicalization-compiler"]
          is proofs.HypothesisStatus.PROVED
          and certificate.groupoidal_closure_exact
          and not certificate.oriented_convergence_claim)
    return {
        "e_certificate_digest": certificate.certificate_digest,
        "cycle_digest": cycle.cycle_digest,
        "compiled_lengths": [len(path.steps) for path in paths],
    }


def termination_resource_panel(
    presentation: proofs.PACPresentation,
) -> dict[str, object]:
    section("C. Symbolic termination, grading, and resource management")
    termination = presentation.s_certificate.symbolic_termination
    resources = presentation.resource_management
    check("C1 symbolic S termination covers all substitutions and contexts",
          termination.verifies() and termination.all_raw_substitutions
          and termination.all_raw_contexts and termination.all_s_steps)
    check("C2 the termination certificate is explicitly not ground-only",
          termination.ground_only is False)
    check("C3 all four exact symbolic root-drop formulas are retained",
          tuple((row[0].value, row[1], row[2])
                for row in termination.root_drop_formulas) == (
                    ("AZ", "3", 3), ("MO", "W(x)", 2),
                    ("MZ", "2*W(x)-2", 2), ("D", "W(x)-1", 1),
                ))
    check("C4 every generic primary inclusion passes the universal step checker",
          all(termination.verifies_step(row)
              for row in presentation.s_certificate.primary_inclusions))
    x, y, z = legacy.Var("cx"), legacy.Var("cy"), legacy.Var("cz")
    contextual = proofs.raw_r_step(
        proofs.R_SCHEMAS[3],
        proofs.RawSubstitution.from_mapping({"x": x, "y": y, "z": z}),
        proofs.RawContext((proofs.ContextFrame(
            proofs.ContextFrameKind.ADD_RIGHT, legacy.Var("outside")
        ),)),
    )
    contextual_s = proofs.primary_in_s(contextual)
    check("C5 a nontrivial raw contextual distributivity instance decreases",
          contextual.address != proofs.ROOT_ADDRESS
          and termination.verifies_step(contextual_s))
    check("C6 E^top preserves W on every compiled regression path",
          all(legacy.termination_weight(step.source)
              == legacy.termination_weight(step.target)
              for step in proofs.compile_equality(
                  legacy.Add(x, y), legacy.Add(y, x)).steps))
    check("C7 the resource presentation has copy, erase, and swap cells",
          resources.verifies()
          and tuple(row.kind.value for row in resources.cells)
          == ("copy", "erase", "swap"))
    translations = {row.rule: row for row in resources.translations}
    check("C8 MZ erases x while D copies and routes x",
          translations[proofs.PrimaryRule.MUL_ZERO].resource_cells
          == ("resource.erase:x",)
          and translations[proofs.PrimaryRule.DISTRIBUTE].resource_cells
          == ("resource.copy:x", "resource.swap:route-x-y-x-z"))
    check("C9 all translations retain categorical whiskering",
          all("one-hole contexts" in row.categorical_whiskering
              for row in resources.translations))
    grade = proofs.term_grade(legacy.Mul(legacy.Add(x, legacy.ZERO), y))
    check("C10 the raw grading includes the exact termination weight",
          grade.termination_weight
          == legacy.termination_weight(legacy.Mul(legacy.Add(x, legacy.ZERO), y))
          and grade.variables == 2 and grade.constructors == 2)
    return {
        "termination_digest": termination.certificate_digest,
        "resource_digest": resources.presentation_digest,
    }


def critical_panel(presentation: proofs.PACPresentation) -> dict[str, object]:
    section("D. Independent raw strict and mixed critical inventories")
    inventory = presentation.critical_inventory
    strict = proofs.raw_strict_branchings()
    mixed = proofs.raw_mixed_branchings()
    joins = proofs.raw_strict_joins()
    local_strict = local_strict_keys()
    local_mixed = local_mixed_keys()
    strict_keys = production_strict_keys(strict)
    mixed_keys = production_mixed_keys(mixed)
    check("D1 experiment-local traversal and unification recover exact raw sets",
          local_strict == strict_keys and local_mixed == mixed_keys)
    check("D2 raw generator counts are independently rebuilt as 5 and 22",
          len(strict) == inventory.strict_count_from_rebuild == 5
          and len(mixed) == inventory.mixed_count_from_rebuild == 22
          and len(local_strict) == 5 and len(local_mixed) == 22)
    check("D3 every raw strict branching replays both S branches",
          all(row.verifies() and row.outer_branch.source == row.inner_branch.source
              for row in strict))
    check("D4 every raw mixed branching replays one S and one forward-E branch",
          all(row.verifies() and row.s_branch.source == row.e_branch.source
              for row in mixed))
    check("D5 raw critical digests are unique within and across families",
          len({row.branching_digest for row in strict + mixed})
          == len(strict) + len(mixed))
    check("D6 every critical retains an executable first-order unifier",
          all(row.unifier.verifies() for row in strict + mixed))
    check("D7 every raw orbit map retains its literal indexed member",
          all(row.orbit.members == (row.branching_digest,)
              for row in strict + mixed))
    check("D8 raw stabilizers are exactly the identity in the declared action",
          all(row.orbit.stabilizer_words == ("identity",)
              for row in strict + mixed))
    check("D9 both mixed branching directions occur",
          {row.kind for row in mixed} == set(proofs.MixedBranchKind))
    check("D10 every raw strict branching has a two-sided endpoint join",
          len(joins) == len(strict)
          and all(join.verifies(branching)
                  for join, branching in zip(joins, strict)))
    check("D11 raw joins return horizontal S and vertical E^top paths",
          all(row.left_normalization.horizontal.verifies()
              and row.left_normalization.vertical.verifies()
              and row.right_normalization.horizontal.verifies()
              and row.right_normalization.vertical.verifies()
              for row in joins))
    check("D12 endpoint joins remain explicitly cell-free",
          all(row.endpoint_join_only and row.filler_cell is None for row in joins)
          and presentation.endpoint_joins_are_cells is False)
    check("D13 the finite cut is not promoted to all E-R-E prefixes",
          inventory.complete_for_declared_generator_cut
          and not inventory.complete_for_all_ere_prefixes
          and len(strict) != 190 and len(mixed) != 814)
    independent_set_digest = production_digest((
        tuple(sorted(local_strict, key=repr)),
        tuple(sorted(local_mixed, key=repr)),
    ))
    production_set_digest = production_digest((
        tuple(sorted(strict_keys, key=repr)),
        tuple(sorted(mixed_keys, key=repr)),
    ))
    check("D14 independent and production critical-set digests agree exactly",
          independent_set_digest == production_set_digest)
    return {
        "critical_digest": inventory.certificate_digest,
        "strict_count": len(strict),
        "mixed_count": len(mixed),
        "independent_set_digest": independent_set_digest,
    }


def transport_panel(presentation: proofs.PACPresentation) -> dict[str, object]:
    section("E. Complete 814/190 legacy transport")
    table = presentation.legacy_transport
    origins = completion.strict_critical_origins()
    schemes = completion.strict_critical_schemes()
    check("E1 the legacy source independently rebuilds 814 origins and 190 schemes",
          len(origins) == 814 and len(schemes) == 190)
    check("E2 the transport table has one row for every rebuilt record",
          len(table.origin_rows) == len(origins)
          and len(table.scheme_rows) == len(schemes))
    check("E3 no legacy row was silently dropped or failed to lift",
          table.lifted_origin_count == 814 and table.failed_origin_count == 0
          and table.lifted_scheme_count == 190
          and table.failed_scheme_count == 0)
    check("E4 every origin and scheme row replays its typed lift",
          all(row.verifies() for row in table.origin_rows + table.scheme_rows))
    members = [member for orbit in table.orbit_maps
               for member in orbit.member_origin_indices]
    check("E5 the explicit orbit map covers every origin exactly once",
          len(members) == len(set(members)) == 814
          and sorted(members) == list(range(814)))
    check("E6 all 190 orbit maps retain the exact legacy quotient relation",
          len(table.orbit_maps) == 190
          and all(orbit.verifies() for orbit in table.orbit_maps))
    check("E7 endpoint branch-exchange stabilizers recover all 25 trivial schemes",
          sum(orbit.stabilizer_words == ("identity", "branch-exchange")
              for orbit in table.orbit_maps)
          == sum(scheme.trivial for scheme in schemes) == 25)
    check("E8 every transported origin retains its explicit AC unifier",
          all(row.lifted is not None
              and row.lifted.unifier == origins[row.record_index].unifier
              for row in table.origin_rows))
    check("E9 every lifted branch has a literal raw occurrence address",
          all(isinstance(step.primary.address, proofs.OccurrenceAddress)
              for row in table.origin_rows if row.lifted is not None
              for step in (row.lifted.outer_branch, row.lifted.inner_branch)))
    joins = tuple(row.join for row in table.scheme_rows if row.join is not None)
    check("E10 all 190 scheme joins contain both normalization sides",
          len(joins) == 190
          and all(join.left.verifies() and join.right.verifies()
                  for join in joins))
    check("E11 raw horizontal paths retain all 1,016 compressed legacy steps",
          sum(len(join.left.horizontal.steps) + len(join.right.horizontal.steps)
              for join in joins) == 1016)
    check("E12 every transported join also stores both vertical E^top paths",
          all(join.left.vertical.verifies() and join.right.vertical.verifies()
              and join.left.vertical.target == join.common_target
              and join.right.vertical.target == join.common_target
              for join in joins))
    check("E13 transported joins are endpoints, never inferred filler cells",
          all(join.endpoint_join_only and join.filler_cell is None
              for join in joins))
    check("E14 all row certificates have distinct deterministic digests",
          len({row.row_digest for row in table.origin_rows + table.scheme_rows})
          == 1004)
    check("E15 transported raw sources and targets equal their retained rows literally",
          all(row.lifted is not None
              and row.lifted.outer_branch.target == row.lifted.outer_target
              and row.lifted.inner_branch.target == row.lifted.inner_target
              for row in table.origin_rows + table.scheme_rows))
    replayed = tuple(
        completion.replay_critical_origin(origin.origins[0])
        for origin in origins
    )
    check("E16 every origin row binds the exact independently replayed metadata",
          all(row.lifted is not None
              and row.lifted.legacy_record == replayed[row.record_index]
              and row.lifted.retained_origin
              == origins[row.record_index].origins[0]
              for row in table.origin_rows))
    origin_index = {row.origins[0]: index for index, row in enumerate(origins)}
    independent_partition = tuple(
        tuple(sorted(origin_index[origin] for origin in scheme.origins))
        for scheme in schemes
    )
    check("E17 the experiment-local 190-part partition equals every orbit map",
          independent_partition
          == tuple(orbit.member_origin_indices for orbit in table.orbit_maps))
    check("E18 every representative assignment is the exact rebuilt scheme",
          all(row.lifted is not None
              and row.lifted.legacy_record == schemes[row.record_index]
              and row.lifted.retained_origin == schemes[row.record_index].origins[0]
              for row in table.scheme_rows))
    origin_inventory_digest = production_digest((
        "work92-rebuilt-origin-inventory-v1",
        tuple(row.legacy_record_digest for row in table.origin_rows),
    ))
    scheme_inventory_digest = production_digest((
        "work92-rebuilt-scheme-inventory-v1",
        tuple(row.legacy_record_digest for row in table.scheme_rows),
    ))
    check("E19 independently sealed rebuilt inventory digests agree",
          origin_inventory_digest == table.rebuilt_origin_inventory_digest
          and scheme_inventory_digest == table.rebuilt_scheme_inventory_digest)
    from collections import Counter
    image_fibres = Counter(
        row.lifted.provenance_image_digest
        for row in table.origin_rows if row.lifted is not None
    )
    check("E20 exact provenance transport is honestly many-to-one",
          table.raw_branch_image_count == len(image_fibres) == 798
          and table.provenance_collision_fibre_count
          == sum(size > 1 for size in image_fibres.values()) == 16
          and table.maximum_provenance_fibre_size
          == max(image_fibres.values()) == 2
          and table.distinct_provenance_claim is False)
    return {
        "transport_digest": table.table_digest,
        "origin_count": len(table.origin_rows),
        "scheme_count": len(table.scheme_rows),
        "compressed_join_steps": 1016,
    }


def attack_panel(presentation: proofs.PACPresentation) -> dict[str, object]:
    section("F. Adversarial scope and proof-path controls")
    proper = presentation.s_certificate.proper_ere_witness
    malformed_s = replace(proper, target=legacy.Var("disconnected-target"))
    malformed_s = reseal(malformed_s, "step_digest")
    check("F1 an S edge with a disconnected E-R-E decomposition is rejected",
          not malformed_s.verifies())
    malformed_bridge = replace(
        proper.legacy_bridge, raw_target=legacy.Var("forged-target")
    )
    malformed_bridge = reseal(malformed_bridge, "bridge_digest")
    forged_s = replace(proper, legacy_bridge=malformed_bridge)
    forged_s = reseal(forged_s, "step_digest")
    check("F2 an S edge without its genuine StepAC bridge is rejected",
          not forged_s.verifies())
    inverse_comm = presentation.e_two_cycle.first.inverse()
    check("F3 a groupoidal inverse is not relabelled as forward oriented E",
          inverse_comm.verifies()
          and inverse_comm.direction is proofs.EquationDirection.INVERSE
          and inverse_comm.direction is not proofs.EquationDirection.FORWARD)
    primary = presentation.s_certificate.primary_inclusions[0].primary
    drifted = replace(
        primary,
        address=proofs.OccurrenceAddress((proofs.AddressSlot.RIGHT,)),
    )
    drifted = reseal(drifted, "step_digest")
    check("F4 an occurrence address changed after AC manipulation is rejected",
          not drifted.verifies())
    check("F5 a legacy quotient orbit cannot be counted as a new raw critical",
          presentation.critical_inventory.strict_count_from_rebuild == 5
          and len(presentation.legacy_transport.scheme_rows) == 190
          and presentation.critical_inventory.indexed_scope
          != presentation.legacy_transport.orbit_maps[0].quotient_relation)
    join_row = next(
        row for row in presentation.legacy_transport.scheme_rows
        if row.lifted is not None
        and row.lifted.outer_target != row.lifted.inner_target
    )
    join = join_row.join
    assert join is not None
    one_sided = replace(join, right=join.left)
    one_sided = reseal(one_sided, "join_digest")
    lifted = join_row.lifted
    assert lifted is not None
    check("F6 a join with the wrong second side is rejected",
          not one_sided.verifies(lifted))
    ground_only = replace(
        presentation.s_certificate.symbolic_termination, ground_only=True
    )
    ground_only = reseal(ground_only, "certificate_digest")
    check("F7 a ground-only termination certificate cannot pass as symbolic",
          not ground_only.verifies())
    missing_resource = replace(
        presentation.resource_management,
        cells=presentation.resource_management.cells[:-1],
    )
    missing_resource = reseal(missing_resource, "presentation_digest")
    check("F8 deleting the swap resource cell invalidates the translation",
          not missing_resource.verifies())
    interface = presentation.tietze_interfaces[0]
    fake_tietze = replace(interface, complete=True, transfer_claim=True)
    fake_tietze = reseal(fake_tietze, "interface_digest")
    check("F9 object/generator maps alone cannot claim a finite-Tietze transfer",
          not fake_tietze.verifies()
          and not interface.complete and not interface.transfer_claim)
    fake_cell = replace(join, endpoint_join_only=False, filler_cell="forged-cell")
    fake_cell = reseal(fake_cell, "join_digest")
    check("F10 endpoint equality cannot be promoted to a filler cell",
          not fake_cell.verifies(lifted))
    stale_pin = replace(
        presentation.source_pins, ac_completion_sha256="0" * 64
    )
    check("F11 a stale predecessor source pin is rejected",
          not stale_pin.verifies())
    convergent = replace(
        presentation.e_certificate, oriented_convergence_claim=True
    )
    convergent = reseal(convergent, "certificate_digest")
    check("F12 the symmetric compiler cannot certify oriented convergence",
          not convergent.verifies())
    identity = proofs.e_top_path(presentation.e_two_cycle.source, ())
    check("F13 two proofs with equal endpoints remain different typed paths",
          identity.path_digest != presentation.e_two_cycle.cycle_path.path_digest)
    check("F14 frozen certificates reject direct mutation",
          rejects(lambda: setattr(presentation, "presentation_digest", "0" * 64),
                  FrozenInstanceError))

    table = presentation.legacy_transport
    first_row = table.origin_rows[0]
    assert first_row.lifted is not None
    forged_lift = replace(first_row.lifted, occurrence="FORGED_OCCURRENCE")
    forged_lift = reseal(forged_lift, "branching_digest")
    forged_row = replace(first_row, lifted=forged_lift)
    forged_row = reseal(forged_row, "row_digest")
    forged_table = replace(
        table, origin_rows=(forged_row,) + table.origin_rows[1:]
    )
    forged_table = reseal(forged_table, "table_digest")
    check("F15 forged occurrence metadata fails lift, row, and table replay",
          not forged_lift.verifies()
          and not forged_row.verifies()
          and not forged_table.verifies())

    left_orbit, right_orbit = next(
        (left, right)
        for left in table.orbit_maps for right in table.orbit_maps
        if left.scheme_index < right.scheme_index
        and left.member_origin_indices != right.member_origin_indices
    )
    swapped_left = replace(
        left_orbit,
        member_origin_indices=right_orbit.member_origin_indices,
        member_origin_digests=right_orbit.member_origin_digests,
    )
    swapped_left = reseal(swapped_left, "orbit_digest")
    swapped_right = replace(
        right_orbit,
        member_origin_indices=left_orbit.member_origin_indices,
        member_origin_digests=left_orbit.member_origin_digests,
    )
    swapped_right = reseal(swapped_right, "orbit_digest")
    swapped_orbits = list(table.orbit_maps)
    swapped_orbits[left_orbit.scheme_index] = swapped_left
    swapped_orbits[right_orbit.scheme_index] = swapped_right
    swapped_table = replace(table, orbit_maps=tuple(swapped_orbits))
    swapped_table = reseal(swapped_table, "table_digest")
    check("F16 swapping exact orbit-member sets between representatives is rejected",
          swapped_left.verifies() and swapped_right.verifies()
          and not swapped_table.verifies())

    reassigned_index = next(
        orbit.scheme_index for orbit in table.orbit_maps
        if first_row.record_index not in orbit.member_origin_indices
    )
    reassigned_row = replace(first_row, scheme_index=reassigned_index)
    reassigned_row = reseal(reassigned_row, "row_digest")
    reassigned_table = replace(
        table, origin_rows=(reassigned_row,) + table.origin_rows[1:]
    )
    reassigned_table = reseal(reassigned_table, "table_digest")
    check("F17 resealed origin-to-scheme reassignment is rejected",
          reassigned_row.verifies() and not reassigned_table.verifies())

    join_row_with_path = next(
        row for row in table.scheme_rows
        if row.join is not None and row.join.legacy_join.left_path
    )
    exact_join = join_row_with_path.join
    exact_lift = join_row_with_path.lifted
    assert exact_join is not None and exact_lift is not None
    malformed_legacy_join = replace(exact_join.legacy_join, left_path=())
    malformed_join = replace(exact_join, legacy_join=malformed_legacy_join)
    malformed_join = reseal(malformed_join, "join_digest")
    check("F18 a resealed legacy join not matching the raw retained paths is rejected",
          not malformed_join.verifies(exact_lift))

    resources = presentation.resource_management
    mz_translation = resources.translations[2]
    forged_counts = replace(
        mz_translation, lhs_variable_counts=(("x", 99),)
    )
    forged_translations = (
        resources.translations[:2] + (forged_counts,)
        + resources.translations[3:]
    )
    forged_resource_counts = replace(
        resources, translations=forged_translations
    )
    forged_resource_counts = reseal(
        forged_resource_counts, "presentation_digest"
    )
    check("F19 forged variable multiplicities are rejected against R_SCHEMAS",
          not forged_resource_counts.verifies())

    distribute_translation = resources.translations[3]
    forged_copy = replace(
        distribute_translation.resource_uses[0], cell=resources.cells[1]
    )
    forged_distribute = replace(
        distribute_translation,
        resource_uses=(forged_copy,) + distribute_translation.resource_uses[1:],
    )
    forged_resource_cell = replace(
        resources,
        translations=resources.translations[:3] + (forged_distribute,),
    )
    forged_resource_cell = reseal(
        forged_resource_cell, "presentation_digest"
    )
    check("F20 a wrong typed copy/erase cell in D is rejected",
          not forged_resource_cell.verifies())

    reindexed_lift = replace(first_row.lifted, record_index=1)
    reindexed_lift = reseal(reindexed_lift, "branching_digest")
    reindexed_row = replace(first_row, lifted=reindexed_lift)
    reindexed_row = reseal(reindexed_row, "row_digest")
    check("F21 a lifted payload index must equal its enclosing row index",
          reindexed_lift.verifies() and not reindexed_row.verifies())

    failure = proofs.NamedLiftFailure(
        first_row.record_kind, first_row.record_index,
        first_row.legacy_record_digest, "raw branching lift",
        "SyntheticReviewFailure", "typed failure-branch binding control", "",
    )
    failure = reseal(failure, "failure_digest")
    bound_failure_row = replace(
        first_row, status=proofs.LiftStatus.NAMED_FAILURE,
        lifted=None, join=None, failure=failure,
    )
    bound_failure_row = reseal(bound_failure_row, "row_digest")
    wrong_failure = replace(
        failure, record_index=first_row.record_index + 1,
        legacy_record_digest="0" * 64,
        phase="raw branching/join lift",
    )
    wrong_failure = reseal(wrong_failure, "failure_digest")
    wrong_failure_row = replace(bound_failure_row, failure=wrong_failure)
    wrong_failure_row = reseal(wrong_failure_row, "row_digest")
    check("F22 named failures are bound to exact row kind/index/digest/phase",
          failure.verifies() and bound_failure_row.verifies()
          and not wrong_failure.verifies()
          and not wrong_failure_row.verifies())

    strict = presentation.critical_inventory.strict
    strict_swaps = []
    for row in strict:
        for donor in strict:
            if donor is row:
                continue
            forged = replace(row, unifier=donor.unifier, branching_digest="")
            forged = replace(
                forged,
                branching_digest=production_digest(forged.canonical_payload),
            )
            forged = replace(
                forged,
                orbit=replace(forged.orbit,
                              members=(forged.branching_digest,)),
            )
            strict_swaps.append(forged)
    check("F23 all 20 resealed cross-row strict unifier swaps are rejected",
          len(strict_swaps) == 20
          and all(not row.verifies() for row in strict_swaps))

    mixed = presentation.critical_inventory.mixed
    mixed_swaps = []
    for row in mixed:
        for donor in mixed:
            if donor is row:
                continue
            forged = replace(row, unifier=donor.unifier, branching_digest="")
            forged = replace(
                forged,
                branching_digest=production_digest(forged.canonical_payload),
            )
            forged = replace(
                forged,
                orbit=replace(forged.orbit,
                              members=(forged.branching_digest,)),
            )
            mixed_swaps.append(forged)
    check("F24 all 462 resealed cross-row mixed unifier swaps are rejected",
          len(mixed_swaps) == 462
          and all(not row.verifies() for row in mixed_swaps))

    scheme_row = next(
        row for row in table.scheme_rows
        if row.lifted is not None
        and len(row.lifted.legacy_record.origins) == 1
    )
    assert scheme_row.lifted is not None
    relabelled_lift = replace(
        scheme_row.lifted, record_kind="ordered-origin"
    )
    relabelled_lift = reseal(relabelled_lift, "branching_digest")
    relabelled_row = replace(
        scheme_row, record_kind="ordered-origin",
        lifted=relabelled_lift, join=None,
    )
    relabelled_row = reseal(relabelled_row, "row_digest")
    relabelled_schemes = list(table.scheme_rows)
    relabelled_schemes[scheme_row.record_index] = relabelled_row
    relabelled_table = replace(
        table, scheme_rows=tuple(relabelled_schemes)
    )
    relabelled_table = reseal(relabelled_table, "table_digest")
    check("F25 a scheme-table row cannot be relabelled as an origin row",
          relabelled_lift.verifies() and relabelled_row.verifies()
          and not relabelled_table.verifies())

    strict_row = strict[0]
    forged_strict_orbit = replace(
        strict_row.orbit, orbit_id="forged-strict-orbit"
    )
    forged_strict = replace(
        strict_row, orbit=forged_strict_orbit, branching_digest=""
    )
    forged_strict = replace(
        forged_strict,
        branching_digest=production_digest(forged_strict.canonical_payload),
    )
    forged_strict = replace(
        forged_strict,
        orbit=replace(forged_strict.orbit,
                      members=(forged_strict.branching_digest,)),
    )
    mixed_row = mixed[0]
    forged_mixed_orbit = replace(
        mixed_row.orbit, orbit_id="forged-mixed-orbit"
    )
    forged_mixed = replace(
        mixed_row, orbit=forged_mixed_orbit, branching_digest=""
    )
    forged_mixed = replace(
        forged_mixed,
        branching_digest=production_digest(forged_mixed.canonical_payload),
    )
    forged_mixed = replace(
        forged_mixed,
        orbit=replace(forged_mixed.orbit,
                      members=(forged_mixed.branching_digest,)),
    )
    check("F26 raw orbit identifiers are bound to family and row index",
          not forged_strict.verifies() and not forged_mixed.verifies())

    fdt_index, fdt = next(
        (index, row)
        for index, row in enumerate(presentation.dispositions)
        if row.identifier == "finite-derivation-type"
    )
    promoted_fdt = replace(
        fdt, status=proofs.HypothesisStatus.PROVED,
        evidence="forged finite homotopy basis",
    )
    promoted_dispositions = list(presentation.dispositions)
    promoted_dispositions[fdt_index] = promoted_fdt
    promoted_presentation = replace(
        presentation, dispositions=tuple(promoted_dispositions)
    )
    promoted_presentation = reseal(
        promoted_presentation, "presentation_digest"
    )
    check("F27 a well-typed FDT disposition cannot be promoted by resealing",
          promoted_fdt.verifies() and not promoted_presentation.verifies())

    empty_tietze = replace(presentation, tietze_interfaces=())
    empty_tietze = reseal(empty_tietze, "presentation_digest")
    check("F28 the aggregate requires the exact incomplete Tietze interfaces",
          not empty_tietze.verifies())

    forged_mz_use = replace(
        mz_translation.resource_uses[0], route="forged-erase-route"
    )
    forged_mz_translation = replace(
        mz_translation, resource_uses=(forged_mz_use,)
    )
    forged_mz_resources = replace(
        resources,
        translations=(
            resources.translations[:2] + (forged_mz_translation,)
            + resources.translations[3:]
        ),
    )
    forged_mz_resources = reseal(
        forged_mz_resources, "presentation_digest"
    )
    forged_swap_use = replace(
        distribute_translation.resource_uses[1], variable="y"
    )
    forged_d_translation = replace(
        distribute_translation,
        resource_uses=(
            distribute_translation.resource_uses[0], forged_swap_use,
        ),
    )
    forged_d_resources = replace(
        resources,
        translations=resources.translations[:3] + (forged_d_translation,),
    )
    forged_d_resources = reseal(
        forged_d_resources, "presentation_digest"
    )
    check("F29 resource routes and variables are bound to exact rule plans",
          forged_mz_use.verifies()
          and forged_mz_translation.verifies(proofs.R_SCHEMAS[2], resources.cells)
          and not forged_mz_resources.verifies()
          and forged_swap_use.verifies()
          and forged_d_translation.verifies(proofs.R_SCHEMAS[3], resources.cells)
          and not forged_d_resources.verifies())

    joins = presentation.critical_inventory.strict_joins
    unrelated_join = replace(
        joins[0], branching_digest=strict[1].branching_digest
    )
    unrelated_join = reseal(unrelated_join, "join_digest")
    check("F30 a raw endpoint join is bound to its exact strict branching",
          not unrelated_join.verifies(strict[0])
          and not unrelated_join.verifies(strict[1]))
    return {"attack_count": 30}


def repository_panel(presentation: proofs.PACPresentation) -> dict[str, object]:
    section("G. Lean, repository, and phase-aware records")
    required = (
        "apoly/ac_equation_proofs.py",
        "env-lean/EnvLean/ACProofPresentation.lean",
        "experiments/exp107_ac_equation_proofs.py",
        "work-92.md",
    )
    check("G1 all four primary Work-92 artifacts exist",
          all((ROOT / path).is_file() for path in required))
    root_lean = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("G2 the aggregate Lean root imports Work 92 exactly once",
          root_lean.count("import EnvLean.ACProofPresentation\n") == 1)
    lean = (ROOT / required[1]).read_text(encoding="utf-8")
    check("G3 the Lean artifact contains no sorry or admitted placeholder",
          "sorry" not in lean.lower() and "admit" not in lean.lower())
    check("G4 Lean retains exact E^top, S, and failed-orientation theorems",
          all(fragment in lean for fragment in (
              "theorem iff_AC", "structure SStep", "theorem sRel_wellFounded",
              "theorem orientedE_not_wellFounded",
          )))
    lean_run = subprocess.run(
        ["lake", "env", "lean", "EnvLean/ACProofPresentation.lean"],
        cwd=ROOT / "env-lean", text=True, capture_output=True,
        env={**__import__("os").environ,
             "PATH": f"{Path.home() / '.elan/bin'}:"
                     + __import__("os").environ.get("PATH", "")},
        check=False,
    )
    check("G5 the focused Lean proof artifact recompiles", lean_run.returncode == 0,
          lean_run.stderr[-300:] if lean_run.returncode else "Lean PASS")
    check("G6 every public Python export is unique and resolves",
          len(proofs.__all__) == len(set(proofs.__all__))
          and all(hasattr(proofs, name) for name in proofs.__all__))
    check("G7 the no-argument aggregate builder is deterministic and cached",
          proofs.build_pac_presentation() is presentation)
    production = (ROOT / required[0]).read_text(encoding="utf-8")
    check("G8 production uses no random, numerical, or timeout fallback",
          all(token not in production for token in (
              "import random", "from random", "numpy", "time.time", "timeout=",
          )))
    work = " ".join((ROOT / required[3]).read_text(encoding="utf-8").split())
    plain_work = work.replace("`", "")
    check("G9 the Work log records the exact positive transport counts",
          all(fragment in plain_work for fragment in (
              "814/814", "190/190", "5", "22", "P_AC=(R,E,S)",
          )))
    check("G10 the Work log retains the nonconvergence/coherence boundary",
          all(fragment in plain_work for fragment in (
              "two-cycle", "not established", "endpoint joins", "not cells",
          )))
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    row = next(record for record in ledger["records"]
               if record["id"] == "rewrite.ac-proof-presentation")
    planned = ledger["updated_after_work"] < 92 and row["status"] == "open"
    promoted = (
        ledger["updated_after_work"] >= 92
        and row["status"] in ("computed", "presentation_only")
        and set(required) <= set(row["evidence"])
        and set(required) <= set(ledger["artifact_index"][row["id"]])
    )
    check("G11 the machine ledger permits only planned or presentation-complete phase",
          planned or promoted)
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage = next(line for line in coverage.splitlines()
                 if line.startswith("| 92 | `exp107` |"))
    check("G12 cumulative coverage retains one phase-aware Work-92 row",
          coverage.count("| 92 | `exp107` |") == 1
          and any(word in stage for word in ("planned", "live", "complete")))
    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required
    }
    check("G13 all primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", value)
              for value in digests.values())
          and len(set(digests.values())) == len(digests))
    return {
        "artifact_digests": digests,
        "ledger_phase": [ledger["updated_after_work"], row["status"]],
    }


print("Experiment 107 -- proof-producing AC-modulo presentation", flush=True)
_presentation = proofs.build_pac_presentation()
_a = presentation_panel(_presentation)
_b = equation_panel(_presentation)
_c = termination_resource_panel(_presentation)
_d = critical_panel(_presentation)
_e = transport_panel(_presentation)
_f = attack_panel(_presentation)
_g = repository_panel(_presentation)


EXPECTED_CHECKS = 109
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
MANIFEST_SHA256 = manifest_digest({
    "presentation": _a, "equations": _b, "termination_resources": _c,
    "criticals": _d, "transport": _e, "attacks": _f, "repository": _g,
})
print(f"\nExperiment 107 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)

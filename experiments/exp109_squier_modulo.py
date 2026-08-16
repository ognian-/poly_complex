"""Experiment 109 -- scoped coherence and FDT dispositions.

This no-argument gate independently audits the Work-94 theorem adapters,
finite-computad distinction, scoped positive controls, six OPEN global
verdicts, and every forbidden promotion.  Failure of a sufficient theorem
route is never accepted as evidence for noncoherence or non-FDT.
"""

from __future__ import annotations

from dataclasses import replace
import hashlib
import itertools
import json
import os
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import ac_modulo_squares as squares  # noqa: E402
from apoly import audit4_contracts as contracts  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_fdt as gfdt  # noqa: E402
from apoly import geometric_interchange as interchange  # noqa: E402
from apoly import kernel_gadgets as gadgets  # noqa: E402
from apoly import squier_modulo as sm  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp109 accepts no arguments")


PASS = 0
EXPECTED_CHECKS = 142
EXPERIMENT_GATE_VERSION = "work94-exp109-phase-safe-v2"


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def digest(value: object) -> str:
    return hashlib.sha256(repr(value).encode("utf-8")).hexdigest()


def file_digest(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def json_digest(value: object, *, sort_keys: bool = True) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=sort_keys, separators=(",", ":"),
    ).encode()).hexdigest()


def reseal(record, field: str):
    provisional = replace(record, **{field: ""})
    return replace(provisional, **{field: digest(provisional.canonical_payload)})


def rejects(thunk, exception: type[BaseException] = Exception) -> bool:
    try:
        thunk()
    except exception:
        return True
    return False


PAC_EXPECTED = (
    (
        "adapter.dupont-malbos-modulo",
        "dupont_malbos.coherent_completion_modulo",
        (
            ("dm.raw-horizontal-vertical", "ac_modulo.raw_horizontal_vertical_paths",
             sm.PremiseDisposition.SATISFIED),
            ("dm.convergence-modulo", "ac_modulo.termination_confluence_modulo",
             sm.PremiseDisposition.FAILED_BY_WITNESS),
            ("dm.equation-actions", "ac_modulo.complete_equation_action_squares",
             sm.PremiseDisposition.NOT_CONSTRUCTED),
            ("dm.import", "source_trust.dupont_malbos_pin",
             sm.PremiseDisposition.SATISFIED),
        ),
    ),
    (
        "adapter.squier-fdt",
        "squier_otto_kobayashi.finite_complete_implies_fdt",
        (
            ("squier.finite-presentation", "squier_modulo.finite_string_presentation",
             sm.PremiseDisposition.SCOPE_MISMATCH),
            ("squier.raw-convergence", "squier_modulo.raw_termination_confluence",
             sm.PremiseDisposition.NOT_ESTABLISHED),
            ("squier.raw-path-data", "squier_modulo.derivation_graph_homotopy",
             sm.PremiseDisposition.NOT_ESTABLISHED),
            ("squier.import", "source_trust.squier_pin",
             sm.PremiseDisposition.SATISFIED),
        ),
    ),
    (
        "adapter.guiraud-malbos-fdt",
        "guiraud_malbos.critical_branching_fdt",
        (
            ("gm.finite-computad", "higher_rewrite.finite_computad_encoding",
             sm.PremiseDisposition.SCOPE_MISMATCH),
            ("gm.convergence", "higher_rewrite.complete_critical_branchings",
             sm.PremiseDisposition.NOT_ESTABLISHED),
            ("gm.tietze", "higher_rewrite.finite_tietze_comparison",
             sm.PremiseDisposition.INCOMPLETE),
            ("gm.import", "source_trust.guiraud_malbos_pin",
             sm.PremiseDisposition.SATISFIED),
        ),
    ),
)

GEOMETRIC_EXPECTED_STATUSES = {
    "dm.raw-horizontal-vertical": sm.PremiseDisposition.NOT_ESTABLISHED,
    "dm.convergence-modulo": sm.PremiseDisposition.NOT_ESTABLISHED,
    "dm.equation-actions": sm.PremiseDisposition.NOT_CONSTRUCTED,
    "dm.import": sm.PremiseDisposition.SATISFIED,
    "squier.finite-presentation": sm.PremiseDisposition.SCOPE_MISMATCH,
    "squier.raw-convergence": sm.PremiseDisposition.NOT_ESTABLISHED,
    "squier.raw-path-data": sm.PremiseDisposition.NOT_ESTABLISHED,
    "squier.import": sm.PremiseDisposition.SATISFIED,
    "gm.finite-computad": sm.PremiseDisposition.SATISFIED,
    "gm.convergence": sm.PremiseDisposition.NOT_ESTABLISHED,
    "gm.tietze": sm.PremiseDisposition.INCOMPLETE,
    "gm.import": sm.PremiseDisposition.SATISFIED,
}


def aggregate_panel(pac_report: sm.PACWork94,
                    geo_report: gfdt.GeometricWork94) -> None:
    section("A. Frozen sources and exact Work-94 aggregates")
    check("A1 the PAC Work-94 aggregate replays", pac_report.verifies())
    check("A2 the G_total Work-94 aggregate replays", geo_report.verifies())
    check("A3 the frozen aggregate digests are exact",
          pac_report.aggregate_digest
          == "0fdbeb2ad80222e3a6720b329e51eb25df2beb052f2ad33355181b231f465023"
          and geo_report.aggregate_digest
          == "d251268947e60e67a105c757d08e9e145d44a84866a88d1108f83436a37907bc")
    check("A4 both reports bind the exact Audit-4 contracts source",
          pac_report.audit4_contracts_sha256
          == geo_report.audit4_contracts_sha256
          == sm.FROZEN_AUDIT4_CONTRACTS_SHA256
          == gfdt.FROZEN_AUDIT4_CONTRACTS_SHA256
          == file_digest("apoly/audit4_contracts.py"))
    check("A5 PAC binds exact Work-92, Work-93, and Work-72 sources",
          pac_report.work92_source_sha256 == sm.FROZEN_WORK92_SOURCE_SHA256
          == file_digest("apoly/ac_equation_proofs.py")
          and pac_report.work93_source_sha256
          == sm.FROZEN_WORK93_AC_SOURCE_SHA256
          == file_digest("apoly/ac_modulo_squares.py")
          and pac_report.work72_source_sha256 == sm.FROZEN_WORK72_SOURCE_SHA256
          == file_digest("apoly/coherence_modulo.py"))
    check("A6 G_total binds exact Work-85 and Work-93 sources",
          geo_report.work85_source_sha256 == gfdt.FROZEN_WORK85_SOURCE_SHA256
          == file_digest("apoly/kernel_gadgets.py")
          and geo_report.work93_source_sha256
          == gfdt.FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256
          == file_digest("apoly/geometric_interchange.py"))
    check("A7 the shared Work-94 source pin is exact",
          geo_report.squier_modulo_source_sha256
          == gfdt.FROZEN_SQUIER_MODULO_SOURCE_SHA256
          == file_digest("apoly/squier_modulo.py"))
    check("A8 final G_total and geometric-atlas digests are exact",
          geo_report.presentation_digest == gfdt.FROZEN_GTOTAL_DIGEST
          and geo_report.atlas_digest == gfdt.FROZEN_GEOMETRIC_ATLAS_DIGEST)
    check("A9 both builders are deterministic cached no-argument builders",
          sm.build_pac_work94() is pac_report
          and gfdt.build_geometric_work94() is geo_report)
    check("A10 public export manifests are unique and resolve",
          len(sm.__all__) == len(set(sm.__all__))
          and len(gfdt.__all__) == len(set(gfdt.__all__))
          and all(hasattr(sm, name) for name in sm.__all__)
          and all(hasattr(gfdt, name) for name in gfdt.__all__))


def pac_adapter_panel(pac_report: sm.PACWork94) -> None:
    section("B. Exact PAC theorem-obligation matrix")
    manifest = {row.identifier: row for row in contracts.source_adapter_manifest()}
    expected_ids = tuple(item[0] for _, _, rows in PAC_EXPECTED for item in rows)
    premise_lookup = {row.identifier: row for row in pac_report.premises}
    check("B1 all twelve exact obligations occur once and in frozen order",
          len(pac_report.premises) == len(premise_lookup) == 12
          and tuple(row.identifier for row in pac_report.premises) == expected_ids)
    check("B2 the independent disposition table matches all twelve rows",
          all(premise_lookup[identifier].disposition is status
              for _, _, rows in PAC_EXPECTED
              for identifier, _predicate, status in rows))
    check("B3 every local predicate ID is verbatim from the source manifest",
          all(premise_lookup[identifier].exact_scope == predicate
              for _, _, rows in PAC_EXPECTED
              for identifier, predicate, _status in rows))
    check("B4 exactly four PAC source obligations are satisfied",
          sum(row.disposition is sm.PremiseDisposition.SATISFIED
              for row in pac_report.premises) == 4)
    failed = premise_lookup["dm.convergence-modulo"]
    check("B5 selected forward-E convergence fails by the exact witness",
          failed.disposition is sm.PremiseDisposition.FAILED_BY_WITNESS
          and failed.evidence_artifact == "apoly/ac_equation_proofs.py"
          and "two-cycle" in failed.evidence)
    check("B6 Squier finite-presentation is a scope mismatch",
          premise_lookup["squier.finite-presentation"].disposition
          is sm.PremiseDisposition.SCOPE_MISMATCH
          and "string" in premise_lookup["squier.finite-presentation"].evidence)
    check("B7 finite registry is not called a Guiraud-Malbos computad adapter",
          premise_lookup["gm.finite-computad"].disposition
          is sm.PremiseDisposition.SCOPE_MISMATCH
          and "source-compatible" in premise_lookup["gm.finite-computad"].evidence)
    check("B8 all three trust imports use the contracts source pin",
          all(premise_lookup[key].evidence_sha256
              == sm.FROZEN_AUDIT4_CONTRACTS_SHA256
              for key in ("dm.import", "squier.import", "gm.import")))
    check("B9 each source adapter retains its exact theorem and obligations",
          all(manifest[key].theorem_key == theorem
                  and tuple(row.identifier for row in manifest[key].obligations)
                  == tuple(item[0] for item in rows)
              for key, theorem, rows in PAC_EXPECTED))
    check("B10 every premise row is independently well formed",
          all(row.verifies() for row in pac_report.premises))


def pac_criterion_panel(pac_report: sm.PACWork94) -> None:
    section("C. Sufficient criteria without contraposition")
    expected = tuple((key, theorem) for key, theorem, _ in PAC_EXPECTED)
    check("C1 the three adapter keys and theorem names are verbatim",
          tuple((row.identifier, row.theorem_role)
                for row in pac_report.adapters) == expected)
    check("C2 none of the three sufficient theorem routes is applicable",
          all(not row.applicable for row in pac_report.adapters))
    check("C3 failed or unavailable premises never create a negative conclusion",
          all(not row.negative_conclusion for row in pac_report.adapters))
    check("C4 the Dupont-Malbos route records exactly one failed witness",
          pac_report.adapters[0].failed_premises
          == ("dm.convergence-modulo",)
          and pac_report.adapters[0].unavailable_premises
          == ("dm.equation-actions",))
    check("C5 the Squier route has one scope mismatch and two open rows",
          pac_report.adapters[1].failed_premises == ()
          and pac_report.adapters[1].unavailable_premises
          == ("squier.finite-presentation", "squier.raw-convergence",
              "squier.raw-path-data"))
    check("C6 the Guiraud-Malbos route retains all three unavailable rows",
          pac_report.adapters[2].failed_premises == ()
          and pac_report.adapters[2].unavailable_premises
          == ("gm.finite-computad", "gm.convergence", "gm.tietze"))
    check("C7 all adapters are marked sufficient-only",
          all(row.sufficient_only for row in pac_report.adapters))
    check("C8 no adapter returns either positive or negative global proof",
          all(not row.positive_conclusion and not row.negative_conclusion
              for row in pac_report.adapters))


def inherited_pac_panel(pac_report: sm.PACWork94) -> None:
    section("D. Exact Work-92/93 prerequisite replay")
    work92 = {row.identifier: row.status.value
              for row in pac_report.work92_dispositions}
    expected_work92 = {
        "Etop-presents-legacy-AC": "proved",
        "literal-oriented-E-termination": "failed-by-witness",
        "literal-oriented-E-convergence": "failed-by-witness",
        "Etop-canonicalization-compiler": "proved",
        "symbolic-S-termination": "proved",
        "finite-generator-critical-index": "proved",
        "all-ERE-prefix-critical-index": "not-established",
        "E-normalizing-P-and-diconvergence": "not-established",
        "coherent-extension-S(E)": "not-constructed",
        "Gamma-local-confluence-and-coherence": "not-established",
        "finite-derivation-type": "not-established",
    }
    check("D1 all eleven Work-92 dispositions replay exactly",
          work92 == expected_work92)
    prerequisites = {row.identifier: row.status.value
                     for row in pac_report.work93_prerequisites}
    check("D2 Work-93 retains the two exact failed orientation rows",
          prerequisites["oriented-E-termination"] == "failed-by-witness"
          and prerequisites["oriented-E-convergence"] == "failed-by-witness")
    check("D3 normalization and diconvergence remain unestablished",
          prerequisites["E-normalizing-P_AC"] == "not-established"
          and prerequisites["diconvergence"] == "not-established")
    check("D4 coherent S(E) remains unconstructed",
          prerequisites["coherent-extension-S(E)"] == "not-constructed")
    check("D5 the exact prerequisite/census/residual cardinalities are 5/6/3",
          len(pac_report.work93_prerequisites) == 5
          and len(pac_report.work93_census) == 6
          and len(pac_report.work93_peiffer_residuals) == 3)
    check("D6 the Work-93 boundary counts are exactly 5/22/12/32/20/1",
          tuple(row.boundary_count for row in pac_report.work93_census)
          == (5, 22, 12, 32, 20, 1))
    check("D7 only the bounded Work-72 row has one filler",
          tuple(row.filler_count for row in pac_report.work93_census)
          == (0, 0, 0, 0, 0, 1))
    check("D8 all three Peiffer residuals remain incomplete and filler-free",
          all(not row.occurrence_complete and row.filler is None
              and row.constructed_boundary_digests == ()
              for row in pac_report.work93_peiffer_residuals))


def pac_status_panel(pac_report: sm.PACWork94) -> None:
    section("E. PAC finiteness, globularization, and fail-closed status")
    finite = pac_report.finiteness
    check("E1 the local PAC registries and presentation are finite",
          finite.finite_registry and finite.finite_presentation)
    check("E2 that registry is not a source-compatible finite computad",
          not finite.finite_computad
          and finite.computad_evidence_kind is None
          and not finite.registry_alone_proves_computad)
    check("E3 no occurrence-complete, convergence, or finite-basis claim follows",
          not finite.all_derived_occurrences_enumerated
          and not finite.finite_convergence_proved
          and not finite.finite_homotopy_basis_supplied)
    globular = pac_report.globularization
    check("E4 all three typed PAC globular obligations are exact missing rows",
          globular.source_double_coherence
          is sm.PremiseDisposition.NOT_ESTABLISHED
          and globular.quotient_compatibility
          is sm.PremiseDisposition.NOT_CONSTRUCTED
          and globular.comparison_homotopies
          is sm.PremiseDisposition.INCOMPLETE)
    check("E5 the missing globular adapter has neither conclusion",
          globular.verifies() and not globular.applicable
          and not globular.positive_conclusion
          and not globular.negative_conclusion)
    check("E6 each globular OPEN blocker carries its typed adapter digest",
          all(globular.adapter_digest in blocker
              for blocker in pac_report.dispositions[1].blocking_premises))
    guard = pac_report.nonfdt_guard
    check("E7 the PAC NonFDTGuard has no universal witness",
          guard.universal_witness is None and not guard.proved_non_fdt)
    check("E8 current-atlas evidence is explicitly scoped and nonuniversal",
          guard.current_atlas_independence_only
          and "current" in guard.current_atlas_scope)
    check("E9 all three PAC global verdicts are independently OPEN",
          tuple(row.verdict for row in pac_report.dispositions)
          == (sm.GlobalVerdict.OPEN,) * 3)
    check("E10 no aggregate completion or FDT Boolean is promoted",
          not pac_report.coherent_completion_claim and not pac_report.fdt_claim)


def independent_word_replay(reduction: sm.FreeWordReduction) -> bool:
    chain = reduction.source_word
    for step in reduction.steps:
        if step.before != chain or step.suffix != ():
            return False
        if not chain or step.prefix != chain[:-1] \
                or step.applied_word != (chain[-1],):
            return False
        expected_use = (
            sm.RelatorUse.RELATOR if chain[-1][1] == -1
            else sm.RelatorUse.INVERSE_RELATOR
        )
        if step.relator_use is not expected_use or step.after != chain[:-1]:
            return False
        chain = step.after
    return chain == () and len(reduction.steps) == len(reduction.source_word)


def work72_panel(pac_report: sm.PACWork94) -> None:
    section("F. Scoped Work-72 nonabelian word decomposition")
    repair = pac_report.bounded_repair
    check("F1 the repaired bounded H1 changes exactly Z to zero",
          repair.h1_before == (1, ()) and repair.h1_after == (0, ()))
    check("F2 the primitive free-group relator is the literal g^-1 word",
          repair.free_group_generators == ("g",)
          and repair.attaching_words == ((("g", -1),),)
          and repair.primitive_relators)
    check("F3 the declared quotient group is checked only on the Work-72 scope",
          repair.quotient_group == "trivial group"
          and repair.complete_for_scope and not repair.global_transfer)
    check("F4 the explicit boundary and filler digests remain separate",
          len(repair.boundary_digests) == len(repair.filler_digests) == 1
          and repair.boundary_digests != repair.filler_digests)
    alphabet = (("g", -1), ("g", 1))
    words = tuple(
        tuple(word)
        for length in range(7)
        for word in itertools.product(alphabet, repeat=length)
    )
    reductions = tuple(sm.work72_free_word_reduction(word) for word in words)
    check("F5 the executable reducer handles all 127 ordered words of length <= 6",
          len(words) == 127 and all(row.verifies() for row in reductions))
    check("F6 an independent ordered-path replay validates every step",
          all(independent_word_replay(row) for row in reductions))
    uses = {step.relator_use for row in reductions for step in row.steps}
    check("F7 both the relator and inverse-relator directions are exercised",
          uses == set(sm.RelatorUse))
    check("F8 the production repair stores nontrivial and empty decompositions",
          tuple(len(row.steps) for row in repair.path_decompositions) == (1, 5, 0)
          and all(independent_word_replay(row)
                  for row in repair.path_decompositions))
    check("F9 the reducer rejects a wrong generator and a zero exponent",
          rejects(lambda: sm.work72_free_word_reduction((("h", 1),)), ValueError)
          and rejects(lambda: sm.work72_free_word_reduction((("g", 0),)), ValueError))
    check("F10 this positive word result remains explicitly local",
          repair.kind is sm.ScopedControlKind.POSITIVE_BOUNDED_REPAIR
          and "three-vertex" in repair.finite_scope
          and not repair.global_transfer)


def geometric_panel(geo_report: gfdt.GeometricWork94) -> None:
    section("G. G_total roles, finite computad, and exact obligation matrix")
    finite = geo_report.finiteness
    total = gadgets.build_total_move_presentation()
    indexing = total.g_total.indexing
    regression = total.g_total.regression_category
    check("G1 G_total has exact finite indexing, not merely a finite registry flag",
          finite.finite_registry and finite.finite_presentation
          and finite.finite_computad
          and finite.computad_evidence_kind
          is sm.ComputadEvidenceKind.EXACT_FINITE_INDEXING
          and not finite.registry_alone_proves_computad)
    check("G2 exact generator counts are four Mv, zero Mh, and two Egeom",
          len(finite.rewrite_generators) == 4
          and len(finite.equation_generators) == 2
          and geo_report.role_adapter.horizontal_move_candidates == ())
    check("G3 the seven exact indexing counts are 4/0/2/3/0/0/1",
          indexing is not None
          and tuple(len(rows) for rows in (
              indexing.vertical_generators,
              indexing.horizontal_generators,
              indexing.structural_equations,
              indexing.label_generators,
              indexing.context_generators,
              indexing.substitution_generators,
              indexing.whiskering_generators,
          )) == (4, 0, 2, 3, 0, 0, 1))
    check("G4 finite indexing is separate from the 2/2/0/0 regression category",
          regression is not None and regression.verifies()
          and len(regression.objects) == 2
          and len(regression.generating_one_cells) == 2
          and len(regression.confluence_cells) == 0
          and len(regression.identities_among_confluences) == 0)
    check("G5 finite computad does not claim convergence or a homotopy basis",
          not finite.finite_convergence_proved
          and not finite.finite_homotopy_basis_supplied
          and not finite.all_derived_occurrences_enumerated)
    role = geo_report.role_adapter
    check("G6 the local R/E/S adapter has exact missing/satisfied/missing roles",
          role.r_role is sm.PremiseDisposition.NOT_ESTABLISHED
          and role.e_role is sm.PremiseDisposition.SATISFIED
          and role.s_role is sm.PremiseDisposition.NOT_CONSTRUCTED)
    check("G7 no orientation, double coherence, or FDT conclusion is selected",
          not role.orientation_selected and not role.complete
          and not role.double_coherence_conclusion and not role.fdt_conclusion)
    family = geo_report.family_premises
    check("G8 the six geometric family counts are exact",
          tuple((row.schema_pair_count, row.boundary_count, row.filler_count)
                for row in family)
          == ((16, 1, 0), (0, 0, 0), (0, 0, 0),
              (8, 0, 0), (16, 1, 0), (2, 2, 0)))
    check("G9 only exact empty-Mh HH and Mv/Mh rows are satisfied",
          tuple(row.disposition for row in family)
          == (sm.PremiseDisposition.NOT_ESTABLISHED,
              sm.PremiseDisposition.SATISFIED,
              sm.PremiseDisposition.SATISFIED,
              sm.PremiseDisposition.NOT_CONSTRUCTED,
              sm.PremiseDisposition.NOT_CONSTRUCTED,
              sm.PremiseDisposition.NOT_CONSTRUCTED))
    source_rows = geo_report.source_obligations
    check("G10 every one of the twelve source obligations has one G_total audit row",
          len(source_rows) == len({row.obligation_identifier for row in source_rows}) == 12
          and {row.obligation_identifier for row in source_rows}
          == set(GEOMETRIC_EXPECTED_STATUSES))
    check("G11 the exact geometric source dispositions match independently",
          all(row.disposition is GEOMETRIC_EXPECTED_STATUSES[row.obligation_identifier]
              for row in source_rows))
    check("G12 only three trust pins plus gm.finite-computad are satisfied",
          {row.obligation_identifier for row in source_rows
           if row.disposition is sm.PremiseDisposition.SATISFIED}
          == {"dm.import", "squier.import", "gm.import", "gm.finite-computad"})
    check("G13 source predicate IDs are copied verbatim from all three manifests",
          all(row.source_predicate_id == next(
              obligation.local_predicate_id
              for adapter in contracts.source_adapter_manifest()
              if adapter.identifier == row.adapter_identifier
              for obligation in adapter.obligations
              if obligation.identifier == row.obligation_identifier
          ) for row in source_rows))
    check("G14 no complete source adapter is inferred from individual rows",
          not any(row.complete_adapter_inferred for row in source_rows)
          and not geo_report.source_adapter_audit.source_adapter_inferred
          and geo_report.source_adapter_audit.inferred_adapter_ids == ())
    check("G15 object maps, translations, and comparison homotopies are all blank",
          geo_report.source_adapter_audit.object_maps == ()
          and geo_report.source_adapter_audit.hypothesis_translations == ()
          and geo_report.source_adapter_audit.comparison_homotopies == ())
    completion = {row.identifier: row.disposition
                  for row in geo_report.completion_premises}
    check("G16 convergence, double coherence, basis, and Tietze rows remain missing",
          completion == {
              "Gtotal.selected-convergent-orientation":
                  sm.PremiseDisposition.NOT_ESTABLISHED,
              "Gtotal.double-coherence": sm.PremiseDisposition.NOT_ESTABLISHED,
              "Gtotal.finite-homotopy-basis":
                  sm.PremiseDisposition.NOT_CONSTRUCTED,
              "Gtotal.finite-Tietze-comparison": sm.PremiseDisposition.INCOMPLETE,
          })
    globular = geo_report.globularization
    check("G17 the typed G_total globular adapter has all three missing obligations",
          globular.source_double_coherence
          is sm.PremiseDisposition.NOT_ESTABLISHED
          and globular.quotient_compatibility
          is sm.PremiseDisposition.NOT_CONSTRUCTED
          and globular.comparison_homotopies
          is sm.PremiseDisposition.INCOMPLETE
          and not globular.applicable and not globular.negative_conclusion)
    check("G18 G_total's NonFDTGuard remains fail-closed",
          geo_report.nonfdt_guard.universal_witness is None
          and not geo_report.nonfdt_guard.proved_non_fdt)


def geometric_control_panel(geo_report: gfdt.GeometricWork94) -> None:
    section("H. Ground controls and the rejected all-Mv role")
    controls = geo_report.scoped_controls
    check("H1 exactly two ground boundary controls are retained",
          len(controls) == 2 and all(row.verifies() for row in controls))
    check("H2 the VV fixture has one boundary, zero fillers, and no completeness promotion",
          len(controls[0].boundary_digests) == 1
          and controls[0].filler_digests == ()
          and not controls[0].occurrence_complete)
    check("H3 both Egeom round trips are complete only for the ground registry",
          len(controls[1].boundary_digests) == 2
          and controls[1].filler_digests == ()
          and controls[1].occurrence_complete)
    check("H4 neither ground control transfers globally or claims coherence/non-FDT",
          all(not row.global_transfer and not row.coherence_claim
                  and not row.nonfdt_claim for row in controls))
    trial = geo_report.all_mv_trial
    forward, reverse = trial.retained_occurrence, trial.retained_reverse
    check("H5 the all-Mv trial retains a genuine occurrence and exact inverse",
          forward.verifies() and reverse.verifies()
          and reverse == forward.inverse())
    check("H6 its literal endpoints form the directed two-cycle",
          trial.directed_edges
          == ((forward.source.digest, forward.target.digest),
              (forward.target.digest, forward.source.digest))
          and trial.directed_two_cycle)
    check("H7 both directions use schemas in the exact Mv manifest",
          forward.kind in {row.kind for row in bf.M_V}
          and reverse.kind in {row.kind for row in bf.M_V}
          and reverse.kind is forward.kind.inverse)
    check("H8 only this provisional role is rejected",
          not trial.selected_role_well_founded and not trial.role_accepted
          and trial.rejects_only_this_role)
    check("H9 the trial makes no global nontermination/noncoherence/non-FDT claim",
          not trial.global_nontermination_claim
          and not trial.noncoherence_claim and not trial.nonfdt_claim)
    check("H10 the trial digest is absent from every global blocker",
          all(trial.trial_digest not in blocker
              for row in geo_report.dispositions
              for blocker in row.blocking_premises))
    transfer = geo_report.pac_transfer
    check("H11 PAC-to-G_total transfer remains blank in both directions",
          transfer.forward_object_map == transfer.reverse_object_map == ()
          and transfer.forward_generator_map == transfer.reverse_generator_map == ()
          and transfer.comparison_homotopies == ())
    check("H12 no finite Tietze, coherence, or FDT transfer is claimed",
          not transfer.finite_tietze_equivalence
          and not transfer.double_coherence_transfer and not transfer.fdt_transfer)


def six_verdict_panel(pac_report: sm.PACWork94,
                      geo_report: gfdt.GeometricWork94) -> None:
    section("I. Six independent global OPEN dispositions")
    rows = pac_report.dispositions + geo_report.dispositions
    expected = tuple(
        (presentation, target)
        for presentation in (sm.PresentationKind.PAC,
                              sm.PresentationKind.GEOMETRIC_TOTAL)
        for target in tuple(sm.GlobalProperty)
    )
    check("I1 the exact six presentation/property pairs occur once",
          tuple((row.presentation, row.target) for row in rows) == expected)
    check("I2 all six global verdicts are OPEN",
          all(row.verdict is sm.GlobalVerdict.OPEN for row in rows))
    check("I3 all six OPEN rows have named blockers and no proof digest",
          all(row.blocking_premises
                  and row.positive_proof_sha256 is None
                  and row.negative_proof_sha256 is None for row in rows))
    check("I4 the PAC and G_total disposition digests are disjoint",
          not ({row.disposition_digest for row in pac_report.dispositions}
               & {row.disposition_digest for row in geo_report.dispositions}))
    check("I5 no scoped repair is used as a cross-presentation transfer",
          not pac_report.bounded_repair.global_transfer
          and all(not row.global_transfer for row in geo_report.scoped_controls)
          and not geo_report.pac_transfer.fdt_transfer)
    check("I6 neither universal NonFDTGuard returns a negative theorem",
          not pac_report.nonfdt_guard.proved_non_fdt
          and not geo_report.nonfdt_guard.proved_non_fdt)
    check("I7 both exact Work-94 proof registries are empty",
          sm.registered_nonfdt_proofs() == ()
          and sm.registered_global_proofs() == ())
    check("I8 all four aggregate global-claim Booleans are false",
          not geo_report.double_coherence_claim
          and not geo_report.globular_coherence_claim
          and not geo_report.fdt_claim and not geo_report.nonfdt_claim)
    check("I9 the failed PAC sufficient criterion does not change any OPEN verdict",
          pac_report.adapters[0].failed_premises == ("dm.convergence-modulo",)
          and all(row.verdict is sm.GlobalVerdict.OPEN
                  for row in pac_report.dispositions))


def attack_panel(pac_report: sm.PACWork94,
                 geo_report: gfdt.GeometricWork94) -> None:
    section("J. Fail-closed adversarial controls")
    dm = pac_report.adapters[0]
    negative_dm = reseal(replace(dm, negative_conclusion=True), "adapter_digest")
    check("J1 a failed sufficient criterion cannot be contraposed globally",
          not negative_dm.verifies(pac_report.premises))
    fake_computad = reseal(replace(
        pac_report.finiteness, finite_computad=True,
        computad_evidence_kind=sm.ComputadEvidenceKind.FINITE_SCHEMA_POLYGRAPH,
    ), "profile_digest")
    check("J2 a finite PAC registry cannot be relabelled a finite computad",
          not fake_computad.verifies())
    erased_geometric_computad = reseal(replace(
        geo_report.finiteness, finite_computad=False,
        computad_evidence_kind=None,
    ), "profile_digest")
    check("J3 exact G_total finite indexing cannot be erased",
          not erased_geometric_computad.verifies())
    deleted_census = reseal(replace(
        pac_report, work93_census=pac_report.work93_census[:-1],
    ), "aggregate_digest")
    check("J4 deleting one exact critical-family row invalidates PAC",
          not deleted_census.verifies())
    deleted_residual = reseal(replace(
        pac_report,
        work93_peiffer_residuals=pac_report.work93_peiffer_residuals[:-1],
    ), "aggregate_digest")
    check("J5 deleting one Peiffer residual invalidates PAC",
          not deleted_residual.verifies())
    abelian_only = reseal(replace(
        pac_report.bounded_repair, path_decompositions=(),
    ), "repair_digest")
    check("J6 H1 and a relator string cannot replace word decompositions",
          not abelian_only.verifies())
    reduction = pac_report.bounded_repair.path_decompositions[1]
    first = reduction.steps[0]
    malformed_step = reseal(replace(
        first, after=first.before,
    ), "step_digest")
    check("J7 a malformed contextual word step is rejected",
          not malformed_step.verifies())
    ground_nonfdt = reseal(replace(
        geo_report.nonfdt_guard, proved_non_fdt=True,
    ), "guard_digest")
    check("J8 ground loops cannot be promoted to non-FDT",
          not ground_nonfdt.verifies())
    natural_system_route = sm.UniversalNonFDTWitness(
        pac_report.presentation_digest, True, True, True, False,
        "work-72.md", file_digest("work-72.md"), "",
    )
    natural_system_route = reseal(natural_system_route, "witness_digest")
    check("J9 the route predicate accepts natural-system non-finite generation",
          natural_system_route.universal_route_satisfied()
          and not natural_system_route.verifies())
    equivalent_route = reseal(replace(
        natural_system_route,
        identities_natural_system_not_finitely_generated=False,
        equivalent_universal_argument=True,
    ), "witness_digest")
    check("J10 the route predicate separately accepts an equivalent argument",
          equivalent_route.universal_route_satisfied()
          and not equivalent_route.verifies())
    fully_truthy = reseal(replace(
        natural_system_route, equivalent_universal_argument=True,
        proof_sha256="f" * 64,
    ), "witness_digest")
    truthy_guard = reseal(replace(
        pac_report.nonfdt_guard, universal_witness=fully_truthy,
        proved_non_fdt=True,
    ), "guard_digest")
    check("J11 an all-truthy witness with an unregistered hash proves nothing",
          fully_truthy.universal_route_satisfied()
          and not fully_truthy.verifies() and not truthy_guard.verifies())
    fake_universal = sm.UniversalNonFDTWitness(
        geo_report.presentation_digest, False, False, False, False,
        "current-atlas-only", geo_report.atlas_digest, "",
    )
    fake_universal = reseal(fake_universal, "witness_digest")
    fake_guard = reseal(replace(
        geo_report.nonfdt_guard, universal_witness=fake_universal,
        proved_non_fdt=True,
    ), "guard_digest")
    check("J12 current-atlas independence is not a universal witness",
          not fake_universal.verifies() and not fake_guard.verifies())
    transfer = geo_report.pac_transfer
    maps_are_tietze = reseal(replace(
        transfer, forward_object_map=("object-map",),
        reverse_object_map=("reverse-object-map",),
        forward_generator_map=("generator-map",),
        reverse_generator_map=("reverse-generator-map",),
        finite_tietze_equivalence=True, fdt_transfer=True,
    ), "transfer_digest")
    check("J13 functors in two directions are not a finite Tietze equivalence",
          not maps_are_tietze.verifies())
    promoted_trial = reseal(replace(
        geo_report.all_mv_trial, global_nontermination_claim=True,
    ), "trial_digest")
    check("J14 the all-Mv role trial cannot become global nontermination",
          not promoted_trial.verifies())
    open_row = geo_report.dispositions[0]
    promoted_open = reseal(replace(
        open_row, verdict=sm.GlobalVerdict.PROVED,
        blocking_premises=(), positive_proof_sha256="e" * 64,
    ), "disposition_digest")
    check("J15 OPEN rejects even an unregistered proof-shaped hash",
          not promoted_open.verifies())
    forged_globular = reseal(replace(
        geo_report.globularization, applicable=True,
        positive_conclusion=True,
    ), "adapter_digest")
    check("J16 a typed globular adapter cannot ignore missing fields",
          not forged_globular.verifies())
    wrong_transfer_digest = reseal(replace(
        transfer, geometric_presentation_digest=transfer.pac_presentation_digest,
    ), "transfer_digest")
    check("J17 one presentation digest cannot authorize cross transfer",
          not wrong_transfer_digest.verifies())
    inferred = reseal(replace(
        geo_report.source_adapter_audit,
        inferred_adapter_ids=("adapter.guiraud-malbos-fdt",),
        source_adapter_inferred=True,
    ), "audit_digest")
    check("J18 empty translations cannot be promoted to a sourced adapter",
          not inferred.verifies())
    missing_source_row = reseal(replace(
        geo_report, source_obligations=geo_report.source_obligations[:-1],
    ), "aggregate_digest")
    check("J19 omission of one geometric source obligation is visible",
          not missing_source_row.verifies())
    fake_convergence = reseal(replace(
        geo_report.finiteness, finite_convergence_proved=True,
    ), "profile_digest")
    check("J20 finite computad data cannot be relabelled convergence",
          not fake_convergence.verifies())
    fake_filler = reseal(replace(
        geo_report.scoped_controls[0], filler_digests=("0" * 64,),
    ), "control_digest")
    check("J21 a ground boundary cannot silently acquire a filler",
          not fake_filler.verifies())
    hh = geo_report.family_premises[1]
    fake_hh = reseal(replace(
        hh, vacuous=False,
    ), "premise_digest")
    check("J22 empty-Mh vacuity cannot be changed under a fresh digest",
          not fake_hh.verifies())
    vv = geo_report.family_premises[0]
    fake_vv = reseal(replace(
        vv, disposition=sm.PremiseDisposition.SATISFIED,
    ), "premise_digest")
    check("J23 one unfilled VV boundary cannot be marked satisfied",
          not fake_vv.verifies())
    wrong_reverse = reseal(replace(
        geo_report.all_mv_trial,
        retained_reverse=geo_report.all_mv_trial.retained_occurrence,
    ), "trial_digest")
    check("J24 the all-Mv cycle requires the genuine reverse occurrence",
          not wrong_reverse.verifies())
    gm = next(row for row in geo_report.source_obligations
              if row.obligation_identifier == "gm.finite-computad")
    denied_gm = reseal(replace(
        gm, disposition=sm.PremiseDisposition.SCOPE_MISMATCH,
    ), "obligation_digest")
    check("J25 exact internal finite-computad evidence cannot be erased",
          not denied_gm.verifies())
    dm_convergence = next(row for row in pac_report.premises
                          if row.identifier == "dm.convergence-modulo")
    softened = replace(
        dm_convergence, disposition=sm.PremiseDisposition.NOT_ESTABLISHED,
    )
    check("J26 the exact PAC failed witness cannot be softened to unknown",
          softened.verifies()
          and softened != sm.pac_theorem_premises()[1])
    forged_premises = list(pac_report.premises)
    forged_premises[1] = softened
    forged_pac = reseal(replace(
        pac_report, premises=tuple(forged_premises),
    ), "aggregate_digest")
    check("J27 aggregate replay rejects the softened failed witness",
          not forged_pac.verifies())


def repository_panel(pac_report: sm.PACWork94,
                     geo_report: gfdt.GeometricWork94) -> dict[str, str]:
    section("K. Predecessors, Lean, artifacts, and phase guards")
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(
        encoding="utf-8"
    ))
    phase_marker = ledger["updated_after_work"]
    required = (
        "apoly/squier_modulo.py", "apoly/geometric_fdt.py",
        "env-lean/EnvLean/SquierModulo.lean",
        "env-lean/EnvLean/GeometricFDT.lean",
        "experiments/exp109_squier_modulo.py", "work-94.md",
    )
    check("K1 all six primary Work-94 artifacts exist",
          all((ROOT / path).is_file() for path in required))
    root_lean = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("K2 the Lean root imports both Work-94 modules exactly once",
          root_lean.count("import EnvLean.SquierModulo\n") == 1
          and root_lean.count("import EnvLean.GeometricFDT\n") == 1)
    lean_sources = tuple(
        (ROOT / path).read_text(encoding="utf-8") for path in required[2:4]
    )
    forbidden = re.compile(r"\b(sorry|admit)\b|^[ \t]*axiom\b", re.MULTILINE)
    check("K3 Work-94 Lean has no sorry, admit, or custom axiom declaration",
          all(forbidden.search(source) is None for source in lean_sources))
    check("K4 the finite-basis interface uses its finite generator words",
          all(fragment in lean_sources[0] for fragment in (
              "generatorBoundary", "evaluateBoundary",
              "generatorBoundaryReplay", "decompose",
              "evaluateBoundary word = boundary", "realize",
          )))
    check("K5 Lean states selected-premise impossibility, not noncoherence",
          "noSelectedPACForwardEPremisePackage" in lean_sources[0]
          and "work72_every_freeWord_reduces" in lean_sources[0]
          and "theorem pac_noncoherent" not in lean_sources[0]
          and "theorem pac_nonFDT" not in lean_sources[0])
    check("K6 geometric Lean is conditional on occurrence plus reverse",
          "allMv_not_wellFounded_of_occurrence" in lean_sources[1]
          and "occurrence.reverse" in lean_sources[1]
          and "noAllMvAsOrientedPremisePackage_of_occurrence" in lean_sources[1])
    check("K7 finite computad and completion certificates have distinct types",
          "def exactFiniteComputadData" in lean_sources[1]
          and "structure GeometricCompletionCertificates" in lean_sources[1]
          and "FiniteRawGeometricComputad parameters.payload" in lean_sources[1])
    lean_env = {
        **os.environ,
        "PATH": f"{Path.home() / '.elan/bin'}:{os.environ.get('PATH', '')}",
    }
    focused = tuple(subprocess.run(
        ["lake", "env", "lean", path.split("env-lean/")[1]],
        cwd=ROOT / "env-lean", text=True, capture_output=True,
        env=lean_env, check=False,
    ) for path in required[2:4])
    check("K8 both focused Lean modules recompile",
          all(run.returncode == 0 for run in focused),
          "Lean PASS" if all(run.returncode == 0 for run in focused)
          else tuple(run.stderr[-500:] for run in focused))
    root_run = subprocess.run(
        ["lake", "env", "lean", "EnvLean.lean"], cwd=ROOT / "env-lean",
        text=True, capture_output=True, env=lean_env, check=False,
    )
    check("K9 the aggregate Lean root recompiles", root_run.returncode == 0,
          "Lean PASS" if root_run.returncode == 0 else root_run.stderr[-500:])
    build_run = subprocess.run(
        ["lake", "build", "EnvLean"], cwd=ROOT / "env-lean",
        text=True, capture_output=True, env=lean_env, check=False,
    )
    check("K10 the full EnvLean build passes",
          build_run.returncode == 0
          and (phase_marker > 94 or "8744 jobs" in build_run.stdout),
          ("full root PASS" if phase_marker > 94 else "8,744 jobs PASS")
          if build_run.returncode == 0
          else build_run.stderr[-500:])
    predecessor_paths = tuple(
        next((ROOT / "experiments").glob(f"exp{number}_*.py"))
        for number in range(94, 109)
    )
    predecessor_env = {
        **os.environ,
        "PATH": (
            f"{Path(sys.executable).resolve().parent}:"
            f"{os.environ.get('PATH', '')}"
        ),
    }
    predecessor_runs_list = []
    for path in predecessor_paths:
        print(f"    [K11 RUN] {path.name}", flush=True)
        run = subprocess.run(
            [sys.executable, str(path)], cwd=ROOT, text=True,
            capture_output=True, env=predecessor_env, check=False,
        )
        predecessor_runs_list.append(run)
        outcome = (
            "PASS" if run.returncode == 0 and "0 FAIL" in run.stdout
            else f"FAIL({run.returncode})"
        )
        print(f"    [K11 {outcome}] {path.name}", flush=True)
    predecessor_runs = tuple(predecessor_runs_list)
    failures = tuple(
        (path.name, run.returncode, (run.stdout + run.stderr)[-500:])
        for path, run in zip(predecessor_paths, predecessor_runs)
        if run.returncode != 0
    )
    check("K11 every Audit-4 predecessor exp94 through exp108 passes",
          not failures and all("0 FAIL" in run.stdout
                               for run in predecessor_runs), failures)
    production = "\n".join(
        (ROOT / path).read_text(encoding="utf-8") for path in required[:2]
    )
    check("K12 production uses no random, float, timeout, or numerical fallback",
          all(token not in production for token in (
              "import random", "from random", "numpy", "float(",
              "time.time", "timeout=",
          )))
    work = " ".join((ROOT / "work-94.md").read_text(
        encoding="utf-8").split()).replace("`", "")
    check("K13 the Work log records the exact 12/4 matrices and six OPEN rows",
          all(fragment in work for fragment in (
              "12", "4", "P_AC", "G_total", "double coherence",
              "globular coherence", "finite derivation type", "OPEN",
          )))
    check("K14 the Work log preserves every major nonclaim",
          all(fragment in work for fragment in (
              "sufficient criterion", "non-FDT", "finite computad",
              "finite homotopy basis", "all-M_v", "finite Tietze",
          )))
    records = ledger["records"]
    artifact_items = list(ledger["artifact_index"].items())
    check("K15 ledger retains the exact inherited 81-record prefixes",
          json_digest(records[:81])
          == "d3bdbcc6a46749279ef307be8080dca37455a232c4dc62989ff073f278d339bc"
          and json_digest(dict(artifact_items[:81]))
          == "68731e4c91b3912d63fdb7df4e2ca32d1ebc5e71d9fe391bd892f48afffabda9"
          and json_digest(artifact_items[:81], sort_keys=False)
          == "664ae141a745a34f433052f90ed343ebb6e0d84e3e76bd20a5c5d8861cd2c661")
    target = "rewrite.geometric-fdt"
    records_without_target = [row for row in records if row["id"] != target]
    artifacts_without_target = [(key, value) for key, value in artifact_items
                                if key != target]
    before_work95 = ledger["updated_after_work"] <= 94
    check("K16 the pre-Work95 phase freezes every non-Work94 ledger row",
          not before_work95 or (
              json_digest(records_without_target)
              == "215b089cb69924629b1c2cdacde74a218fc2955b536ab5b4a0d204c50e772be2"
              and json_digest(dict(artifacts_without_target))
              == "ea61ccee2b6a1755a67b6a1326071d339ff5fb7fcb3585c1e61dd59af8a9df57"
              and json_digest(artifacts_without_target, sort_keys=False)
              == "9ead3a2e224b165eb6ca26181bce25995b86fae801efd1b5b74b00680ae4e3e8"
          ))
    records_by_id = {row["id"]: row for row in records}
    protected_keys = (
        "rewrite.fdt", "rewrite.four-rule-ac-convergence",
        "rewrite.four-rule-fdt",
    )
    protected_rows = [records_by_id[key] for key in protected_keys]
    protected_artifacts = [
        (key, ledger["artifact_index"][key]) for key in protected_keys
    ]
    check("K17 broad and four-rule FDT rows remain byte-frozen OPEN rows",
          all(row["status"] == "open" for row in protected_rows)
          and json_digest(protected_rows)
          == "7039d43000c650a4fcef9ce0772149b23b7faffd869b15d9ec2599eaaf595b4a"
          and json_digest(dict(protected_artifacts))
          == "ba70235bfaecbf82870242b015887004380417b0e44ab932592892a3bc80f129"
          and json_digest(protected_artifacts, sort_keys=False)
          == "9bafda802b80dad9a820b53239c88b12bd0d95b3ae9efbd805e50d0e3fb61504")
    target_row = records_by_id[target]
    planned_row = {
        "id": target,
        "status": "open",
        "object": "finite derivation type for the exact frozen geometric polygraphic presentation",
        "hypotheses": [
            "a finite exact presentation",
            "an actual finite homotopy basis or a fully adapted sourced criterion",
            "double and globular coherence scopes remain explicit",
        ],
        "quantifiers": "not established; planned Work 94 applies only to G_total and does not update the broad rewrite.fdt record without identical scope",
        "scope": "planned presentation-specific FDT verdict, separate from four-rule AC FDT and global pi0 connectivity",
        "evidence": ["audit-4.md", "audit-4-coverage.md"],
        "permitted_wording": "FDT for the final geometric presentation remains a scoped Work-94 question",
        "forbidden_wording": "bounded homology, convergence of another presentation, or pi0 completeness proves geometric FDT",
    }
    promoted_row = {
        "id": target,
        "status": "open",
        "object": "finite derivation type for the exact frozen geometric polygraphic presentation",
        "hypotheses": [
            "the exact Work-85 finite computad G_total with four M_v generators, empty M_h, two E_geom generators, and exact finite indexing",
            "a selected convergent R/E/S role and an occurrence-complete coherent square atlas",
            "an actual finite homotopy basis or a fully adapted sourced criterion with every comparison homotopy",
            "double and globular coherence scopes remain explicit",
        ],
        "quantifiers": "all raw proof paths and all identities among relations of exact G_total under its declared contexts, substitutions, and whiskerings; no result is transferred from P_AC or bounded ground controls",
        "scope": "Work 94 proves exact finite-computad indexing but leaves G_total double coherence, globular coherence, and FDT open at named missing orientation, filler, homotopy-basis, globular-adapter, and finite-Tietze premises; broad rewrite.fdt and four-rule AC records remain unchanged",
        "evidence": list(required),
        "permitted_wording": "G_total is a finite computad; its double coherence, globular coherence, and FDT remain OPEN with named blockers",
        "forbidden_wording": "finite indexing, bounded word decompositions or homology, failed sufficient criteria, or an all-M_v two-cycle proves coherence or non-FDT, or transfers to broad or four-rule objects",
    }
    planned = (
        phase_marker == 93
        and target_row == planned_row
        and ledger["artifact_index"][target]
        == ["audit-4.md", "audit-4-coverage.md"]
    )
    promoted = (
        phase_marker >= 94
        and target_row == promoted_row
        and ledger["artifact_index"][target] == list(required)
    )
    check("K18 only the literal planned or promoted Work-94 row is accepted",
          planned or promoted)
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage_rows = tuple(line for line in coverage.splitlines()
                       if line.startswith("| 94 | `exp109` |"))
    check("K19 coverage has exactly one phase-aware Work-94 marker",
          len(stage_rows) == 1
          and any(word in stage_rows[0] for word in ("planned", "live", "complete")))
    hashes = {path: file_digest(path) for path in required}
    check("K20 every primary artifact has a distinct lowercase SHA-256",
          all(re.fullmatch(r"[0-9a-f]{64}", value)
              for value in hashes.values())
          and len(set(hashes.values())) == len(hashes))
    print("\nArtifact SHA-256", flush=True)
    for path, value in hashes.items():
        print(f"  {path}: {value}", flush=True)
    print(f"  PAC aggregate: {pac_report.aggregate_digest}", flush=True)
    print(f"  G_total aggregate: {geo_report.aggregate_digest}", flush=True)
    return hashes


print(
    "Experiment 109 -- scoped Squier modulo and geometric FDT "
    f"[{EXPERIMENT_GATE_VERSION}; expected={EXPECTED_CHECKS}]",
    flush=True,
)
_pac = sm.build_pac_work94()
_geo = gfdt.build_geometric_work94()
aggregate_panel(_pac, _geo)
pac_adapter_panel(_pac)
pac_criterion_panel(_pac)
inherited_pac_panel(_pac)
pac_status_panel(_pac)
work72_panel(_pac)
geometric_panel(_geo)
geometric_control_panel(_geo)
six_verdict_panel(_pac, _geo)
attack_panel(_pac, _geo)
_hashes = repository_panel(_pac, _geo)


if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)

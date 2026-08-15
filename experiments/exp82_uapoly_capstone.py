"""Experiment 82 -- scoped UAPoly presentations and Audit-3 parity.

This driver is intentionally a capstone rather than another discovery search.
It replays Work 48's evaluator/reifier identities, keeps ribbon and state-sum
functors in separate typed layers, exposes geometric completeness as a live
hypothesis, and checks machine/human/formal artifact parity for Work 47--67.
"""

from __future__ import annotations

from dataclasses import replace
import json
import os
from pathlib import Path
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import lawvere as lv
from apoly import rank2_braiding as r2
from apoly import uapoly as ua


N_PASS = 0


def check(label: str, condition: bool, detail: str = "") -> None:
    global N_PASS
    if not condition:
        raise AssertionError(f"{label}: {detail}")
    N_PASS += 1
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}")


def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def scalar_panel() -> dict[str, object]:
    section("A. Imported Work-48 scalar semantic-kernel equivalence")

    presentation = ua.scalar_kernel_presentation()
    check("the scalar presentation is the exact Work-48 kernel quotient",
          presentation.name == "UAPoly.scalar-kernel"
          and presentation.source_work == 48
          and "iff" in presentation.relation)
    check("nullary zero and one are retained as genuine 0->1 generators",
          tuple((item.name, item.domain, item.codomain)
                for item in presentation.generators[:2])
          == (("zero", "0", "1"), ("one", "0", "1")))
    check("the cartesian scalar signature contains no crossing or twist",
          all("cross" not in item.name and "twist" not in item.name
              for item in presentation.generators))

    x0, x1 = lv.input_variables(2)
    requested = lv.PolynomialMap(
        2, (x0 * x1 + 1, x0 ** 3 - 2 * x1, sp.Integer(-7))
    )
    surjective = ua.certify_scalar_surjectivity(requested)
    check("evaluator after imported reifier is the requested polynomial tuple",
          surjective.verify()
          and lv.polynomial_normal_form(surjective.reified) == requested)
    nullary = ua.certify_scalar_surjectivity(
        lv.PolynomialMap(0, (sp.Integer(0), sp.Integer(1), sp.Integer(-3)))
    )
    check("the equivalence includes arity-zero constants",
          nullary.verify() and nullary.reified.type == (0, 3))
    empty_output = ua.certify_scalar_surjectivity(lv.PolynomialMap(3, ()))
    check("the equivalence includes the unique deletion into arity zero",
          empty_output.verify() and empty_output.reified.type == (3, 0))

    diagram = lv.compose(
        lv.copy_inputs(2, 2),
        lv.tensor(lv.addition(), lv.multiplication()),
    )
    normalized = ua.certify_scalar_normalization(diagram)
    check("reifier after evaluator is equal in the explicit quotient",
          normalized.verify()
          and presentation.classify(diagram)
          == presentation.classify(normalized.reified))
    check("differently typed scalar diagrams never share a quotient class",
          not lv.semantic_kernel_equivalent(lv.zero(), lv.identity(1)))

    forged_surjective = replace(
        surjective, requested=lv.PolynomialMap(2, (x0 + x1,))
    )
    check("a forged scalar-surjectivity target fails closed",
          not forged_surjective.verify())
    forged_normal = replace(
        normalized, normal_form=lv.PolynomialMap(2, (x0, x1))
    )
    check("a forged quotient normal form fails closed", not forged_normal.verify())
    check("inexact scalar targets remain rejected by the imported contract",
          rejects(lambda: lv.PolynomialMap(1, (sp.Rational(1, 2) * x0,)),
                  ValueError, "integer"))

    equations = lv.displayed_equations()
    check("the finite control is exactly eighteen uniquely named displayed rows",
          len(equations) == 18
          and len({equation.name for equation in equations}) == 18
          and sum(equation.name == "additive inverse"
                  for equation in equations) == 1)
    countermodel = ua.dropped_additive_inverse_countermodel()
    check("the dropped-relation Boolean countermodel replays",
          countermodel.verify())
    check("all seventeen retained displayed rows hold exhaustively",
          len(countermodel.satisfied_relations) == 17)
    check("additive inverse alone fails at the Boolean element one",
          countermodel.omitted_relation == "additive inverse"
          and countermodel.failing_inputs == ((1,),))
    check("a forged omitted-relation witness fails closed",
          not replace(countermodel, failing_inputs=((0,),)).verify())
    probe = lv.finite_equation_completeness_probe()
    check("the finite displayed panel is still not called complete",
          probe["presentation_verdict"] == "undetermined"
          and not probe["congruence_completeness_proved"])
    check("a forged scalar presentation cannot add a crossing family",
          rejects(lambda: replace(
              presentation,
              generators=presentation.generators + (
                  ua.GeneratorSchema("crossing", "2", "2", "cartesian-scalar"),
              ),
          ), ValueError, "exact Work-48"))

    return {
        "presentation": presentation,
        "surjective": surjective,
        "normalization": normalized,
        "countermodel": countermodel,
    }


def extension_panel() -> dict[str, object]:
    section("B. Symmetric, braided/ribbon, state-sum, and boundary separation")

    crossing = ua.crossing_separation_certificate()
    check("positive and negative crossings have one underlying permutation",
          crossing.verify() and crossing.common_permutation == (1, 0))
    check("the two crossings retain opposite braid writhe",
          crossing.positive_writhe == 1
          and crossing.negative_writhe == -1
          and crossing.positive_word != crossing.negative_word)
    check("a forged common crossing permutation fails closed",
          not replace(crossing, common_permutation=(0, 1)).verify())

    ribbon = ua.ribbon_functor_certificates()
    check("all twelve fixed Work-56 ribbon functors replay",
          len(ribbon) == 12 and all(item.verify() for item in ribbon))
    check("each ribbon functor names one unique retained gauge orbit",
          len({item.orbit_key for item in ribbon}) == 12)
    check("ribbon functors do not claim faithful scalar forgetting",
          all(not item.scalar_forgetting_is_faithful for item in ribbon))
    check("the ribbon target is not the cartesian scalar target",
          all(item.source_layer != "cartesian-scalar"
              and "number-field" in item.target_layer for item in ribbon))
    check("a forged ribbon orbit key fails closed",
          not replace(ribbon[0], orbit_key="not-an-orbit").verify())
    check("a forged faithful scalar-forgetting flag fails closed",
          not replace(ribbon[0], scalar_forgetting_is_faithful=True).verify())

    state_sum = ua.state_sum_functor_certificates()
    check("all twelve fixed Work-57 state-sum functors replay",
          len(state_sum) == 12 and all(item.verify() for item in state_sum)
          and tuple(item.orbit_key for item in state_sum)
          == tuple(item.orbit_key for item in ribbon))
    check("state-sum functors use exactly the weighted 2-3 and 1-4 relations",
          all(item.relation_family == ("weighted 2-3", "weighted 1-4")
              for item in state_sum))
    check("ribbon and state-sum source layers remain differently typed",
          all(left.source_layer != right.source_layer
              for left, right in zip(ribbon, state_sum)))
    check("a missing Pachner relation invalidates a state-sum contract",
          not replace(state_sum[0], relation_family=("weighted 2-3",)).verify())

    boundaries = ua.boundary_functor_certificates()
    check("the three implemented regular-boundary maps replay",
          len(boundaries) == 3 and all(item.verify() for item in boundaries))
    check("every regular boundary records only the specialization a=b=d_X",
          all(item.scalar_specialization == "a=b=d_X"
              and not item.formal_phi_recovered for item in boundaries))
    check("a false formal-Phi promotion invalidates the boundary contract",
          not replace(boundaries[0], formal_phi_recovered=True).verify()
          and not replace(
              boundaries[0], scalar_specialization="formal independent a,b"
          ).verify())

    orbits = r2.ribbon_orbits()
    reverse = tuple(r2.reverse_ribbon_orbit(orbit) for orbit in orbits)
    mirror = tuple(r2.complex_mirror_ribbon_orbit(orbit) for orbit in orbits)
    check("categorical orientation reversal is replayed on every orbit",
          all(item.exact and item.operation == "categorical-reverse"
              for item in reverse))
    check("complex mirror retains its required gauge/root correction",
          all(item.exact and item.operation == "complex-mirror" for item in mirror))
    check("orientation reversal fixes only the four symmetric pointed branches",
          sum(item.source_key == item.target_key for item in reverse) == 4
          and sum(item.source_key != item.target_key for item in reverse) == 8)
    base_f = r2.gauge_transform_f111("fibonacci", 1, 1)
    gauged_f = r2.gauge_transform_f111("fibonacci", 2, 3)
    gauge_model = r2.gauge_model("fibonacci")
    check("a nontrivial vertex gauge changes the F representative, not its orbit",
          base_f != gauged_f
          and base_f[0, 0] == gauged_f[0, 0]
          and base_f[1, 1] == gauged_f[1, 1]
          and base_f[0, 1] * base_f[1, 0]
          == gauged_f[0, 1] * gauged_f[1, 0]
          and gauge_model.r_is_gauge_invariant)

    return {
        "crossing": crossing,
        "ribbon": ribbon,
        "state_sum": state_sum,
        "boundaries": boundaries,
    }


def geometric_panel() -> dict[str, object]:
    section("C. Parametric geometric presentation and explicit completeness")

    complete_presentation = ua.FiniteGeometricPresentation(
        ("a", "b", "c"),
        (("a", "p"), ("b", "p"), ("c", "q")),
        (ua.FiniteGeometricMove("a-to-b", "a", "b"),),
    )
    complete = ua.certify_finite_geometric_quotient(complete_presentation)
    check("a complete finite move quotient is certified by exhaustive replay",
          complete.verify() and complete.sound and complete.complete)
    check("its move components are literally its semantic fibers",
          complete.components == complete.semantic_fibers
          == (("a", "b"), ("c",)))

    incomplete_presentation = ua.FiniteGeometricPresentation(
        ("a", "b", "c"),
        (("a", "p"), ("b", "p"), ("c", "p")),
        (ua.FiniteGeometricMove("a-to-b", "a", "b"),),
    )
    incomplete = ua.certify_finite_geometric_quotient(incomplete_presentation)
    check("removing one needed move leaves a sound but incomplete family",
          incomplete.verify() and incomplete.sound and not incomplete.complete)
    check("the incomplete quotient has two components in one semantic fiber",
          incomplete.components == (("a", "b"), ("c",))
          and incomplete.semantic_fibers == (("a", "b", "c"),))

    unsound_presentation = ua.FiniteGeometricPresentation(
        ("a", "b"), (("a", "p"), ("b", "q")),
        (ua.FiniteGeometricMove("bad", "a", "b"),),
    )
    unsound = ua.certify_finite_geometric_quotient(unsound_presentation)
    check("an equal-component move with unequal semantics fails soundness",
          unsound.verify() and not unsound.sound and not unsound.complete)
    check("forged finite completeness is rejected by recomputation",
          not replace(incomplete, complete=True).verify())

    move_family = (
        "1-4", "4-1", "2-3", "3-2", "boundary 1-3", "boundary 3-1"
    )
    contract = ua.geometric_universality_contract(move_family)
    check("the geometric presentation is parametrized by its declared family",
          contract.verify() and contract.move_family == move_family)
    check("global geometric-kernel completeness remains undischarged",
          not contract.completeness_discharged
          and "every equal-semantic" in contract.completeness_hypothesis)
    check("Work 52 and bounded Work 63 are named non-discharging evidence",
          contract.non_discharging_evidence
          == ("Work 52: scoped four-rule rewriting modulo AC only",
              "Work 63: bounded induced 3-ball census only"))
    check("a forged unconditional geometric contract fails closed",
          not replace(contract, completeness_discharged=True).verify())
    check("a duplicated or empty declared move family is rejected",
          rejects(lambda: ua.geometric_universality_contract(("2-3", "2-3")),
                  ValueError, "unique")
          and rejects(lambda: ua.geometric_universality_contract(()),
                      ValueError, "nonempty"))
    check("malformed finite endpoints and reflexive moves are rejected",
          rejects(lambda: ua.FiniteGeometricMove("loop", "a", "a"),
                  ValueError, "reflexive")
          and rejects(lambda: ua.FiniteGeometricPresentation(
              ("a",), (("a", "p"),),
              (ua.FiniteGeometricMove("bad", "a", "b"),)),
              ValueError, "endpoint"))

    return {
        "complete": complete,
        "incomplete": incomplete,
        "unsound": unsound,
        "conditional": contract,
    }


def parity_panel() -> dict[str, object]:
    section("D. Work-47--67 artifact, ledger, coverage, and formal parity")

    manifest = ua.campaign_manifest()
    check("the campaign manifest contains all twenty-one contiguous stages",
          len(manifest) == 21
          and tuple(stage.work for stage in manifest) == tuple(range(47, 68)))
    check("experiment numbers are Work numbers plus fifteen",
          all(stage.experiment.startswith(
              f"experiments/exp{stage.work + 15:02d}_")
              for stage in manifest))
    check("every stage has its matching work log and reusable artifact",
          all(stage.log == f"work-{stage.work}.md"
              and stage.required_artifacts for stage in manifest))
    check("the final manifest depends on all three central parity documents",
          {"theory-1.md", "audit-3-coverage.md", "theorem-ledger.json"}
          <= set(manifest[-1].required_artifacts))
    check("the manifest retains the unrestricted open question and aggregate Lean file",
          "rewrite.unrestricted-evaluation-connectivity"
          in manifest[0].claim_ids
          and "env-lean/EnvLean.lean" in manifest[-1].required_artifacts)

    files = ua.audit_campaign_files(ROOT)
    check("every declared Work-47--67 artifact exists",
          files.verify() and not files.missing_paths,
          ", ".join(files.missing_paths))
    check("a forged campaign-file report fails independent replay",
          not replace(files, stage_count=20).verify())

    ledger_report = ua.audit_campaign_ledger(ROOT)
    check("the ledger report itself replays against its recorded root",
          ledger_report.verify())
    check("machine records, artifact rows, and human rows are exactly 70 each",
          ledger_report.record_count == ledger_report.artifact_index_count
          == ledger_report.coverage_row_count == 70)
    check("every capstone claim identifier has one machine ledger record",
          not ledger_report.missing_claim_ids)
    check("every capstone claim identifier has an artifact-index entry",
          not ledger_report.missing_artifact_index_ids)
    check("every capstone claim identifier has one human coverage row",
          not ledger_report.coverage_missing_ids)
    check("all 70 machine, artifact, and parsed human identifiers agree exactly",
          not ledger_report.record_artifact_id_mismatch
          and not ledger_report.record_coverage_id_mismatch
          and not ledger_report.duplicate_coverage_ids
          and not ledger_report.coverage_status_mismatches)
    check("every indexed path exists and is named in its record evidence",
          not ledger_report.invalid_artifact_index_ids
          and not ledger_report.missing_artifact_paths
          and not ledger_report.evidence_missing_indexed_paths)
    check("each Audit-3 stage claim cites its own work log",
          not ledger_report.evidence_missing_work_logs,
          repr(ledger_report.evidence_missing_work_logs))
    check("a forged ledger count fails replay and parity",
          not replace(ledger_report, record_count=0).verify()
          and not replace(ledger_report, record_count=0).parity)
    check("machine/human/artifact parity holds", ledger_report.parity)

    with (ROOT / "theorem-ledger.json").open(encoding="utf-8") as handle:
        ledger = json.load(handle)
    records = {record["id"]: record for record in ledger["records"]}
    check("the machine ledger retains the exact Work-67 Audit-3 completion",
          ledger.get("audit3_completed_after_work") == 67
          and ledger["updated_after_work"] >= 67)
    check("UAPoly records a conditional, not global, geometric universal claim",
          records["category.uapoly-universality"]["status"] == "conditional"
          and "completeness" in records["category.uapoly-universality"]["scope"])
    check("the unrestricted and both broad rewrite questions retain their scopes",
          records["rewrite.unrestricted-evaluation-connectivity"]["status"] == "open"
          and records["rewrite.pi0-confluence"]["status"] == "conditional"
          and records["rewrite.fdt"]["status"] == "open"
          and records["rewrite.four-rule-ac-convergence"]["status"] == "open"
          and records["rewrite.four-rule-fdt"]["status"] == "open")
    check("the broad boundary pairing remains open after its exact obstruction",
          records["boundary.phi-tv-pairing"]["status"] == "open")
    check("the bounded ball result is not described with global wording",
          records["ball-search.bounded-universe-classification"]["status"]
          == "computed"
          and "bounded" in records[
              "ball-search.bounded-universe-classification"]["scope"])

    check("all twenty-one human stage gates are independently reviewed",
          len(ledger_report.stage_gate_rows) == 21
          and not ledger_report.missing_stage_gates
          and not ledger_report.duplicate_stage_gates
          and not ledger_report.nonreviewed_stage_gates,
          repr(ledger_report.stage_gate_rows))

    lean_paths = (
        "env-lean/EnvLean/Lawvere.lean",
        "env-lean/EnvLean/ACRewrite.lean",
        "env-lean/EnvLean/ACCompletion.lean",
        "env-lean/EnvLean/CarrierSignature.lean",
        "env-lean/EnvLean/UAPoly.lean",
    )
    trust = ua.audit_lean_trust_surface(ROOT, lean_paths)
    check("the Audit-3 Lean declaration surface contains no axiom/sorry/admit",
          trust.verify() and trust.clean, repr(trust.forbidden_hits))
    check("every audited Lean artifact contributes a real declaration",
          all(count > 0 for _path, count in trust.declaration_counts))
    check("an empty forged formal-trust report fails closed",
          not replace(trust, declaration_counts=()).verify()
          and not replace(trust, declaration_counts=()).clean)

    uapoly_lean = (ROOT / "env-lean/EnvLean/UAPoly.lean").read_text(
        encoding="utf-8"
    )
    check("the formal capstone imports the four named prior formal lanes",
          all(f"import EnvLean.{name}" in uapoly_lean
              for name in ("Lawvere", "ACRewrite", "ACCompletion",
                           "CarrierSignature")))
    check("the formal geometric theorem takes an explicit Complete hypothesis",
          "(complete : Complete presentation)" in uapoly_lean
          and "quotientSemantic_injective_of_complete" in uapoly_lean)
    aggregator = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("the Lean aggregator imports each capstone module exactly once",
          all(aggregator.count(f"import EnvLean.{name}") == 1
              for name in ("ACRewrite", "ACCompletion", "Lawvere",
                           "CarrierSignature", "UAPoly")))

    theory = (ROOT / "theory-1.md").read_text(encoding="utf-8")
    check("theory Section 25.12 now states the scoped capstone disposition",
          "Audit 3 capstone disposition" in theory
          and "geometric-kernel completeness" in theory
          and "conditional" in theory)

    return {
        "manifest": manifest,
        "files": files,
        "ledger": ledger_report,
        "trust": trust,
    }


def main() -> None:
    scalar_panel()
    extension_panel()
    geometric_panel()
    parity_panel()
    print("\n" + "=" * 78)
    print(f"Experiment 82 complete: {N_PASS} PASS, 0 FAIL")
    print("=" * 78)


if __name__ == "__main__":
    main()

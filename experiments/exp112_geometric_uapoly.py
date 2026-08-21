#!/usr/bin/env python3
"""Work-97 fail-closed gate for the geometric component quotient."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import geometric_fdt as gfdt  # noqa: E402
from apoly import geometric_kernel_classification as gk  # noqa: E402
from apoly import geometric_uapoly as gu  # noqa: E402
from apoly import uapoly  # noqa: E402


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail}")
    PASS += 1
    print(f"PASS: {label}", flush=True)


def digest(value: object, *, sort_keys: bool = True) -> str:
    payload = json.dumps(
        value, sort_keys=sort_keys, separators=(",", ":"), ensure_ascii=True,
        default=lambda item: item.value if hasattr(item, "value") else repr(item),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def file_digest(relative_path: str) -> str:
    return hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()


def reseal(record, field: str):
    return replace(record, **{field: digest(record.canonical_payload)})


def reseal_aggregate(record: gu.GeometricUAPolyDisposition):
    return reseal(record, "aggregate_digest")


def aggregate_panel(report: gu.GeometricUAPolyDisposition) -> None:
    section("A. Exact Work-88 branch and set-level quotient")
    check("A1 the full Work-97 aggregate verifies", report.verifies())
    check("A2 all six byte-pinned source records verify",
          len(report.sources) == 6 and all(row.verifies() for row in report.sources))
    check("A3 the selected branch is exactly negative_for_M_total",
          report.selected_work88_branch == "negative_for_M_total")
    check("A4 the relation is the exact Work85 M_total component closure",
          report.relation.presentation_identifier == "Work85.M_total"
          and report.relation.equivalence_closure)
    check("A5 the relation covers all typed schema occurrences",
          report.relation.generated_by_all_typed_occurrences)
    check("A6 finite path length is arbitrary rather than bounded",
          report.relation.arbitrary_finite_length)
    check("A7 intermediate carrier size is arbitrary rather than bounded",
          report.relation.arbitrary_intermediate_size)
    check("A8 Phi is constant on the admitted component relation",
          report.relation.phi_constant_on_components)
    check("A9 the left representative is exact K0",
          report.witness.left.object_identifier == "K0")
    check("A10 the right representative is exact G(empty)",
          report.witness.right.object_identifier == "G(empty)")
    check("A11 the representatives have equal scalar value zero",
          report.witness.equal_phi
          and report.witness.left.phi_srepr == report.witness.right.phi_srepr
          == "Integer(0)")
    check("A12 the certified quotient classes are distinct",
          report.witness.distinct_component_classes)
    check("A13 the decisive occurrence bags are both empty",
          report.witness.left.occurrence_bag == report.witness.right.occurrence_bag == ())
    check("A14 the exact vertex-count separator is retained",
          report.witness.left.constant_vertex_counts == (0, 0, 4)
          and report.witness.right.constant_vertex_counts == (0, 2, 2))
    check("A15 the exact incidence-count separator is retained",
          report.witness.left.constant_incidence_counts == (0, 0, 12)
          and report.witness.right.constant_incidence_counts == (0, 6, 6))
    check("A16 no all-finite-locality theorem is attached",
          report.witness.all_finite_locality_claim is False)


def induced_map_panel(report: gu.GeometricUAPolyDisposition) -> None:
    section("B. Induced Phi map and independent reconstruction")
    induced = report.induced_phi
    check("B1 barPhi is well defined on pi0(M_total)", induced.well_defined)
    check("B2 barPhi is onto the declared implemented image",
          induced.onto_implemented_image)
    check("B3 barPhi is directly noninjective", induced.injective is False)
    check("B4 the exact machine verdict is refuted-for-M_total",
          induced.verdict is gu.GeometricQuotientVerdict.REFUTED_FOR_M_TOTAL)
    check("B5 the inherited conditional kernel hypothesis remains visible",
          induced.conditional_kernel_hypothesis_retained)

    classification = gk.build_geometric_kernel_classification()
    check("B6 the independently rebuilt Work-88 classification verifies",
          classification.verifies())
    negative = classification.decision.negative_for_m_total
    check("B7 the negative payload is present and exact",
          negative is not None and negative.verifies())
    decisive = negative.decisive_witness
    check("B8 stored endpoint digests equal the independent Work-87 endpoints",
          report.witness.left.endpoint_digest == decisive.source.endpoint_digest
          and report.witness.right.endpoint_digest == decisive.target.endpoint_digest)
    check("B9 stored semantic digests equal the independent endpoints",
          report.witness.left.semantic_digest == decisive.source.semantic_digest
          and report.witness.right.semantic_digest == decisive.target.semantic_digest)
    check("B10 the no-path evidence is the decisive certificate itself",
          report.witness.no_path_certificate_digest == decisive.certificate_digest
          and decisive.no_frozen_total_path)
    check("B11 the invariant digest is not replaced by the finite search",
          report.witness.detector_certificate_digest
          == decisive.invariant.certificate_digest)
    check("B12 the Work-88 source scope is not all finite presentations",
          classification.scope.all_finite_presentations_quantified is False)
    check("B13 the inherited Section-1 syntax is not silently included",
          classification.scope.inherited_section1_syntax_quantified is False)


def comparison_panel(report: gu.GeometricUAPolyDisposition) -> None:
    section("C. Scalar contrast and independent Work-94 dispositions")
    scalar = uapoly.scalar_kernel_presentation()
    check("C1 the scalar quotient is still Work 48 evaluator equality",
          scalar.source_work == 48
          and scalar.relation
          == "D~E iff their exact integer-polynomial maps are equal")
    check("C2 the scalar semantic map remains recorded as bijective",
          report.scalar_comparison.scalar_map_bijective)
    check("C3 the geometric semantic map remains noninjective",
          report.scalar_comparison.geometric_map_injective is False)
    check("C4 the quotient triangle commutes",
          report.scalar_comparison.quotient_triangle_commutes)
    check("C5 scalar completeness does not imply geometric injectivity",
          report.scalar_comparison.scalar_result_implies_geometric_injectivity
          is False)

    work94 = gfdt.build_geometric_work94()
    check("C6 the independently rebuilt Work-94 geometric report verifies",
          work94.verifies())
    check("C7 the cross-link binds the exact Work-94 aggregate",
          report.coherence.work94_aggregate_digest == work94.aggregate_digest)
    check("C8 geometric double coherence remains OPEN",
          report.coherence.double_coherence == "open")
    check("C9 geometric globular coherence remains OPEN",
          report.coherence.globular_coherence == "open")
    check("C10 geometric finite derivation type remains OPEN",
          report.coherence.finite_derivation_type == "open")
    check("C11 coherence was not used to infer the pi0 counterexample",
          report.coherence.used_to_infer_pi0_result is False)
    check("C12 pi0 noninjectivity was not used to infer noncoherence",
          report.coherence.pi0_result_used_to_infer_coherence is False)
    check("C13 no CircuitMacroball promotion is made",
          report.circuit_macroball_claim is False)
    check("C14 no braided/ribbon promotion is made",
          report.braided_ribbon_claim is False)
    check("C15 no arbitrary-PL-complex promotion is made",
          report.arbitrary_pl_complex_claim is False)


def attack_panel(report: gu.GeometricUAPolyDisposition) -> None:
    section("D. Fully resealed adversarial mutations")

    bad_pin = replace(report.sources[0], sha256=report.sources[1].sha256)
    forged = reseal_aggregate(replace(report, sources=(bad_pin,) + report.sources[1:]))
    check("D1 a valid but unrelated source hash is rejected", not forged.verifies())

    relation = reseal(replace(
        report.relation, presentation_digest="0" * 64,
    ), "relation_digest")
    forged = reseal_aggregate(replace(report, relation=relation))
    check("D2 a fully resealed wrong presentation digest is rejected",
          not forged.verifies())

    relation = reseal(replace(
        report.relation, generated_by_all_typed_occurrences=False,
    ), "relation_digest")
    forged = reseal_aggregate(replace(report, relation=relation))
    check("D3 bounded occurrence evidence cannot replace total step coverage",
          not forged.verifies())

    relation = reseal(replace(
        report.relation, arbitrary_finite_length=False,
    ), "relation_digest")
    forged = reseal_aggregate(replace(report, relation=relation))
    check("D4 a bounded path quantifier is rejected", not forged.verifies())

    relation = reseal(replace(
        report.relation, arbitrary_intermediate_size=False,
    ), "relation_digest")
    forged = reseal_aggregate(replace(report, relation=relation))
    check("D5 a bounded intermediate-size quantifier is rejected",
          not forged.verifies())

    relation = reseal(replace(
        report.relation, phi_constant_on_components=False,
    ), "relation_digest")
    forged = reseal_aggregate(replace(report, relation=relation))
    check("D6 a quotient map without soundness is rejected", not forged.verifies())

    left = reseal(replace(
        report.witness.left, constant_vertex_counts=(0, 2, 2),
    ), "representative_digest")
    witness = reseal(replace(report.witness, left=left), "witness_digest")
    induced = reseal(replace(
        report.induced_phi, witness_digest=witness.witness_digest,
    ), "map_digest")
    forged = reseal_aggregate(replace(
        report, witness=witness, induced_phi=induced,
    ))
    check("D7 a fully resealed erased endpoint separator is rejected",
          not forged.verifies())

    witness = reseal(replace(report.witness, equal_phi=False), "witness_digest")
    induced = reseal(replace(
        report.induced_phi, witness_digest=witness.witness_digest,
    ), "map_digest")
    forged = reseal_aggregate(replace(
        report, witness=witness, induced_phi=induced,
    ))
    check("D8 distinct components without equal Phi are not a kernel witness",
          not forged.verifies())

    witness = reseal(replace(
        report.witness, distinct_component_classes=False,
    ), "witness_digest")
    induced = reseal(replace(
        report.induced_phi, witness_digest=witness.witness_digest,
    ), "map_digest")
    forged = reseal_aggregate(replace(
        report, witness=witness, induced_phi=induced,
    ))
    check("D9 equal Phi without distinct classes is not noninjectivity",
          not forged.verifies())

    witness = reseal(replace(
        report.witness, all_finite_locality_claim=True,
    ), "witness_digest")
    induced = reseal(replace(
        report.induced_phi, witness_digest=witness.witness_digest,
    ), "map_digest")
    forged = reseal_aggregate(replace(
        report, witness=witness, induced_phi=induced,
    ))
    check("D10 the M_total witness cannot become an all-locality diagonal",
          not forged.verifies())

    induced = reseal(replace(report.induced_phi, injective=True), "map_digest")
    forged = reseal_aggregate(replace(report, induced_phi=induced))
    check("D11 surjectivity cannot be relabelled injectivity", not forged.verifies())

    induced = reseal(replace(
        report.induced_phi,
        verdict=gu.GeometricQuotientVerdict.PROVED_INJECTIVE,
    ), "map_digest")
    forged = reseal_aggregate(replace(report, induced_phi=induced))
    check("D12 the selected negative branch cannot be relabelled positive",
          not forged.verifies())

    induced = reseal(replace(
        report.induced_phi, conditional_kernel_hypothesis_retained=False,
    ), "map_digest")
    forged = reseal_aggregate(replace(report, induced_phi=induced))
    check("D13 the inherited conditional hypothesis cannot be erased",
          not forged.verifies())

    comparison = reseal(replace(
        report.scalar_comparison,
        scalar_result_implies_geometric_injectivity=True,
    ), "comparison_digest")
    forged = reseal_aggregate(replace(report, scalar_comparison=comparison))
    check("D14 scalar universality cannot promote geometric injectivity",
          not forged.verifies())

    comparison = reseal(replace(
        report.scalar_comparison,
        normal_form_section_implies_geometric_injectivity=True,
    ), "comparison_digest")
    forged = reseal_aggregate(replace(report, scalar_comparison=comparison))
    check("D15 a normal-form section cannot be promoted to full faithfulness",
          not forged.verifies())

    coherence = reseal(replace(
        report.coherence, finite_derivation_type="proved",
    ), "crosslink_digest")
    forged = reseal_aggregate(replace(report, coherence=coherence))
    check("D16 an OPEN Work-94 verdict cannot be forged as proved",
          not forged.verifies())

    coherence = reseal(replace(
        report.coherence, used_to_infer_pi0_result=True,
    ), "crosslink_digest")
    forged = reseal_aggregate(replace(report, coherence=coherence))
    check("D17 an FDT or coherence premise cannot infer pi0 completeness",
          not forged.verifies())

    coherence = reseal(replace(
        report.coherence, pi0_result_used_to_infer_coherence=True,
    ), "crosslink_digest")
    forged = reseal_aggregate(replace(report, coherence=coherence))
    check("D18 pi0 noninjectivity cannot infer noncoherence", not forged.verifies())

    forged = reseal_aggregate(replace(
        report, certified_carrier_scope_retained=False,
    ))
    check("D19 the certified-carrier restriction cannot be dropped",
          not forged.verifies())

    forged = reseal_aggregate(replace(report, circuit_macroball_claim=True))
    check("D20 the result cannot be promoted to CircuitMacroball",
          not forged.verifies())

    forged = reseal_aggregate(replace(
        report, selected_work88_branch="positive",
    ))
    check("D21 the selected Work-88 branch is exact", not forged.verifies())

    classification = gk.build_geometric_kernel_classification()
    fake_relation = reseal(replace(
        report.relation,
        object_class="X",
        presentation_identifier="X",
        generated_by_all_typed_occurrences=False,
        arbitrary_finite_length=False,
        arbitrary_intermediate_size=False,
        equivalence_closure=False,
    ), "relation_digest")
    check("D22 the standalone induced-map verifier rejects a resealed fake relation",
          not report.induced_phi.verifies(
              fake_relation, report.witness, classification,
          ))

    fake_left = reseal(replace(
        report.witness.left,
        object_identifier="X",
        constant_vertex_counts=(0, 2, 2),
    ), "representative_digest")
    fake_witness = reseal(replace(
        report.witness,
        left=fake_left,
        equal_phi=False,
        distinct_component_classes=False,
    ), "witness_digest")
    check("D23 the standalone induced-map verifier rejects resealed fake representatives",
          not report.induced_phi.verifies(
              report.relation, fake_witness, classification,
          ))

    fake_induced = reseal(replace(
        report.induced_phi,
        onto_implemented_image=False,
        verdict=gu.GeometricQuotientVerdict.PROVED_INJECTIVE,
        conditional_kernel_hypothesis_retained=False,
    ), "map_digest")
    check("D24 the standalone comparison verifier validates its induced-map dependency",
          not report.scalar_comparison.verifies(
              fake_induced, report.relation, report.witness,
              classification,
          ))

    class DuckCertificate:
        phi_constant_on_components = True
        witness_digest = report.witness.witness_digest
        equal_phi = True
        distinct_component_classes = True
        map_digest = report.induced_phi.map_digest
        comparison_digest = report.scalar_comparison.comparison_digest
        crosslink_digest = report.coherence.crosslink_digest

        @staticmethod
        def verifies(*_args) -> bool:
            return True

    duck = DuckCertificate()
    check("D25 the standalone induced-map verifier rejects duck-typed provenance",
          not report.induced_phi.verifies(duck, duck, duck))
    check("D26 the standalone comparison verifier rejects duck-typed provenance",
          not report.scalar_comparison.verifies(
              duck, report.relation, report.witness, classification,
          ))
    check("D27 the standalone coherence verifier rejects duck-typed provenance",
          not report.coherence.verifies(duck))
    forged = reseal_aggregate(replace(
        report,
        induced_phi=duck,
        scalar_comparison=duck,
        coherence=duck,
    ))
    check("D28 the aggregate rejects fully resealed duck-typed subcertificates",
          not forged.verifies())

    canonical_pin = report.sources[0]

    class EqualityPathDuck:
        fspath_calls = 0

        def __hash__(self) -> int:
            return hash(canonical_pin.identifier)

        def __eq__(self, _other: object) -> bool:
            return True

        def __fspath__(self) -> str:
            self.fspath_calls += 1
            return canonical_pin.path

    field_duck = EqualityPathDuck()
    duck_pin = gu.SourcePin(
        field_duck, field_duck, canonical_pin.sha256, field_duck,
    )
    check("D29 source pins reject equality/path field ducks before filesystem use",
          not duck_pin.verifies() and field_duck.fspath_calls == 0)
    forged = reseal_aggregate(replace(
        report, sources=(duck_pin,) + report.sources[1:],
    ))
    check("D30 the aggregate rejects a resealed nested field-duck source pin",
          not forged.verifies() and field_duck.fspath_calls == 0)


def repository_panel() -> dict[str, str]:
    section("E. Lean, artifacts, predecessors, and phase guards")
    required = (
        "apoly/geometric_uapoly.py",
        "env-lean/EnvLean/GeometricUAPoly.lean",
        "experiments/exp112_geometric_uapoly.py",
        "work-97.md",
    )
    check("E1 all four primary Work-97 artifacts exist",
          all((ROOT / path).is_file() for path in required))
    lean = (ROOT / required[1]).read_text(encoding="utf-8")
    forbidden = re.compile(r"\b(sorry|admit)\b|^[ \t]*axiom\b", re.MULTILINE)
    check("E2 Work-97 Lean has no sorry, admit, or custom axiom",
          forbidden.search(lean) is None)
    check("E3 Lean constructs the path quotient and induced map",
          all(fragment in lean for fragment in (
              "componentSetoid", "GeometricPi0", "ImplementedPhiImage",
              "componentPhi", "Quotient.lift",
          )))
    check("E4 Lean proves the direct two-class noninjectivity witness",
          all(fragment in lean for fragment in (
              "k0Component_ne_gEmptyComponent",
              "componentPhi_k0_eq_gEmpty", "componentPhi_not_injective",
          )))
    check("E5 scalar and coherence statements remain separately typed",
          "scalarSemanticKernelEquiv" in lean
          and "selectedGeometricBranch_agrees_with_Work88" in lean
          and "scalar_bijective_and_geometric_noninjective" in lean
          and "normalFormSectionImpliesGeometricInjectivity_exact" in lean
          and "geometricWork94_statuses_exact" in lean
          and "pi0_noninjectivity_does_not_supply_coherence" in lean)

    lean_env = {
        **os.environ,
        "PATH": f"{Path.home() / '.elan/bin'}:{os.environ.get('PATH', '')}",
    }
    focused = subprocess.run(
        ["lake", "env", "lean", "EnvLean/GeometricUAPoly.lean"],
        cwd=ROOT / "env-lean", text=True, capture_output=True,
        env=lean_env, check=False,
    )
    check("E6 the focused Lean module recompiles", focused.returncode == 0,
          focused.stderr[-700:])

    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    target = "category.geometric-uapoly"
    row = next(record for record in ledger["records"] if record["id"] == target)
    planned_row = {
        "id": target,
        "status": "open",
        "object": "set-level map from geometric M_total components to the implemented image of Phi",
        "hypotheses": [
            "the exact Work-88 branch",
            "the declared certified macroball class",
            "coherence and pi0 claims remain separate",
        ],
        "quantifiers": "not established; planned Work 97 must report injective, noninjective for M_total, or conditional exactly as Work 88 permits",
        "scope": "planned narrower geometric UAPoly disposition; the inherited scalar universality theorem and its broad conditional record are not overwritten",
        "evidence": ["audit-4.md", "audit-4-coverage.md"],
        "permitted_wording": "geometric UAPoly injectivity remains conditional on the Work-88 pi0 verdict",
        "forbidden_wording": "scalar universality, surjectivity, normal forms, or FDT proves geometric quotient injectivity",
    }
    promoted_row = {
        "id": target,
        "status": "refuted",
        "object": "set-level map from exact frozen M_total components to the implemented image of Phi on the Work-79 certified arithmetic-macroball class",
        "hypotheses": [
            "the exact inverse-closed Work-85 M_total presentation",
            "the Work-88 negative_for_M_total branch with its Work-87 K0 and G(empty) detector certificate",
            "arbitrary finite M_total path length and arbitrary intermediate carrier size on the declared Work-79 class",
            "coherence, all-finite-locality, and pi0 claims remain separate",
        ],
        "quantifiers": "every typed finite M_total occurrence and every finite M_total path on the declared Work-79 certified class; the K0/G(empty) pair refutes injectivity there, without quantifying over every finite local presentation",
        "scope": "the induced map pi0(M_total) to the implemented image of Phi is well defined and surjective by construction but is not injective; the inherited scalar universality and unrestricted geometric-connectivity records are unchanged",
        "evidence": list(required),
        "permitted_wording": "K0 and G(empty) have equal Phi but distinct exact M_total component classes, so the declared geometric quotient map is noninjective",
        "forbidden_wording": "this refutes every finite local presentation, proves a CircuitMacroball or PL-complex result, or settles double coherence, globular coherence, or finite derivation type",
    }
    root_lean = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    planned = (
        ledger["updated_after_work"] == 96
        and row == planned_row
        and ledger["artifact_index"][target]
        == ["audit-4.md", "audit-4-coverage.md"]
        and root_lean.count("import EnvLean.GeometricUAPoly\n") == 0
    )
    promoted = (
        ledger["updated_after_work"] >= 97
        and row == promoted_row
        and ledger["artifact_index"][target] == list(required)
        and root_lean.count("import EnvLean.GeometricUAPoly\n") == 1
    )
    check("E7 only the planned or exact promoted Work-97 phase is accepted",
          planned or promoted)
    artifact_items = list(ledger["artifact_index"].items())
    check("E8 all three immutable Detour 81-entry prefixes are unchanged",
          digest(ledger["records"][:81])
          == "d3bdbcc6a46749279ef307be8080dca37455a232c4dc62989ff073f278d339bc"
          and digest(dict(artifact_items[:81]))
          == "68731e4c91b3912d63fdb7df4e2ca32d1ebc5e71d9fe391bd892f48afffabda9"
          and digest(artifact_items[:81], sort_keys=False)
          == "664ae141a745a34f433052f90ed343ebb6e0d84e3e76bd20a5c5d8861cd2c661")
    records_without_target = [record for record in ledger["records"]
                              if record["id"] != target]
    artifacts_without_target = [(key, value) for key, value in artifact_items
                                if key != target]
    non_target_frozen = (
        digest(records_without_target)
        == "ea132c1c43e0219b38216fefe173f8fba66f13580d4daa5328ce3185d7b423e9"
        and digest(dict(artifacts_without_target))
        == "2159b62bd654ace6084047e21bcc581cc6d18202a6dbc0213894590c6fc22346"
        and digest(artifacts_without_target, sort_keys=False)
        == "4a265eee24b387f78d8ed54e4398152eee5030e423af67361857cd9a8b2de497"
    )
    check("E8b non-Work97 entries are frozen through its own promotion",
          ledger["updated_after_work"] > 97 or non_target_frozen)

    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    rows = tuple(line for line in coverage.splitlines()
                 if line.startswith("| 97 | `exp112` |"))
    check("E9 coverage has exactly one phase-aware Work-97 stage row",
          len(rows) == 1 and any(word in rows[0]
                                 for word in ("planned", "live", "complete")))
    work = " ".join((ROOT / "work-97.md").read_text(
        encoding="utf-8").split()).replace("`", "")
    check("E10 the Work log records the exact branch and witness",
          all(fragment in work for fragment in (
              "negative_for_M_total", "K0", "G(empty)",
              "pi0(M_total)", "not injective",
          )))
    check("E11 the Work log preserves the all-locality and coherence boundary",
          all(fragment in work for fragment in (
              "does not quantify over every finite local presentation",
              "double coherence", "globular coherence",
              "finite derivation type",
          )))

    predecessor_paths = tuple(
        next((ROOT / "experiments").glob(f"exp{number}_*.py"))
        for number in range(94, 112)
    )
    predecessor_env = {
        **os.environ,
        "PATH": (
            f"{Path(sys.executable).resolve().parent}:"
            f"{os.environ.get('PATH', '')}"
        ),
    }
    predecessor_runs = tuple(subprocess.run(
        [sys.executable, str(path)], cwd=ROOT, text=True,
        capture_output=True, check=False, env=predecessor_env,
    ) for path in predecessor_paths)
    failures = tuple(
        (path.name, run.returncode, (run.stdout + run.stderr)[-500:])
        for path, run in zip(predecessor_paths, predecessor_runs)
        if run.returncode != 0 or "0 FAIL" not in run.stdout
    )
    check("E12 every Audit-4 predecessor exp94 through exp111 passes",
          not failures, failures)

    root_run = subprocess.run(
        ["lake", "env", "lean", "EnvLean.lean"], cwd=ROOT / "env-lean",
        text=True, capture_output=True, env=lean_env, check=False,
    )
    if promoted:
        check("E13 the promoted aggregate Lean root recompiles",
              root_run.returncode == 0, root_run.stderr[-700:])
    else:
        check("E13 the planned phase deliberately keeps Work-97 out of root",
              root_lean.count("import EnvLean.GeometricUAPoly\n") == 0)

    hashes = {path: file_digest(path) for path in required}
    check("E14 every primary artifact has a distinct lowercase SHA-256",
          len(set(hashes.values())) == len(hashes)
          and all(re.fullmatch(r"[0-9a-f]{64}", value)
                  for value in hashes.values()))
    print("\nArtifact SHA-256", flush=True)
    for path, value in hashes.items():
        print(f"  {path}: {value}", flush=True)
    return hashes


print("Experiment 112 -- set-level geometric UAPoly disposition", flush=True)
_report = gu.build_geometric_uapoly_disposition()
aggregate_panel(_report)
induced_map_panel(_report)
comparison_panel(_report)
attack_panel(_report)
_hashes = repository_panel()


EXPECTED_CHECKS = 89
if EXPECTED_CHECKS >= 0 and PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)

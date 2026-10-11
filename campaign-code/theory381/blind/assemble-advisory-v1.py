"""Manual client adjudication of the frozen blind retrieval; no promotions."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(name):
    return json.loads((OUT / name).read_text())


def ref(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(name, value):
    path = OUT / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    return ref(path)


def stamp():
    return datetime.now(timezone.utc).isoformat()


questions = read("questions-before-proposals-v1.json")
queries = [read(f"query-{i}-v1.json") for i in range(1, 9)]
services = read("service-discovery-v1.json")["result"]["matches"]
service_by_id = {r["id"]: r for r in services}
review = {
    "classical-hodge": dict(
        hypotheses=["An explicitly supplied divisor on the same Fano variety may yield a rational Chow-cycle recipe under the existing cylinder theorem; an independently marked class outside the old rational span could then justify a typed reopening."],
        selected_records=["t380-cubic329-inverse-Fano-cylinder-and-scroll-divisor",
                          "370-geometry-CM15-explicit-exceptional-rational-cycle",
                          "371-geometry-factor-isogeny2025-cycle-push-pull"],
        proposed_guard_probe="Compare the retrieved rational Betti cylinder recipe with the full-cycle-span and filtered-comparison discharge tests on the same marked variety.",
        probe_result="The cubic record explicitly keeps the same rational span and requires a supplied divisor; the CM15 cycle and push/pull records remain questions. Neither an independent new target nor the global filtered comparison is supplied.",
        falsifiers=["Exhibit an independent supplied divisor/target outside AJ(V) and check its actual cycle marking and full comparison; this would falsify the current missing-producer assessment for that receiver.",
                    "A rational Betti equality with no Chow witness fails the stated Chow-passage test; integral saturation cannot be inferred by changing coefficients."],
        missing_producers=["Explicit coefficient-correct cycle-class map on the named receiver with commuting filtered comparison.",
                           "A guarded cycle family spanning the complete declared target, including any exceptional directions.",
                           "Required rational descent, effectivity and proper push/pull data."],
        callable_service_ids=["marked-rational-Hodge-fourcup", "supplied-cycle-Gram", "CM11-Tate-weight"],
        callability_qualification="These services check supplied arithmetic tensors, a supplied Gram span, or actual CM11 finite-prime weights. They do not synthesize a general Chow producer or comparison.",
        hostile_control="Reject positivity/period equality or rational Tate weights as a global algebraic-cycle family."),
    "categorical-kahler": dict(
        hypotheses=["An actual same-carrier disk/quilt and continuation construction could connect the existing guarded response ingredients to the categorical output; the missing categorical arrow must be provided separately."],
        selected_records=["369-geometry-moment-spin-Maslov4-source-adapter",
                          "t378-integral-correction-native-coherent-choice",
                          "t380-integral-cubical-power-multiplicative-homotopy"],
        proposed_guard_probe="Check whether retrieved local jets, source-scoped Floer carrier premises, additive carries or a single multiplicative homotopy produce the four named categorical output types.",
        probe_result="The response carrier record explicitly requires the named categorical object, disk/quilt products and continuation. Integral carry and cubical multiplicative homotopy records retain separate geometric and higher-coherence debt. They do not supply the nonlinear same-object categorical comparison.",
        falsifiers=["Construct a named same-carrier geometric morphism with the full off-diagonal matrix and receiver-valid naturality/nonlinear identity.",
                    "A finite jet, changed torus action or freely adjoined coherence filler does not meet that test."],
        missing_producers=["Actual off-diagonal response on the conjecture carrier.",
                           "Native geometric/categorical arrow and a same-object comparison.",
                           "Nonlinear natural correspondence with higher coherence and retained brane/spin choices."],
        callable_service_ids=["compact-toric-moment-level", "toric-response-Floer", "integral-cubical-power-homotopy"],
        callability_qualification="Toric services require literal independent torus data and retain Floer theorem imports; cubical execution returns one homotopy component. These are separately callable local checks, not the required native categorical composition.",
        hostile_control="Reject a different torus action, positive local response, finite jet or one homotopy component as a full nonlinear natural categorical reconstruction."),
    "discrete-lie": dict(
        hypotheses=["Retaining the actual integral cochain and stabilizer can be a useful local input to an action-compatible comparison; boundary realization and apartment gluing require new receiver-local producers."],
        selected_records=["t377-native-integral-degree-two-stabilizers", "t370-graph-lattice"],
        proposed_guard_probe="Compare the marked finite translation stabilizer theorem and CM graph-lattice arithmetic with the measurable-boundary and global-building output types.",
        probe_result="The degree-two service explicitly constructs no cocycle, quotient map or building adapter. A CM graph lattice is an arithmetic intersection lattice, not a building or measurable boundary. The displayed records contain no such native producer.",
        falsifiers=["Produce an action-compatible chain comparison and measurable boundary map with all panel-overlap and opposition coherences, preserving every stabilizer.",
                    "Equal periods, a finite apartment or a Gram matrix alone fails this construction test."],
        missing_producers=["Incidence- and action-compatible chain comparison on the named lattice/building.",
                           "Measurable equivariant boundary map.",
                           "Native panel/opposition globalization and the ambient field/lattice rigidity hypotheses."],
        callable_service_ids=[],
        separately_configured_service="integral_degree_two_service",
        callability_qualification="Theory380 separately declares apoly/integral_degree_two.py on MarkedIntegralDegreeTwoInput-v1. Its guard-restricted arithmetic status is inherited metadata; no invocation or native construction was performed here.",
        hostile_control="Reject stabilizer erasure and the lexical collision between an arithmetic intersection lattice and a geometric building."),
    "condensed-perfectoid": dict(
        hypotheses=["Actual geometric finite-free comparison maps with retained witnesses could enter the existing exact homotopy/lifting services; a solid tensor/limit theorem still needs explicit topology and categorical hypotheses."],
        selected_records=["t379-finite-free-derived-comparison-and-squarezero-ghost-ideal",
                          "t380-finite-padic-tower-and-integer-lift-certificate"],
        proposed_guard_probe="Compare ordinary fixed-finite-rank p-adic compatibility and exact finite cochain homotopy with solid base change and tensor/limit exchange on a perfectoid tower.",
        probe_result="The records and services require supplied integer/cochain data and explicitly exclude inferred geometric Frobenius, varying-rank towers and solid exchange. Ordinary compatible inverse-limit existence therefore leaves the original condensed/perfectoid output types unmet.",
        falsifiers=["Provide the geometric cochain/Frobenius maps with compatible retained homotopies and a proved exchange equivalence in the specified solid category.",
                    "An arbitrary chosen lower witness without descendants at every level, varying rank, or ordinary tensor substituted for completed tensor fails the guards."],
        missing_producers=["Geometric finite-free comparison and semilinear Frobenius/filtered cochain maps.",
                           "Topology-preserving solid base change.",
                           "Completed tensor/infinite-limit exchange and effective descent on the actual tower."],
        callable_service_ids=["finite-horizontal-specialization", "finite-free-derived-homotopy",
                              "retained-filtered-homotopy-lift", "integer-presented-padic-lift"],
        callability_qualification="The services accept explicit bounded matrices, cochain maps and retained witnesses. Registry discovery confirms separate callability; neither these calls nor any geometric/native constructor were executed.",
        hostile_control="Reject finite-stage success, an ordinary fixed-rank tower, or a cohomology profile as completed tensor exchange or effective perfectoid descent."),
}
sentinels = []
for spec in questions["clients"]:
    client = spec["client_id"]
    qs = [q for q in queries if q["client"] == client]
    data = review[client]
    available = {m["id"] for q in qs for m in q["result"]["matches"]}
    assert set(data["selected_records"]) <= available
    service_status = [{k: service_by_id[s][k] for k in
                      ["id", "input_schema", "output_schema", "guards", "native_source_port"]}
                      for s in data["callable_service_ids"]]
    sentinels.append(dict(
        schema="SentinelDelta-v1", client_id=client, baseline_digest=spec["digest"],
        obligation_ids=[r["id"] for r in spec["hard_obligations"]],
        query_receipts=[ref(OUT / f"query-{queries.index(q)+1}-v1.json") for q in qs],
        reason="Pre-frontier blind baseline; no Theory381 frontier delta was visible.",
        changed_typed_inputs=[], status="baseline-open-no-discharge",
        residual_before=spec["normalized_residuals"], residual_after=spec["normalized_residuals"],
        type_guards=spec["type_guards"], forbidden_relaxations=spec["forbidden_relaxations"],
        hard_discharge_count=0, new_native_constructions=0,
        reachability=dict(reviewed_retrieval="Observed bounded record retrieval with full eligible orders retained.",
                          native_path_reachability="Not re-executed; unchanged Theory368 rules/interfaces are pinned. No negative path theorem is claimed."),
        callability=dict(registry_status="Validated public registry listing; literal input required.",
                         relevant_services=service_status, execution_calls=0,
                         qualification=data["callability_qualification"]),
        native_status="No native producer or receiver binding is constructed by this sentinel; displayed records have native_ports=0 and semantic_executable=false.",
        conclusion_class="No new broad-client discharge from the displayed pinned baseline ingredients.",
        authority_class="Advisory manual guard/type review of existing root-admitted records; no new mathematical authority.",
        deep_attack_trigger=False,
        deep_attack_reason="Displayed ingredients preserve explicit receiver/producer gaps; lexical overlap and existing local advances alone do not trigger a fresh attack.",
        reopening_condition=spec["reopening_policy"] + "; supply the exact missing producer with receiver-local guard and discharge evidence.",
        **data, automatic_promotions=0))

advisory = write("advisory-v1.json", dict(
    schema="Theory381BlindAdvisory-v1", frozen_utc=stamp(),
    baseline_commit=questions["baseline_commit"], role="fresh-blind-four-client-sentinel",
    input_manifest=ref(OUT / "input-pin-manifest-v1.json"),
    question_manifest=ref(OUT / "questions-before-proposals-v1.json"),
    query_summary=ref(OUT / "query-summary-v1.json"),
    service_discovery=ref(OUT / "service-discovery-v1.json"),
    sentinels=sentinels, first_origin="Questions frozen before queries; proposals retrieved from Theory380 only; this manual guard review supplies feedback.",
    actual_probe_kind="Manual receiver/type/guard comparison, not a newly executed mathematical checker.",
    literature_status="No corpus or new campaign suggestions read; source paths/digests are provenance only.",
    reachability_callability_native_distinct=True,
    visibility_denominators=dict(indexed_records=read("input-pin-manifest-v1.json")["indexed_records"],
                                 eligible_per_query=[q["result"]["eligible_records"] for q in queries],
                                 displayed_occurrences=32,
                                 distinct_displayed_records=len({m["id"] for q in queries for m in q["result"]["matches"]}),
                                 registry_services=len(services), source_reading_calls=0,
                                 native_search_calls=0, mathematical_checker_calls=0,
                                 reviewed_queries=8, service_discovery_calls=1),
    cross_client_feedback="Several clients require an actual marked receiver map after finite arithmetic/cohomological evidence. These gaps are not anti-unified into a shared theorem because their coefficients, categories and discharge tests differ.",
    retrieval_quality_observation="Literal-overlap retrieval surfaces off-topic analytic laws for some Hodge/condensed questions and arithmetic lattices for building questions; preserve output ranks without treating these collisions as bridges.",
    hard_obligations_retained=15, hard_discharges=0, atlas_mutations=0,
    authority_promotions=0, automatic_promotions=0))

pins = read("input-pin-manifest-v1.json")["pins"]
for pin in pins:
    assert ref(ROOT / pin["path"]) == pin, pin["path"]
assert all(q["returncode"] == 0 for q in queries)
assert all(q["result"]["library_records"] == 604 for q in queries)
assert all(q["started_utc"] > questions["frozen_utc"] for q in queries)
assert all(q["result"]["native_checker_calls"] == 0 for q in queries)
assert len(services) == 24
assert sum(len(s["obligation_ids"]) for s in sentinels) == 15
assert all(s["residual_before"] == s["residual_after"] for s in sentinels)
assert all(p.stat().st_size < 100_000_000 for p in OUT.iterdir() if p.is_file())
validation = write("packet-validation-v1.json", dict(
    schema="Theory381BlindValidation-v1", validated_utc=stamp(), status="PASS",
    input_pins_rechecked=len(pins), clients=4, questions=8, retained_hard_obligations=15,
    registry_services=24, all_questions_precede_queries=True,
    native_and_checker_calls=0, all_artifacts_under_100MB=True,
    residuals_preserved=True, provenance_pinned=True, automatic_promotions=0))
seal = write("seal-v1.json", dict(
    schema="Theory381BlindChronologySeal-v1", sealed_utc=stamp(),
    baseline_commit=questions["baseline_commit"], advisory=advisory, validation=validation,
    files=[ref(p) for p in sorted(OUT.iterdir()) if p.is_file()],
    blind_status="FROZEN-BEFORE-CAMPAIGN-SCOPE-OR-CORPUS-EXPOSURE",
    chronology=["Pinned baseline policy, client, operator and indexed evidence inputs.",
                "Froze independent client-obligation questions before any query result.",
                "Ran eight bounded reviewed queries and one service registry discovery.",
                "Manually compared displayed ingredients with receiver-local guards and discharge tests.",
                "Retained all fifteen hard obligations and sealed advisory/provenance."],
    forbidden_material_not_opened=["next-campaign-after-theory380.md", "Theory381 scopes/plans/portfolio/research", "../poly-assist corpus"],
    allowed_campaign_work_after_this_seal="Root may release pinned corpus/conditioned research; this blind packet remains immutable.",
    automatic_promotions=0, atlas_mutations=0))
print(json.dumps(seal, indent=2))

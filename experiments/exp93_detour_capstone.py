"""Experiment 93 -- Detour-1 exact-map capstone and full regression gate.

This is a fail-fast integration experiment.  It keeps theorem maps separate
from analogy edges, replays every stable Work-68--77 payload adapter, checks
the final ledger/coverage/theory parity, and runs the predecessor and Detour
gates required by Work 78.  Every child process receives a fresh external
Python cache directory.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import detour_capstone as dc
from apoly import detour_dictionary as dd


PASS = 0


def check(label: str, condition: bool, detail: str = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail}")
    PASS += 1
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}", flush=True)


def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78, flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def classification_panel() -> dc.DetourCapstone:
    section("A. Six-way classification and two-phase campaign completion")

    capstone = dc.build_detour_capstone()
    review = dc.recorded_independent_review()
    review_signed = review.status is dc.IndependentReviewStatus.SIGNED_OFF
    check("the canonical implementation capstone verifies",
          capstone.verifies() and capstone.implementation_ready)
    check("campaign completion is derived from the repository review record",
          capstone.campaign_complete is review_signed
          and capstone.independent_review == review
          and capstone.reviewed_works == review.reviewed_works)
    check("the repository review record has an exact pending or signed form",
          (
              not review_signed
              and review.reviewed_works == ()
              and review.reviewer is None
              and review.attested_structural_digest is None
              and review.attestation is None
          ) or (
              review_signed
              and review.reviewed_works == dc.DETOUR_WORKS
              and review.reviewer is not None
              and review.attested_structural_digest
                  == capstone.structural_digest
              and review.attestation is not None
          ))
    check("callers cannot supply or override the independent-review state",
          rejects(lambda: dc.build_detour_capstone(dc.DETOUR_WORKS), TypeError))
    check("all canonical structural manifests have their frozen sizes",
          len(capstone.classifications) == 73
          and len(capstone.actual_maps.nodes) == 61
          and len(capstone.actual_maps.maps) == 42
          and len(capstone.analogies.edges) == 12
          and len(capstone.artifacts) == 41
          and len(capstone.stages) == 11
          and len(capstone.reviews) == 11
          and len(capstone.payload_contracts) == 14)

    judgments = capstone.classifications
    identifiers = tuple(item.identifier for item in judgments)
    check("every proposed bridge has one stable unique classification",
          len(identifiers) == len(set(identifiers)))
    distribution = Counter(item.classification for item in judgments)
    check("all six Work-78 classification classes occur",
          set(distribution) == set(dc.BridgeClass),
          ", ".join(
              f"{kind.value}={distribution[kind]}" for kind in dc.BridgeClass
          ))
    check("the six-way disposition profile is frozen",
          tuple(distribution[kind] for kind in dc.BridgeClass)
          == (14, 24, 3, 6, 15, 11))

    mapped = {
        dc.BridgeClass.PROVED_ISOMORPHISM_OR_EQUIVALENCE,
        dc.BridgeClass.COMPUTED_EXPLICIT_MAP_WITH_INVARIANT,
    }
    check("proved and computed bridge rows cite actual maps",
          all(item.actual_map_ids
              for item in judgments if item.classification in mapped))
    check("finite-evidence rows name both conjecture and exact bound",
          all(item.named_conjecture and item.bounded_scope
              for item in judgments
              if item.classification is
              dc.BridgeClass.FINITE_EVIDENCE_SUPPORTING_NAMED_CONJECTURE))
    check("conditional rows retain named missing hypotheses",
          all(item.missing_hypotheses
              for item in judgments
              if item.classification is
              dc.BridgeClass.CONDITIONAL_BRIDGE_WITH_NAMED_MISSING_HYPOTHESIS))
    check("negative rows retain an exact obstruction witness",
          all(item.obstruction_witness
              for item in judgments
              if item.classification is
              dc.BridgeClass.EXACT_OBSTRUCTION_OR_COUNTEREXAMPLE))
    check("rejected rows retain a type or index mismatch",
          all(item.mismatch_reason and not item.actual_map_ids
              for item in judgments
              if item.classification is
              dc.BridgeClass.REJECTED_TYPE_OR_INDEX_MISMATCH))

    origin_ids = tuple(
        relation_id for item in judgments
        for relation_id in item.origin_work68_relation_ids
    )
    dictionary_ids = tuple(item.identifier for item in dd.relation_manifest())
    check("every Work-68 proposed relation receives one final disposition",
          len(origin_ids) == len(set(origin_ids))
          and set(origin_ids) == set(dictionary_ids))
    cited_source_ids = {
        source_id for item in judgments for source_id in item.imported_source_ids
    }
    check("all sixteen resolved primary-source pins are cited by final judgments",
          cited_source_ids
          == {item.identifier for item in dd.source_manifest()})

    check("the structural digest is canonical and excludes review status",
          capstone.structural_digest == dc.canonical_capstone_digest())
    check("all eight canonical capstone forgeries fail closed",
          dc.verify_adversarial_forgeries()
          and len(dc.adversarial_forgery_panel(capstone)) == 8
          and all(not item.verifies()
                  for item in dc.adversarial_forgery_panel(capstone)))
    check("a deleted negative result invalidates the capstone",
          not dc.forge_deleted_negative_result(capstone).verifies())
    check("a promoted conditional result invalidates the capstone",
          not dc.forge_promoted_conditional(capstone).verifies())
    check("a forged early completion bit invalidates the capstone",
          not dc.forge_premature_campaign_completion(capstone).verifies())
    check("review attestations reject duplicates, gaps, booleans, and bad digests",
          rejects(lambda: dc.IndependentReviewAttestation(
              dc.IndependentReviewStatus.SIGNED_OFF,
              (68, 68), "reviewer", capstone.structural_digest, "attested",
          ), ValueError)
          and rejects(lambda: dc.IndependentReviewAttestation(
              dc.IndependentReviewStatus.SIGNED_OFF,
              tuple(range(68, 78)), "reviewer",
              capstone.structural_digest, "attested",
          ), ValueError)
          and rejects(lambda: dc.IndependentReviewAttestation(
              dc.IndependentReviewStatus.SIGNED_OFF,
              (True,), "reviewer", capstone.structural_digest, "attested",
          ), TypeError)
          and rejects(lambda: dc.IndependentReviewAttestation(
              dc.IndependentReviewStatus.SIGNED_OFF,
              dc.DETOUR_WORKS, "reviewer", "0" * 63, "attested",
          ), ValueError))
    return capstone


def graph_panel(capstone: dc.DetourCapstone) -> None:
    section("B. Actual-map graph and non-composable analogy graph")

    payload_ids = tuple(item.identifier for item in capstone.payload_contracts)
    graph = capstone.actual_maps
    check("the typed actual-map graph verifies", graph.verifies(payload_ids))
    check("actual nodes and maps have duplicate-free identifiers",
          len({item.identifier for item in graph.nodes}) == len(graph.nodes)
          and len({item.identifier for item in graph.maps}) == len(graph.maps))
    cited = {
        map_id for item in capstone.classifications
        for map_id in item.actual_map_ids
    }
    check("every and only actual maps are cited by classified judgments",
          cited == {item.identifier for item in graph.maps})
    route_count = sum(
        len(item.actual_map_routes) for item in capstone.classifications
    )
    check("all forty-six claimed routes partition their cited maps in order",
          route_count == 46
          and all(
              tuple(map_id for route in item.actual_map_routes
                    for map_id in route) == item.actual_map_ids
              for item in capstone.classifications
          ))
    node_by_id = {item.identifier: item for item in graph.nodes}
    map_by_id = {item.identifier: item for item in graph.maps}
    independently_typed_routes = True
    for judgment in capstone.classifications:
        for route_ids in judgment.actual_map_routes:
            route = tuple(map_by_id[map_id] for map_id in route_ids)
            independently_typed_routes = independently_typed_routes and (
                all(left.target == right.source
                    for left, right in zip(route, route[1:]))
                and node_by_id[route[0].source].object_type
                    is judgment.source_type
                and node_by_id[route[-1].target].object_type
                    is judgment.target_type
            )
    check("every claimed route composes and has the judgment endpoint types",
          independently_typed_routes)
    cycle_minimal = next(
        item for item in graph.maps
        if item.identifier == "map.w69.cycle-minimal"
    )
    check("the Work-69 zero comparison remains an integral-lattice map",
          node_by_id[cycle_minimal.source].object_type
              is dc.ObjectType.INTEGRAL_LATTICE
          and node_by_id[cycle_minimal.target].object_type
              is dc.ObjectType.INTEGRAL_LATTICE)
    package_screen = next(
        item for item in graph.maps
        if item.identifier == "map.w76.package-screen"
    )
    check("the Work-76 screen is elementwise over the four-package panel",
          package_screen.source == "four-package-panel-member"
          and "four fixed packages" in package_screen.invariant)
    scalar_forgetting = next(
        item for item in capstone.classifications
        if item.identifier == "w75.typed-scalar-forgetting"
    )
    check("the three Work-75 forgetting functors remain parallel routes",
          len(scalar_forgetting.actual_map_routes) == 3
          and all(len(route) == 1
                  for route in scalar_forgetting.actual_map_routes))

    fan_path = dc.compose_actual_maps((
        "map.w68.positive-full", "map.w68.full-grobner",
    ), graph)
    check("a genuine positive-to-full-to-Groebner inclusion path composes",
          fan_path.source == "positive-trop-fan"
          and fan_path.target == "plucker-grobner-fan"
          and fan_path.intermediate_nodes == ("full-trop-fan",))
    tree_path = dc.compose_actual_maps((
        "map.w71.triangulation-cluster", "map.w71.cluster-tree",
    ), graph)
    check("the explicit triangulation-cluster-planar-tree path composes",
          tree_path.source == "hex-triangulations"
          and tree_path.target == "planar-tree-cones")
    reciprocal_path = dc.compose_actual_maps((
        "map.w77.circuit-ideal", "map.w77.reciprocal-closure",
    ), graph)
    check("the represented-matroid circuit-to-reciprocal path composes",
          reciprocal_path.source == "represented-matroid"
          and reciprocal_path.target == "reciprocal-closure")
    check("endpoint-mismatched actual maps cannot be composed",
          rejects(lambda: dc.compose_actual_maps((
              "map.w68.positive-full", "map.w71.forget-open",
          ), graph), ValueError, "matching"))
    check("unknown actual map identifiers fail closed",
          rejects(lambda: dc.compose_actual_maps(("map.not-present",), graph),
                  KeyError, "unknown"))

    analogies = capstone.analogies
    check("the separate analogy graph verifies and has no composable edge",
          analogies.verifies() and all(not item.composable
                                       for item in analogies.edges))
    check("even endpoint-compatible analogy edges cannot enter composition",
          rejects(lambda: dc.compose_analogy_edges((
              analogies.edges[0].identifier,
          ), analogies), TypeError, "non-composable"))
    check("promoting an analogy to the actual-map graph invalidates parity",
          not dc.forge_analogy_as_actual_map(capstone).verifies())
    check("a reversed non-composable route invalidates the capstone",
          not dc.forge_noncomposable_map_route(capstone).verifies())
    check("map-kind signature checks reject an ill-typed forged graph",
          not replace(
              graph,
              maps=(replace(
                  graph.maps[0],
                  kind=dc.MapKind.POISSON_ISOMORPHISM,
              ),) + graph.maps[1:],
          ).verifies(payload_ids))


def payload_and_artifact_panel(capstone: dc.DetourCapstone) -> None:
    section("C. Stable payload replay, artifacts, stages, and reviews")

    audit = dc.replay_stable_payloads(range(68, 78))
    check("all replayable Work-68--77 payload adapters pass", audit.valid,
          "; ".join(item.detail for item in audit.results if not item.passed))
    check("twelve no-argument payload contracts replay",
          audit.replayed_count == 12)
    check("only the explicit Work-73 tower-argument adapter is deferred",
          audit.skipped_contract_ids == ("payload.w73.topology-functor",))
    check("every bridge judgment is validated by one payload contract",
          len({bridge_id for item in capstone.payload_contracts
               for bridge_id in item.validates_bridge_ids}) == 73
          and sum(len(item.validates_bridge_ids)
                  for item in capstone.payload_contracts) == 73)
    payload_work_by_bridge = {
        bridge_id: item.work
        for item in capstone.payload_contracts
        for bridge_id in item.validates_bridge_ids
    }
    check("payload ownership follows the Work that resolved each judgment",
          all(payload_work_by_bridge[item.identifier] == item.resolution_work
              for item in capstone.classifications)
          and payload_work_by_bridge["w68.forget-six-four-open"] == 71
          and payload_work_by_bridge["w68.forget-six-four-compact"] == 71
          and payload_work_by_bridge["w68.work65-rank-two-fiber"] == 76
          and not dc.forge_wrong_work_payload_ownership(capstone).verifies())
    relation_by_id = {
        item.identifier: item for item in dd.relation_manifest()
    }
    check("each imported source pin remains attached to its local relation",
          all(
              judgment.imported_source_ids
              == relation_by_id[relation_id].source_ids
              for judgment in capstone.classifications
              for relation_id in judgment.origin_work68_relation_ids
          )
          and not dc.forge_relation_local_source_swap(capstone).verifies())

    files = dc.audit_artifact_files(ROOT)
    check("all forty-one final Detour artifacts exist",
          files.valid and len(files.checked_paths) == 41,
          repr(files.missing_paths))
    check("artifact paths are duplicate-free and workspace-relative",
          len(files.checked_paths) == len(set(files.checked_paths))
          and all(not Path(path).is_absolute() and ".." not in Path(path).parts
                  for path in files.checked_paths))

    check("the stage manifest covers every Work from 68 through 78 once",
          tuple(item.work for item in capstone.stages) == tuple(range(68, 79)))
    check("each stage names its experiment, log, claim, and final disposition",
          all(item.experiment_artifact_id in item.artifact_ids
              and item.log_artifact_id in item.artifact_ids
              and item.claim_id
              and item.final_status_requirement
              for item in capstone.stages))
    staged_artifacts = {
        artifact_id for item in capstone.stages for artifact_id in item.artifact_ids
    }
    check("stage requirements cover every artifact manifest row",
          staged_artifacts == {item.identifier for item in capstone.artifacts})
    check("the eleven review protocols remain read-only-then-replay",
          tuple(item.work for item in capstone.reviews) == tuple(range(68, 79))
          and all(item.read_only_until_findings and item.repair_then_replay
                  for item in capstone.reviews))
    check("deleting the Work-78 theory artifact invalidates the capstone",
          not dc.forge_stage_artifact_omission(capstone).verifies())


def parity_panel(capstone: dc.DetourCapstone) -> bool:
    section("D. Ledger, coverage, work-log, specification, and theory parity")

    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    records = ledger["records"]
    record_by_id = {item["id"]: item for item in records}
    artifacts = ledger["artifact_index"]
    detour_ids = tuple(item.claim_id for item in capstone.stages)
    final_state = ledger.get("detour1_completed_after_work") == 78
    detour_prefix = records[:81]
    detour_prefix_by_id = {item["id"]: item for item in detour_prefix}
    check("the cumulative ledger retains the exact 81-record Detour prefix",
          len(records) >= 81
          and len(records) == len(artifacts) == len(record_by_id)
          and len(detour_prefix_by_id) == 81)
    check("the exact eleven stage claim IDs close the Detour ledger prefix",
          tuple(item["id"] for item in records[70:81]) == detour_ids
          and set(detour_ids) <= set(artifacts))
    check("Audit 3 remains frozen and the Detour phase bit is consistent",
          ledger.get("audit3_completed_after_work") == 67
          and ledger.get("detour1_started_after_work") == 68
          and final_state is capstone.campaign_complete
          and (
              (final_state and ledger.get("updated_after_work", 0) >= 78)
              or (not final_state
                  and "detour1_completed_after_work" not in ledger
                  and ledger.get("updated_after_work") == 77)
          ))

    expected_status = {
        "detour.object-source-dictionary": "definition",
        "defect.associahedral-comparison-gap": "computed",
        "defect.polygon-family-gap": "computed",
        "geometry.cluster-tropical-moduli-bridge": "computed",
        "rewrite.missing-square-coherence": "computed",
        "rewrite.cellular-fi-functoriality": "computed",
        "complexity.shared-dag-ef-pit": "conditional",
        "categorification.phi-fiber-refinement": "computed",
        "category.rank-two-correspondence": "computed",
        "incidence.matroid-hodge-rigidity": "computed",
        "detour.cross-lane-capstone": "computed" if final_state else "open",
    }
    check("all eleven Detour ledger statuses match their earned scopes",
          {identifier: record_by_id[identifier]["status"]
           for identifier in detour_ids} == expected_status)
    check("every Detour record has complete theorem-language fields",
          all(record_by_id[identifier].get(field)
              for identifier in detour_ids
              for field in ("object", "hypotheses", "quantifiers", "scope",
                            "evidence", "permitted_wording", "forbidden_wording")))
    check("every indexed Detour artifact exists and appears in record evidence",
          all(
              set(artifacts[identifier])
              <= set(record_by_id[identifier]["evidence"])
              and all((ROOT / path).is_file() for path in artifacts[identifier])
              for identifier in detour_ids
          ))

    coverage = (ROOT / "detour-1-coverage.md").read_text(encoding="utf-8")
    coverage_rows = dict(re.findall(
        r"^\| `([^`]+)` \| `([^`]+)` \|", coverage, flags=re.MULTILINE
    ))
    check("coverage has exact machine-status parity for the 81-record Detour prefix",
          len(coverage_rows) == 81
          and set(coverage_rows) == set(detour_prefix_by_id)
          and all(
              coverage_rows[identifier] == detour_prefix_by_id[identifier]["status"]
              for identifier in detour_prefix_by_id
          ))
    reviewed_stage_count = len(re.findall(
              r"^\| (?:6[89]|7[0-8]) \|.*\| complete and independently reviewed \|$",
              coverage,
              flags=re.MULTILINE,
          ))
    check("human Detour stage gates match the two-phase review state",
          reviewed_stage_count == (11 if final_state else 10)
          and (final_state or
               "implementation complete; independent review pending" in coverage))
    check("coverage retains the historical 70-record boundary and global opens",
          "70-record historical snapshot" in coverage
          and "global geometric-kernel completeness" in coverage
          and "completeness open" in coverage)

    for work in range(68, 78):
        text = (ROOT / f"work-{work}.md").read_text(encoding="utf-8")
        check(f"Work {work} log records completed independent review",
              "Status:" in text and "complete" in text.splitlines()[2].lower()
              and "review" in text.splitlines()[2].lower())

    work78 = (ROOT / "work-78.md").read_text(encoding="utf-8")
    check("Work 78 log matches the two-phase review state",
          (final_state
           and "Status: complete and independently reviewed." in work78)
          or (not final_state
              and "Status: implementation complete; independent adversarial review pending." in work78))

    specification = (ROOT / "detour-1.md").read_text(encoding="utf-8")
    check("the Detour specification matches the two-phase review state",
          (final_state
           and "Status: complete and independently reviewed." in specification)
          or (not final_state and
              "Status: implementation complete; independent capstone review pending." in specification))
    check("the specification still returns to the exact recommended campaign",
          "global geometric-kernel and coherent-completeness campaign" in specification
          and "no further transversal detour is recommended" in specification)

    theory = (ROOT / "theory-1.md").read_text(encoding="utf-8")
    check("the theory contains the bounded associahedral comparison theorem",
          "The bounded associahedral comparison gap" in theory
          and "map to zero" in theory
          and "sole minimal polynomial Koszul direction" in theory)
    check("the theory separates theorem maps from analogy edges",
          "Analogy edges are recorded separately" in theory
          and "used in theorem composition" in theory)
    check("the theory retains all major rejected promotions",
          "No Pluecker-resolution" in theory
          and "no FI-module or stability theorem" in theory
          and "Lipshitz--Sarkar" in theory
          and "monodromy tensor functor" in theory)
    check("the theory explicitly returns to the unresolved global kernel",
          "next campaign returns to the global geometric kernel" in theory
          and "only then seek coherent completion/FDT" in theory)
    return final_state


EXPECTED_REGRESSION_GATES = (
    (40, "experiments/exp55_defect_toric.py", 39),
    (49, "experiments/exp64_rewrite_tower.py", 50),
    (50, "experiments/exp65_rewrite_3coherence.py", 63),
    (52, "experiments/exp67_ac_completion.py", 46),
    (53, "experiments/exp68_defect_resolution.py", 63),
    (55, "experiments/exp70_secondary_persistence.py", 56),
    (56, "experiments/exp71_rank2_ribbon.py", 104),
    (57, "experiments/exp72_modular_tube.py", 110),
    (58, "experiments/exp73_boundary_pairing.py", 46),
    (59, "experiments/exp74_filtered_categorification.py", 147),
    (64, "experiments/exp79_hochschild.py", 95),
    (65, "experiments/exp80_realization_monodromy.py", 82),
    (66, "experiments/exp81_geometry_complexity.py", 62),
    (67, "experiments/exp82_uapoly_capstone.py", 80),
)
REGRESSION_GATES = EXPECTED_REGRESSION_GATES

EXPECTED_DETOUR_GATES = (
    (68, "experiments/exp83_detour_contracts.py", 80),
    (69, "experiments/exp84_associahedral_gap.py", 83),
    (70, "experiments/exp85_polygon_gap.py", 83),
    (71, "experiments/exp86_cluster_moduli.py", 73),
    (72, "experiments/exp87_coherence_modulo.py", 51),
    (73, "experiments/exp88_cellular_fi.py", 78),
    (74, "experiments/exp89_sharing_ef_pit.py", 112),
    (75, "experiments/exp90_phi_fibers.py", 87),
    (76, "experiments/exp91_rank2_bridge.py", 85),
    (77, "experiments/exp92_matroid_hodge.py", 80),
)
DETOUR_GATES = EXPECTED_DETOUR_GATES

EXPECTED_SAGE_GATE_SCRIPTS = frozenset({
    "exp68_defect_resolution.py",
    "exp70_secondary_persistence.py",
    "exp71_rank2_ribbon.py",
    "exp72_modular_tube.py",
    "exp74_filtered_categorification.py",
    "exp79_hochschild.py",
    "exp85_polygon_gap.py",
})
SAGE_GATE_SCRIPTS = EXPECTED_SAGE_GATE_SCRIPTS


def gate_manifests_verify(
    regressions: object,
    detour: object,
    sage_scripts: object,
) -> bool:
    """Freeze every Work, path, count, and established Sage entry point."""

    return bool(
        type(regressions) is tuple
        and regressions == EXPECTED_REGRESSION_GATES
        and type(detour) is tuple
        and detour == EXPECTED_DETOUR_GATES
        and type(sage_scripts) is frozenset
        and sage_scripts == EXPECTED_SAGE_GATE_SCRIPTS
    )

SUMMARY_COUNT_PATTERNS = (
    re.compile(
        r"\b(?:Experiment\s+\d+\s+complete|exp\d+\s+summary)"
        r"\s*:\s*(\d+)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bexp\d+\s*:\s*(\d+)(?:/\d+)?\s+checks\s+passed\b",
        re.IGNORECASE,
    ),
    re.compile(r"\bALL\s+(\d+)\b.*\bASSERTIONS\s+PASSED\b",
               re.IGNORECASE),
    re.compile(r"\bAll\s+(\d+)\b.*\bchecks?\s+passed\b",
               re.IGNORECASE),
    re.compile(r"\bassertions\s+passed\s*:\s*(\d+)\b",
               re.IGNORECASE),
)


def exact_summary_count(summary: str) -> int:
    """Parse the advertised check count, never by substring coincidence."""

    matches = [
        int(match.group(1))
        for pattern in SUMMARY_COUNT_PATTERNS
        for match in (pattern.search(summary),)
        if match is not None
    ]
    if len(matches) != 1:
        raise AssertionError(
            f"success summary needs one exact count field, got {matches}: {summary}"
        )
    return matches[0]


def run_clean_gate(work: int, script: str, expected_checks: int) -> str:
    """Run one gate under a fresh cache outside the workspace."""

    with tempfile.TemporaryDirectory(
        prefix=f"apoly-work78-w{work}-", dir="/tmp"
    ) as cache_dir:
        cache = Path(cache_dir).resolve()
        if cache.is_relative_to(ROOT.resolve()) or any(cache.iterdir()):
            raise AssertionError("child cache must start empty outside the workspace")
        env = os.environ.copy()
        env.update({
            "PYTHONPYCACHEPREFIX": str(cache),
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONHASHSEED": "0",
        })
        command = (
            ["sage", "-python", "-u", script]
            if Path(script).name in SAGE_GATE_SCRIPTS
            else [sys.executable, "-u", script]
        )
        result = subprocess.run(
            command,
            cwd=ROOT,
            env=env,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=1200,
            check=False,
        )
    if result.returncode != 0:
        tail = "\n".join(result.stdout.splitlines()[-80:])
        raise AssertionError(
            f"Work {work} gate {script} exited {result.returncode}:\n{tail}"
        )
    summary_lines = [
        line.strip() for line in result.stdout.splitlines()
        if re.search(
            r"(?:PASS, 0 FAIL|checks passed|ASSERTIONS PASSED|"
            r"assertions passed|contract checks passed|Work-[0-9]+ .*checks passed)",
            line,
            flags=re.IGNORECASE,
        )
    ]
    if not summary_lines:
        raise AssertionError(f"Work {work} gate emitted no success summary")
    summary = summary_lines[-1]
    observed_checks = exact_summary_count(summary)
    if observed_checks != expected_checks:
        raise AssertionError(
            f"Work {work} expected {expected_checks} checks, "
            f"observed {observed_checks}: {summary}"
        )
    return summary


def regression_panel() -> None:
    section("E. Required predecessor regressions from fresh external caches")
    check("the predecessor manifest freezes every Work, script, count, and runner",
          gate_manifests_verify(
              REGRESSION_GATES, DETOUR_GATES, SAGE_GATE_SCRIPTS
          ))
    check("the predecessor manifest freezes all 1,043 advertised checks",
          sum(count for _work, _script, count in REGRESSION_GATES) == 1043)
    swapped = list(REGRESSION_GATES)
    left, right = swapped[2], swapped[4]
    swapped[2] = (left[0], right[1], left[2])
    swapped[4] = (right[0], left[1], right[2])
    check("equal-count predecessor script swaps fail manifest verification",
          not gate_manifests_verify(
              tuple(swapped), DETOUR_GATES, SAGE_GATE_SCRIPTS
          ))
    check("summary counts are parsed exactly rather than by digit substring",
          exact_summary_count(
              "Experiment 90 complete: 80 PASS, 0 FAIL"
          ) == 80
          and exact_summary_count(
              "Experiment 90 complete: 80 PASS, 0 FAIL"
          ) != 8)
    for work, script, expected_checks in REGRESSION_GATES:
        summary = run_clean_gate(work, script, expected_checks)
        check(f"Work {work} predecessor gate passes from a clean cache",
              True, summary)


def detour_gate_panel() -> None:
    section("F. Work-68--77 gates from fresh external caches")
    check("the Detour manifest freezes every Work, script, count, and runner",
          gate_manifests_verify(
              REGRESSION_GATES, DETOUR_GATES, SAGE_GATE_SCRIPTS
          ))
    check("the repaired Detour gates freeze all 812 advertised checks",
          sum(count for _work, _script, count in DETOUR_GATES) == 812)
    for work, script, expected_checks in DETOUR_GATES:
        summary = run_clean_gate(work, script, expected_checks)
        check(f"Work {work} Detour gate passes from a clean cache", True, summary)


def main() -> None:
    capstone = classification_panel()
    graph_panel(capstone)
    payload_and_artifact_panel(capstone)
    final_state = parity_panel(capstone)
    regression_panel()
    detour_gate_panel()
    section("G. Deterministic Work-78 disposition")
    accepted = dc.build_detour_capstone()
    check("the capstone's two-phase completion state verifies",
          accepted.verifies()
          and accepted.independent_review == dc.recorded_independent_review()
          and accepted.campaign_complete is final_state)
    print(f"\nExperiment 93 complete: {PASS} PASS, 0 FAIL (fail-fast).")
    print(
        "Detour 1 is complete at its bounded typed scopes; analogy edges remain non-composable."
        if final_state else
        "Work 78 is implementation-ready; independent capstone review remains pending."
    )
    print("Return scope: global geometric-kernel and coherent-completeness campaign.")


if __name__ == "__main__":
    main()

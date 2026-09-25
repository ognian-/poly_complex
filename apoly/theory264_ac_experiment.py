"""Emit deterministic Theory264 AC receipts to stdout; never writes sibling data.

Run: PYTHONDONTWRITEBYTECODE=1 python apoly/theory264_ac_experiment.py
The compact proof-arc payload is lossless zlib/base64 JSON, not discarded paths.
"""
from __future__ import annotations

import base64
from dataclasses import asdict, replace
import hashlib
import json
from pathlib import Path
import sys
import zlib

if __package__:
    from . import theory264_ac_receiver as ac
    from . import theory264_ac_geometry as geometry
else:
    import theory264_ac_receiver as ac
    import theory264_ac_geometry as geometry

ROOT = Path(__file__).resolve().parents[1]
SIBLING = ROOT.parent / "Andrews-Curtis"
BASELINE = "fb44242d643d0ddd43301712742c1cf8492af6bd"
SIBLING_COMMIT = "a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e"
TOY_SCRAMBLES = ((), (0,), (2,), (2, 8), (4, 6, 2), (9, 3, 1, 4))
SEARCH_BUDGET = 256
SEARCH_LIMITS = ac.Limits(16, 32, 256)


def pin(path: Path):
    return {"path": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def pack_arcs(arcs):
    raw = json.dumps(arcs, separators=(",", ":")).encode()
    encoded = base64.b64encode(zlib.compress(raw, 9)).decode()
    assert zlib.decompress(base64.b64decode(encoded)) == raw
    return {"encoding": "JSON UTF-8 / zlib / base64", "arc_count": len(arcs),
            "sha256_uncompressed": hashlib.sha256(raw).hexdigest(), "payload": encoded}


def result_row(result):
    row = asdict(result)
    row["proof_arcs"] = pack_arcs(result.proof_arcs)
    row["final_certification_atomic_moves"] = (result.certificate.atomic_length if result.certificate else 0)
    row["no_path_scope"] = None if result.status == "found" else {
        "receiver": ac.ORDINARY, "budget": result.budget, "limits": asdict(result.limits),
        "reopening": ["increase atomic-probe quota", "increase word/path/work caps",
                      "add independently checked macro proposals", "change deterministic ordering"],
        "claim": "this run did not return a path; not non-reachability or a counterexample"}
    return row


def rejected(call):
    try:
        call()
    except ac.GuardError as error:
        return {"rejected": True, "reason": str(error)}
    return {"rejected": False}


def build():
    training_path = SIBLING / "competition/examples/training_424.json"
    stable_path = SIBLING / "competition/examples/stable_training_424.json"
    ordinary = json.loads(training_path.read_text())["instances"]
    stable = json.loads(stable_path.read_text())["instances"]
    # Compatibility oracle import is read-only even when Python normally caches imports.
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(SIBLING / "competition/tools"))
    from verifier import core, stable_core
    conformance_rows = []
    for rows, spec in ((ordinary, ac.ORDINARY), (stable, ac.STABLE)):
        for row in rows:
            source = tuple(tuple(w) for w in row["initial_relators"])
            target = tuple(tuple(w) for w in row["target_relators"])
            cert = ac.replay(source, row["moves"], spec=spec, target=target)
            assert (cert.atomic_length, cert.peak_total_length, cert.work) == (
                row["length"], row["peak_total_relator_length"], row["work"])
            conformance_rows.append({"id": row["training_id"], "spec": spec,
                                     "certificate": asdict(cert)})
    move_checks = legal_stable = rejected_stable = fox_checks = 0
    for rank in range(9):
        source = tuple((i + 1,) for i in range(rank))
        for move_id in range(257):
            oracle, reason = stable_core.apply_move(source, move_id)
            if reason:
                assert rejected(lambda: ac.apply(source, move_id, ac.STABLE))["rejected"]
                rejected_stable += 1
            else:
                assert ac.apply(source, move_id, ac.STABLE) == oracle
                assert ac.fox_transport(source, move_id, ac.STABLE)["exact"]
                fox_checks += 1
                legal_stable += 1
            move_checks += 1
    noncommuting = ((1, 2, -1, -2), (-2, 1, 2))
    for move_id in range(14):
        assert ac.apply(noncommuting, move_id) == core.apply_move(noncommuting, move_id)
        assert ac.fox_transport(noncommuting, move_id)["exact"]
        fox_checks += 1
        move_checks += 1
    # Frozen source: all adjacent pairs in ONE disclosed published certificate.
    seed = tuple(ordinary[0]["moves"])
    templates = tuple(dict.fromkeys(zip(seed, seed[1:])))
    instances = []
    for index, scramble in enumerate(TOY_SCRAMBLES):
        source = ac.replay(ac.TARGET, scramble).target
        witness = tuple(ac.inverse_move(m) for m in reversed(scramble))
        instances.append((f"toy-{index}", "generated reversible rank-two scramble", source, witness))
    for row in ordinary[:3]:
        source = tuple(tuple(w) for w in row["initial_relators"])
        instances.append((row["training_id"], "published Miller-Schupp training; source-exposed", source,
                          tuple(row["moves"])))
    experiments = []
    for name, family, source, known in instances:
        arms = {}
        for arm, proposals in (("atomic-length", ()), ("template-length", templates)):
            result = ac.search(source, budget=SEARCH_BUDGET, limits=SEARCH_LIMITS,
                               templates=proposals, ordering="length")
            assert result.atomic_probes <= SEARCH_BUDGET
            if result.certificate:
                ac.check_certificate(result.certificate, SEARCH_LIMITS)
            arms[arm] = result_row(result)
        experiments.append({"id": name, "family": family, "source": source,
                            "known_native_witness": asdict(ac.replay(source, known, target=ac.TARGET)),
                            "arms": arms})
    macro_source = ac.replay(ac.TARGET, (2, 8)).target
    macro = ac.replay(macro_source, (9, 3), target=ac.TARGET)
    x_lift = ac.replay(((2, 1, -2), (2,)), (9,), target=ac.TARGET)
    y_lift = ac.replay(((-1,), (2,)), (0,), target=ac.TARGET)
    lifted = ac.lifted_edge(x_lift, ac.replay(ac.TARGET, ()), y_lift)
    hostiles = {
        "ordinary_stabilization": rejected(lambda: ac.apply(ac.TARGET, 14)),
        "shared_generator_deletion": rejected(lambda: ac.apply(((1,), (1, 2)), 15, ac.STABLE)),
        "negative_singleton_deletion": rejected(lambda: ac.apply(((-1,), (2,)), 15, ac.STABLE)),
        "non_singleton_deletion": rejected(lambda: ac.apply(((1, 2, -1), (2,)), 15, ac.STABLE)),
        "cyclic_shadow_is_not_target": rejected(lambda: ac.replay(((2, 1, -2), (2,)), (), target=ac.TARGET)),
        "permutation_is_not_free": rejected(lambda: ac.replay(((2,), (1,)), (), target=ac.TARGET)),
        "macro_cost_lie": rejected(lambda: ac.check_certificate(replace(macro, atomic_length=0))),
        "macro_boundary_lie": rejected(lambda: ac.check_certificate(replace(macro, target=macro.source))),
        "macro_path_limit": rejected(lambda: ac.check_certificate(macro, ac.Limits(1, 100, 100))),
        "macro_work_limit": rejected(lambda: ac.check_certificate(macro, ac.Limits(10, 100, 1))),
        "bool_move": rejected(lambda: ac.apply(ac.TARGET, True)),
        "initial_cost_limit": rejected(lambda: ac.replay(ac.TARGET, (), limits=ac.Limits(0, 1, 1))),
        "missing_representative_lift": rejected(lambda: ac.lifted_edge(
            replace(x_lift, moves=()), ac.replay(ac.TARGET, ()), y_lift)),
    }
    assert all(row["rejected"] for row in hostiles.values())
    receiver_files = ["apoly/presentation_residual_core.py", "apoly/theory264_ac_receiver.py",
                      "apoly/test_theory264_ac_receiver.py", "apoly/theory264_ac_experiment.py",
                      "apoly/theory264_ac_geometry.py",
                      "env-lean/EnvLean/Theory264AC.lean", "theory264-ac-plan.md"]
    sibling_files = ["competition/tools/verifier/core.py", "competition/tools/verifier/stable_core.py",
                     "competition/tools/verifier/data/move_spec.json",
                     "competition/tools/verifier/data/stable_move_spec.json",
                     "competition/examples/training_424.json", "competition/examples/stable_training_424.json"]
    return {"schema": "Theory264-native-AC-receiver-v1", "baseline": BASELINE,
            "sibling_commit": SIBLING_COMMIT, "automatic_promotions": 0,
            "pins": [pin(ROOT / p) for p in receiver_files] + [pin(SIBLING / p) for p in sibling_files],
            "conformance": {"ordinary_certificates": len(ordinary), "stable_certificates": len(stable),
                            "all_receipts_digest": ac.digest(conformance_rows), "frozen_move_checks": move_checks,
                            "legal_stable_moves": legal_stable, "rejected_stable_moves": rejected_stable,
                            "exact_Fox_transports": fox_checks,
                            "authority": "independent implementation conformance on published training, not holdout discovery",
                            "deliberate_difference": "native replay checks initial cost/alphabet too; sibling assumes manifest validity and checks budgets after moves"},
            "fold_lift": {"source_lift": asdict(x_lift), "target_lift": asdict(y_lift),
                          "composite_native_path": asdict(lifted)},
            "geometric_calibration": geometry.packet(),
            "hostiles": hostiles, "template_source": {"training_id": ordinary[0]["training_id"],
                "extraction": "all distinct adjacent pairs, original order", "templates": templates},
            "equal_budget_experiments": experiments,
            "evaluation_guards": {"budget_unit": "every attempted native atomic apply, including rejected and macro interiors",
                "same_budget_per_arm": SEARCH_BUDGET, "same_limits_per_arm": asdict(SEARCH_LIMITS),
                "same_ordering": "current total word length, FIFO ties", "final_replay": "separate disclosed validation pass",
                "effective_independent_families_at_most": 2, "temporal_holdout": False,
                "whole_lineage_holdout": False, "training": "none; deterministic pair extraction only",
                "source_exposure": "all published examples inspected; ms-train-0001 supplies templates",
                "nonclaims": ["general AC or stable AC", "unreachability from a bounded stop", "learned-policy superiority",
                              "native S3/Pachner compiler", "an AC invariant from a Fox observer"]}}


if __name__ == "__main__":
    print(json.dumps(build(), sort_keys=True, separators=(",", ":")))

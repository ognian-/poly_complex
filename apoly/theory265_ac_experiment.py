"""Deterministic Theory265 receipt generator; stdout only, sibling read-only."""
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
    from . import theory265_ac_substitution as sub
    from . import theory265_ac_geometry as geo
else:
    import theory264_ac_receiver as ac
    import theory265_ac_substitution as sub
    import theory265_ac_geometry as geo

ROOT = Path(__file__).resolve().parents[1]
SIBLING = ROOT.parent / "Andrews-Curtis"


def pin(path):
    return {"path": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def pack_arcs(arcs):
    raw = json.dumps(arcs, separators=(",", ":")).encode()
    packed = base64.b64encode(zlib.compress(raw, 9)).decode()
    assert zlib.decompress(base64.b64decode(packed)) == raw
    return {"encoding": "JSON UTF-8 / zlib / base64", "arc_count": len(arcs),
            "sha256_uncompressed": hashlib.sha256(raw).hexdigest(), "payload": packed}


def reject(call):
    try:
        call()
    except ac.GuardError as error:
        return {"rejected": True, "reason": str(error)}
    raise AssertionError("hostile unexpectedly accepted")


def audit(cert):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(SIBLING / "competition/tools"))
    from verifier import core, stable_core
    state = cert.source
    states = [state]
    work = peak = sum(map(len, state))
    for move in cert.moves:
        if cert.spec == ac.STABLE:
            next_state, reason = stable_core.apply_move(state, move)
            assert reason is None
        else:
            next_state = core.apply_move(state, move)
        fox = ac.fox_transport(state, move, cert.spec)
        assert fox["exact"] and fox["target"] == next_state
        state = next_state
        states.append(state)
        total = sum(map(len, state))
        peak, work = max(peak, total), work + total
    assert (state, work, peak, ac.digest(states)) == (cert.target, cert.work, cert.peak_total_length, cert.states_digest)
    return {"sibling_atomic_replays": len(cert.moves), "exact_Fox_transports": len(cert.moves),
            "whole_trace_costs_and_digest_agree": True, "state_trace": states}


def build():
    freeze = json.loads((ROOT / "theory265-ac-freeze.json").read_text())
    limits = ac.Limits(**freeze["limits"])
    budget = freeze["probe_budget"]
    rows = []
    for item in freeze["cases"]:
        raw = item["polygon"]
        polygon = geo.Polygon(**{key: tuple(tuple(entry) for entry in values) for key, values in raw.items()})
        cert, rotation = geo.realize(polygon, budget=budget, limits=limits)
        m = len(cert.source)
        assert sum(map(len, cert.source)) == 2 * m - 1
        assert cert.atomic_length <= 7 * m - 5 and cert.peak_total_length <= 2 * m + 3
        atomic = ac.search(cert.source, target=(), spec=ac.STABLE, budget=budget,
                           limits=limits, ordering="length")
        atomic_row = asdict(atomic)
        atomic_row["proof_arcs"] = pack_arcs(atomic.proof_arcs)
        atomic_row["final_replay_atoms_outside_probe_budget"] = atomic.certificate.atomic_length if atomic.certificate else 0
        if atomic.certificate:
            atomic_row["independent_audit"] = audit(atomic.certificate)
        else:
            atomic_row["bounded_stop_scope"] = {"receiver": ac.STABLE, "budget": budget,
                "limits": asdict(limits), "ordering": "total word length, FIFO ties",
                "claim": "no returned path in this finite run; not non-reachability",
                "reopening": ["more probes", "wider path/word/work limits", "changed ordering", "checked structural proposals"]}
        rows.append({"id": item["id"], "source": cert.source, "rotation": rotation,
                     "geometric_producer": {"status": "found", "atomic_probes": cert.atomic_length,
                         "budget": budget, "certificate": asdict(cert),
                         "final_replay_atoms_outside_probe_budget": cert.atomic_length,
                         "independent_audit": audit(cert),
                         "theorem_bounds": {"atomic_length": 7 * m - 5, "peak_total_length": 2 * m + 3}},
                     "atomic_length_baseline": atomic_row})
    source = ((1, 2), (2,))
    witness = sub.Witness((1,), (sub.Factor(0, 1), sub.Factor(1, -1)))
    intro = sub.introduce_null_word(source, witness, limits=limits)
    substitute = sub.substitute_occurrence(intro.target, 0, 2, witness.word, 0, limits=limits)
    finish = sub.singleton_collapse(substitute.target, limits=limits)
    composite = ac.compose(ac.compose(intro, substitute, limits), finish, limits)
    ordinary_witness = sub.Witness((1, 2, -1), (sub.Factor(1, 1, (1,)),))
    ordinary = sub.multiply_by_witness(ac.TARGET, 0, ordinary_witness, spec=ac.ORDINARY)
    hostiles = {
        "false_normal_closure_witness": reject(lambda: sub.introduce_null_word(source, replace(witness, word=(2,)))),
        "self_supporting_changed_row": reject(lambda: sub.multiply_by_witness(source, 0, sub.Witness(source[0], (sub.Factor(0, 1),)))),
        "stable_introduction_under_ordinary": reject(lambda: sub.introduce_null_word(source, witness, spec=ac.ORDINARY)),
        "rank_cap": reject(lambda: sub.introduce_null_word(tuple((i,) for i in range(1, 9)), sub.Witness((), ()))),
        "wrong_defining_row": reject(lambda: sub.substitute_occurrence(intro.target, 0, 1, witness.word, 0)),
        "wrong_occurrence": reject(lambda: sub.substitute_occurrence(intro.target, 0, 2, witness.word, 1)),
        "shared_generator_raw_deletion": reject(lambda: ac.apply(((1,), (1, 2)), 15, ac.STABLE)),
        "negative_singleton_raw_deletion": reject(lambda: ac.apply(((-1,), (2,)), 15, ac.STABLE)),
        "cost_lie": reject(lambda: ac.check_certificate(replace(composite, work=1))),
        "partial_macro_cannot_finish": reject(lambda: sub.introduce_null_word(source, witness, budget=2)),
        "nonsingleton_frontier": reject(lambda: sub.singleton_collapse(((1, 2), (2, 1)))),
        "geometric_rank_cap": reject(lambda: geo.realize(geo.prospective_polygon(11, 0, 0))),
    }
    local_files = ["theory265-ac-freeze.json", "apoly/theory264_ac_receiver.py",
                   "apoly/presentation_residual_core.py", "apoly/theory264_ac_geometry.py",
                   "apoly/theory265_ac_substitution.py", "apoly/theory265_ac_geometry.py",
                   "apoly/theory265_ac_experiment.py", "apoly/test_theory265_ac.py",
                   "env-lean/EnvLean/Theory265AC.lean"]
    sibling_files = ["competition/tools/verifier/core.py", "competition/tools/verifier/stable_core.py",
                     "competition/tools/verifier/README.md", "competition/tools/verifier/data/move_spec.json",
                     "competition/tools/verifier/data/stable_move_spec.json"]
    return {"schema": "theory265-ac-witness-substitution-v3", "baseline": freeze["baseline"],
            "retained_predecessors": ["theory265-ac.json", "theory265-ac-v2.json"],
            "revision": "v2 added the exact-area guard and failed-probe test; v3 checks triangle entry types before hashing so malformed JSON is a typed rejection rather than TypeError",
            "sibling_commit": "a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e", "automatic_promotions": 0,
            "pins": [pin(ROOT / p) for p in local_files] + [pin(SIBLING / p) for p in sibling_files],
            "witness_backed_stable_example": {"source": source, "witness": asdict(witness),
                "introduction": asdict(intro), "substitution": asdict(substitute), "finish": asdict(finish),
                "composite": asdict(composite), "independent_audit": audit(composite)},
            "ordinary_factor_example": {"witness": asdict(ordinary_witness), "certificate": asdict(ordinary),
                "independent_audit": audit(ordinary)},
            "geometric_comparisons": rows, "hostiles": hostiles,
            "evaluation": {"atomic_probe_budget_per_arm": budget, "limits": asdict(limits),
                "geometry_successes": len(rows), "atomic_successes": sum(r["atomic_length_baseline"]["status"] == "found" for r in rows),
                "cost_unit": "native atomic apply calls; failed applications charged; excludes geometry/witness free-word preprocessing and independent audits",
                "information_guard": freeze["comparison"], "exposure": freeze["exposure"],
                "scope": "constructive bounded geometric family; not a general AC search speedup, not new hard instances",
                "atomic_baseline_guard": "frozen 257-move enumerator includes invalid rank/deletion moves; not an optimized atomic solver",
                "training": "none", "whole_lineage_holdout": False, "temporal_holdout": False,
                "effective_independent_geometric_families_at_most": 1,
                "readiness": "RL/return-conditioned training not enabled; no policy advantage claim"},
            "formal_kernel": {"file": "env-lean/EnvLean/Theory265AC.lean", "theorems": 5,
                "axioms": ["propext"], "sorryAx": False,
                "boundary": "group equations only, not Python correctness, geometry recognition, stable moves, or conjecture"},
            "trajectory_export": [{"family": "convex-polygon-dual-tree-collapse", "instance": r["id"],
                "receiver": ac.STABLE, "source": r["source"], "target": (),
                "moves": r["geometric_producer"]["certificate"]["moves"],
                "native_trace_digest": r["geometric_producer"]["certificate"]["states_digest"],
                "authority": "exact computational native path; receiver-local mathematical family proof separate"}
                for r in rows],
            "remaining_debt": ["no arbitrary 2-complex thickenability recognizer", "no Pachner/triangulation-to-AC compiler beyond the checked polygon class",
                "no discovery of general normal-closure witnesses", "no all-presentation stable or ordinary AC theorem",
                "no ordinary rank-two certificate inferred from stable deletion", "no Python-to-Lean bridge"]}


if __name__ == "__main__":
    print(json.dumps(build(), sort_keys=True, indent=2))

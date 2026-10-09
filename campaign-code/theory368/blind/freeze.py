#!/usr/bin/env python3
"""Freeze a client-only advisory. Run once; refuses an existing freeze."""

from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import shutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
COMMIT = "77ef030f07ee498aeaf6f03d5292e29c9c40a21c"
CLIENTS = ["classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


OPERANDS = {
    "HODGE-CYCLE-CLASS-PASSAGE": [
        "named smooth projective complex X and codimension p",
        "native CH^p(X)_Q carrier and rational Hdg^(2p)(X) receiver",
        "cycle-class morphism commuting with the same-X comparison",
    ],
    "HODGE-GLOBAL-CYCLE-SPAN": [
        "full declared rational Hodge target space and its spanning criterion",
        "actual algebraic cycle family with coefficient and family gluing guards",
        "certificate of coverage; effectivity separately if required",
    ],
    "HODGE-FILTERED-PERIOD": [
        "native cycles and selected Hodge classes on the same X",
        "coefficient-correct filtered period comparison square",
        "proper-push/flat-pull variance and filtration compatibility",
    ],
    "KAHLER-OFF-DIAGONAL-RESPONSE": [
        "named categorical Kahler carrier and full response matrix",
        "off-diagonal entries with a certificate of the named identity",
        "declared coefficient object, response order and any analytic branch",
    ],
    "KAHLER-NATIVE-GEOMETRIC-ARROW": [
        "actual geometric/categorical receiver and source/target objects",
        "morphism native to that receiver, rather than a freely adjoined arrow",
        "receiver-valid coherence and named variance",
    ],
    "KAHLER-SAME-OBJECT-COMPARISON": [
        "both constructions on the same specified carrier",
        "comparison preserving every object datum and its coefficients",
        "naturality squares for the conjecture arrows",
    ],
    "KAHLER-NONLINEAR-MOMENT": [
        "native nonlinear moment correspondence and its domain",
        "full nonlinear identity beyond a finite jet",
        "naturality and receiver-validity certificate",
    ],
    "LIE-EQUIVARIANT-CHAIN-MAP": [
        "named lattice/group action and declared coefficient module",
        "source/target complexes with incidence, augmentation and stabilizers",
        "native chain map commuting with every action square",
    ],
    "LIE-MEASURABLE-BOUNDARY-MAP": [
        "specified measurable boundary and measure class",
        "actual measurable map into the declared receiver",
        "almost-everywhere equivariance with exceptional sets controlled",
    ],
    "LIE-APARTMENT-GLOBALIZATION": [
        "native apartment maps on all required charts",
        "panel/overlap agreement and opposition coherence",
        "global building morphism retaining action and stabilizer data",
    ],
    "LIE-COVOLUME-ARITHMETICITY": [
        "ambient algebraic/rigidity receiver and candidate global map",
        "specific lattice, field/place, chamber and covolume hypotheses",
        "receiver-local certificate of the intended rigidity conclusion",
    ],
    "COND-FINITE-FREE-COMPARISON": [
        "named condensed/solid ring and finite-free generating class",
        "both native functors and their actual natural comparison",
        "isomorphism with all source theorem hypotheses retained",
    ],
    "COND-SOLID-BASE-CHANGE": [
        "named solid coefficient transport and completed tensor",
        "topology-compatible base-change map",
        "preservation certificate for the native comparison",
    ],
    "COND-TENSOR-LIMIT-EXCHANGE": [
        "specified tower, completed tensor and actual exchange arrow",
        "completeness/continuity guards in the chosen category",
        "equivalence certificate controlling infinite limits",
    ],
    "COND-PERFECTOID-REALIZATION": [
        "specified perfectoid tower and site with untilt/place choices",
        "effective descent data and all tower/limit coherences",
        "global section realizing the native comparison",
    ],
}

TRIGGERS = {
    "classical-hodge": ["native cycle-class arrow", "native rational cycle family with a span certificate", "same-object filtered comparison"],
    "categorical-kahler": ["full typed off-diagonal response", "native same-object geometric arrow", "natural nonlinear moment adapter"],
    "discrete-lie": ["native action-compatible chain map", "measurable equivariant boundary map", "native overlap/opposition certificate or exact obstruction"],
    "condensed-perfectoid": ["native finite-free natural comparison", "completed solid base-change adapter", "guarded tensor/limit or effective-descent certificate"],
}


def main():
    if (HERE / "freeze-v1.json").exists():
        raise SystemExit("Existing freeze retained; do not overwrite append-only evidence")
    inputs = []
    frozen = HERE / "frozen"
    frozen.mkdir(exist_ok=True)
    readable = ["AGENTS.md", "benchmark-halo-protocol.md", "benchmark-clients/manifest.json", "benchmark-clients/manifest-v31.json"]
    readable += [f"benchmark-clients/{n}-v31.json" for n in CLIENTS]
    for rel in readable:
        source = ROOT / rel
        target = frozen / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        inputs.append({"path": rel, "sha256": sha(source), "bytes": source.stat().st_size, "visibility": "readable client/protocol input", "frozen_path": str(target.relative_to(ROOT))})

    # These hashes are opaque version pins. No mathematical entries are parsed.
    opaque = ["atlas-deltas/theory367/atlas/manifest.json", "atlas-deltas/theory367/grammar-manifest.json", "theory367-coordinate-delta.json"]
    for rel in opaque:
        path = ROOT / rel
        inputs.append({"path": rel, "sha256": sha(path), "bytes": path.stat().st_size, "visibility": "opaque hash-only version pin; contents not inspected"})

    # Persistent halo visibility is restricted to native-client state metadata.
    manifest_path = ROOT / "halo-deltas/theory367/manifest.json"
    manifest = json.loads(manifest_path.read_text())
    projected_clients = []
    for client in manifest["clients"]:
        declared = client["receipt"]
        path = ROOT / declared["path"]
        assert sha(path) == declared["sha256"]
        receipt = json.loads(path.read_text())
        projection = {k: receipt[k] for k in ["client_id", "hard_residuals_unchanged", "native_client_changed", "new_native_discharges", "automatic_promotions"]}
        assert projection["native_client_changed"] is False
        assert projection["new_native_discharges"] == 0
        projected_clients.append({"projection": projection, "source_path": declared["path"], "source_sha256": sha(path), "source_bytes": path.stat().st_size})
    projection = {
        "schema": "Theory368AllowedPersistentHaloProjection-v1",
        "source_manifest_path": str(manifest_path.relative_to(ROOT)),
        "source_manifest_sha256": sha(manifest_path),
        "global_targets": manifest["global_targets"],
        "hard_targets": manifest["hard_targets"],
        "new_native_discharges": manifest["new_native_discharges"],
        "automatic_promotions": manifest["automatic_promotions"],
        "clients": projected_clients,
        "excluded_fields": "root_disposition, receiver_disposition, proof/integration/literature links and all campaign mathematical entries",
    }
    dump(HERE / "persistent-state-projection-v1.json", projection)
    assert sum(x["projection"]["hard_residuals_unchanged"] for x in projected_clients) == 15

    timestamp = datetime.now(timezone.utc).isoformat()
    pins = {
        "schema": "Theory368BlindPins-v1", "campaign": "Theory368", "role": "fresh blind four-client sentinel",
        "opening_commit": COMMIT, "commit_authority": "supplied by integrator; no Git command executed",
        "frozen_at_utc": timestamp, "inputs": inputs,
        "persistent_state_projection": {"path": str((HERE / "persistent-state-projection-v1.json").relative_to(ROOT)), "sha256": sha(HERE / "persistent-state-projection-v1.json")},
        "bounds": {
            "visible_mathematics": "four standing v31 specs plus permitted persistent native-client metadata and elementary receiver-local controls",
            "backend_imports": 0, "full_atlas_searches": 0, "source_initializations": 0,
            "corpus_reads": 0, "authoritative_mutations": 0,
            "prohibited_context_read": False,
        },
        "automatic_promotions": 0,
    }
    dump(HERE / "pins-v1.json", pins)

    controls = json.loads((HERE / "exact-controls-v1.json").read_text())
    packets = []
    for n in CLIENTS:
        path = ROOT / f"benchmark-clients/{n}-v31.json"
        spec = json.loads(path.read_text())
        state = next(x for x in projected_clients if x["projection"]["client_id"] == n)
        assert len(spec["hard_obligations"]) == state["projection"]["hard_residuals_unchanged"]
        packets.append({
            "client_id": n, "spec_version": 31,
            "baseline_raw_sha256": sha(path), "baseline_declared_digest": spec["digest"],
            "persistent_state": state,
            "blind_status": "unchanged-open",
            "hard_obligations": [{**o, "missing_operands": OPERANDS[o["id"]]} for o in spec["hard_obligations"]],
            "residual_before": spec["normalized_residuals"],
            "residual_after": spec["normalized_residuals"],
            "guards": spec["type_guards"], "forbidden_relaxations": spec["forbidden_relaxations"],
            "fresh_hostile_control": controls["controls"][n],
            "control_authority": controls["authority"],
            "native_realization_debt": OPERANDS,
            "deep_trigger": {"fired": False, "reason": "No campaign typed input exposed; controls reject shortcuts without producing a native output or strict residual reduction", "reopen_on": TRIGGERS[n]},
            "bounded_conclusion": "No native hard-gate change in this frozen client-only slice; not an exhaustive atlas no-path claim",
            "new_native_discharges": 0, "automatic_promotions": 0,
        })
        # Debt is client-local, avoiding unrelated cross-client operands.
        packets[-1]["native_realization_debt"] = {o["id"]: OPERANDS[o["id"]] for o in spec["hard_obligations"]}

    packet = {
        "schema": "Theory368FreshBlindHaloAdvisory-v1", "campaign": "Theory368", "run_id": "theory368-blind-four-client-v1",
        "opening_commit": COMMIT, "role": "fresh blind sentinel", "frozen_at_utc": timestamp,
        "pins_path": str((HERE / "pins-v1.json").relative_to(ROOT)), "pins_sha256": sha(HERE / "pins-v1.json"),
        "clients": packets,
        "portfolio": {"clients": 4, "hard_targets": 15, "unchanged_open": 15, "deep_triggers_fired": 0, "new_native_discharges": 0},
        "authority": "advisory; exact elementary separators and client-spec guard analysis; integrator adjudication required",
        "conclusion_class": "bounded no progress on native gates in the visible slice",
        "automatic_promotions": 0,
        "literature_gate": "freeze complete before literature conditioning; no source suggestions consumed",
    }
    dump(HERE / "packet-v1.json", packet)
    files = sorted(p for p in HERE.rglob("*") if p.is_file() and p.name != "freeze-v1.json")
    records = [{"path": str(p.relative_to(ROOT)), "sha256": sha(p), "bytes": p.stat().st_size} for p in files]
    freeze = {
        "schema": "Theory368BlindFreeze-v1", "opening_commit": COMMIT, "frozen_at_utc": timestamp,
        "files": records, "artifact_count": len(records),
        "gate": "fresh blind packet frozen; literature conditioning may now begin",
        "all_four_clients_received_fresh_sentinel": True, "hard_targets_unchanged": 15,
        "new_native_discharges": 0, "automatic_promotions": 0,
    }
    dump(HERE / "freeze-v1.json", freeze)
    print(json.dumps({"freeze_path": str((HERE / "freeze-v1.json").relative_to(ROOT)), "freeze_sha256": sha(HERE / "freeze-v1.json"), "packet_sha256": sha(HERE / "packet-v1.json"), "pins_sha256": sha(HERE / "pins-v1.json"), "artifact_count": len(records), "gate": freeze["gate"]}, indent=2))


if __name__ == "__main__":
    main()

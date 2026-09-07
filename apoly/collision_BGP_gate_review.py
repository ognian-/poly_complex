"""Work 1810: adversarial review of controlled collision and BGP results."""
from __future__ import annotations

import argparse
import hashlib
import json

from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1810-collision-BGP-gate-review/v1"
ARCHIVE_PATH = "evidence/collision-BGP-gate-review-v1.json"

EVIDENCE = (
    "evidence/modulus-quotient-hyperfield-v1.json",
    "evidence/triangle-witness-fibre-topology-v1.json",
    "evidence/modulus-witness-complement-observer-v1.json",
    "evidence/block-spectral-collision-theorem-v1.json",
    "evidence/tropical-block-collision-packet-v1.json",
    "evidence/Rees-HN-collision-block-v1.json",
    "evidence/noncommuting-sink-star-Lyapunov-v1.json",
    "evidence/BGP-central-parameter-connection-v1.json",
    "evidence/BGP-hyperfield-rank-shadow-v1.json",
)


def load(path):
    raw = (root() / path).read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def build(write=False):
    rows = tuple((path, *load(path)) for path in EVIDENCE)
    corpus = "\n".join(json.dumps(data, sort_keys=True) for _, data, _ in rows)
    controls = {
        "quotient_not_shrinkability": "not cell-like" in corpus and "Bing" in corpus,
        "observer_triviality_no_converse": "do not prove a converse shrinkability theorem" in corpus,
        "multiplicity_not_projector": "do not determine a spectral projector" in corpus,
        "HN_not_frame": "do not identify framed projectors" in corpus,
        "sink_scope_guard": "higher-rank spaces on both ends are not covered" in corpus,
        "parameter_transport_not_flow_conjugacy": "is not full BGP flow conjugacy" in corpus,
        "matroid_no_Lyapunov_authority": "cannot supply the Hermitian norm" in corpus,
    }
    checks = {
        "nine_gate_artifacts": len(rows) == 9,
        "all_gate_artifacts_pass": all(data["failures"] == 0 for _, data, _ in rows),
        "all_gate_artifacts_sealed": all(data.get("archive_digest") for _, data, _ in rows),
        "continuous_fibre_present": "C/U(1)" in corpus,
        "ramification_divisor_present": "branch-merger divisor" in corpus,
        "block_collision_theorem_present": "full collision-block projector" in corpus,
        "higher_rank_sink_theorem_present": "finite sink star" in corpus and "converges to zero" in corpus,
        "BGP_parameter_cocycle_present": "involutive affine parameter cocycle" in corpus,
        "all_seven_overpromotion_controls": len(controls) == 7 and all(controls.values()),
        "historical_replays_zero": all(data.get("historical_work_replays", 0) == 0 for _, data, _ in rows),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "the controlled-collision/BGP gate closes with a ramified witness model, canonical collision blocks, a higher-rank sink Lyapunov theorem, and a guarded BGP parameter cocycle",
        "reviewed_artifacts": tuple({"path": path, "sha256": digest,
                                     "identifier": data["identifier"]}
                                    for path, data, digest in rows),
        "promoted_results": (
            "modulus hyperaddition is a two-sheet witness fibration ramified at triangle endpoints",
            "intrinsic and complement homology detect that ramification",
            "spectral collision retains the full block but not an eigenline",
            "tropical and HN packets record gap order/equal-slope block but not framed projector",
            "higher-rank sink stars with scalar sources have strict mass Lyapunov decay and converge to zero",
            "endpoint BGP has an exact moving-parameter cocycle and a projective hyperfield rank shadow",
        ),
        "retained_controls": controls,
        "open_frontier": ("mixed internal-vertex or higher-rank-to-higher-rank flow",
                          "full dynamic BGP conjugacy with endpoint response",
                          "wild complement classification beyond the tame torus model"),
        "next_gate": "valued-hyperfield truncation towers and reflective grammar integration",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()

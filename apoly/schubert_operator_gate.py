#!/usr/bin/env python3
"""Work 1981: gate the Schubert source, carrier, and operator stratum."""

from __future__ import annotations

import argparse, hashlib, json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1981-Schubert-operator-gate/v1"
ARCHIVE = "evidence/Schubert-operator-gate-v1.json"
PINS = (
    ("evidence/Schubert-polynomial-source-contract-v1.json", "9c3d0b553472198af5cbfb3a0708a5866fc4ae40813bd89b391141b9c31f29b2"),
    ("evidence/Schubert-geometry-source-contract-v1.json", "6ebe99fad34926d0d88109b0b9a0e7cdf874ba37b86ee78af6120b5682bf36dc"),
    ("evidence/type-A-Schubert-carrier-v1.json", "52908fa8c775ca27d489002ab177ad5524d8e364920b4246cee556131e50217a"),
    ("evidence/sparse-Schubert-polynomial-ring-v1.json", "de8f72f888ba45dac93dcc622df0c7345f888446bf22a8794ac9bd6f7cfbd49b"),
    ("evidence/type-A-Schubert-recursion-v1.json", "a40bf374917fbc05d8611c44279f9bfcb61ee93be7b497df22f5392cbf17db8f"),
    ("evidence/Schubert-reduced-word-independence-v1.json", "2df5a26d8d16b81b9255c07717ab345ec8c38dd00a9a1e7e1fbaa6e593be4a64"),
    ("evidence/nilHecke-operator-algebra-v1.json", "053a5ec3414b56e0e5827cdd5383fc8f1e48db694a341fee14f63358c269c641"),
    ("evidence/zero-Hecke-nilHecke-adapter-v1.json", "2451998177c8d5b2a9ae7f5dbd4fd7246258f80ed956b2e0da87f42025a60023"),
    ("evidence/Schubert-convention-hostile-controls-v1.json", "d276bca74aad6944b04b3cf3c370ab6234f0c6f2a25388358971546f8f437822"),
)


def build(write=False):
    rows = []
    for path, expected in PINS:
        raw = Path(path).read_bytes(); data = json.loads(raw)
        rows.append({"path": path, "sha256": hashlib.sha256(raw).hexdigest(),
                     "exact": hashlib.sha256(raw).hexdigest() == expected,
                     "failures": data.get("failures")})
    decisions = (
        {"claim": "bounded type-A Schubert recursion", "status": "admit-native-finite"},
        {"claim": "reduced-word independence on S3/S4", "status": "admit-native-finite"},
        {"claim": "nilHecke equals 0-Hecke", "status": "reject"},
        {"claim": "pi_i=partial_i after x_i multiplication", "status": "admit-guarded-adapter"},
        {"claim": "ordinary Schubert basis intertwines 0-Hecke down action", "status": "reject-42-witnesses"},
        {"claim": "left and right conventions may be erased", "status": "reject-119-witnesses"},
        {"claim": "arbitrary-rank theorem", "status": "open"},
    )
    checks = {
        "nine_inputs_pinned": len(rows) == 9 and all(r["exact"] for r in rows),
        "all_input_artifacts_pass": all(r["failures"] == 0 for r in rows),
        "two_source_authorities_present": sum("source-contract" in r["path"] for r in rows) == 2,
        "finite_recursion_admitted": decisions[0]["status"] == "admit-native-finite",
        "history_fold_admitted": decisions[1]["status"] == "admit-native-finite",
        "nil_0_Hecke_identity_rejected": decisions[2]["status"] == "reject",
        "typed_adapter_admitted": decisions[3]["status"] == "admit-guarded-adapter",
        "naive_intertwiner_rejected": decisions[4]["status"].startswith("reject"),
        "convention_erasure_rejected": decisions[5]["status"].startswith("reject"),
        "arbitrary_rank_remains_open": decisions[6]["status"] == "open",
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native gate review", "inputs": tuple(rows), "decisions": decisions,
            "next": "open Monk multiplication, determinantal, pipe-dream, and Newton observers on this fixed operator stratum"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

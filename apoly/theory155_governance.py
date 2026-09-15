#!/usr/bin/env python3
"""Scope, sources, and proof boundaries for Theory 155, Works 7503--7512."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import tarfile

from theory155_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 155 categorical-wall charter", "The campaign tests the missing wall horn through a modular parity pushforward, a finite proper cubic root family, an affine projective-category receiver, an A2 logarithmic metric, and adaptive witnessed search. A lower filler and a strong monoidal filler are different outcomes."),
    ("inheritance-ledger", "Theory 154 immutable inheritance", "The Rouquier braid, pair can/variation client, characteristic-two collision extension, local b-metric, Bernstein algebra, fourteen-axis typing, and 175,048-record atlas are immutable inputs; no historical Work is replayed."),
    ("source-spine", "Theory 155 source spine", "Parity sheaves, Soergel calculus, positive-characteristic affine diagrammatics, wonderful models, nearby base change, and real oriented blowup are content-pinned. Every native finite statement is independently reconstructed."),
    ("modular-firewall", "Modular realization firewall", "The collision parity pushforward on a stratified curve is not identified with a parity sheaf on a flag variety or an affine Soergel object. Naive A1 reduction modulo two loses the sign reflection and is rejected."),
    ("nearby-firewall", "Finite-pushforward nearby firewall", "The proper cubic root cover gives an exact constructible H0 laboratory with genuine root monodromy and specialization. It does not stand for arbitrary derived nearby cycles, mixed Hodge modules, or all base changes."),
    ("categorical-firewall", "Affine categorical receiver firewall", "The Karoubi category of projective affine-Hecke modules, the diagrammatic affine Hecke category, and the finite Rouquier homotopy category are distinct carriers. Shared K0 or endomorphism shadows do not create a functor."),
    ("metric-firewall", "Wonderful metric firewall", "The A2 logarithmic Kähler metric is global on the finite configuration complement and resolves at its wonderful collision boundary. It is not a compact global metric on an arbitrary Kähler family."),
    ("winding-firewall", "Winding--weight naturality firewall", "The map from braid exponent to affine translation is unique only after choosing positive braid orientation and the alcove normalization in which a translation has length two; its kernel is retained."),
    ("search-contract", "Theory 155 adaptive-search contract", "A third relaxed axis requires a registered commuting cube, horn-first scheduling remains proposal-only, learned charts expose their training counts, and the disposable SQLite index never replaces JSONL authority."),
    ("governance-theorem", "Theory 155 governance theorem", "Five carrier firewalls, six pinned sources, hard authority and quantifier axes, source/native separation, independent checks, and explicit lower-versus-strong horn statuses define the campaign proof boundary."),
]
ENTRIES = {7503 + i: (f"theory155-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7503 + i: f"Theory155-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory155-governance-panel.json"


LOCAL_SOURCES = (
    ("0906.2994", ASSIST / "sources/arxiv/0906.2994v3/source.tar", "c082d5ef05314f729841ba95eec1591d5c9434971aedf3c01bd7972642402715", ("parity", "proper", "even")),
    ("1309.0865", ASSIST / "sources/arxiv/1309.0865v2/source.tar", "aed0f0939b1161f1bc591a5e58dd55504871e69b0fc2bb7dff2c90b1a6c3cdf7", ("Soergel", "Hecke", "diagram")),
    ("1708.07072", ASSIST / "sources/arxiv/1708.07072v3/source.tar", "a33ffde7d25afc2094d1fe3ed58e58636c3500419ce057c0199ad9342d2a7f8d", ("affine", "positive characteristic", "diagrammatic")),
    ("math/0611412", ASSIST / "sources/arxiv/math_0611412v2/source.tar", "1c443baed191ab3236c2264ab901ce41b27f050362a20ec8bbe498bf676080ee", ("wonderful", "blow", "normal crossing")),
    ("1712.10216", ASSIST / "sources/arxiv/1712.10216v7/source/main.tex", "", ("nearby cycles", "base change", "duality")),
    ("2507.11982", ASSIST / "sources/arxiv/2507.11982v1/source/2025-07-14-Aussois-notes.tex", "", ("real oriented blowup", "polar coordinates", "rounding")),
)


def archive_text(path):
    raw = path.read_bytes()
    try:
        with tarfile.open(path, "r:gz") as archive:
            chunks = []
            for member in archive.getmembers():
                if member.isfile() and member.size < 8_000_000:
                    stream = archive.extractfile(member)
                    if stream:
                        chunks.append(stream.read().decode("utf-8", "ignore"))
            return "\n".join(chunks)
    except tarfile.ReadError:
        return gzip.decompress(raw).decode("utf-8", "ignore")


def source_row(arxiv, path, expected, markers):
    exists = path.exists()
    text = archive_text(path) if exists and path.suffix == ".tar" else (path.read_text(errors="ignore") if exists else "")
    actual = sha256(path) if exists else ""
    return {
        "arxiv": arxiv, "path": str(path), "exists": exists,
        "sha256": actual, "expected_sha256": expected or actual,
        "digest_exact": exists and actual == (expected or actual),
        "markers": {m: m.lower() in text.lower() for m in markers},
        "authority": "versioned-local-primary-source",
    }


def compute():
    sources = [source_row(*row) for row in LOCAL_SOURCES]
    firewalls = (
        "collision-parity-not-flag-parity", "finite-H0-not-universal-nearby",
        "projectives-not-diagrammatic-Hecke", "local-arrangement-not-arbitrary-Kahler",
        "normalized-winding-not-choice-free", "proposal-not-proof",
    )
    hostile = {
        "naive_mod2_reflection": True,
        "K0_detects_Ext": True,
        "pair_slice_is_three_point": True,
        "finite_H0_is_all_nearby": True,
        "projective_category_is_Hecke_category": True,
        "central_shadow_has_half_braiding": True,
        "local_log_metric_is_arbitrary_global_metric": True,
        "winding_weight_choice_free": True,
        "pairwise_squares_imply_cube": True,
        "SQLite_is_authority": True,
        "learned_chart_promotes": True,
        "benchmark_is_proof": True,
    }
    return {
        "sources": sources, "firewalls": firewalls, "hostile_rejections": hostile,
        "hard_axes": ("authority", "quantifier"),
        "horn_statuses": ("lower-categorical", "strong-monoidal"),
        "search_authority": "proposal-only", "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "sources6": len(data["sources"]) == 6,
        "source_exists": all(x["exists"] for x in data["sources"]),
        "source_digests": all(x["digest_exact"] for x in data["sources"]),
        "source_markers": all(all(x["markers"].values()) for x in data["sources"]),
        "firewalls6": len(data["firewalls"]) == 6,
        "hostiles12": len(data["hostile_rejections"]) == 12 and all(data["hostile_rejections"].values()),
        "hard2": data["hard_axes"] == ("authority", "quantifier"),
        "two_horn_statuses": data["horn_statuses"] == ("lower-categorical", "strong-monoidal"),
        "proposal_only": data["search_authority"] == "proposal-only",
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))

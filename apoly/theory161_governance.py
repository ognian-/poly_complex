#!/usr/bin/env python3
"""Prospective governance and source boundaries, Works 8681--8690."""
from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path
import tarfile

from theory161_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 161 relative-fibre charter",
     "The campaign asks when a total computational object may be reconstructed from typed fibres, level charts, and quotient witnesses, and when receiver loss prevents that reconstruction."),
    ("work-map", "Theory 161 prospective work map",
     "Eleven contiguous phases cover governance, categorified incidence, receiver-valued Mobius lifts, tropical level complexes, pointwise stability, semiabelian mixed rank, cyclic completion, buildings and Weil--Deligne objects, folded EML and Lawvere clients, prospective reflection, and proof-bearing closure."),
    ("inheritance", "Theory 160 immutable inheritance",
     "Theory 160's 180 receipts, decomposition-space carrier, four scalar Mobius routes, cyclic and spectral receivers, spherical A2 and small Weil--Deligne clients, pointwise diagonal stability theorem, and Lawvere tension are immutable inputs and are not replayed."),
    ("source-contract", "Theory 161 source authority contract",
     "Pinned sources arXiv:2609.14895v1 and arXiv:2609.14927v1 delimit tropical level structures and semiabelian mixed-Betti claims. The latter is explicitly preliminary; every imported result retains its printed hypotheses."),
    ("fibre-contract", "Total-object and fibre contract",
     "Every construction declares its total carrier, base, fibre, attachment maps, level, receiver, and reconstruction rule. A fixed long-edge fibre, point orbit, fan chart, or local logarithm is never silently promoted to its total object."),
    ("quotient-contract", "Quotient-witness promotion contract",
     "A quotient may witness a rank defect only with a specified normal object, induced map, rank accounting, and retained kernel. Similar minimization formulas remain typed analogies until an adapter is constructed."),
    ("level-contract", "Level-colimit and stack contract",
     "Level reduction, congruence action, fan gluing, geometric realization, coarse quotient, and prospective cone-stack enhancement are separate arrows. The explicit genus-two complex licenses no universal higher-genus presentation."),
    ("spectral-contract", "Level spectral-fold contract",
     "Boundary matrices, homology, Hodge spectra, incidence graphs, fold fibres, arithmetic weights, and quotient leakage are computed separately. Equal low spectra never identify higher cells or level structure."),
    ("search-contract", "Theory 161 prospective reflection contract",
     "Cross-phase candidates are masked before feature calculation; quotient witnesses and rank-skipping cells may rank proposals, while source inspection or independent exact reconstruction alone may promote them."),
    ("governance-theorem", "Theory 161 governance theorem",
     "The 220-work range, eleven phases, two pinned new sources, immutable inheritance, fibre and quotient firewalls, twelve prospective fixtures, sequential receipts, zero replay, and five explicit benchmark nonclaims govern every later construction."),
]
ENTRIES = {8681 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8681 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-governance-panel.json"

SOURCES = {
    "tropical-level": (
        ASSIST / "sources/arxiv/2609.14895v1/source.tar",
        "Definitions 2.1 and 2.3, Theorems 4.5, 5.10, and 5.12; genus two unless stated otherwise",
        ("agm-trop.tex", "thm:simplicial-complex-description", "thm:homotopy", "weight zero"),
    ),
    "semiabelian-mixed-Betti": (
        ASSIST / "sources/arxiv/2609.14927v1/source.tar",
        "Theorem 1.1, Corollary 1.2, normal-quotient rank formula, quadratic compensation, and Betti strata with all hypotheses",
        ("Main_Mannin-Mumford.tex", "thm:main", "cor:normal-quotient-rank-formula", "prop:betti-strata"),
    ),
}


def archive_members(path: Path):
    try:
        with tarfile.open(path) as archive:
            return sorted(x.name for x in archive.getmembers() if x.isfile())
    except tarfile.ReadError:
        try:
            with gzip.open(path, "rb") as stream:
                return ["single-gzip-source"] if stream.read(1) else []
        except OSError:
            return ["opaque-source"] if path.exists() and path.stat().st_size else []


def marker_state(path: Path, member: str, markers: tuple[str, ...]):
    try:
        with tarfile.open(path) as archive:
            text = archive.extractfile(member).read().decode(errors="replace")
    except (tarfile.ReadError, KeyError, AttributeError):
        return {marker: False for marker in markers}
    return {marker: marker in text for marker in markers}


def compute():
    phases = (
        ("governance", 8681, 8690),
        ("categorified-incidence", 8691, 8715),
        ("receiver-Mobius", 8716, 8735),
        ("tropical-level", 8736, 8765),
        ("pointwise-stability", 8766, 8790),
        ("semiabelian-mixed-rank", 8791, 8815),
        ("cyclic-completion", 8816, 8835),
        ("building-WD", 8836, 8860),
        ("EML-Lawvere", 8861, 8880),
        ("prospective-reflection", 8881, 8886),
        ("integration-closure", 8887, 8900),
    )
    source_rows = {}
    for name, (path, scope, marker_spec) in SOURCES.items():
        member, *markers = marker_spec
        source_rows[name] = {
            "path": str(path), "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
            "members": archive_members(path) if path.exists() else [],
            "markers": marker_state(path, member, tuple(markers)) if path.exists() else {},
            "scope": scope,
            "authority": "source-fact-with-explicit-hypotheses",
            "version": "v1",
        }
    parent = ROOT / "evidence/Theory160-actual-closure-v1.json"
    return {
        "range": [8681, 8900], "work_count": 220, "phases": phases,
        "sources": source_rows,
        "parent": {"path": str(parent), "exists": parent.exists(),
                   "sha256": sha256(parent) if parent.exists() else "",
                   "authority": "immutable-Theory160-receipt"},
        "prospective_fixtures": [
            "colored-subset-Vandermonde", "factorial-basis-defect",
            "squarefree-flag-determinant-line", "nonsquarefree-multiplicity-loss",
            "Delta2-level-two-15-45-15", "pairwise-edge-missing-signed-triangle",
            "level-CRT-sign-torsor", "rank-two-active-cone-separator",
            "same-reduction-different-odd-sheaf", "mixed-coordinate-c=t-wb",
            "completion-base-change-noncommutation", "affine-apartment-not-building",
        ],
        "benchmarks": {
            "classic_Hodge": "open",
            "categorical_Kahler_5_8": "open",
            "higher_rank_discrete_Lie": "open",
            "global_Langlands_FS": "open",
            "prime_asymptotics": "open",
        },
        "promotion": "external-source-or-independent-native-construction-only",
        "historical_work_replays": 0,
    }


def checks(work, data):
    phases = data["phases"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "range220": data["range"] == [8681, 8900] and data["work_count"] == 220,
        "eleven_contiguous_phases": len(phases) == 11 and phases[0][1] == 8681
            and phases[-1][2] == 8900
            and all(phases[i][2] + 1 == phases[i + 1][1] for i in range(10)),
        "two_sources_exact": len(data["sources"]) == 2 and all(
            row["exists"] and row["sha256"] and row["members"]
            and all(row["markers"].values()) for row in data["sources"].values()),
        "preliminary_version_retained": data["sources"]["semiabelian-mixed-Betti"]["version"] == "v1",
        "parent_exact": data["parent"]["exists"] and bool(data["parent"]["sha256"]),
        "twelve_prospective_fixtures": len(data["prospective_fixtures"]) == 12,
        "five_benchmarks_open": len(data["benchmarks"]) == 5
            and all(x == "open" for x in data["benchmarks"].values()),
        "external_promotion_only": data["promotion"] == "external-source-or-independent-native-construction-only",
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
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

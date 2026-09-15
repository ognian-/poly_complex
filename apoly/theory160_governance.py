#!/usr/bin/env python3
"""Prospective governance and source boundaries, Works 8501--8510."""
from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path
import tarfile

from theory160_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 160 graded incidence charter",
     "The campaign asks whether factor flags and rank-two building flags support comparable but nonidentified incidence--convolution structures, and whether graded, cyclic, spectral, and stability observers measure their distinct losses."),
    ("work-map", "Theory 160 prospective work map",
     "Nine contiguous phases cover governance, decomposition incidence, fermionic factorization, cyclic receivers, spectral response, Weil--Deligne and A2 building clients, pointwise super-GIT, Lawvere/meta-grammar probes, and proof-bearing integration."),
    ("inheritance", "Theory 159 immutable inheritance",
     "Theory 159's 140 receipts, three factor carriers, cyclic extension residual, finite exodromy and Balmer clients, Work2 obstruction, rank-one building response, and signed search chart are immutable inputs and are not replayed."),
    ("source-contract", "Theory 160 source authority contract",
     "Pinned primary sources delimit super-GIT, Lawvere homology, local cyclic homology, equivariant tensor-triangular support, geometric crystals, quantum metrics, exodromy, and Coulomb convolution. Wave 23 remains triage rather than theorem authority."),
    ("decomposition-contract", "Decomposition-space promotion contract",
     "A full all-integer simplicial carrier, its active--inert pullbacks, local finiteness, and coassociative incidence coproduct must be constructed before Hall language is admitted; fixed-product fibres and reduced nonunit words remain separately typed."),
    ("cyclic-coefficient-contract", "Cyclic coefficient and completion contract",
     "Ordinary, super, rational semisimple, modular, 2-adic, Banach, bornological, and local cyclic theories are distinct coefficient fields. A comparison functor is mandatory before a class crosses between them."),
    ("spectral-contract", "Joint spectral-response contract",
     "Every proposal records carrier, grading, signs, coefficient fibre, inner product, operator family, boundary response, state, fold, leakage, perturbation, and authority. No single spectrum licenses a mathematical identification."),
    ("pointwise-git-contract", "Pointwise super-GIT audit contract",
     "The global coaction extension and the point-evaluated orbit-map extension are distinct. The scaling-origin fixture is fixed prospectively, and no Hilbert--Mumford statement from arXiv:2609.14904 is imported before it survives that fixture."),
    ("prospective-search-contract", "Theory 160 prospective search contract",
     "Heldouts, two-axis relaxations, hard negatives, delayed re-entry, and lens ablations are fixed before search. Search and meta-grammar rank candidates only; exact reconstruction is the sole promotion path."),
    ("governance-theorem", "Theory 160 governance theorem",
     "The 180-work range, nine phases, source hashes, carrier and coefficient firewalls, pointwise audit, prospective controls, sequential receipts, zero replay, and explicit benchmark nonclaims govern every later construction."),
]
ENTRIES = {8501 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8501 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-governance-panel.json"

SOURCES = {
    "super-GIT": (ASSIST / "sources/arxiv/2609.14904v1/source.tar",
                  "definitions and examples; numerical criterion quarantined pending reconstruction"),
    "Lawvere-homology": (ASSIST / "sources/arxiv/2603.28382/source.tar",
                         "algebraic discrete Morse and normalized-bar methodology"),
    "local-cyclic": (ASSIST / "sources/arxiv/1612.07588v1/source.tar",
                     "local cyclic theory only in its stated analytic category"),
    "equivariant-Balmer": (ASSIST / "sources/arxiv/1508.03969/source.tar",
                           "genuine equivariant tensor-triangular support pattern"),
    "geometric-crystals": (ASSIST / "sources/arxiv/1302.0902/source.tar",
                           "positive geometric-crystal potential and tropical limit"),
    "Hecke-quantum-metric": (ASSIST / "sources/arxiv/2508.07857v1/source.tar",
                            "right-angled scope only; type-A2 requires a native finite proof"),
    "exodromy": (ASSIST / "sources/arxiv/1807.03281v7/source.tar",
                 "constructible/exodromy source within its stratified hypotheses"),
    "BFN-convolution": (ASSIST / "sources/arxiv/1601.03586/source.tar",
                        "equivariant-homology convolution template, not a native identification"),
}
WAVE23 = ASSIST / "wave-23.md"


def members(path: Path):
    try:
        with tarfile.open(path) as archive:
            return sorted(x.name for x in archive.getmembers() if x.isfile())
    except tarfile.ReadError:
        try:
            with gzip.open(path, "rb") as stream:
                return ["single-gzip-source"] if stream.read(1) else []
        except OSError:
            return ["opaque-source"] if path.stat().st_size else []


def compute():
    phases = (
        ("governance", 8501, 8510),
        ("decomposition-incidence", 8511, 8535),
        ("fermionic-factorization", 8536, 8555),
        ("cyclic-receivers", 8556, 8575),
        ("joint-spectral-response", 8576, 8600),
        ("WD-A2-building", 8601, 8630),
        ("pointwise-super-GIT", 8631, 8650),
        ("Lawvere-meta-grammar", 8651, 8665),
        ("integration-closure", 8666, 8680),
    )
    source_rows = {name: {
        "path": str(path), "exists": path.exists(),
        "sha256": sha256(path) if path.exists() else "",
        "members": members(path) if path.exists() else [],
        "scope": scope, "authority": "source-fact-with-explicit-hypotheses",
    } for name, (path, scope) in SOURCES.items()}
    return {
        "range": [8501, 8680], "work_count": 180, "phases": phases,
        "sources": source_rows,
        "wave23": {"path": str(WAVE23), "exists": WAVE23.exists(),
                   "sha256": sha256(WAVE23) if WAVE23.exists() else "",
                   "authority": "assistant-triage-only"},
        "prospective_fixtures": [
            "monoid-nerve-active-inert-square", "fixed-product-fibre-failure",
            "squarefree-exterior-orientation", "2-adic-to-bornological-gate",
            "same-topology-different-super-sheaf", "scaling-origin-pointwise-limit",
            "A2-thickness-vs-apartment", "same-L0-higher-cell-hostile",
            "two-axis-relaxed-heldout", "zero-automatic-promotion",
        ],
        "wave23_status": {
            "substantially_ingested": ["S-01 weighted BC", "S-02 finite Balmer support"],
            "partially_ingested": ["S-03 finite exit classifier"],
            "reopened": ["equivariant Balmer", "S-15 local cyclic", "S-06 Lawvere homology",
                         "geometric crystals", "finite Hecke metric", "full exodromy"],
        },
        "benchmarks": {
            "classic_Hodge": "open",
            "categorical_Kahler_5_8": "open",
            "higher_rank_discrete_Lie": "open",
            "global_Langlands_FS": "open",
            "prime_asymptotics": "open",
        },
        "historical_work_replays": 0,
        "promotion": "independent-native-construction-only",
    }


def checks(work, data):
    phases = data["phases"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "range180": data["range"] == [8501, 8680] and data["work_count"] == 180,
        "nine_contiguous_phases": len(phases) == 9 and phases[0][1] == 8501
            and phases[-1][2] == 8680
            and all(phases[i][2] + 1 == phases[i + 1][1] for i in range(8)),
        "eight_sources_exact": len(data["sources"]) == 8 and all(
            row["exists"] and row["sha256"] and row["members"]
            for row in data["sources"].values()),
        "wave23_triage_separate": data["wave23"]["exists"]
            and bool(data["wave23"]["sha256"])
            and data["wave23"]["authority"] == "assistant-triage-only",
        "ten_prospective_fixtures": len(data["prospective_fixtures"]) == 10,
        "five_benchmarks_open": len(data["benchmarks"]) == 5
            and all(x == "open" for x in data["benchmarks"].values()),
        "external_promotion_only": data["promotion"] == "independent-native-construction-only",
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

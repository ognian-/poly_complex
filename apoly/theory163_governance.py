#!/usr/bin/env python3
"""Theory 163 governance and source contracts, Works 9141--9152."""
from __future__ import annotations

import argparse
from pathlib import Path

from theory163_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Multiplicity-aware adaptive-descent charter",
     "The campaign tests whether chart-relative polynomial grading operators, an equivariant occurrence--Mobius packet, active spectral diagnosis, and metric normalization form one useful discovery loop without identifying their native carriers."),
    ("work-map", "Theory 163 prospective work map",
     "Seven contiguous phases cover governance, polynomial rank calculus, occurrence--Mobius multiplicity, Chow--Wasserstein normalization, an adaptive operator engine, cross-client validation, and proof-bearing integration."),
    ("authority-contract", "Evidence and authority contract",
     "Exact construction, source reconstruction, finite computation, heuristic nomination, and open conjecture remain distinct authorities; only independent construction or obstruction changes mathematical status."),
    ("wave24-pin", "Wave 24 relative-rank source pin",
     "The commissioned Wave 24 report and its direction document are content-addressed inputs. Their literature claims are hypotheses for selective reconstruction, not automatic atlas facts."),
    ("wasserstein-v2-pin", "Wasserstein normalization v2 pin",
     "The project pins arXiv:2609.15965v2 rather than an unversioned latest manuscript because v2 materially strengthens the degree-two endpoint claim."),
    ("four-core-interface", "Four-core successor interface",
     "The rank calculus supplies probes, the occurrence quotient supplies a multiplicity client, the adaptive engine supplies visibility, and Chow--Wasserstein normalization supplies a branch-sensitive geometric client."),
    ("relative-rank-contract", "Chart-relative grading contract",
     "Every grading operator names its carrier, chart, coefficient, coordinate and domain. Equal integer eigenvalues on unrelated charts do not create an adapter."),
    ("typed-observer-contract", "Typed observer contract",
     "Coefficient, metric, boundary condition, symmetry action, fold, normalization and branch address are explicit fields of every operator observation."),
    ("search-authority", "Adaptive-search authority boundary",
     "V3 retrieval, polynomial moments, Hodge spectra, isotypic blocks and moment refinements nominate visibility-only candidates and cannot mutate theorem, grammar or atlas authority."),
    ("prospective-mask-contract", "Prospective masking contract",
     "Masked targets and their direct labels are removed before chart construction; strict recovery, relaxed surprise, false-positive load and checker burden are measured against frozen expectations."),
    ("branch-retention-contract", "Collapse-versus-branch contract",
     "A resolution fibre may collapse only with a declared descent witness; distinct normalization branches remain addressed even when their endpoint measure or scalar observer agrees."),
    ("governance-synthesis", "Theory 163 governance synthesis",
     "The campaign is licensed to discover comparisons among multiplicity, rank, spectrum and metric path geometry while preserving every coefficient wall, failed descent, longer proof route and hostile collision."),
]
ENTRIES = {9141 + i: (f"theory163-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9141 + i: f"Theory163-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory163-governance-panel.json"


def source_pins():
    direction = ASSIST / "relative-rank-polynomial-functional-calculus-direction.md"
    wave = ASSIST / "wave-24.md"
    return {
        "wave24": {
            "direction": str(direction),
            "direction_sha256": sha256(direction) if direction.exists() else None,
            "report": str(wave),
            "report_sha256": sha256(wave) if wave.exists() else None,
        },
        "wasserstein": {
            "arxiv": "2609.15965v2",
            "submitted": "2026-09-14",
            "revised": "2026-09-15",
            "source_sha256": "f53545931145d5cc1d8b8d414d58cbd14b64608a373e7cb4a4fa4081dd29d11b",
            "pdf_sha256": "fd8cb1f93f9a17daa76fd4e2fb23d02986cee77762f20d93c396ab5e9945f2d4",
            "authority": "source-claim-pending-native-reconstruction",
        },
    }


def compute(write=False):
    pins = source_pins()
    panel = {
        "scope": {"theory": 163, "works": [9141, 9260], "phase": "governance"},
        "source_pins": pins,
        "cores": ["relative-rank-operator", "occurrence-Mobius",
                  "adaptive-operator-search", "Chow-Wasserstein-normalization"],
        "authority_levels": ["proved-native", "reconstructed-source", "computed-finite",
                             "candidate-only", "open"],
        "automatic_promotion": False,
        "historical_work_replays": 0,
        "required_guards": ["chart", "coefficient", "metric", "boundary", "symmetry",
                            "fold", "normalization", "branch", "authority"],
    }
    if write:
        from theory163_common import canonical
        PANEL.write_text(__import__("json").dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work: int, write=False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
    panel = compute(write=write)
    checks = {
        **phase_common(work, ENTRIES[work][0]),
        "source_inputs_present": all(panel["source_pins"]["wave24"][x]
                                     for x in ("direction_sha256", "report_sha256")),
        "v2_pinned": panel["source_pins"]["wasserstein"]["arxiv"].endswith("v2"),
        "promotion_zero": panel["automatic_promotion"] is False,
        "historical_replays_zero": panel["historical_work_replays"] == 0,
    }
    body = {"claim": work - 9140, "document": ENTRIES[work][0], "panel": panel,
            "source_files": [ENTRIES[work][0], PANEL.name]}
    return emit(work, SLUGS[work], body, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(run(args.work, write=args.write))


if __name__ == "__main__":
    main()

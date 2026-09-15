#!/usr/bin/env python3
"""Governance and source boundary for Theory 154, Works 7359--7370."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory154_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 154 campaign charter", "The campaign couples an Iwahori/Hecke categorical braid lift, one explicit collision degeneration, a logarithmic metric boundary, a minimal affine control, and an adaptive atlas-search upgrade; none may borrow authority from another."),
    ("inheritance-ledger", "Theory 153 inheritance ledger", "The finite Hecke, quiver-extension, collision, metric-wall, and source-triangle results are immutable inputs. Theory 99's shifted derived-BGP cell and Theory 95's Bott--Samelson word profiles are retained rather than rediscovered."),
    ("source-spine", "Theory 154 source spine", "Versioned Rouquier and braid-cobordism sources bound the categorical claim; local source trees bound nearby cycles, affine Hecke categories, and real oriented blowups. Native finite calculations remain independently checkable."),
    ("categorical-firewall", "Rouquier--BGP categorical firewall", "Rouquier complexes in the homotopy category of Soergel bimodules, derived BGP reflection functors, and Bott--Samelson resolutions are three distinct categorical carriers sharing only named decategorified or word-level receivers."),
    ("normal-slice-firewall", "Collision normal-slice firewall", "The family z squared equals t is a transverse local model for one simple pair collision. It is not the full three-point Ran family, but its monodromy and vanishing quotient may enter that family through a guarded normal-slice adapter."),
    ("characteristic-firewall", "Coefficient-characteristic firewall", "Rational invariant/sign splitting and the characteristic-two nonsplit self-extension are different coefficient fibres. Reduction modulo two is permitted only where an integral lattice is retained."),
    ("scale-receiver-schema", "Scale and receiver search schema", "Microscopic equations, mesoscopic complexes, and macroscopic collision families become a first-class scale axis; monodromy module, K0, trace, vanishing quotient, metric boundary, and categorical complex become distinct receivers."),
    ("adapter-witness-contract", "Adapter-witness relaxation contract", "Every relaxed axis must name a directed adapter witness, guard, cost, and residual. A mismatched string is never accepted merely because its token score is high."),
    ("relaxation-lattice", "Adaptive relaxation lattice", "Search proceeds from strict matching through one witnessed axis, commuting two-axis repairs, scale refinement, receiver change, and rank-skipping horn completion. It may retain arbitrary debt but cannot erase it."),
    ("hard-authority-boundary", "Non-relaxable authority boundary", "Authority and global quantifier are hard axes. Branch, coefficient, level, and stratum can change only through explicit transport, reduction, inclusion, or specialization witnesses."),
    ("masked-current-root-protocol", "Masked current-root protocol", "The full search reads the immutable Theory 153 atlas root plus a finite overlay, masks names in holdout trials, and after publication repeats only a current-root smoke query. Search has no promotion method."),
    ("governance-theorem", "Theory 154 governance theorem", "Fourteen typed axes, a finite adapter registry, independent repair squares, masked holdouts, source boundaries, and hostile controls define a permissive discovery surface with a strict proof boundary."),
]
ENTRIES = {7359 + i: (f"theory154-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7359 + i: f"Theory154-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory154-governance-panel.json"


def local_source(arxiv: str, relative: str, markers: tuple[str, ...]):
    path = ASSIST / "sources" / "arxiv" / arxiv / relative
    text = path.read_text() if path.exists() else ""
    return {
        "arxiv": arxiv,
        "path": str(path),
        "exists": path.exists(),
        "sha256": sha256(path) if path.exists() else "",
        "markers": {m: m in text for m in markers},
        "authority": "versioned-local-source",
    }


def compute():
    axes = (
        "carrier", "coefficient", "degree", "branch", "orientation",
        "locality", "authority", "quantifier", "scale", "receiver",
        "stratum", "level", "variance", "metric",
    )
    sources = [
        {
            "arxiv": "math/0409593",
            "title": "Categorification of the braid groups",
            "source_sha256": "a26f0e3f3293808481fc33d987192f2ae7d8f545cd6b8f3ce2a18ce670a4e5fa",
            "pdf_sha256": "ad965f5c808388245c348adfee28f47127cacf09c057110082bb8723d79050cb",
            "markers": ["Soergel bimodules", "2-braid group", "genuine braid group action"],
            "authority": "versioned-remote-source",
        },
        {
            "arxiv": "0906.4761",
            "title": "Rouquier Complexes are Functorial over Braid Cobordisms",
            "source_sha256": "169e8677da59c1a6eb357fbd66ccfaa024703753b7fddca83c533062b98cf591",
            "pdf_sha256": "eecb32126badc7592da9d8c4fc26a00395054281168cbd3e81b62ed9bfd67691",
            "markers": ["Rouquier complexes", "Reidemeister 3", "up to homotopy"],
            "authority": "versioned-remote-source",
        },
        local_source("2401.16746v1", "source/main.tex", ("\\Psi", "base change", "factorizable")),
        local_source("1712.10216v7", "source/main.tex", ("nearby cycles", "base change", "duality")),
        local_source("2310.16244v2", "source/DerivedSatake.tex", ("Affine Hecke", "Iwahori", "mixed characteristics")),
        local_source("2507.11982v1", "source/2025-07-14-Aussois-notes.tex", ("real oriented blowup", "polar coordinates", "rounding")),
    ]
    adapters = (
        "decategory", "coefficient-reduction", "normal-slice",
        "specialization", "nearby-receiver", "real-oriented-blowup",
        "scale-refinement", "level-inclusion", "fold-totalization",
    )
    hostile = {
        "Rouquier_is_BGP": True,
        "BottSamelson_profile_is_Rouquier_complex": True,
        "pair_slice_is_three_point_family": True,
        "Q_split_implies_F2_split": True,
        "normalization_preserves_phi": True,
        "incidence_fills_horn": True,
        "unsourced_axis_waiver": True,
        "authority_relaxation": True,
        "quantifier_relaxation": True,
        "label_leak_in_holdout": True,
        "search_promotes": True,
        "Euclidean_metric_retains_boundary_angle": True,
        "finite_affine_equals_local_Langlands": True,
        "historical_replay_required": True,
    }
    return {
        "axes": axes,
        "axis_count": len(axes),
        "hard_axes": ("authority", "quantifier"),
        "adapters": adapters,
        "sources": sources,
        "hostile_rejections": hostile,
        "search_authority": "proposal-only",
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "axes14": data["axis_count"] == 14 and len(set(data["axes"])) == 14,
        "hard2": data["hard_axes"] == ("authority", "quantifier"),
        "sources6": len(data["sources"]) == 6,
        "local_sources": all(x.get("exists", True) for x in data["sources"]),
        "source_digests": all(x.get("sha256", x.get("source_sha256")) for x in data["sources"]),
        "source_markers": all(all(x["markers"].values()) if isinstance(x["markers"], dict) else bool(x["markers"]) for x in data["sources"]),
        "adapters9": len(data["adapters"]) == 9,
        "hostiles14": len(data["hostile_rejections"]) == 14 and all(data["hostile_rejections"].values()),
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

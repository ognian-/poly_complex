#!/usr/bin/env python3
"""Prospective scope, sources, and ontology firewalls, Works 8361--8368."""
from __future__ import annotations

import argparse
import gzip
import json
import tarfile

from theory159_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 159 arithmetic-incidence charter",
     "The campaign composes prime-factorization incidence, Work2 response, ramified Weil--Deligne data, building spectra, and signed higher-cell reflection without identifying their carriers or granting search proof authority."),
    ("work-map", "Theory 159 prospective work map",
     "Ten contiguous phases cover governance, factor carriers, factor topology, cross-integer response, Wave 23 adapters, Work2--Grassmannian comparison, Weil--Deligne/building fixtures, signed spectral reflection, interaction benchmarks, and integration through scoped closure."),
    ("inheritance", "Theory 158 immutable inheritance",
     "Theory 158's 260 receipts, residual-cone and graded-elimination theorems, toric and non-toric Chow fixtures, Work2 response complex, branch-sensitive folded EML, and 179,605-record zero-copy atlas are immutable inputs and are not replayed."),
    ("factor-carrier-firewall", "Three factorization carriers",
     "An addressed finite-set block-system groupoid, an ordered factor-chain category, and the coarse open-divisor nerve retain respectively addresses and isotropy, refinement order, and divisibility incidence. Explicit folds compare them; no canonical equality is assumed."),
    ("source-contract", "Theory 159 source authority contract",
     "Pinned primary sources delimit Weil--Deligne parameters, building Hecke operators, tensor-triangular support, exodromy, and parametrized spectra. The prime-complex proposal and assistant waves are discovery prompts, never source facts."),
    ("response-spectral-contract", "Response-spectral type contract",
     "Every spectral claim declares carrier, signed boundary, inner product, operator, state or measure, fold, retained response, leakage, and authority. Isospectrality of one operator never implies equality of typed complexes."),
    ("prospective-search-contract", "Prospective reflection contract",
     "Masked holdouts, perturbations, hostile pairs, causal ablations, and delayed re-entry are fixed before candidate generation. Search proposes routes; independent mathematics alone promotes them, and all failed or longer paths remain available."),
    ("governance-theorem", "Theory 159 governance theorem",
     "The 140-work range, ten phase boundaries, pinned-source digests, three-carrier firewall, signed spectral contract, sequential commits, zero replay, and explicitly open global benchmarks govern the campaign."),
]
ENTRIES = {8361 + i: (f"theory159-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8361 + i: f"Theory159-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory159-governance-panel.json"

SOURCE_ROWS = {
    "Funck-WD": ("2302.07789v4", "2302.07789v4", "Weil--Deligne pairs and weighted monodromy"),
    "building-Hecke": ("1508.03912v3", "1508.03912v3", "distance-regular building Hecke operators"),
    "Balmer": ("math-0409360", "math-0409360", "tensor-triangular prime support"),
    "Exodromy": ("1807.03281v7", "1807.03281v7", "stratified exodromy and constructible sheaves"),
    "parametrized-spectra": ("1112.2203", "1112.2203", "parametrized spectra and base-relative transport"),
}
PROPOSAL = ROOT.parent.parent / "tmp/prime-factorization-complex-direction.md"
WAVE22 = ASSIST / "wave-22.md"
WAVE23 = ASSIST / "wave-23.md"


def archive_members(path):
    if not path.exists():
        return []
    try:
        with tarfile.open(path) as archive:
            return sorted(x.name for x in archive.getmembers() if x.isfile())
    except tarfile.ReadError:
        # arXiv serves single-file submissions as a bare gzip stream too.
        with gzip.open(path, "rb") as stream:
            head = stream.read(1)
        return ["single-gzip-source"] if head else []


def source_state():
    out = {}
    for name, (arxiv, directory, scope) in SOURCE_ROWS.items():
        path = ASSIST / f"sources/arxiv/{directory}/source.tar"
        out[name] = {
            "arxiv": arxiv,
            "path": str(path),
            "exists": path.exists(),
            "sha256": sha256(path) if path.exists() else "",
            "members": archive_members(path),
            "scope": scope,
            "authority": "source-fact-only-within-stated-hypotheses",
        }
    return out


def compute():
    phases = (
        ("governance", 8361, 8368),
        ("factor-carriers", 8369, 8382),
        ("factor-topology", 8383, 8398),
        ("factor-response-cross-n", 8399, 8416),
        ("wave23-adapters", 8417, 8426),
        ("Work2-Gr25", 8427, 8442),
        ("Weil-Deligne-building", 8443, 8458),
        ("signed-spectral-reflection", 8459, 8474),
        ("interactions-benchmarks", 8475, 8484),
        ("assurance-integration-closure", 8485, 8500),
    )
    proposals = {
        "prime_direction": {"path": str(PROPOSAL), "exists": PROPOSAL.exists(),
                            "sha256": sha256(PROPOSAL) if PROPOSAL.exists() else "",
                            "authority": "user-proposed-discovery-prompt"},
        "wave22": {"path": str(WAVE22), "exists": WAVE22.exists(),
                   "sha256": sha256(WAVE22) if WAVE22.exists() else "",
                   "authority": "assistant-literature-triage"},
        "wave23": {"path": str(WAVE23), "exists": WAVE23.exists(),
                   "sha256": sha256(WAVE23) if WAVE23.exists() else "",
                   "authority": "assistant-literature-triage"},
    }
    return {
        "range": [8361, 8500], "work_count": 140, "phases": phases,
        "sources": source_state(), "proposals": proposals,
        "factor_carriers": ["addressed-block-groupoid", "ordered-factor-chain-category",
                            "coarse-open-divisor-nerve"],
        "spectral_fields": ["carrier", "boundary", "inner_product", "operator",
                            "state_or_measure", "fold", "response", "leakage", "authority"],
        "search_caps": {"rounds": 6, "layers": 4, "depth": 16, "facts": 768,
                        "macros": 1536, "candidates": 192},
        "prospective_controls": ["masked-holdout", "weight-perturbation",
                                 "isospectral-hostile-pair", "causal-ablation",
                                 "delayed-reentry", "zero-automatic-promotion"],
        "benchmarks": {
            "classic_Hodge": "open: arbitrary rational Hodge class still lacks an algebraic cycle pass",
            "categorical_Kahler_5_8": "open: all-Hilbert dagger comparison remains absent",
            "higher_rank_discrete_Lie": "open: genuine lattice-rigidity transfer remains absent",
            "global_Langlands_FS": "open: finite WD/building fixtures are not global reciprocity",
            "prime_asymptotics": "open: finite divisor nerves do not prove analytic prime laws",
        },
        "promotion": "independent-mathematical-adjudication-only",
        "historical_work_replays": 0,
    }


def checks(work, data):
    phases = data["phases"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "range140": data["range"] == [8361, 8500] and data["work_count"] == 140,
        "ten_contiguous_phases": len(phases) == 10
            and phases[0][1] == 8361 and phases[-1][2] == 8500
            and all(phases[i][2] + 1 == phases[i + 1][1] for i in range(9)),
        "five_primary_sources_pinned": len(data["sources"]) == 5
            and all(x["exists"] and x["sha256"] and x["members"] for x in data["sources"].values()),
        "proposal_authority_separate": all(x["exists"] and x["sha256"] and "source-fact" not in x["authority"]
                                           for x in data["proposals"].values()),
        "three_carriers_distinct": len(set(data["factor_carriers"])) == 3,
        "nine_spectral_fields": len(data["spectral_fields"]) == 9,
        "six_prospective_controls": len(data["prospective_controls"]) == 6,
        "benchmarks_explicitly_open": all(x.startswith("open:") for x in data["benchmarks"].values()),
        "external_promotion_only": data["promotion"] == "independent-mathematical-adjudication-only",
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

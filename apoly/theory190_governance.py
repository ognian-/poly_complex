#!/usr/bin/env python3
"""Theory 190, Claims 1--20: campaign governance and source contracts."""
from __future__ import annotations

import argparse

from theory190_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory190-governance-panel.json"
CHARTER = ROOT / "theory190-campaign-charter.json"
BASELINE = ROOT / "theory190-baseline-commitment.json"
SOURCES = ROOT / "theory190-source-ledger.json"
AUTHORITY = ROOT / "theory190-authority-contract.json"
PARENT_HEAD = "1ab4095f09689993200db36d0b6265fca64e65fb"
PARENT_DIGEST = "40a073b6a93d4dab1c5bab996792a2e7d13edbb77e556fd4dcae2bba813fc93d"

ROWS = (
    (14889, "campaign-charter", "Theory 190 campaign charter", "Twelve phases couple eight inherited residuals to five theorem-bounded external constructions."),
    (14890, "baseline-freeze", "Theory 190 baseline freeze", "Theory189 remains an immutable append-only parent and no historical Work is replayed."),
    (14891, "source-18162", "Condensed-duality source scope", "arXiv:2609.18162v1 authorizes locally compact condensed spectral biduality, not unrestricted perfectoid comparison."),
    (14892, "source-19341", "Associator source scope", "arXiv:2609.19341v1 authorizes an explicit Hodge defect and formal relative A-infinity interpretation on its stated mixed Hodge-Tate source."),
    (14893, "source-19744", "Cluster-motive source scope", "arXiv:2609.19744v1 authorizes recursive RFR sink-recurrent stratification, Chow vanishing, and mixed-Tate cycle comparison under its hypotheses."),
    (14894, "source-19446", "Thom-obstruction source scope", "arXiv:2609.19446v1 authorizes the exceptional HZ/4 E2-Thom nonrealizability theorem and its displayed power-operation obstruction."),
    (14895, "source-14386", "Motzkin-Jacobi source scope", "arXiv:2609.14386v1 authorizes its weighted-path, continued-fraction, gamma, and total-positivity identities, not a prime or Hodge theorem."),
    (14896, "primality-gate", "Primality effectivity gate", "Exact classification, certificate verification, construction cost, and search heuristics remain separate fields."),
    (14897, "condensed-gate", "Condensed duality gate", "Local compactness and topology are mandatory guards on every biduality transport."),
    (14898, "filtered-defect-gate", "Filtered defect gate", "Agreement on associated gradeds cannot be promoted to filtered agreement when the Hodge defect is nontrivial."),
    (14899, "motivic-gate", "Motivic stratification gate", "Mixed Tate, split motive, Chow vanishing, properness, and classical Hodge are recorded as distinct predicates."),
    (14900, "realization-gate", "Native realization gate", "Object equivalence and algebraic shadows do not imply an E2-Thom presentation or native filler."),
    (14901, "automata-gate", "Automata-spectral gate", "Finite path reconstruction and positivity certificates precede any spectral-search promotion."),
    (14902, "kahler-gate", "Categorical Kahler gate", "The external Hodge-Tate response is a native comparison client, not the categorical Kahler conjectural receiver."),
    (14903, "lie-gate", "Semisimple lattice gate", "The SL2Z rank-one client does not imply higher-rank arithmeticity or classify lattices."),
    (14904, "search-gate", "Reflective search gate", "Multihop similarity proposes packets while receiver-local verification alone promotes them."),
    (14905, "paper-role-partition", "Five-paper role partition", "The five sources enter respectively as duality, defect, stratification, obstruction, and automata-spectral adapters."),
    (14906, "phase-plan", "Theory 190 phase plan", "Three hundred twenty Works are partitioned into twelve construction, integration, publication, and closure phases."),
    (14907, "success-criteria", "Theory 190 success criteria", "Each phase must produce an exact client or exact negative, a hostile neighbor, a named residual, and reconstructible evidence."),
    (14908, "governance-synthesis", "Theory 190 governance synthesis", "The campaign asks whether duality, filtered defect, recursive strata, native obstruction, and spectral automata sharpen one common relation atlas."),
)

PHASES = (
    ("governance", 14889, 14908, 20),
    ("primality-effectivity", 14909, 14948, 40),
    ("condensed-duality", 14949, 14980, 32),
    ("hodge-defect", 14981, 15020, 40),
    ("cluster-motive", 15021, 15060, 40),
    ("thom-realization", 15061, 15088, 28),
    ("motzkin-jacobi", 15089, 15124, 36),
    ("categorical-response", 15125, 15152, 28),
    ("semisimple-lie", 15153, 15176, 24),
    ("search-integration", 15177, 15192, 16),
    ("publication", 15193, 15200, 8),
    ("independent-closure", 15201, 15208, 8),
)

PAPERS = (
    ("2609.18162v1", "Condensed Brown Comenetz Duality", "locally compact condensed spectra", "duality"),
    ("2609.19341v1", "The Drinfeld associator and A-infinity functors", "mixed Hodge-Tate variations on P1 minus three points", "filtered defect"),
    ("2609.19744v1", "Chow Vanishing and Motives of Cluster Varieties", "RFR sink-recurrent cluster varieties", "recursive stratification"),
    ("2609.19446v1", "HZ/4 is not an E2-Thom Spectrum", "2-complete and 2-local sphere spectra", "native obstruction"),
    ("2609.14386v1", "The (p,q)-Analogues of Bi-Stirling Eulerian Polynomials", "enumerative polynomial families in the paper", "spectral automata"),
)


def build():
    parent = load("theory189-actual-closure-panel.json")
    baseline = seal({
        "schema": "Theory190-baseline-commitment-v1", "parent_theory": 189,
        "parent_work_range": [14577, 14888], "parent_claims": 312,
        "parent_head": PARENT_HEAD, "parent_closure_digest": PARENT_DIGEST,
        "observed_parent_digest": parent["digest"], "append_only": True,
        "historical_work_replays": 0,
    })
    sources = seal({
        "schema": "Theory190-source-ledger-v1",
        "papers": [{"arxiv": aid, "title": title, "scope": scope, "role": role,
                    "url": f"https://arxiv.org/abs/{aid}"} for aid, title, scope, role in PAPERS],
        "internal_sources": [
            {"id": "Theory189", "authority": "eight named successor residuals"},
            {"id": "Theory188", "authority": "K7 response and Work2 effectivity"},
            {"id": "Theory173-175", "authority": "addressed K7 incidence and support complexes"},
        ],
        "not_claimed": [
            "a small quotient alone proves primality", "certificate construction is polynomial-time",
            "locally compact biduality is a perfectoid comparison theorem",
            "the associator paper proves the categorical Kahler conjectures",
            "mixed-Tate cluster vanishing proves classical Hodge",
            "the HZ/4 obstruction extends to neighboring p-power cases",
            "a binomial power-operation correction is a primality criterion",
            "continued fractions prove Hodge or primality statements",
            "SL2Z proves higher-rank arithmeticity", "a search candidate is a theorem",
        ],
    })
    authority = seal({
        "schema": "Theory190-authority-contract-v1",
        "levels": ["native-exact", "exact-scoped", "source-authorized", "checker-certified",
                   "exact-negative", "heuristic", "proposal-only", "external-open"],
        "packet_fields": ["carrier", "operation", "hypotheses", "witness", "residual",
                          "hostile_neighbor", "checker", "provenance", "authority"],
        "hard_guards": ["local compactness", "filtered compatibility", "RFR sink recurrence",
                        "E2 realization", "native receiver", "properness", "finite covolume"],
        "promotion_rule": "a receiver-local checker discharges the residual on the same carrier",
        "automatic_promotions": 0, "governing_rule": "freeze evidence, not ontology",
    })
    charter = seal({
        "schema": "Theory190-campaign-charter-v1", "theory": 190,
        "work_range": [14889, 15208], "claim_range": [1, 320],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": [
            "prime decision effectivity", "condensed character duality", "Hodge filtration defect",
            "recursive cluster motives", "native E2-Thom obstruction", "Motzkin-Jacobi automata",
            "K7 and categorical response", "semisimple nonuniform lattices",
            "condensed-perfectoid residual", "classic Hodge residual",
            "categorical Kahler residual", "common reflective search",
        ],
        "phases": [{"name": n, "work_range": [a, b], "claims": c} for n, a, b, c in PHASES],
    })
    checks = {
        "parent_head_pinned": baseline["parent_head"] == PARENT_HEAD,
        "parent_digest_pinned": baseline["observed_parent_digest"] == PARENT_DIGEST,
        "five_versioned_papers": len(sources["papers"]) == 5 and all("v1" in p["arxiv"] for p in sources["papers"]),
        "five_distinct_roles": len({p["role"] for p in sources["papers"]}) == 5,
        "twelve_phases": len(PHASES) == 12,
        "three_hundred_twenty_works": charter["work_range"][1] - charter["work_range"][0] + 1 == 320,
        "three_hundred_twenty_claims": sum(p[3] for p in PHASES) == 320,
        "contiguous_phases": all(PHASES[i][2] + 1 == PHASES[i + 1][1] for i in range(len(PHASES) - 1)),
        "nine_packet_fields": len(authority["packet_fields"]) == 9,
        "seven_hard_guards": len(authority["hard_guards"]) == 7,
        "ten_nonclaims": len(sources["not_claimed"]) == 10,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory190-governance-panel-v1", "theory": 190,
        "claim_range": [1, 20], "work_range": [14889, 14908],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "sources": {"path": SOURCES.name, "digest": sources["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, baseline, sources, authority


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CHARTER, BASELINE, SOURCES, AUTHORITY), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

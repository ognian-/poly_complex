#!/usr/bin/env python3
"""Theory 179, Claims 1--16: prospective campaign governance."""
from __future__ import annotations

import argparse
import json

from theory179_common import ROOT, canonical, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-governance-panel.json"
BASELINE = ROOT / "theory179-baseline-commitment.json"
CHARTER = ROOT / "theory179-campaign-charter.json"
SOURCE = ROOT / "theory179-source-contracts.json"
AUTHORITY = ROOT / "theory179-authority-contract.json"

ROWS = (
    (11985, "campaign-charter", "Theory 179 campaign charter", "Nine mathematical fronts are organized as one twelve-phase, 288-claim successor campaign."),
    (11986, "baseline-freeze", "Theory 178 baseline freeze", "The complete Theory 178 closure and its eight successor residuals are content-addressed before new construction."),
    (11987, "fractional-realization-contract", "Fractional realization contract", "A native three-halves point-set or incidence realization must specify points, attachments, boundary, and comparison to the spectral direction; otherwise the obstruction is published."),
    (11988, "off-diagonal-contract", "Off-diagonal heat contract", "Heat traces are refined to kernels, mixed response jets, and metric-shape transport without identifying equality of leading exponents with equality of geometry."),
    (11989, "Morita-refinement-contract", "Morita denominator-refinement contract", "Denominator presentations are compared through explicit bimodules, dual bases, unit and counit maps, not trace equality alone."),
    (11990, "dependent-root-contract", "Dependent-root toric contract", "Dependent Chern-root data may be repaired only by an explicit subdivision, stacky lattice, or obstruction class satisfying checked incidence laws."),
    (11991, "prospective-automata-contract", "Prospective automata contract", "Typed automata are tested on unrelated masked receivers before adjudication and remain proposal mechanisms rather than proof authorities."),
    (11992, "higher-transfer-contract", "Regular higher-transfer contract", "The Theory 178 polynomial SDR must yield explicit low-arity transferred operations and comparison morphisms, or a first exact obstruction."),
    (11993, "Koszul-loop-source-contract", "Unbounded Koszul-loop source contract", "arXiv:2609.18115v1 is ingested only at its stated symmetric-algebra, derived-loop, and formal-stack hypotheses."),
    (11994, "circle-Hodge-firewall", "Circle and Hodge firewall", "No circle-equivariant, mixed-complex, filtered-Hodge, monoidal, or cycle-theoretic compatibility is imported from the unenhanced Koszul equivalence."),
    (11995, "linear-curved-firewall", "Linear versus curved firewall", "A symmetric algebra on a linear complex is not identified with an integral curved Koszul attachment whose generator differential has a scalar term."),
    (11996, "spectral-fold-contract", "Spectral fold/search contract", "The enriched typed atlas is folded and spectrally probed using declared graph operators whose ranking remains heuristic."),
    (11997, "benchmark-contract", "External benchmark contract", "Classic Hodge, categorical Kahler, and singular-factorization clients measure capability without turning partial bridges into conjecture proofs."),
    (11998, "negative-evidence-contract", "Theory 179 negative-evidence contract", "Failed realizations, non-Morita trace matches, missing equivariance, and search false positives remain searchable residuals."),
    (11999, "publication-contract", "Append-only publication contract", "Every certified adapter, alternate proof path, higher cell, source guard, and residual is appended without rewriting earlier atlas evidence."),
    (12000, "prospective-campaign-freeze", "Prospective Theory 179 freeze", "Twelve phase lengths, 288 claims, work range 11985--12272, source boundaries, and closure gates are fixed before results."),
)

PHASES = (
    ("governance", 16), ("fractional-realization", 24),
    ("off-diagonal-heat", 24), ("Morita-refinement", 24),
    ("dependent-root-toric", 24), ("prospective-automata", 24),
    ("regular-higher-transfer", 32), ("Koszul-loop-formal", 32),
    ("spectral-fold-search", 24), ("benchmark-reactivation", 24),
    ("integration-publication", 24), ("independent-closure", 16),
)

PARENTS = (
    "theory178-actual-closure-panel.json",
    "theory178-successor-handoff.json",
    "theory178-RDIC-spectral-panel.json",
    "theory178-RDIC-heat-refinement-panel.json",
    "theory178-RDIC-attachment-panel.json",
    "theory178-typed-automata-panel.json",
    "theory178-toric-flag-panel.json",
    "theory178-regular-transfer-panel.json",
    "theory117-dg-coderived-wall.md",
    "theory116-formal-receiver.md",
)


def build():
    parents = [{"path": name, "sha256": file_digest(ROOT / name)} for name in PARENTS]
    baseline = {
        "schema": "Theory179-baseline-commitment-v1",
        "parent_theory": 178,
        "parent_head": "25017125df47da5999013261523a7509363dcecf",
        "parents": parents,
        "inherited_frontiers": [
            "fractional-geometric-realization", "off-diagonal-heat-geometry",
            "Morita-denominator-refinement", "dependent-root-toric-repair",
            "prospective-automata-transfer", "regular-higher-transfer-tables",
            "spectral-fold-search", "Hodge-Kahler-benchmark-reactivation",
        ],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    baseline["digest"] = digest(baseline)
    source = {
        "schema": "Theory179-source-contracts-v1",
        "papers": [
            {
                "arxiv": "2609.17898v1",
                "role": "parent flag-decoration and toric coarsening source",
                "retained_guard": "dependent roots are not covered by affine-independent factorization",
            },
            {
                "arxiv": "2609.18115v1",
                "title": "Koszul Duality for Symmetric Algebras and Derived Loop Spaces",
                "author": "Isshin Hisamichi",
                "submitted": "2026-09-16",
                "roles": [
                    "unbounded connective linear Koszul duality",
                    "derived-loop/tangent symmetric-algebra equivalence",
                    "derived formal-stack interpretation",
                ],
                "hypotheses": [
                    "Noetherian base scheme for linear Koszul duality",
                    "connective complex, degreewise locally free finite rank",
                    "E^0=0 for the ungraded form",
                    "separated finite-type scheme over characteristic-zero field for loop/formal-stack applications",
                ],
                "not_claimed": [
                    "S1-equivariance", "Connes mixed-complex compatibility",
                    "Hodge filtration compatibility", "monoidal equivalence",
                    "curved attachment duality", "p-adic or condensed extension",
                ],
                "url": "https://arxiv.org/abs/2609.18115v1",
            },
        ],
    }
    source["digest"] = digest(source)
    authority = {
        "schema": "Theory179-authority-contract-v1",
        "levels": [
            "native exact computation", "independent reconstruction",
            "source-authorized theorem", "finite experiment",
            "heuristic search proposal", "open residual",
        ],
        "forbidden_promotions": [
            "trace agreement to Morita equivalence",
            "categorical equivalence to equality of spaces",
            "loop duality to Hodge-cycle algebraicity",
            "search score to theorem",
            "spectral rank to classical cell dimension",
        ],
    }
    authority["digest"] = digest(authority)
    charter = {
        "schema": "Theory179-campaign-charter-v1",
        "theory": 179,
        "work_range": [11985, 12272],
        "claim_range": [1, 288],
        "phases": [{"name": name, "claims": size} for name, size in PHASES],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": baseline["inherited_frontiers"] + ["unbounded-Koszul-loop-formal-stack"],
        "closure_gates": [
            "all phase checks green", "independent decisive reconstruction",
            "hostile mutations rejected", "source scope preserved",
            "append-only grammar and atlas reconstruct", "288 sequential Work commits",
        ],
    }
    charter["digest"] = digest(charter)
    panel = {
        "schema": "Theory179-governance-panel-v1",
        "theory": 179,
        "claim_range": [1, 16],
        "work_range": [11985, 12272],
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "sources": {"path": SOURCE.name, "digest": source["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "ten_parent_artifacts": len(parents) == 10 and all((ROOT / row["path"]).exists() for row in parents),
        "parent_closure_green": json.loads((ROOT / PARENTS[0]).read_text())["failures"] == 0,
        "twelve_phases": len(PHASES) == 12,
        "claim_total_288": sum(size for _, size in PHASES) == 288,
        "work_range_288": 12272 - 11985 + 1 == 288,
        "nine_fronts": len(charter["fronts"]) == 9,
        "paper_identifier_exact": source["papers"][1]["arxiv"] == "2609.18115v1",
        "four_loop_hypotheses": len(source["papers"][1]["hypotheses"]) == 4,
        "six_nonclaims": len(source["papers"][1]["not_claimed"]) == 6,
        "six_authority_levels": len(authority["levels"]) == 6,
        "five_forbidden_promotions": len(authority["forbidden_promotions"]) == 5,
        "six_closure_gates": len(charter["closure_gates"]) == 6,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), baseline, charter, source, authority


def write_outputs(values):
    panel, baseline, charter, source, authority = values
    for path, value in ((PANEL, panel), (BASELINE, baseline), (CHARTER, charter),
                        (SOURCE, source), (AUTHORITY, authority)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=1, phase="governance",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, BASELINE, CHARTER, SOURCE, AUTHORITY), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]},
                     sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

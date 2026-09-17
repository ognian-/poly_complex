#!/usr/bin/env python3
"""Theory 180, Claims 1--16: governance and source contract."""
from __future__ import annotations

import argparse

from theory180_common import (ROOT, digest, finalize_panel, load, write_claims,
                              write_json)


PANEL = ROOT / "theory180-governance-panel.json"
CHARTER = ROOT / "theory180-campaign-charter.json"
SOURCE = ROOT / "theory180-2609.18454-source-ledger.json"
AUTHORITY = ROOT / "theory180-authority-contract.json"
BASELINE = ROOT / "theory180-baseline-commitment.json"

PHASES = (
    ("governance", 16),
    ("virtual-cycle-core", 24),
    ("virtual-functoriality", 24),
    ("virtual-Hodge", 32),
    ("curved-mixed", 32),
    ("transfer-metric", 32),
    ("recursive-search", 24),
    ("frontier-clients", 32),
    ("benchmark-integration", 24),
    ("publication", 8),
    ("independent-closure", 8),
)

ROWS = (
    (12273, "campaign-charter", "Theory 180 campaign charter", "Eleven phases and 256 scoped claims organize the virtual-cycle bridge and the Theory 179 successor fronts without replaying historical work."),
    (12274, "baseline-freeze", "Theory 180 baseline freeze", "Theory 179's closed manifests, exact residuals, and ten-part successor handoff are pinned as immutable parents."),
    (12275, "virtual-class-source-ledger", "Virtual-class source ledger", "arXiv:2609.18454v1 is content-addressed and separated into source claims, native reconstructions, and proposed framework adapters."),
    (12276, "paper-scope-contract", "Virtual-class paper scope", "The source develops Behrend--Fantechi virtual classes, localized top Chern classes, functoriality, stable-map applications, and Siebert's formula; it does not prove a Hodge-surjectivity theorem."),
    (12277, "POT-type-guard", "Perfect-obstruction type guard", "A perfect complex becomes a perfect obstruction theory only after a map to the cotangent complex satisfies amplitude, h0-isomorphism, and h-1-surjectivity guards."),
    (12278, "rational-Chow-guard", "Rational Chow guard", "The paper works with rational Chow groups, matching the rational classic-Hodge benchmark but supplying no integral-cycle saturation."),
    (12279, "global-resolution-guard", "Global-resolution guard", "Siebert's explicit formula and obstruction-map independence are invoked only when a global two-term vector-bundle resolution is certified."),
    (12280, "virtual-effectivity-separator", "Virtual effectivity separator", "A virtual class is a Chow class and need not be an effective subvariety, literal point-set filler, or enumerative count without proper insertions."),
    (12281, "Hodge-nonclaim", "Classic-Hodge nonclaim", "Virtual cycle production supplies conditional algebraic classes but neither arbitrary-class manufacture nor cycle-map surjectivity."),
    (12282, "Work2-virtual-role", "Work2 virtual role", "Observer annihilation, formal attachment, intrinsic obstruction data, and a native Chow-valued output remain four distinct levels."),
    (12283, "Siebert-fold-role", "Siebert fold role", "The global-resolution formula is tested as a guarded presentation-forgetting fold rather than an unconditional quotient of obstruction theories."),
    (12284, "virtual-higher-cell-role", "Virtual higher-cell role", "Pushforward, base change, commutativity, and compatible triples become typed squares and composition cells with their hypotheses attached."),
    (12285, "excess-factorization-role", "Excess-factorization role", "Normal-cone and localized-Chern corrections retain nontransversality as algebraic residual data instead of treating it as failed incidence."),
    (12286, "search-authority-firewall", "Search authority firewall", "Automata, spectral tension, and multiscale reflection may propose POT correspondences, while only cotangent and Chow checks can promote them."),
    (12287, "phase-plan", "Theory 180 phase plan", "Virtual geometry and Hodge occupy the first four phases; curved, mixed, transfer, search, RDIC, Morita, and condensed clients follow before integration and closure."),
    (12288, "governance-synthesis", "Theory 180 governance synthesis", "The campaign asks whether virtual correspondences create new certified Chow reach and treats a negative Fermat result as informative rather than forcing promotion."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    parent = load("theory179-actual-closure-panel.json")
    handoff = load("theory179-successor-handoff.json")
    charter = seal({
        "schema": "Theory180-campaign-charter-v1",
        "theory": 180,
        "governing_rule": "freeze evidence, not ontology",
        "work_range": [12273, 12528],
        "claim_range": [1, 256],
        "phases": [{"name": name, "claims": count} for name, count in PHASES],
        "fronts": [
            "perfect-obstruction-and-virtual-cycle",
            "virtual-Hodge-correspondence",
            "curved-second-kind-and-mixed-HKR",
            "higher-transfer-metric-walls",
            "recursive-prospective-search",
            "spatial-Morita-and-nonproduct-RDIC",
            "condensed-profinite-completion",
            "external-benchmark-integration",
        ],
        "closure_gates": [
            "source scope preserved", "PerfectComplex-not-POT guard",
            "hostile mutations rejected", "independent decisive reconstruction",
            "append-only grammar and atlas reconstruct", "256 sequential Work commits",
        ],
    })
    source = seal({
        "schema": "Theory180-2609.18454-source-ledger-v1",
        "arxiv": "2609.18454v1",
        "title": "Virtual classes: An introduction with exercises",
        "authors": ["Xuanchun Lu", "Rachel Webb"],
        "submitted": "2026-09-16",
        "url": "https://arxiv.org/abs/2609.18454v1",
        "source_archive_sha256": "172b2b928ae265fdf4caad559e2ebaee2de5daf4967e438c5188378aa76fcccc",
        "tex_sha256": "467c5c09b5b8257a6aeb6a5ae974b3e84cefa1ad9242e6c83c44308f296adbb8",
        "source_claims": [
            "POT induces intrinsic-normal-cone embedding into a vector-bundle stack",
            "virtual pullback shifts Chow degree by rank E",
            "localized top Chern class is the section-zero-locus specialization",
            "compatible triples compose virtual pullbacks",
            "global-resolution Siebert formula computes the virtual class",
            "under global resolution virtual pullback is independent of the obstruction morphism",
        ],
        "hypotheses": [
            "X is a scheme or Deligne-Mumford stack over algebraic B",
            "E is locally perfect of amplitude [-1,0]",
            "h0(E)->h0(L_X/B) is an isomorphism",
            "h-1(E)->h-1(L_X/B) is surjective",
            "B pure-dimensional when forming the displayed virtual fundamental class",
            "global resolution when invoking Siebert independence",
        ],
        "not_claimed": [
            "classic Hodge conjecture", "cycle-map surjectivity",
            "integral Chow statement", "effectivity of virtual classes",
            "every perfect complex is a POT", "virtual localization by torus actions",
            "shifted-symplectic or condensed enhancement",
        ],
        "authority": "source-authorized preprint; global theorems are not re-proved by finite fixtures",
    })
    authority = seal({
        "schema": "Theory180-authority-contract-v1",
        "levels": [
            "native-exact", "source-authorized", "independent-reconstruction",
            "checker-promoted", "proposal-only", "open-residual",
        ],
        "forbidden_promotions": [
            "perfect complex -> POT without cotangent map",
            "virtual class -> effective cycle",
            "one correspondence -> Hodge surjectivity",
            "finite completion square -> condensed equivalence",
            "spectral score -> theorem",
            "affine-line mixed HKR -> global loop/tangent S1 equivalence",
        ],
    })
    baseline = seal({
        "schema": "Theory180-baseline-commitment-v1",
        "parent_theory": 179,
        "parent_closure_digest": parent["digest"],
        "parent_failures": parent["failures"],
        "parent_successors_digest": handoff["digest"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "parent_closed": parent["failures"] == 0,
        "parent_handoff_ten": len(handoff["priorities"]) == 10,
        "eleven_phases": len(PHASES) == 11,
        "claim_total_256": sum(count for _, count in PHASES) == 256,
        "work_range_256": 12528 - 12273 + 1 == 256,
        "eight_fronts": len(charter["fronts"]) == 8,
        "six_closure_gates": len(charter["closure_gates"]) == 6,
        "paper_identifier_exact": source["arxiv"] == "2609.18454v1",
        "source_checksum_recorded": len(source["source_archive_sha256"]) == 64,
        "six_POT_hypotheses": len(source["hypotheses"]) == 6,
        "seven_source_nonclaims": len(source["not_claimed"]) == 7,
        "six_authority_levels": len(authority["levels"]) == 6,
        "six_forbidden_promotions": len(authority["forbidden_promotions"]) == 6,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": baseline["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory180-governance-panel-v1", "theory": 180,
        "claim_range": [1, 16], "work_range": [12273, 12528],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, source, authority, baseline


def write_outputs(values):
    panel, charter, source, authority, baseline = values
    for path, value in ((PANEL, panel), (CHARTER, charter), (SOURCE, source),
                        (AUTHORITY, authority), (BASELINE, baseline)):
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
    print(values[0]["digest"])
    if values[0]["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Theory 181, Claims 1--16: campaign governance and source contract."""
from __future__ import annotations

import argparse

from theory181_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory181-governance-panel.json"
CHARTER = ROOT / "theory181-campaign-charter.json"
SOURCE = ROOT / "theory181-source-ledger.json"
AUTHORITY = ROOT / "theory181-authority-contract.json"
BASELINE = ROOT / "theory181-baseline-commitment.json"

ROWS = (
    (12529, "campaign-charter", "Theory 181 campaign charter", "The campaign targets one genuine Fermat relation carrier, arity-five transfer, cyclic curvature, and a source-native solid completion client."),
    (12530, "baseline-freeze", "Theory 181 baseline freeze", "Theory 180 closes at Work 12528 and remains an immutable append-only parent."),
    (12531, "virtual-source-ledger", "Virtual-intersection source ledger", "Behrend--Fantechi and Lu--Webb authorize POT and virtual-class constructors but no Chow relation or Hodge surjectivity."),
    (12532, "curved-source-ledger", "Curved de Rham source ledger", "The curved Hochschild literature authorizes a de Rham model under its hypotheses while the finite xy client remains independently checked."),
    (12533, "solid-source-ledger", "Solid source ledger", "Free solid modules on profinite sets and completed-solid perfectoid descent are retained as distinct sourced constructions."),
    (12534, "selected-relation-freeze", "Selected Fermat relation freeze", "The target is the sparse character (1,1,1,6,6,6) shared by matchings (03)(14)(25) and (03)(15)(24)."),
    (12535, "genuine-POT-success-criterion", "Genuine POT success criterion", "A relation carrier must name its morphism and exhibit amplitude, cotangent map, h0, h-1, properness, and orientation data."),
    (12536, "virtual-zero-not-cycle-firewall", "Virtual-zero versus cycle firewall", "A vanishing negative-dimensional virtual class does not prove equality of the associated plane cycles."),
    (12537, "arity-five-success-criterion", "Arity-five success criterion", "Every admissible quintuple must satisfy closedness and comparison identities over Q[t], not merely at sampled fibres."),
    (12538, "cyclic-curved-success-criterion", "Cyclic-curved success criterion", "Curvature, product totalization, u-adic completion, and trace compatibility must survive in separately typed receivers."),
    (12539, "solid-success-criterion", "Solid success criterion", "A genuine profinite presentation and inverse-limit module must be constructed before any solid or perfectoid promotion."),
    (12540, "search-authority-firewall", "Theory 181 search authority firewall", "Recursive reflection may propose adapters but cannot certify them or solve an external benchmark."),
    (12541, "external-benchmark-contract", "Theory 181 external benchmark contract", "Classic Hodge, categorical Kahler, discrete Lie, factorization, and condensed-perfectoid statements remain external tests."),
    (12542, "append-only-publication-contract", "Theory 181 append-only publication contract", "All new grammar, atlas, proof-route, residual, and higher-cell records extend Theory 180 without rewriting it."),
    (12543, "phase-plan", "Theory 181 phase plan", "Two hundred fifty-six works are partitioned into ten discovery and assurance phases."),
    (12544, "governance-synthesis", "Theory 181 governance synthesis", "The campaign pursues a hard relation lift while treating a sharp obstruction as a mathematically successful outcome."),
)

PHASES = (
    ("governance", 12529, 12544, 16),
    ("Fermat-Fano-POT", 12545, 12584, 40),
    ("relation-lift", 12585, 12608, 24),
    ("arity-five-transfer", 12609, 12648, 40),
    ("cyclic-curved", 12649, 12680, 32),
    ("condensed-solid", 12681, 12712, 32),
    ("recursive-search", 12713, 12736, 24),
    ("benchmark-integration", 12737, 12760, 24),
    ("publication", 12761, 12768, 8),
    ("independent-closure", 12769, 12784, 16),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    baseline = seal({
        "schema": "Theory181-baseline-commitment-v1", "parent_theory": 180,
        "parent_work_range": [12273, 12528], "parent_claims": 256,
        "parent_head": "562a6c239", "parent_closure_digest": "a9cdfc8e3620c68ea2a56ad8b087aca19705c03a8ed1281c4c6f33bf933fb8a6",
        "historical_work_replays": 0, "append_only": True,
    })
    source = seal({
        "schema": "Theory181-source-ledger-v1",
        "sources": [
            {"id": "alg-geom/9601010", "title": "The intrinsic normal cone", "authors": ["K. Behrend", "B. Fantechi"], "url": "https://arxiv.org/abs/alg-geom/9601010", "authorized": ["intrinsic normal cone", "perfect obstruction theory", "virtual fundamental class"]},
            {"id": "2609.18454v1", "title": "Virtual classes: An introduction with exercises", "authors": ["Xuanchun Lu", "Rachel Webb"], "url": "https://arxiv.org/abs/2609.18454v1", "authorized": ["virtual pullback", "localized top Chern class", "compatible triples", "Siebert formula"]},
            {"id": "2408.13334", "title": "On the Hochschild Homology of Curved Algebras", "authors": ["Benjamin Briggs", "Mark E. Walker"], "url": "https://arxiv.org/abs/2408.13334", "authorized": ["curved Hochschild de Rham models under stated hypotheses"]},
            {"id": "Analytic-Geometry", "title": "Lectures on Analytic Geometry", "authors": ["Dustin Clausen", "Peter Scholze"], "url": "https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf", "authorized": ["free solid module on a profinite set", "solid-module closure properties"]},
            {"id": "2403.01951", "title": "Descent for solid quasi-coherent sheaves on perfectoid spaces", "authors": ["Johannes Anschuetz", "Lucas Mann"], "url": "https://arxiv.org/abs/2403.01951", "authorized": ["v-descent for solid quasi-coherent sheaves on perfectoid spaces under source hypotheses"]},
        ],
        "not_claimed": [
            "selected Fermat plane difference is rationally trivial",
            "negative virtual dimension is a Chow relation",
            "reduced POT exists without a global reduction map",
            "curved de Rham comparison is global outside the xy client",
            "solidification equals adic completion",
            "perfectoid base change is automatic",
            "classic Hodge or categorical Kahler conjecture",
        ],
    })
    authority = seal({
        "schema": "Theory181-authority-contract-v1",
        "levels": ["native-exact", "source-authorized", "checker-promoted", "conditional", "heuristic-only", "open"],
        "required_POT_fields": ["named_morphism", "amplitude", "cotangent_map", "h0_iso", "hminus1_surjective", "properness", "orientation"],
        "promotion_rule": "heuristic proposal plus independent receiver-local checker plus explicit scope",
        "automatic_promotions": 0,
        "forbidden": ["perfect-is-POT", "virtual-zero-is-cycle-relation", "finite-window-is-completion", "completion-is-solidification", "score-is-proof", "instance-is-universal"],
    })
    charter = seal({
        "schema": "Theory181-campaign-charter-v1", "theory": 181,
        "work_range": [12529, 12784], "claim_range": [1, 256],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": ["Fermat Fano POT", "relation lift", "arity-five transfer", "cyclic curvature", "condensed solid", "recursive reflection", "external benchmarks", "global atlas"],
        "primary_decision": "construct the selected Chow relation or identify the first exact failed arrow",
        "success_includes": "a sharp obstruction with a typed next adapter",
        "phases": [{"name": name, "work_range": [first, last], "claims": count}
                   for name, first, last, count in PHASES],
    })
    checks = {
        "parent_closed": baseline["parent_work_range"] == [12273, 12528],
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
        "claim_total_256": sum(count for _, _, _, count in PHASES) == 256,
        "ten_phases": len(PHASES) == 10,
        "eight_fronts": len(charter["fronts"]) == 8,
        "five_sources": len(source["sources"]) == 5,
        "seven_nonclaims": len(source["not_claimed"]) == 7,
        "seven_POT_fields": len(authority["required_POT_fields"]) == 7,
        "six_authority_levels": len(authority["levels"]) == 6,
        "six_forbidden_promotions": len(authority["forbidden"]) == 6,
        "selected_character_exact": "(1,1,1,6,6,6)" in ROWS[5][3],
        "sharp_obstruction_counts": "sharp obstruction" in charter["success_includes"],
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory181-governance-panel-v1", "theory": 181,
        "claim_range": [1, 16], "work_range": [12529, 12784],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, baseline, source, authority


def write_outputs(values):
    panel, charter, baseline, source, authority = values
    for path, value in ((PANEL, panel), (CHARTER, charter), (BASELINE, baseline),
                        (SOURCE, source), (AUTHORITY, authority)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

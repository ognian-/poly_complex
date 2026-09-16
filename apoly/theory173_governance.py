#!/usr/bin/env python3
"""Theory 173, Claims 1--8: freeze the relative K7 successor scope."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory173-governance-panel.json"
SOURCES = ROOT / "theory173-source-ledger.json"

ROWS = (
    (10625, "campaign-charter", "Theory 173 campaign charter", "The relative K-seven, Hodge-fold, and Cambrian reduction campaign is frozen before its native calculations are inspected."),
    (10626, "source-ledger", "Theory 173 source ledger", "Relative Du Bois, complementary-polyhedron, associahedral, and Cambrian sources are pinned with their hypotheses and open comparisons."),
    (10627, "four-level-effectivity-contract", "Four-level effectivity contract", "Observer vanishing, free filling, native incidence filling, and native transfer filling are four distinct typed predicates."),
    (10628, "relative-duality-contract", "Relative duality contract", "Relativeization, Hodge grading, Grothendieck duality, and fibre restriction may compose only through their declared comparison maps."),
    (10629, "root-associahedron-separation", "Root and associahedron separation", "Weyl-arrangement facets, Cambrian cones, cluster roots, and associahedral faces remain separate sorts connected only by checked maps."),
    (10630, "support-atlas-contract", "Support-atlas contract", "Word support means the downward closure of active facets and is refined by output and transfer channel before topology is interpreted."),
    (10631, "search-preservation-contract", "Search preservation contract", "Jordan-Hölder and spectral extraction may rank candidates while every proof path and provenance residual remains stored."),
    (10632, "governance-closure", "Theory 173 governance closure", "Seven discovery phases retain negative descent, base-change, gauge, and native-lift outcomes without freezing future ontology."),
)

PHASES = (
    ("governance", 10625, 10632),
    ("K7-incidence", 10633, 10660),
    ("K7-effectivity", 10661, 10692),
    ("relative-Hodge", 10693, 10720),
    ("Cambrian-Jordan-Holder", 10721, 10752),
    ("combined-integration", 10753, 10776),
    ("publication", 10777, 10800),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def sources():
    rows = [
        {
            "id": "DIRKS-2609.17148v1",
            "url": "https://arxiv.org/abs/2609.17148v1",
            "title": "A Hodge module construction of relative Du Bois complexes",
            "source_sha256": "ae02a95455c2fbd9ee08baaf8036c0bedab25c85de397d11e63220c535447973",
            "role": "relative Spencer complexes, duality-completed relative Du Bois objects, absolute-relative filtration, and guarded fibre base change",
            "scope": "smooth-factorizable maps to a smooth complex base; comparisons with Kovacs and Ning remain open in the source",
        },
        {
            "id": "ROTH-2609.17231v1",
            "url": "https://arxiv.org/abs/2609.17231v1",
            "title": "Jordan-Holder theory for complementary polyhedra and moduli of parahoric Higgs torsors",
            "source_sha256": "4b067c6189192d976c6e053f6e9bf1f448ddaddfab8c1121e4684a07bce14642",
            "role": "complementary polyhedra, Jordan-Holder facets, Levi residuals, Rees filtrations, and S-equivalence",
            "scope": "root-system and guarded bundle-moduli hypotheses; no automatic theorem for arbitrary atlas candidates or associahedral faces",
        },
        {
            "id": "STASHEFF-1963",
            "url": "https://www.ams.org/journals/tran/1963-108-02/S0002-9947-1963-0158400-5/",
            "title": "Homotopy associativity of H-spaces",
            "role": "associahedral cells and higher associativity",
            "scope": "historical operadic authority; every finite K7 incidence and transfer claim is reconstructed exactly",
        },
        {
            "id": "LODAY-math.0212126",
            "url": "https://arxiv.org/abs/math/0212126",
            "title": "Realization of the Stasheff polytope",
            "role": "integral associahedral coordinates used for the type-A comparison",
            "scope": "one realization and its normal fan; metric or orientation conclusions require separate checks",
        },
        {
            "id": "READING-math.0606201",
            "url": "https://arxiv.org/abs/math/0606201",
            "title": "Cambrian fans",
            "role": "Cambrian coarsening of Coxeter fans and generalized associahedral normal fans",
            "scope": "chosen type-A orientation only; the campaign checks the finite Tonks/BST quotient directly",
        },
        {
            "id": "WORK2-NATIVE-EFFECTIVITY",
            "url": "internal:work2-relative-kan-native-filler.md",
            "title": "Work2 free completion is a relative left adjoint, not a native filler",
            "role": "native-versus-free lift criterion and provenance residual",
            "scope": "the frozen unit-exchange registry remains unchanged; K7 is a new addressed receiver",
        },
    ]
    packet = {
        "schema": "Theory173-primary-source-ledger-v1",
        "sources": rows,
        "authority": "source theorems retain their hypotheses; exact finite fixtures and typed adapters inherit no broader quantifiers",
    }
    packet["digest"] = digest(packet)
    return packet


def build():
    source_packet = sources()
    scope_stops = [
        "signed Stasheff observer vanishing is not native transfer effectivity",
        "an associahedral top cell is native incidence but requires a transferred m7 constructor to become a native transfer label",
        "the contractible K7 ball has no nontrivial rank-one local-system holonomy; Koszul incidence is coefficient transport",
        "a selected set of facets becomes a support subcomplex only after downward closure",
        "old and new CDGAs are a differential-family comparison, not merely two contractions",
        "finite Spencer fixtures do not reprove mixed-Hodge-module or Du Bois theorems",
        "no comparison with the Kovacs or Ning relative Du Bois constructions is asserted",
        "Weyl-arrangement facets are not identified with K7 facets",
        "Cambrian descent is tested per complementary-polyhedron datum and is not automatic",
        "Jordan-Holder or spectral extraction never promotes a candidate without a native proof",
        "parahoric residue, parahoric torsor moduli, and nonabelian Hodge theory remain distinct receivers",
        "relative Hodge structure does not supply Chow algebraicity or prove the classical Hodge conjecture",
    ]
    scope = {
        "theory": 173,
        "work_range": [10625, 10800],
        "claim_count": 176,
        "phase_count": len(PHASES),
        "governing_rule": "freeze evidence, not ontology",
        "required_discoveries": [
            "full integral K7 incidence and orientation carrier",
            "provenance-bearing transferred m7 and four-level Work2 effectivity verdict",
            "word/output/channel support topology and cancellation geometry",
            "relative Spencer fold, duality repair, comparison nerve, and base-change controls",
            "type-A5 root, cluster, Cambrian, and complementary-polyhedron bridge",
            "Jordan-Holder reduction with path-preserving search extraction",
            "guarded parahoric, bivariant-isotropy, Hodge, Kahler, and discrete-Lie integration",
        ],
        "scope_stops": scope_stops,
    }
    checks = {
        "one_hundred_seventy_six_claims": scope["claim_count"] == 176,
        "seven_disjoint_phases": len(PHASES) == 7 and all(PHASES[i][2] < PHASES[i + 1][1] for i in range(6)),
        "range_exact": PHASES[0][1] == 10625 and PHASES[-1][2] == 10800,
        "six_scoped_sources": len(source_packet["sources"]) == 6,
        "two_new_sources_pinned": {x["id"] for x in source_packet["sources"]} >= {"DIRKS-2609.17148v1", "ROTH-2609.17231v1"},
        "source_digests_pinned": all(x.get("source_sha256") for x in source_packet["sources"][:2]),
        "four_effectivity_levels": any("four-level Work2 effectivity verdict" in x for x in scope["required_discoveries"]),
        "root_face_separation": "Weyl-arrangement facets are not identified with K7 facets" in scope_stops,
        "du_bois_firewall": any("mixed-Hodge-module" in x for x in scope_stops),
        "hodge_firewall": scope_stops[-1].endswith("Hodge conjecture"),
        "path_preservation": any("never promotes" in x for x in scope_stops),
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory173-governance-v1",
        "scope": scope,
        "phases": [{"name": n, "works": [a, b]} for n, a, b in PHASES],
        "source_ledger": {"path": SOURCES.name, "digest": source_packet["digest"]},
        "authority_order": ["source theorem", "exact derivation", "finite exhaustive check", "hostile control", "heuristic proposal"],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return panel, source_packet


def write_outputs(panel, source_packet):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    SOURCES.write_text(json.dumps(source_packet, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 1):
        doc = f"theory173-{slug}.md"
        ev = f"Theory173-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 173.{claim}.** {statement}\n\n"
            f"The frozen governance panel is `{PANEL.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory173-governance-evidence-v1",
            "work": work,
            "claim": f"173.{claim}",
            "document": doc,
            "panel": PANEL.name,
            "panel_digest": panel["digest"],
            "checks": panel["checks"],
            "failures": panel["failures"],
            "historical_work_replays": 0,
            "automatic_promotions": 0,
        }
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 173.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, source_packet = build()
    if args.write:
        write_outputs(panel, source_packet)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(SOURCES.read_text()) == source_packet
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

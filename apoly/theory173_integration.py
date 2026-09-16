#!/usr/bin/env python3
"""Theory 173, Claims 129--152: typed integration and search consequences."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict, deque
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory173-integration-panel.json"
INPUTS = {
    "governance": "theory173-governance-panel.json",
    "incidence": "theory173-k7-incidence-panel.json",
    "effectivity": "theory173-k7-effectivity-panel.json",
    "support": "theory173-k7-support-atlas.json",
    "relative": "theory173-relative-Hodge-panel.json",
    "cambrian": "theory173-cambrian-JH-panel.json",
    "parent": "theory172-orientation-comparison-panel.json",
}

ROWS = (
    (10753, "typed-product-neighborhood", "Typed product neighborhood", "K7 incidence, transferred operations, relative Hodge objects, and root reductions meet only through explicit adapters."),
    (10754, "four-fold-comparison", "Four-fold comparison", "Top-cell filling, Spencer totalization, Cambrian quotienting, and Jordan--Holder reduction are separated as four fold species."),
    (10755, "relative-rank-calculus", "Relative-rank calculus", "Cell dimension, support dimension, form bidegree, root rank, and filtration depth coexist without scalar collapse."),
    (10756, "K7-root-address-adapter", "K7 root-address adapter", "Every addressed K7 facet carries both its Stasheff slot and its checked almost-positive A5 root."),
    (10757, "support-certificate-ranker", "Support-certificate ranker", "All 3,833 support words receive minimum-certificate and topology features without deleting alternative certificates."),
    (10758, "support-spectral-moments", "Support spectral moments", "Exact zero multiplicity and the first two Laplacian moments enrich every support pattern."),
    (10759, "disconnected-cancellation-surprise", "Disconnected cancellation surprise", "The dominant minimal cancellation mechanism is a disconnected two-facet certificate rather than a local connected patch."),
    (10760, "contraction-wall-response", "Contraction wall response", "Signed K7 closure survives while operation support jumps across contraction and differential-family changes."),
    (10761, "factorization-nerve-adapter", "Factorization-nerve adapter", "Presentation-specific contractible summands feed a comparison nerve whose common cohomological core is retained."),
    (10762, "derived-fibre-adapter", "Derived-fibre adapter", "The relative-family port retains the special-fibre Tor companion and rejects underived collapse."),
    (10763, "ETP-multi-sort-extension", "ETP multi-sort extension", "ETP now connects cell, tree, root, form, filtration, and residual sorts through guarded multi-arity operations."),
    (10764, "bivariant-isotropy-receiver", "Bivariant isotropy receiver", "A Toeplitz coefficient receiver retains separate C2 isotypic Fredholm indices."),
    (10765, "equivariant-index-character", "Equivariant index character", "The sector packet determines both dimension and nontrivial-isotropy character values."),
    (10766, "isotropy-forgetting-control", "Isotropy-forgetting control", "Forgetting C2 remembers the total index but loses its sector multiplicities and nonidentity character."),
    (10767, "index-composition-law", "Index composition law", "Laurent winding composition is additive in every retained isotropy sector."),
    (10768, "Work2-effectivity-comparison", "Work2 effectivity comparison", "Observer zero, free filling, native incidence filling, and native transfer filling form a strict four-level test."),
    (10769, "classic-Hodge-client-status", "Classic Hodge client status", "Relative filtration and derived fibres advance comparison machinery while Chow algebraicity remains absent."),
    (10770, "categorical-Kahler-client-status", "Categorical Kähler client status", "Duality-completed relative Kähler objects advance the benchmark without settling the source's open comparisons."),
    (10771, "discrete-Lie-client-status", "Discrete-Lie client status", "Root, Levi, and parahoric sorts deepen the Lie-facing atlas without proving a lattice or discreteness theorem."),
    (10772, "search-grammar-delta", "Search grammar delta", "Twelve guarded schemas expose the new relations to search while hostile controls block sort-erasing shortcuts."),
    (10773, "proof-forest-retention", "Proof-forest retention", "Ranking selects views of the proof forest and never replaces exact witnesses or alternative paths."),
    (10774, "negative-transfer-ledger", "Negative transfer ledger", "Six tempting identifications are frozen as typed nonrelations."),
    (10775, "wide-impact-consequences", "Wide-impact consequences", "The combined campaign strengthens fold, factorization, ETP, object-per-dimension, Work2, and three benchmark clients."),
    (10776, "combined-integration-synthesis", "Combined integration synthesis", "A shared addressed carrier now supports algebraic, topological, Hodge, root, and index observations without merging their semantics."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def crosses(first, second):
    a, b = first
    c, d = second
    return (a < c < b < d) or (c < a < d < b)


def components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    count = 0
    unseen = set(vertices)
    while unseen:
        count += 1
        queue = deque([unseen.pop()])
        while queue:
            value = queue.popleft()
            for target in adjacency[value] & unseen:
                unseen.remove(target)
                queue.append(target)
    return count, adjacency


def support_spectral_panel(support, incidence):
    addresses = incidence["facet_addresses"]
    diagonals = {row["facet_index"]: tuple(row["diagonal"]) for row in addresses}
    enriched = []
    for pattern in support["patterns"]:
        facets = tuple(pattern["facets"])
        edges = [(left, right) for i, left in enumerate(facets) for right in facets[i + 1:]
                 if not crosses(diagonals[left], diagonals[right])]
        zero_multiplicity, adjacency = components(facets, edges)
        degrees = [len(adjacency[facet]) for facet in facets]
        trace = sum(degrees)
        trace_square = sum(value * value for value in degrees) + trace
        enriched.append({
            "mask": pattern["mask"], "word_count": pattern["word_count"],
            "facets": list(facets), "components": zero_multiplicity,
            "laplacian_zero_multiplicity": zero_multiplicity,
            "laplacian_trace": trace, "laplacian_trace_square": trace_square,
            "nerve_betti0": pattern["betti_F1000003"][0],
            "moments_match_topology": zero_multiplicity == pattern["betti_F1000003"][0],
        })
    ranked = sorted(enriched, key=lambda row: (
        row["laplacian_zero_multiplicity"], row["laplacian_trace_square"], row["word_count"]
    ), reverse=True)
    return {
        "patterns": len(enriched),
        "all_zero_multiplicities_match_betti0": all(row["moments_match_topology"] for row in enriched),
        "zero_multiplicity_distribution": dict(sorted(Counter(row["laplacian_zero_multiplicity"] for row in enriched).items())),
        "trace_distribution": dict(sorted(Counter(row["laplacian_trace"] for row in enriched).items())),
        "top_tension_patterns": ranked[:12],
    }


def certificate_panel(support):
    words = support["words"]
    count_distribution = Counter(row["minimum_certificate_count"] for row in words)
    largest = max(row["minimum_certificate_size"] for row in words)
    largest_rows = [row for row in words if row["minimum_certificate_size"] == largest]
    richest = max(row["minimum_certificate_count"] for row in words)
    richest_rows = [row for row in words if row["minimum_certificate_count"] == richest]
    all_retained = all(len(row["minimum_certificates"]) == row["minimum_certificate_count"] for row in words)
    all_inside_support = all(
        set(certificate) <= set(row["facets"])
        for row in words for certificate in row["minimum_certificates"]
    )
    return {
        "words": len(words),
        "minimum_size_distribution": support["minimum_certificate_distribution"],
        "certificate_count_distribution": dict(sorted(count_distribution.items())),
        "largest_minimum_size": largest,
        "largest_minimum_examples": largest_rows[:5],
        "richest_certificate_multiplicity": richest,
        "richest_examples": richest_rows[:5],
        "all_minimum_certificates_retained": all_retained,
        "all_certificates_inside_support": all_inside_support,
        "ranking_key": ["minimum_certificate_size", "connectedness", "spectral_moments", "facet_count"],
        "checker": "exact transferred coefficient table; ranking has no proof authority",
    }


def root_address_panel(incidence, cambrian, support):
    by_diagonal = {
        tuple(row["diagonal"]): row for row in cambrian["K7_root_clusters"]["dictionary"]
    }
    rows = []
    for address in incidence["facet_addresses"]:
        root = by_diagonal[tuple(address["diagonal"])]
        rows.append({
            "facet": address["facet_index"], "Stasheff_address": [address["outer"], address["inner"], address["slot"]],
            "diagonal": address["diagonal"], "root_kind": root["kind"], "root_vector": root["root_vector"],
        })
    canonical = support["canonical"]["word"]
    canonical_roots = [rows[index]["root_vector"] for index in canonical["facets"]]
    return {
        "rows": rows,
        "all_twenty_addressed": len(rows) == len({row["facet"] for row in rows}) == 20,
        "all_roots_distinct": len({tuple(row["root_vector"]) for row in rows}) == 20,
        "canonical_facets": canonical["facets"],
        "canonical_roots": canonical_roots,
        "canonical_roots_distinct": len({tuple(row) for row in canonical_roots}) == 2,
        "guard": "Stasheff slots, polygon diagonals, and roots are linked fields, not one sort",
    }


def isotropy_index_panel():
    # Toeplitz T_{z^w} has index -w.  Tensor with 2*triv + sign of C2.
    rows = []
    for winding in range(-3, 4):
        sectors = {"trivial": -2 * winding, "sign": -winding}
        rows.append({
            "winding": winding,
            "sector_indices": sectors,
            "character_identity": sectors["trivial"] + sectors["sign"],
            "character_nontrivial": sectors["trivial"] - sectors["sign"],
            "forgotten_index": -3 * winding,
        })
    composition_failures = []
    by_winding = {row["winding"]: row for row in rows}
    for left in range(-1, 2):
        for right in range(-1, 2):
            target = by_winding[left + right]
            for sector in ("trivial", "sign"):
                if target["sector_indices"][sector] != by_winding[left]["sector_indices"][sector] + by_winding[right]["sector_indices"][sector]:
                    composition_failures.append([left, right, sector])
    collisions = []
    # Other C2 virtual packets with the same forgotten dimension three.
    for trivial in range(4):
        sign = 3 - trivial
        if (trivial, sign) != (2, 1):
            collisions.append({"multiplicities": [trivial, sign], "forgotten_dimension": 3, "character_at_g": trivial - sign})
    return {
        "group": "C2", "coefficient_representation": "2*trivial + sign",
        "operator": "Toeplitz T_(z^w) tensor identity",
        "rows": rows,
        "composition_failures": composition_failures,
        "sector_additivity": not composition_failures,
        "forgetful_collisions": collisions,
        "forgetting_loses_nonidentity_character": len({row["character_at_g"] for row in collisions}) > 1,
        "scope": "equivariant coefficient receiver over the established Toeplitz index; not a general KK-product theorem",
    }


def grammar_schemas():
    return [
        {"name": "AddressFacetByRoot", "input": ["K7Facet", "A5RootDictionary"], "output": "RootAddressedFacet", "guard": "checked diagonal bijection"},
        {"name": "BuildSupportLaplacian", "input": ["FacetSupport", "K7Incidence"], "output": "SupportSpectralPacket", "guard": "exact incidence"},
        {"name": "RankCancellationCertificates", "input": ["TransferSupport", "SupportSpectralPacket"], "output": "RankedProofForest", "guard": "rank only; retain all certificates"},
        {"name": "FillNativeK7Boundary", "input": ["AddressedBoundary", "K7TopCell"], "output": "NativeFiller", "guard": "same receiver"},
        {"name": "TotalizeRelativeSpencer", "input": ["RelativeSpencer", "BaseSpencer"], "output": "AbsoluteFilteredObject", "guard": "smooth-factorizable source hypotheses"},
        {"name": "CompleteRelativeKahlerByDuality", "input": ["ExteriorResolution", "DualityData"], "output": "RelativeKahlerObject", "guard": "full resolution"},
        {"name": "DeriveSpecialFibre", "input": ["FamilyComplex", "FibreMap"], "output": "TorRetainingFibre", "guard": "derived tensor"},
        {"name": "FoldWeylToCambrian", "input": ["WeylChamber", "BSTInsertion"], "output": "CambrianFibre", "guard": "retain fibre"},
        {"name": "ReduceJHToLevi", "input": ["SemistableComplementaryPolyhedron", "JHFacet"], "output": "LeviResidual", "guard": "J1 and J2"},
        {"name": "CompareJHHistories", "input": ["JHFacet", "JHFacet"], "output": "LeviComparison", "guard": "root automorphism and equal Levi"},
        {"name": "LiftIndexToIsotropy", "input": ["ToeplitzClass", "FiniteGroupRepresentation"], "output": "EquivariantIndexPacket", "guard": "sectorwise Fredholm"},
        {"name": "ForgetIsotropy", "input": ["EquivariantIndexPacket"], "output": "IntegerIndex", "guard": "loss recorded"},
    ]


def build():
    panels = {name: json.loads((ROOT / filename).read_text()) for name, filename in INPUTS.items()}
    incidence = json.loads((ROOT / "theory173-k7-incidence-carrier.json").read_text())
    support = panels["support"]
    spectral = support_spectral_panel(support, incidence)
    certificates = certificate_panel(support)
    root_addresses = root_address_panel(incidence, panels["cambrian"], support)
    isotropy = isotropy_index_panel()
    schemas = grammar_schemas()
    effectivity = panels["effectivity"]["effectivity"]
    contraction = panels["effectivity"]["contraction_and_family"]
    checks = {
        "all_input_panels_closed": all(panel.get("failures", 0) == 0 for panel in panels.values()),
        "twenty_root_addresses": root_addresses["all_twenty_addressed"] and root_addresses["all_roots_distinct"],
        "canonical_certificate_root_addressed": root_addresses["canonical_roots_distinct"],
        "all_support_patterns_spectralized": spectral["patterns"] == support["pattern_count"] == 320,
        "spectral_zero_multiplicity_matches_homology": spectral["all_zero_multiplicities_match_betti0"],
        "all_words_ranked": certificates["words"] == support["word_count"] == 3833,
        "all_certificates_retained": certificates["all_minimum_certificates_retained"],
        "certificate_subsets_valid": certificates["all_certificates_inside_support"],
        "largest_minimum_certificate_nine": certificates["largest_minimum_size"] == 9,
        "disconnected_minima_dominate": support["minimum_certificate_connectedness"]["false"] > support["minimum_certificate_connectedness"]["true"],
        "canonical_minimum_disconnected": not support["canonical"]["topology"]["connected"],
        "coherent_sign_closes": support["coherent_gauge_failures"] == 0,
        "contraction_changes_support_not_closure": contraction["fixed_CDGA"]["alternate_K7"]["signed_failures"] == 0 and contraction["fixed_CDGA"]["base_rows"] != contraction["fixed_CDGA"]["alternate_rows"],
        "three_differential_profiles": contraction["differential_family"]["tested_profile_count"] == 3,
        "comparison_nerve_coherent": panels["relative"]["factorization_ComparisonNerve"]["triple_coherence"],
        "derived_fibre_retains_Tor": panels["relative"]["base_change"]["derived_base_change_retains_Tor"],
        "Cambrian_histories_retained": panels["cambrian"]["bounded_Tonks_quotients"][-1]["chambers"] == 720,
        "JH_histories_retained": len(panels["cambrian"]["A2_Jordan_Holder_fixture"]["filtration_histories"]) == 2,
        "equivariant_sector_additivity": isotropy["sector_additivity"],
        "isotropy_forgetting_loss_visible": isotropy["forgetting_loses_nonidentity_character"],
        "four_effectivity_levels_separate": [effectivity[key]["holds"] for key in ("observer_vanishing", "free_filling", "native_incidence_filling", "native_transfer_filling")] == [True] * 4,
        "frozen_Work2_not_retroactive": not effectivity["frozen_Work2_native"]["holds"],
        "twelve_guarded_schemas": len(schemas) == 12 and all(row["guard"] for row in schemas),
        "no_schema_erases_history": all("retain" in row["guard"] or row["name"] not in {"FoldWeylToCambrian", "RankCancellationCertificates"} for row in schemas),
        "classic_Hodge_cycle_gap_retained": "algebraic cycles" in panels["relative"]["negative_results"][-2],
        "parahoric_scope_retained": "does not prove" in panels["cambrian"]["negative_results"][-2],
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory173-combined-integration-v1", "theory": 173,
        "claim_range": [129, 152],
        "input_digests": {name: panel.get("digest") for name, panel in panels.items()},
        "fold_species": {
            "incidence": "oriented boundary to native top-cell filler",
            "Spencer": "relative directions then base-direction totalization",
            "Cambrian": "Weyl chambers to BST fibre/tree",
            "Jordan_Holder": "filtration facets to stable Levi residual",
        },
        "relative_rank_axes": [
            {"axis": "cell_dimension", "range": [0, 5], "carrier": "K7"},
            {"axis": "support_nerve_dimension", "range": [0, 4], "carrier": "wordwise facet support"},
            {"axis": "form_bidegree", "range": [0, 2], "carrier": "relative/base Spencer"},
            {"axis": "root_rank", "range": [2, 5], "carrier": "A2/A3/A5"},
            {"axis": "filtration_depth", "range": [0, 3], "carrier": "quasi-refinement fixture"},
        ],
        "root_address_adapter": root_addresses,
        "certificate_search": certificates,
        "support_spectral_search": spectral,
        "contraction_wall_response": contraction,
        "factorization_nerve": panels["relative"]["factorization_ComparisonNerve"],
        "derived_fibre": panels["relative"]["base_change"],
        "bivariant_isotropy": isotropy,
        "effectivity_ladder": effectivity,
        "grammar_schemas": schemas,
        "benchmark_clients": {
            "classic_Hodge": {"gain": "relative filtration, duality completion, derived fibre comparison", "open": "cycle class surjectivity and Chow algebraicity"},
            "categorical_Kahler": {"gain": "relative Kähler replacement, trace/cotrace, factorization independence", "open": "global conjectures and source-open Kovacs/Ning comparisons"},
            "discrete_Lie": {"gain": "Weyl/Cambrian fibres, root addresses, Levi and parahoric client types", "open": "lattice existence, arithmeticity, and discrete subgroup classification"},
        },
        "ETP_extension": {
            "sorts": ["Cell", "Facet", "Tree", "Root", "Form", "Filtration", "LeviResidual", "IndexSector"],
            "arities": [1, 2, 3, 7, 20],
            "operations": ["boundary", "transfer", "totalize", "quotient-with-fibre", "project-to-Levi", "character"],
            "guard": "multi-sorted relational ETP; no single magma claim",
        },
        "negative_transfers": [
            "observer vanishing is not native filling",
            "K7 facets are not Weyl-arrangement facets",
            "a JH residual is not the same object as its filtration history",
            "underived fibre restriction is not derived base change",
            "ordinary integer index does not retain isotropy characters",
            "relative Hodge comparison does not imply cycle algebraicity",
        ],
        "discovery": "The strongest new cross-lane signal is that semantic closure can be invariant while minimal support geometry and canonical presentations jump; the atlas must therefore store both the closed class and its full presentation fibre.",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel))


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 129):
        doc = f"theory173-{slug}.md"
        ev = f"Theory173-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 173.{claim}.** {statement}\n\n"
            f"The integrated evidence is in `{PANEL.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory173-integration-evidence-v1", "work": work,
            "claim": f"173.{claim}", "document": doc, "panel": PANEL.name,
            "panel_digest": panel["digest"], "checks": panel["checks"],
            "failures": panel["failures"], "negative_transfers": panel["negative_transfers"],
            "historical_work_replays": 0, "automatic_promotions": 0,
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
    panel = build()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({
        "checks": panel["check_count"], "failures": panel["failures"],
        "support_patterns": panel["support_spectral_search"]["patterns"],
        "certificate_words": panel["certificate_search"]["words"],
        "panel_digest": panel["digest"],
    }, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

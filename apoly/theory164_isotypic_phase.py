#!/usr/bin/env python3
"""Colour-isotypic kernel phase, Works 9293--9316."""
from __future__ import annotations

import argparse
import json

from theory163_mobius import equitable_quotient, exponent_chart
from theory164_common import ROOT, emit, materialize, phase_common, serial
from theory164_isotypic import (
    isotypic_hodge_traces, isotypic_kernel_chart, isotypic_kernel_data,
    s2xs2_data, s3_data,
)


ROWS = [
    ("colour-group-action", "Colour permutation action", "The product of symmetric groups on equal-colour occurrences acts simplicially on every source chain group while fixing the exponent-grid target."),
    ("orbit-map-equivariance", "Orbit-map equivariance", "The occurrence orbit map is equivariant for the trivial target action, so its degreewise kernel is a rational colour-group representation."),
    ("kernel-subcomplex", "Isotypic kernel subcomplex", "Equivariance of the simplicial boundary makes ker pi_* a group-stable subcomplex rather than only a collection of kernel dimensions."),
    ("fixed-flag-character", "Fixed-flag character formula", "The source permutation character equals the number of flags fixed by each colour permutation; subtracting the trivial target character gives the kernel character."),
    ("central-idempotents", "Rational central idempotents", "Character-weighted group averages give exact orthogonal projectors whose sum is the identity over Q."),
    ("kernel-bases", "Exact projected kernel bases", "Rational column reduction intersects each central-projector image with ker pi_* and supplies explicit bases without choosing an ontology for the representations."),
    ("S3-degree-zero", "S3 degree-zero kernel decomposition", "For one colour of multiplicity three, K_0 is two copies of the standard S3 representation and contains no trivial or sign summand."),
    ("S3-degree-one", "S3 degree-one kernel decomposition", "For one colour of multiplicity three, K_1 is the sign line plus two copies of the standard representation."),
    ("standard-beyond-determinant", "Standard isotype beyond determinant", "The four-dimensional standard-isotypic part is a genuine kernel component beyond the determinant line."),
    ("standard-acyclic-pair", "Acyclic standard kernel pair", "The kernel boundary is an isomorphism on the two standard copies, so their retained chain information is acyclic rather than new homology."),
    ("determinant-homology", "Determinant homology line", "The sign representation survives as the unique rational kernel homology class in the S3 fixture."),
    ("S3-kernel-synthesis", "S3 isotypic kernel synthesis", "The S3 kernel separates homological determinant information from contractible standard information that the quotient discards."),
    ("S2xS2-character-table", "S2 times S2 colour characters", "The two-colour multiplicity-(2,2) action splits into four rational one-dimensional characters indexed by independent colour signs."),
    ("bicolour-projectors", "Bicolour central projectors", "All four product-sign projectors are exact, orthogonal, complete, boundary-compatible, and orbit-kernel compatible."),
    ("bicolour-degree-decomposition", "Bicolour degreewise decomposition", "The full degreewise dimensions and boundary ranks of every product-sign kernel component are computed exactly."),
    ("bicolour-acyclic-components", "Bicolour acyclic isotypes", "Every non-top product-sign contribution outside the determinant homology is paired by exact kernel boundaries."),
    ("bicolour-determinant", "Bicolour determinant class", "The product sign chi11 is the unique top homology class, agreeing with the restricted orientation determinant."),
    ("orientation-character", "Orientation-character comparison", "The independently computed top kernel homology transforms by the same product sign as the alternating occurrence orientation."),
    ("isotypic-operator-chart", "Native isotypic OperatorChart", "Projected rational kernel bases and their exact boundary coordinates form a verified signed OperatorChart with one declared block per actual isotype."),
    ("isotypic-Hodge-traces", "Isotypic Hodge traces", "Central-projector traces split the source Hodge operator by rational isotype and distinguish acyclic standard energy from determinant harmonicity."),
    ("invariant-quotient-sector", "Invariant quotient sector", "The exponent quotient occupies the trivial colour sector; its weighted spectrum and the nontrivial kernel blocks are complementary receivers, not interchangeable invariants."),
    ("twelve-eighteen-isotypic-collision", "Twelve--eighteen isotypic collision", "The abstract S2 kernel representation is unchanged when the repeated exponent moves between prime addresses, so isotypic data alone does not distinguish twelve from eighteen."),
    ("prime-weighted-complement", "Prime-weighted quotient complement", "Prime-weighted quotient traces distinguish the twelve--eighteen pair precisely where the unaddressed kernel representation collides."),
    ("isotypic-kernel-synthesis", "Theory 164 isotypic-kernel synthesis", "The occurrence quotient loses a homological determinant line, acyclic nontrivial isotypes, and prime placement in different ways; representation and weighted quotient lenses are jointly necessary."),
]
ENTRIES = {9293+i: (f"theory164-{slug}.md", title, body)
           for i,(slug,title,body) in enumerate(ROWS)}
SLUGS = {9293+i: f"Theory164-{slug}" for i,(slug,_title,_body) in enumerate(ROWS)}
PANEL = ROOT / "theory164-isotypic-kernel-panel.json"


def _compact(data):
    return {
        "exponents": data["exponents"],
        "dimensions": {str(degree): {
            irrep: dict(values) for irrep, values in blocks.items()
        } for degree, blocks in data["rows"].items()},
        "equivariant": data["equivariant"],
        "boundary_commutes": data["boundary_commutes"],
        "projector_laws": data["projector_laws"],
    }


def compute():
    s3_group, s3_irreps = s3_data()
    b_group, b_irreps = s2xs2_data()
    s3 = isotypic_kernel_data((3,), s3_group, s3_irreps)
    bicolour = isotypic_kernel_data((2,2), b_group, b_irreps)
    s3_chart = isotypic_kernel_chart("S3-occurrence-kernel", s3)
    b_chart = isotypic_kernel_chart("S2xS2-occurrence-kernel", bicolour)
    s3_traces = isotypic_hodge_traces(s3)
    b_traces = isotypic_hodge_traces(bicolour)

    twelve = equitable_quotient(exponent_chart(12)[1])
    eighteen = equitable_quotient(exponent_chart(18)[1])
    twelve_w = equitable_quotient(exponent_chart(12)[1], exponent_chart(12)[0])
    eighteen_w = equitable_quotient(exponent_chart(18)[1], exponent_chart(18)[0])

    s3_rows = s3["rows"]
    b_rows = bicolour["rows"]
    standard_boundary_iso = (
        s3_rows[1]["standard"]["kernel_dimension"] == 4
        and s3_rows[1]["standard"]["outgoing_rank"] == 4
        and s3_rows[0]["standard"]["kernel_dimension"] == 4)
    s3_homology = {irrep: sum(s3_rows[d][irrep]["homology_dimension"] for d in s3_rows)
                   for irrep in ("trivial","sign","standard")}
    b_homology = {irrep: sum(b_rows[d][irrep]["homology_dimension"] for d in b_rows)
                  for irrep in ("chi00","chi01","chi10","chi11")}
    panel = {
        "scope": {"theory":164,"works":[9293,9316],"phase":"isotypic-kernel"},
        "S3": {
            **_compact(s3), "homology": s3_homology,
            "standard_boundary_isomorphism": standard_boundary_iso,
            "hodge_traces": s3_traces,
            "chart": {"cells": len(s3_chart.cells),
                      "boundary_square_failures": list(s3_chart.boundary_square_failures()),
                      "authority": s3_chart.operator_authority()},
        },
        "S2xS2": {
            **_compact(bicolour), "homology": b_homology,
            "hodge_traces": b_traces,
            "chart": {"cells": len(b_chart.cells),
                      "boundary_square_failures": list(b_chart.boundary_square_failures()),
                      "authority": b_chart.operator_authority()},
        },
        "quotient_comparison": {
            "twelve_eighteen_same_unweighted": twelve["laplacian_power_traces"] == eighteen["laplacian_power_traces"],
            "twelve_eighteen_prime_weighted_separate": twelve_w["laplacian_power_traces"] != eighteen_w["laplacian_power_traces"],
            "same_abstract_repeated_colour_group": "S2",
            "kernel_isotype_alone_recovers_prime_address": False,
            "interpretation": "nontrivial isotypes retain label-loss; weighted invariant sector retains prime placement",
        },
        "coefficient_guard": {
            "proved_over": "Q",
            "central_idempotent_denominators": [2,3],
            "modular_semisimplicity_claimed": False,
        },
        "basis_guard": {
            "projectors_canonical_after_group_chart": True,
            "column_bases_canonical": False,
            "decomposition_dimensions_basis_independent": True,
        },
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    return panel


def checks(work, panel):
    s3, b = panel["S3"], panel["S2xS2"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "S3_equivariant": s3["equivariant"] and s3["boundary_commutes"],
        "S3_projectors": s3["projector_laws"],
        "S3_degree0_two_standard": s3["dimensions"]["0"]["standard"]["multiplicity"] == 2
        and s3["dimensions"]["0"]["standard"]["kernel_dimension"] == 4,
        "S3_degree1_sign_plus_standard": s3["dimensions"]["1"]["sign"]["kernel_dimension"] == 1
        and s3["dimensions"]["1"]["standard"]["kernel_dimension"] == 4,
        "S3_standard_acyclic": s3["standard_boundary_isomorphism"] and s3["homology"]["standard"] == 0,
        "S3_sign_homology": s3["homology"] == {"trivial":0,"sign":1,"standard":0},
        "S3_chart_exact": not s3["chart"]["boundary_square_failures"],
        "bicolour_equivariant": b["equivariant"] and b["boundary_commutes"],
        "bicolour_projectors": b["projector_laws"],
        "bicolour_determinant_homology": b["homology"] == {"chi00":0,"chi01":0,"chi10":0,"chi11":1},
        "bicolour_chart_exact": not b["chart"]["boundary_square_failures"],
        "quotient_complement": panel["quotient_comparison"]["twelve_eighteen_same_unweighted"]
        and panel["quotient_comparison"]["twelve_eighteen_prime_weighted_separate"],
        "coefficient_guard": not panel["coefficient_guard"]["modular_semisimplicity_claimed"],
        "basis_guard": not panel["basis_guard"]["column_bases_canonical"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }


def run(work: int, write=False):
    if work not in ENTRIES: raise ValueError(work)
    if write: materialize(work, ENTRIES, SLUGS)
    # The panel is phase-invariant.  Reuse the already frozen exact artifact
    # for later claim receipts; the test suite always calls compute() afresh.
    panel = json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
    if write: PANEL.write_text(json.dumps(serial(panel),sort_keys=True,indent=2)+"\n")
    body={"claim":work-9260,"document":ENTRIES[work][0],"panel":panel,
          "source_files":[ENTRIES[work][0],PANEL.name]}
    return emit(work,SLUGS[work],body,checks(work,panel),write=write)


def main():
    parser=argparse.ArgumentParser(); parser.add_argument("work",type=int,choices=sorted(ENTRIES)); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); print(json.dumps(serial(run(args.work,args.write)),sort_keys=True,indent=2))


if __name__=="__main__": main()

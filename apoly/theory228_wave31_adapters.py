#!/usr/bin/env python3
"""Guarded Wave31 adapter cluster and finite exact pilots."""
from __future__ import annotations

import argparse
import itertools
import json

from theory228_common import ROOT, finalize_panel, seal, tree_digest, write_json


SOURCES = {
    "noncommutative_hodge": "../poly-assist/sources/arxiv/2609.03784v1/source",
    "parahoric_motives": "../poly-assist/sources/arxiv/2609.05123v1/source",
    "microlocal_ss": "../poly-assist/sources/arxiv/2609.06625v2/source",
    "perfectoid_sen": "../poly-assist/sources/arxiv/2609.08287v1/source",
    "newton_trace": "../poly-assist/sources/arxiv/2609.18665v1/source",
    "g2_hii": "../poly-assist/sources/arxiv/2609.19430v1/source",
    "g2_endoscopy": "../poly-assist/sources/arxiv/2609.19439v1/source",
    "schober_radon": "../poly-assist/sources/arxiv/2609.19692v1/source",
    "weighted_blowdown": "../poly-assist/sources/arxiv/2609.04023v1/source",
}


def determinant_mod(matrix, q):
    a = [[x % q for x in row] for row in matrix]
    det = 1
    for column in range(len(a)):
        pivot = next((i for i in range(column, len(a)) if a[i][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            a[pivot], a[column] = a[column], a[pivot]
            det = -det
        value = a[column][column] % q
        det = det * value % q
        inverse = pow(value, -1, q)
        for i in range(column + 1, len(a)):
            scale = a[i][column] * inverse % q
            for j in range(column, len(a)):
                a[i][j] = (a[i][j] - scale * a[column][j]) % q
    return det % q


def line_to_orthogonal_matrix(vector, q):
    # Columns e_i-(v_i/v_last)e_last span the orthogonal hyperplane.
    n = len(vector); inv = pow(vector[-1], -1, q)
    return [[(1 if row == col else 0) if row < n - 1
             else (-vector[col] * inv) % q
             for col in range(n - 1)] for row in range(n)]


def cyclic_minors_nonzero(matrix, q):
    n, m = len(matrix), len(matrix[0])
    return all(determinant_mod([matrix[(start + k) % n] for k in range(m)], q)
               for start in range(n))


def positroid_duality_pilot(n, q=3):
    lines = [(1,) + tail for tail in itertools.product(range(1, q), repeat=n - 1)]
    images = [line_to_orthogonal_matrix(vector, q) for vector in lines]
    encoded = {tuple(tuple(row) for row in matrix) for matrix in images}
    return {
        "field": f"F_{q}", "n": n, "source_grassmannian": f"Pi(1,{n})",
        "target_grassmannian": f"Pi({n-1},{n})",
        "source_count": len(lines), "target_count": len(encoded),
        "expected_count": (q - 1) ** (n - 1),
        "all_source_coordinates_nonzero": all(all(x for x in vector) for vector in lines),
        "all_target_cyclic_minors_nonzero": all(cyclic_minors_nonzero(matrix, q) for matrix in images),
        "orthogonal_complement_injective": len(encoded) == len(lines),
    }


def newton_breakpoint_pilot():
    # The reader-extracted unitary criterion is a finite arithmetic check.
    positive = {"N": 8, "lambda": "1/8", "proper_k": list(range(1, 4))}
    positive["half_integral_breakpoints"] = [k for k in positive["proper_k"]
                                              if (2 * k) % 8 == 0]
    hostile = {"N": 8, "lambda": "1/4", "proper_k": list(range(1, 4))}
    hostile["half_integral_breakpoints"] = [k for k in hostile["proper_k"]
                                             if (2 * k) % 4 == 0]
    return {"source_case_r_s": [3, 5], "positive": positive,
            "hostile_case_r_s": [2, 6], "hostile": hostile}


def build(write=False):
    pins = {}
    for name, path in SOURCES.items():
        digest, count = tree_digest(path)
        pins[name] = {"read_only_path": path, "source_tree_sha256": digest,
                      "source_file_count": count}
    schober = [positroid_duality_pilot(3), positroid_duality_pilot(4)]
    newton = newton_breakpoint_pilot()
    sp4_order = 3 ** 4 * (3 ** 2 - 1) * (3 ** 4 - 1)
    hodge_fixture = {"m": 2, "d": 8, "primitive_rank": (8 - 1) ** (2 + 1),
                     "full_middle_hodge_rank": (8 - 1) ** 3 + 1}
    result = seal({
        "schema": "Theory228-Wave31-guarded-adapters-v1", "source_pins": pins,
        "schober_cut_adapter": {
            "source_theorems": [
                "localized schobers are recovered as the stabilization limit of symplectic suspension on prelocalized schobers",
                "for 0<m<n, companion-product packets P(m,n) and P(n-m,n) are naturally bijective via open positroid loci and orthogonal complement",
                "Radon invariance for y^m=x^n is proved at object level, with choice-independence still open"],
            "finite_exact_pilots": schober,
            "relation_to_cut_completion": "cuts and cyclic mutation provide the missing basepoint-aware transport shape, while stabilization records the data erased by the prelocalized quotient",
            "guards": ["set bijection, object-class bijection, category equivalence, and 2-category equivalence are distinct",
                       "0<m<n", "cyclic order and product-I condition retained",
                       "general schober Radon equivalence remains conjectural"],
            "residuals": ["SuspensionStabilizationResidual", "AutoequivalenceLossResidual",
                          "CategorificationLiftDebt", "ChoiceIndependenceDebt"],
        },
        "w33_parahoric_adapter": {
            "finite_exact": {"Sp4_F3_order": sp4_order, "points": 40, "lagrangians": 40,
                             "incidences": 160, "apartments": 1620},
            "identification": "Theory227 W(3,3) is the spherical building of Sp4(F3), the residue/link at a hyperspecial vertex for the rank-two p-adic building",
            "source_route": "the parahoric-motive theorem canonically and convolution-monoidally compares constructible Z[1/p]-linear motives on equal- and mixed-characteristic parahoric Hecke stacks for quasi-split tamely ramified groups",
            "missing": ["register the finite-link inclusion into an affine building",
                        "lift the order-32 normalizer extension through the Hecke category",
                        "construct a Satake-to-boundary/trace map", "supply measurable globalization"],
            "residual": "ParahoricLinkGlobalizationDebt",
        },
        "higher_codimension_hodge_adapter": {
            "fixture": hodge_fixture,
            "source_theorem": "for the source's separated-variable hypersurface family, rank-one graded matrix factorizations generate a primitive rational Hodge lattice of rank (d-1)^(m+1), proving the stated rational noncommutative and classical Hodge results",
            "gain": "named higher-codimension non-divisor primitive family and explicit rank fingerprint",
            "missing": "an executable same-object classical Chow cycle producer for arbitrary benchmark inputs",
            "authority": "rank arithmetic exact; family theorem source-scoped",
        },
        "newton_trace_adapter": {
            "source_theorem": "for the paper's abelian-type Shimura hypotheses and sufficiently large Frobenius power, the compactly-supported Newton-stratum Lefschetz number is a sum of elliptic stable geometric distributions with a p-adic stratum cutoff",
            "finite_breakpoint_pilot": newton,
            "guards": ["individual Newton stratum is not the ambient Shimura variety",
                       "geometric stable side is not yet a spectral automorphic formula",
                       "sufficiently-large Frobenius power and all endoscopic normalizations retained"],
            "residuals": ["NewtonEndoscopyContributionResidual", "SpectralPassageDebt"],
        },
        "g2_dependency_adapter": {
            "route": ["TemperedG2Packet", "CanonicalTrialityExtension",
                      "EndoscopicCharacterIdentity", "HIIFormalDegree"],
            "scope": "paired source-dependency DAG: the local endoscopic identity supplies a premise used by the HII result; it is not a numerical formal-degree computation here",
            "guards": ["nonarchimedean characteristic-zero local field", "tempered Gan-Savin packet",
                       "component-group weights and transfer normalization retained",
                       "local result separated from global weighted-fundamental-lemma assumptions"],
            "residuals": ["PacketWeightResidual", "FormalDegreeNormalizationResidual",
                          "UndischargedWeightedFundamentalLemma"],
        },
        "microlocal_and_blowdown_adapters": {
            "singular_support": "under the source's smooth/perfect-field/ell-ne-p guards, microlocal and Beilinson singular supports agree; characteristic cycles agree after closure in pure dimension",
            "weighted_blowdown": "under the source's smooth-DM, proper-contraction, Cartier-exceptional, center, and complement-isomorphism guards, representability selects ordinary blowup while the surface case can recognize regular weighted blowup",
            "hostile_guards": ["do not erase coefficient characteristic or smoothness",
                               "do not infer ordinary blowup from a bare contraction",
                               "do not erase stacky weights or identify reduced and scheme-theoretic exceptional fibres"],
        },
        "typed_nonidentifications": [
            "G2 endoscopy is not the discrete-Lie measurable-boundary benchmark",
            "formal degree is not RDIC trace rank", "stable geometric trace is not spectral realization",
            "etale characteristic-cycle equality is not a classical complex Hodge cycle producer",
            "matroid condensation is not condensed mathematics"],
        "automatic_promotions": 0,
    })
    checks = {
        "nine_source_trees": len(pins) == 9,
        "all_sources_nonempty": all(row["source_file_count"] > 0 for row in pins.values()),
        "two_positroid_controls": len(schober) == 2,
        "positroid_counts_4_and_8": [row["source_count"] for row in schober] == [4, 8],
        "orthogonal_duality_exact": all(row["source_count"] == row["target_count"] == row["expected_count"]
                                        and row["all_target_cyclic_minors_nonzero"]
                                        and row["orthogonal_complement_injective"] for row in schober),
        "sp4_order_matches_theory227": sp4_order == 51840,
        "primitive_fixture_rank_343": hodge_fixture["primitive_rank"] == 343,
        "newton_positive_has_no_breakpoint": not newton["positive"]["half_integral_breakpoints"],
        "newton_hostile_has_breakpoint": newton["hostile"]["half_integral_breakpoints"] == [2],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-Wave31-adapter-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-wave31-adapters.json", result)
        write_json(ROOT / "theory228-wave31-adapters-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["source_pins"]),
                      "positroid_counts": [x["source_count"] for x in result["schober_cut_adapter"]["finite_exact_pilots"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

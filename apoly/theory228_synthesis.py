#!/usr/bin/env python3
"""Guarded mathematical synthesis and successor ranking for Theory228."""
from __future__ import annotations

import argparse
import json

from theory228_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PARENTS = (
    "theory228-governance.json", "theory228-cyclic-source.json",
    "theory228-cyclic-planar.json", "theory228-corpus-exact.json",
    "theory228-observer-relative.json", "theory228-hodge-karoubi.json",
    "theory228-wave31-adapters.json", "theory228-search.json",
    "theory228-halo.json", "theory228-adjudication.json",
    "theory228-lean-build-receipt.json", "theory228-review.json",
)


def build(write=False):
    parents = {path: load(path)["digest"] for path in PARENTS}
    observer = load("theory228-observer-relative.json")
    cyclic = load("theory228-cyclic-planar.json")
    source = load("theory228-cyclic-source.json")
    review = load("theory228-review.json")
    adjudication = load("theory228-adjudication.json")
    halo = load("theory228-halo.json")
    result = seal({
        "schema": "Theory228-guarded-synthesis-v1", "theory": 228,
        "parents": parents, "governing_rule": "freeze evidence, not ontology",
        "aggregate_theorem": {
            "name": "Observer-relative fold and source-receiver separation theorem",
            "statement": "For a surjective typed quotient Q, an observer descends exactly when it is constant on every Q-fibre, and a single counterobserver varying on a kernel pair proves that Q is not sufficient for that observer. In Theory228 this kernel-checked principle organizes a source-scoped positive family theorem (matroid condensation for valuative observers) and exact or source-scoped negative clients (cusp/Sen, DB/Abel-Jacobi, addressed cyclic cuts, schober stabilization, and stacky blowdown). Separately, the exact 48-dimensional C24-induced A2 source realizes star and a nonlinear source moment, but address-faithful comparison with the frozen receiver retains endpoint kernel lower bounds 18 and 20; it therefore does not solve the categorical-Kahler target problem.",
            "authority": "generic quotient core kernel-checked; finite pilots exact; geometric family applications source-scoped; source-to-target conclusion exact and negative within the bounded carriers",
        },
        "discovery_summary": [
            "Corpus intake became a reusable observatory rather than a bibliography: source trees, versions, claims, guards, falsifiers, and atlas admission are separate stages.",
            "Losslessness is observer-relative. Matroid condensation is a positive sufficient statistic for all declared valuative/covaluative observers, while five counterobserver families show why no untyped global losslessness claim is sound.",
            "The cusp normalization u=t^2,v=t^3 has cotangent image (t)dt and one-dimensional truncated cokernel, making perfectoidness-versus-Sen-surjectivity an exact hostile control.",
            "The relative cyclic Karoubi projector and Green inverse were verified exactly for orbit lengths 2 through 8; they expose a plausible harmonic receiver for DB square-zero data without inventing the missing comparison map.",
            "Cyclic closure of the frozen planar carrier adds 15,738 cut addresses and yields 6,190 addressed C4 orbits; 34,792 literal transports fail by basepoint/incidence, so cyclic trace data is additional structure.",
            "Schober stabilization and open-positroid orthogonal complement explain what such additional cyclic structure may look like; F3 pilots have exact dual counts 4 and 8, but categorification and choice-independence remain open.",
            "W(3,3) is now registered as the 40-point/40-Lagrangian spherical Sp4(F3) residue at a hyperspecial rank-two p-adic vertex, opening a guarded parahoric-motive route without pretending it supplies measurable globalization.",
            "Wave31 supplies a named higher-codimension rank-343 primitive matrix-factorization Hodge family, an individual-Newton-stratum stable geometric trace packet, and a guarded G2 endoscopy-to-HII dependency route.",
            "The bounded recursive search retained 16 typed constructions, recovered three masked routes, and exposed the decisive missing sorts DBToRelativeCyclicComparison, NormalizerHeckeLift, SatakeTraceMap, and ClassicalChowCycleProducer.",
            "Manual adjudication admitted 11 scoped atlas addresses, retained five conditional or blocked routes, rejected five false identifications, and left all 15 standing benchmark obligations open.",
        ],
        "cross_lineage_consequences": {
            "fold": "fold residuals are now indexed by observers rather than called globally lossless or lossy",
            "Work2": "observer vanishing, formal extension, and native realization remain separated in DB, cyclic, schober, and parahoric clients",
            "object_per_dimension": "cuts, cyclic orbit components, harmonic projectors, extension classes, and residuals occupy distinct typed ranks",
            "factorization_EML_FoxH": "the beta gamma-factor correction supplies a source-scoped filtered convolution macrocell without enlarging finite EML syntax",
            "poly_tropical": "condensed incidence inversion and Newton/chamber guards add exact coordinate and wall-sensitive packets",
            "spectral_RDIC": "Karoubi harmonic projection and stable trace packets add receivers, while formal degree remains explicitly distinct from von Neumann rank",
            "Work2_topological": "addressed cut completion and hyperspecial residue registration retain incidence information erased by bare quotienting",
        },
        "benchmark_state": {
            "hard_obligations": halo["hard_obligations"], "open": halo["open_hard_obligations"],
            "hard_discharges": halo["hard_discharges"],
            "bounded_partial_witnesses": halo["bounded_partial_witnesses"],
        },
        "successor_ranking": [
            {"rank": 1, "frontier": "DB-to-relative-cyclic harmonic comparison",
             "aim": "construct a graded/Koszul comparison from the Deligne-Beilinson square-zero extension to the relative cyclic mixed complex and test whether the named Abel-Jacobi class survives Karoubi projection"},
            {"rank": 2, "frontier": "normalizer-equivariant parahoric-to-Newton globalization",
             "aim": "register the W33 hyperspecial link, lift the full order-32 normalizer through the parahoric Hecke category, then build a guarded Satake/trace map before attempting measurable boundary globalization"},
            {"rank": 3, "frontier": "primitive matrix-factorization to classical Chow passage",
             "aim": "on the named rank-343 family, produce same-object classical cycles or an exact image-rank obstruction and carry the result through filtered period comparison"},
            {"rank": 4, "frontier": "stabilized cyclic schober transport",
             "aim": "turn cut-address completion into a choice-independent trace/cotrace transport and compare its cyclic mutation action with the frozen 24-address receiver"},
            {"rank": 5, "frontier": "Sen-aware nonsplit condensed descent",
             "aim": "construct one nonsplit v-cover/tower with finite-free comparison, solid base change, tensor-limit exchange, and effective descent while retaining the cotangent/Sen counterresidual"},
        ],
        "nonclaims": [
            "no categorical-Kahler conjecture is discharged", "no classical Hodge conjecture is proved",
            "no measurable rigidity or arithmeticity theorem is obtained",
            "no nonsplit solid/condensed descent theorem is obtained",
            "no general schober Radon equivalence or choice-independence theorem is claimed",
            "no DB-to-cyclic comparison map is constructed", "no automatic atlas promotion occurs"],
        "independent_review": review["verdict"],
        "automatic_promotions": 0,
    })
    checks = {
        "twelve_parent_packets_valid": len(parents) == 12 and all(valid_digest(load(path)) for path in PARENTS),
        "observer_exact_certificate_present": observer["finite_exact_model"]["escape_factors"] is False,
        "cyclic_address_counts_retained": cyclic["cyclic_orbits"]["count"] == 6190,
        "source_kernel_bounds_retained": source["target_interface"]["faithful_endpoint_kernel_lower_bounds"] == [18, 20],
        "ten_discoveries": len(result["discovery_summary"]) == 10,
        "five_ranked_successors": len(result["successor_ranking"]) == 5,
        "sixteen_candidates_all_adjudicated": adjudication["summary"]["search_candidates"] == 16,
        "all_fifteen_obligations_open": result["benchmark_state"]["hard_obligations"] == result["benchmark_state"]["open"] == 15,
        "review_green": review["verdict"].startswith("pass") and not review["defects"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-synthesis.json", result)
        write_json(ROOT / "theory228-synthesis-computation-panel.json", panel)
        write_json(ROOT / "theory228-successor-ranking.json", seal({
            "schema": "Theory228-successor-ranking-v1", "parent": result["digest"],
            "candidates": result["successor_ranking"],
            "primary_recommendation": result["successor_ranking"][0]["frontier"],
            "governing_rule": result["governing_rule"], "automatic_promotions": 0}))
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": len(result["discovery_summary"]),
                      "primary": result["successor_ranking"][0]["frontier"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

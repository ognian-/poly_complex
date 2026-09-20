#!/usr/bin/env python3
"""Theory214 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory214_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "ranksix": (1, 21569, (
        ("global-rank-five-registry", "Global rank-five registry", "Rank-five cells are registered before relative projection.", "Every deep facet remains in the provenance certificate."),
        ("native-six-cubes", "Native six-cube completion", "Six commuting operations construct addressed twelve-facet six-cubes.", "The boundary is oriented over the complete global registry."),
        ("theta-cube-cells", "Theta-by-cube completion", "A theta relation transported over three commuting directions constructs a nine-facet six-cell.", "Six theta-square and three five-cube facets occur."),
        ("TL7-rank-six-exactness", "TL7 rank-six exactness", "Thirty-six native cells have boundary rank thirty-six and kill the entire TL7 H5 obligation.", "The exact integral client creates no H6."),
        ("strict-rank-six-loss", "Strict rank-six receiver loss", "A strict post-quotient construction sees only twelve of the thirty-six native cells.", "Twenty-four fillers require retained deep-facet provenance."),
        ("all-rank-relative-principle", "All-rank relative principle", "Global construction followed by chain projection is the parameterized attachment rule at every rank.", "Finite clients support but do not prove all-rank existence or exactness."),
        ("residual-H4-frontier", "Residual H4 frontier", "Rank-six exactness leaves the TL7 primitive H4 rank twelve unchanged and open.", "Horizontal and vertical completion obligations remain distinct."),
        ("rank-six-synthesis", "Rank-six synthesis", "Native products convert a previously formal syzygy into an exact relative filler family.", "Constructor provenance, not kernel membership alone, licenses promotion."),
    )),
    "product": (33, 21601, (
        ("theta-cube-product-law", "Theta-cube product law", "The product theta times I^k has 2k theta facets and three cube facets.", "Its total facet count is 2k+3 with product orientation."),
        ("theta-tetrahedron-duality", "Theta-tetrahedron duality", "The TL5 shell incidence is the vertex-facet nonincidence graph of a tetrahedron.", "Four theta facets and four cube facets form complementary indexed families."),
        ("tetrahedral-totalizer", "Tetrahedral theta totalizer", "A typed top-cell candidate retains the full oriented eight-facet shell and tetrahedral addressing.", "The candidate is a free filler until a native constructor is supplied."),
        ("filler-provenance-ladder", "Filler provenance ladder", "Observer zero, boundary admissibility, formal attachment, and native filling remain distinct states.", "The totalizer reaches formal attachment without retroactive native authority."),
        ("product-boundary-square", "Product boundary-square law", "The signed product boundary squares to zero by cancellation of cross terms.", "This supplies the reusable orientation mechanism for theta products."),
        ("constructor-recursion", "Constructor recursion", "Cube and theta-product constructors admit a common recursive facet schema.", "Availability guards remain client-local."),
        ("all-rank-obligation-ledger", "All-rank obligation ledger", "Existence, closure, exactness, and stability are separately tracked at each rank.", "No finite exact row is extrapolated automatically."),
        ("product-geometry-synthesis", "Product geometry synthesis", "Associahedral coherence and Work2 filler authority meet in an explicit product-cell calculus.", "The tetrahedral top constructor remains a focused open path."),
    )),
    "residue": (65, 21633, (
        ("finite-residue-jet-theorem", "Finite residue-jet theorem", "An order-r pole requires precisely the degree r-1 regular jet.", "The residue is the top retained coefficient after principal-factor extraction."),
        ("gamma-power-jets", "Gamma-power residue jets", "Gamma(s)^r z^-s yields explicit jets for tested orders one through six.", "Log-gamma coefficients generate the jet by finite convolution."),
        ("multiplicity-erasure-family", "Multiplicity-erasure family", "Forgetting repeated gamma occurrence count corrupts residue degree and value.", "The hostile is witnessed uniformly beyond the double pole."),
        ("finite-pole-wall-engine", "Finite pole-wall engine", "Exact rational collision walls stratify a finite gamma-lattice window.", "Wall multiplicity and adjacent chambers remain addressed."),
        ("residue-convolution-law", "Residue convolution law", "Regular jets multiply by truncated coefficient convolution.", "Factor gluing and additive residue extraction are thereby connected."),
        ("adaptive-contour-certificate", "Adaptive contour certificate", "Numerical contour transfer carries tolerance, truncation, and pole-distance metadata.", "It does not upgrade to exact analytic authority."),
        ("pole-wall-search-adapter", "Pole-wall search adapter", "Collision strata become executable candidates for multiscale reflective search.", "Search preserves branch, contour, slope, and multiplicity guards."),
        ("residue-chamber-synthesis", "Residue chamber synthesis", "Higher jets, factor packets, and tropical walls form one finite exact combinatorial layer.", "General analytic continuation remains scoped."),
    )),
    "spectral": (97, 21665, (
        ("circle-trace-measure", "Circle trace-spectral measure", "The infinite-circle Laplacian has a non-atomic arcsine spectral measure on [0,4].", "It is a measure-valued RDIC observer, not a finite atom packet."),
        ("circle-Mellin-beta", "Circle Mellin Beta law", "Its negative spectral moment equals a guarded gamma ratio for real s below one half.", "Independent quadrature checks the Beta reconstruction."),
        ("zero-edge-integrability", "Zero-edge integrability", "No zero atom is present, yet near-zero density imposes the sharp s less than one-half guard.", "Atomic and continuous zero-mode phenomena are separated."),
        ("gamma-ratio-factor-packet", "Gamma-ratio factor packet", "The circle Mellin moment becomes a typed numerator-denominator gamma packet.", "Pole and cancellation information remains factor resolved."),
        ("Mittag-fractional-evolution", "Mittag-Leffler fractional evolution", "The beta-one-half kernel is reconstructed as exp(t squared) erfc(t).", "Series, closed form, positivity samples, and long-time scaling are compared."),
        ("semigroup-defect", "Fractional semigroup defect", "The Mittag-Leffler evolution is not falsely identified with an exponential semigroup.", "A positive exact-numerical defect is retained as structure."),
        ("spectral-RDIC-interface-214", "Spectral RDIC interface", "Trace distributions, Mellin moments, and fractional kernels share guarded typed coordinates.", "Integer incidence degree remains separate from real spectral dimension."),
        ("spectral-fractional-synthesis", "Spectral and fractional synthesis", "A non-atomic measure client extends Fox H machinery beyond finite heat packets.", "Full inverse Mellin and operator-functional calculus remain future work."),
    )),
    "propagation": (129, 21697, (
        ("Work2-relative-six", "Work2 relative rank-six consequence", "The observer/free/native ladder now has a positive high-rank native-filler family.", "Deep provenance distinguishes native from strict quotient construction."),
        ("fold-multiplicity-jet", "Fold multiplicity-jet consequence", "Folds of repeated factors must retain jet order and coefficient convolution.", "Multiplicity loss is exposed by an infinite hostile family."),
        ("factorization-gamma-packet", "Factorization gamma-packet consequence", "Gamma ratios and pole lattices become factor-resolved atlas objects.", "Cancellation is typed rather than silently simplified."),
        ("OPD-product-rank", "Object-per-dimension product consequence", "Relative chain rank, geometric cell rank, jet order, and trace dimension coexist without identification.", "Cross-rank adapters state each conversion explicitly."),
        ("RDIC-nonatomic-Mellin", "RDIC non-atomic Mellin consequence", "Real spectral distributions gain a finite gamma-ratio observer with a sharp edge guard.", "Measure carriers are not collapsed into fractional cells."),
        ("EML-Mellin-local-global", "EML Mellin local-global consequence", "EML retains local exp(-s Log z) syntax while the packet controls global poles and contour data.", "Finite syntax and global macrocell remain complementary."),
        ("executable-adapter-family-214", "Theory214 executable adapter family", "Rank completion, product incidence, jets, walls, and spectral moments enter guarded search schemas.", "Every result remains a candidate until manually adjudicated."),
        ("cross-lineage-synthesis-214", "Theory214 cross-lineage synthesis", "Geometric syzygy filling and analytic residue extraction share incidence-before-projection discipline.", "The analogy is promoted only where adapters are explicit."),
    )),
    "formal": (161, 21729, (
        ("relative-rank-six-kernel", "Relative rank-six kernel", "Lean proves closure descends through global-to-relative chain projection.", "Deep facets remain formal provenance data."),
        ("rank-nullity-six-kernel", "Rank-nullity six kernel", "Lean proves the reusable rank consequences of a surjective next boundary on the prior kernel.", "Concrete matrix ranks remain computation-backed."),
        ("theta-product-kernel", "Theta product kernel", "Lean proves the 2k+3 facet formula and product-family split.", "Native availability remains an external constructor premise."),
        ("residue-order-kernel", "Residue order kernel", "Lean proves multiplicity r requires jet order r-1 and basic coefficient extraction laws.", "Complex analysis is not simulated by bookkeeping."),
        ("circle-Mellin-guard-kernel", "Circle Mellin guard kernel", "Lean records the sharp one-half convergence guard and gamma-ratio packet type.", "The analytic integral identity remains source-scoped."),
        ("fractional-authority-kernel", "Fractional authority kernel", "Lean separates series, closed-form, numerical, and operator authority.", "No numerical receipt is treated as a theorem of functional calculus."),
        ("typed-authority-kernel-214", "Theory214 typed authority kernel", "Lean distinguishes exact, formal, numerical, source-scoped, proposal, and open claims.", "Search output cannot promote its own authority."),
        ("formal-synthesis-214", "Theory214 formal synthesis", "Rank-six incidence, products, residue jets, and spectral guards form an axiom-clean kernel shadow.", "No sorry, project axiom, or placeholder proposition is accepted."),
    )),
    "publication": (193, 21761, (
        ("kernel-barrel-214", "Theory214 kernel barrel", "Every Theory214 Lean module enters the default build and machine-readable export.", "Unimported declarations do not count."),
        ("independent-reconstruction-214", "Theory214 independent reconstruction", "All five mathematical clients rerun freshly from pinned Theory213 parents.", "Historical Work replay is not used."),
        ("typed-coordinates-214", "Theory214 typed coordinates", "Exact ranks, facet profiles, jet vectors, wall strata, and spectral gamma ratios become first-class coordinates.", "Carrier and authority guards accompany every fingerprint."),
        ("atlas-publication-214", "Theory214 atlas publication", "The append-only atlas gains rank-six, product, residue-wall, and non-atomic spectral charts.", "Theory213 remains pinned and reconstructible."),
        ("search-adapters-214", "Theory214 search adapters", "New executable schemas expose the campaign to recursive multiscale search.", "Search proposes and external proof authority adjudicates."),
        ("adversarial-closure-214", "Theory214 adversarial closure", "Premature quotienting, invented fillers, erased multiplicity, zero-edge loss, and semigroup assumptions all fail.", "No automatic promotion occurs."),
        ("successor-ranking-214", "Theory214 successor ranking", "Residual H4, theta top construction, all-rank completion, and analytic Mellin generalization lead the retained frontier.", "Orthogonal alternatives remain visible."),
        ("actual-closure-214", "Theory214 actual closure", "Receipts, formal builds, reconstructions, controls, coordinates, grammar, and atlas close coherently.", "The campaign publishes one independently meaningful mathematical state."),
    )),
}


MODULES = {
    "ranksix": ("apoly/theory214_math.py", "apoly/theory214_ranksix.py"),
    "product": ("apoly/theory214_product.py",),
    "residue": ("apoly/theory214_residue.py",),
    "spectral": ("apoly/theory214_spectral.py",),
    "propagation": ("apoly/theory214_propagation.py",),
    "formal": ("env-lean/EnvLean/RelativeRankSix.lean", "env-lean/EnvLean/ResidueJetFinite.lean",
               "env-lean/EnvLean/CircleMellin.lean", "env-lean/EnvLean/Theory214Kernel.lean"),
    "publication": ("env-lean/Theory214Export.lean", "apoly/theory214_publication.py"),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {
            "exists": path.exists(), "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(
                r"(?m)^\s*(?:def|structure|inductive|theorem|lemma|class)\s+", text)),
            "sorry": bool(re.search(r"\bsorry\b", text)),
            "admit": bool(re.search(r"\badmit\b", text)),
            "axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
            "native_decide": "native_decide" in text,
            "trivial": bool(re.search(r"Prop\s*:=\s*True", text)),
        }
    return rows


def build_phase(name, write=False):
    claim, work, topics = PHASES[name]
    sources = source_audit(MODULES[name])
    checks = {
        "eight_topics": len(topics) == 8,
        "thirty_two_receipts": len(topic_rows(work, topics)) == 32,
        "modules_exist": all(row["exists"] for row in sources.values()),
        "nontrivial": sum(row["declarations"] for row in sources.values()) >= len(sources),
        "no_sorry": not any(row["sorry"] for row in sources.values()),
        "no_admit": not any(row["admit"] for row in sources.values()),
        "no_project_axiom": not any(row["axiom"] for row in sources.values()),
        "no_native_decide": not any(row["native_decide"] for row in sources.values()),
        "no_trivial_placeholder": not any(row["trivial"] for row in sources.values()),
    }
    panel = finalize_panel({
        "schema": "Theory214-phase-panel-v1", "phase": name,
        "works": [work, work + 31], "claims": [claim, claim + 31], "sources": sources,
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory214-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory214-campaign-contract-v1", "theory": 214,
        "work_range": [21569, 21792], "claim_count": 224,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory214-campaign-contract.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=tuple(PHASES) + ("all",), default="all")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    contract(args.write)
    names = PHASES if args.phase == "all" else (args.phase,)
    panels = [build_phase(name, args.write) for name in names]
    failures = sum(panel["failures"] for panel in panels)
    print(json.dumps({"phases": list(names), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()

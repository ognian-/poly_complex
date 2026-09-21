#!/usr/bin/env python3
"""Claim-local source registry for the Theory227 named clients."""
from __future__ import annotations

import argparse
import json

from theory227_common import ROOT, finalize_panel, load, seal, write_json


SOURCES = (
    {
        "id": "CM-J-INTEGRAL",
        "title": "Computing the endomorphism ring of an elliptic curve over a number field",
        "url": "https://arxiv.org/abs/2301.11169",
        "locator": "Hilbert class polynomial/CM integrality setup",
        "claim_scope": "A complex elliptic curve with CM has algebraic-integer j-invariant.",
        "use": "Since -6912/23 is rational and nonintegral, the named E has no CM.",
        "authority": "source-scoped theorem; exact j arithmetic is local",
    },
    {
        "id": "PRODUCT-NS",
        "title": "Neron-Severi groups of product abelian surfaces",
        "url": "https://arxiv.org/abs/1402.2233",
        "locator": "product E x E' parameterization; non-CM case",
        "claim_scope": "For non-CM E with End(E)=Z, the two fibres and diagonal give rank-three NS(E x E).",
        "use": "Identifies the exact three displayed divisor classes with the full rational divisor/Hodge-(1,1) space.",
        "authority": "source-scoped product-abelian-surface theorem",
    },
    {
        "id": "LEFSCHETZ-11",
        "title": "Lefschetz (1,1) theorem",
        "url": "https://www.math.columbia.edu/~chaoli/docs/TateConjecture.html",
        "locator": "codimension-one Hodge conjecture statement",
        "claim_scope": "Rational integral (1,1) classes on a smooth complex projective variety are divisor classes.",
        "use": "Only codimension one on the named E x E packet.",
        "authority": "classical source-scoped theorem",
    },
    {
        "id": "FINITE-PROJECTIVE-DUAL",
        "title": "Duals and finite projective modules",
        "url": "https://stacks.math.columbia.edu/tag/0FNJ",
        "locator": "Lemma 15.74.1",
        "claim_scope": "In the ordinary module setting, an object with a left dual is finite projective.",
        "use": "Supplies the ordinary-module dual-to-finite-projective criterion; the displayed eA limit comparison is an exact local idempotent calculation, not source-licensed solid theory.",
        "authority": "source-scoped algebra theorem",
    },
    {
        "id": "FINITE-PROJECTIVE-DESCENT",
        "title": "Descent for finite projective modules",
        "url": "https://stacks.math.columbia.edu/tag/058Q",
        "locator": "Section 10.83",
        "claim_scope": "Finite projectivity descends along faithfully flat ring maps.",
        "use": "Licenses preservation of finite projectivity after the algebraic descent datum has been made effective by the separate module-descent source.",
        "authority": "source-scoped descent-of-property theorem; not effectivity by itself",
    },
    {
        "id": "EFFECTIVE-MODULE-DESCENT",
        "title": "Effective descent for modules along faithfully flat ring maps",
        "url": "https://stacks.math.columbia.edu/tag/023N",
        "locator": "Proposition 35.3.9",
        "claim_scope": "Every module descent datum along a faithfully flat ring map is effective, with inverse given by the displayed equalizer/H0 construction.",
        "use": "Licenses only the algebraic module equalizer in the named split cover; it does not license solid or condensed descent.",
        "authority": "source-scoped effective algebraic module descent theorem",
    },
    {
        "id": "DIAMONDS-V-COVER",
        "title": "Etale cohomology of diamonds",
        "url": "https://arxiv.org/abs/1709.07343",
        "locator": "v-topology and v-cover definitions; Sections 8 and 12",
        "claim_scope": "Surjective qc maps of perfectoid/v-sheaf receivers satisfy the displayed v-cover criterion; split covers are locally sectioned.",
        "use": "Classifies the named diagonal split finite faithfully-flat cover as a bounded v-cover client after passage to the fixed perfectoid receiver.",
        "authority": "source-scoped v-topological interpretation",
    },
)


def build(write=False):
    named = load("theory227-named-clients.json")
    result = seal({
        "schema": "Theory227-named-client-source-registry-v1",
        "parent": named["digest"], "retrieved": "2026-09-21",
        "sources": list(SOURCES),
        "authority_partition": {
            "exact_local": ["j and discriminant arithmetic", "cycle and intersection matrices",
                            "idempotent tensor identities", "split Cech matrix ranks"],
            "source_scoped": [row["id"] for row in SOURCES],
        "withheld": ["higher-codimension Hodge", "arbitrary/nonsplit solid v-descent",
                         "general perfectoid realization", "filtered period comparison"],
        },
        "automatic_promotions": 0,
    })
    checks = {
        "seven_claim_local_sources": len(SOURCES) == len({row["id"] for row in SOURCES}) == 7,
        "all_https": all(row["url"].startswith("https://") for row in SOURCES),
        "all_located_and_scoped": all(row["locator"] and row["claim_scope"] for row in SOURCES),
        "local_exact_separated": bool(result["authority_partition"]["exact_local"]),
        "withheld_scope_nonempty": len(result["authority_partition"]["withheld"]) == 4,
        "solid_descent_not_source_licensed": all(
            "solid" not in row["claim_scope"].lower() for row in SOURCES),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-sources-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-sources.json", result)
        write_json(ROOT / "theory227-sources-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["sources"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

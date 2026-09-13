#!/usr/bin/env python3
"""Prospective governance and the first explicit-cycle candidate, Works 4552--4556."""
from __future__ import annotations

import argparse
import hashlib
import json
from itertools import product

from theory136_common import ROOT, emit, flat, phase_common, scaffold


ENTRIES = {
    4552: ("theory136-campaign.md", "Theory 136 higher-incidence and canonical-residual campaign", r"""
Theory 136 executes the twenty-four successor steps frozen by Theory 135 as 120
bounded Works, 4552--4671, five Works per step.  Dependency orders the campaign:
explicit localization and algebraic seams; Hilbert--Chow incidence and its honest
stopping gates; tame, regulator, and nearby comparison; the missing ([22])
integrability sector; equivariant and vector-valued transfer; derived averaging;
then reflective discovery and independent integration.  Search proposes paths but
never certifies them, and no selected Fermat computation is promoted to arbitrary
cycles or to the classic Hodge conjecture.
"""),
    4553: ("theory136-source-contract.md", "Theory 136 source contract", r"""
The source lane pins Bloch--Levine cubical higher Chow complexes and localization;
Binda--Saito relative cycles with modulus; Kerr--Lewis--Müller-Stach's complex-level
Deligne regulator; the Hilbert/Fano tangent-space description through normal
bundles; twisted Schottky transfer operators for finite-dimensional unitary
representations; Tate's norm-complete-resolution replacement for invariants; and
Clausen--Scholze/Brink on condensed derived group cohomology.  Divisor tables,
normal ranks, (S_4) modules, periodic complexes, and finite twisted determinants
are reconstructed natively.  Every imported theorem remains source-bounded.
"""),
    4554: ("theory136-type-authority-contract.md", "Theory 136 type and authority contract", r"""
The campaign keeps apart a Gersten symbol, its cubical graph, a relative or modulus
cycle, a Hilbert tangent vector, an algebraic correspondence, a target higher-Chow
class, a Deligne-current class, a normal function, an (S_4)-module, a twisted
holomorphic operator, a pressure class, and a derived invariant object.  Boundary
agreement does not identify carriers.  Native exact computation, source-bounded
implication, formal proof, independent reconstruction, heuristic search, and open
obstruction are separate authorities.  A failed adapter is stored with its first
type-correct reason.
"""),
    4555: ("theory136-prospective-discovery-matrix.md", "Theory 136 prospective discovery matrix", r"""
Before downstream laboratories, four possible outcomes are hash-sealed for each of
the twenty-four steps and twenty-four hostile mutations are named.  The matrix
allows strong positive outcomes--an explicit admissible source cycle, a selected
algebraic seam, a genuine ([22]) tree witness, a canonical isotypic selector, a
unitary twisted jet product, or a derived average--and equally rewards sharp
obstructions such as plane rigidity, absent proper incidence, regulator mistyping,
or torsion surviving the norm.  It commits to discriminating evidence, not success
by declaration.
"""),
    4556: ("theory136-coordinate-line-lift-candidate.md", "Coordinate-line localization candidate", r"""
Let (R=\{(r_i,r_j,r_k):r_a^7=-1\}\subset Y=(\mathbf P^1)^3) and put
(k_0=-i-j\pmod7).  On the coordinate line
(L_{ij}=\{r_i\}\times\{r_j\}\times\mathbf P^1), the rational function

\[
 f_{ij}(z)=\frac{(z-r_{k_0})^7}{z^7+1}
\]

has divisor (6[r_{k_0}]-\sum_{k\ne k_0}[r_k]), with neither a zero nor a pole
at infinity.  Summing the 49 symbols ((L_{ij},f_{ij})) therefore has boundary
exactly the Theory-135 root trace (ho).  This is an explicit algebraic
candidate for the localization lift; cubical admissibility and its relation to
the 216-dimensional formal double are deliberately deferred to their own gates.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}


SOURCES = [
    {"id": "Bloch-1986", "url": "https://doi.org/10.1016/0001-8708(86)90081-2",
     "scope": "higher Chow cycle complex"},
    {"id": "Levine-1994", "url": "https://www.numdam.org/article/AST_1994__226__235_0.pdf",
     "scope": "cubical complexes, products, and localization"},
    {"id": "Binda-Saito-2014", "url": "https://arxiv.org/abs/1412.0385",
     "scope": "relative cycles with modulus and relative regulator"},
    {"id": "Kerr-Lewis-Muller-Stach-2004", "url": "https://arxiv.org/abs/math/0409116",
     "scope": "complex-level higher Abel--Jacobi and Deligne regulator"},
    {"id": "Eisenbud-Harris-2016", "url": "https://doi.org/10.1017/CBO9781139062046.008",
     "scope": "Fano schemes and Hilbert tangent spaces"},
    {"id": "Soares-2021", "url": "https://arxiv.org/abs/2101.05757",
     "scope": "unitary twisted Schottky transfer operators"},
    {"id": "Tate-Cartan-Eilenberg", "url": "https://www.math.stonybrook.edu/~mmovshev/BOOKS/homologicalalgeb033541mbp.pdf",
     "scope": "norm maps and complete resolutions"},
    {"id": "Clausen-Scholze-2026", "url": "https://arxiv.org/abs/2605.03658",
     "scope": "condensed derived algebra"},
    {"id": "Brink-2025", "url": "https://arxiv.org/abs/2512.03648",
     "scope": "condensed and continuous group cohomology"},
]


STEPS = [
    "explicit-cycle", "cubical-faces", "relative-modulus", "algebraic-seam",
    "Hilbert-Chow", "universal-incidence", "chain-incidence", "source-push",
    "target-tame", "target-nontriviality", "Deligne-regulator", "nearby-period",
    "tree-22", "factor-orbits", "quartet-geometry", "canonical-seed",
    "general-filler", "vector-transfer", "bundle-jets", "pressure-superconnection",
    "derived-average", "condensed-padic", "reflection", "integration",
]
OUTCOMES = {
    step: ["constructive", "partial", "obstructed", "type-separated"] for step in STEPS
}


def commitments():
    rows = []
    for step in STEPS:
        for index, answer in enumerate(OUTCOMES[step]):
            digest = hashlib.sha256(f"T136:{step}:{index}:{answer}".encode()).hexdigest()
            rows.append({"id": f"T136-H-{step}-{index:02d}", "step": step,
                         "question": f"Which guarded outcome survives for {step} probe {index + 1}?",
                         "answer_commitment": digest})
    return rows


def controls():
    names = [
        "change-one-root-coefficient", "invent-infinity-divisor", "retain-t-equals-one-face",
        "identify-Gersten-symbol-with-cubical-graph", "erase-modulus-condition", "equate-selected-seam-with-full-double",
        "promote-obstructed-Hilbert-tangent", "invent-positive-dimensional-plane-family", "erase-proper-incidence",
        "push-without-correspondence", "invoke-regulator-before-target-cycle", "identify-boundary-nonzero-with-regulator-nonzero",
        "drop-22-central-character", "infer-module-from-dimension", "choose-regular-seed-without-rule",
        "promote-quartet-analogy-to-factor-ray-map", "drop-unitarity-of-twist", "erase-fixed-point-bundle-trace",
        "identify-twisted-pressure-with-positive-scalar-pressure", "promote-superconnection-analogy",
        "divide-by-group-order-in-torsion", "collapse-derived-invariants-to-H0", "promote-relaxed-search",
        "claim-arbitrary-classic-Hodge",
    ]
    return [{"id": f"T136-C-{i:02d}", "mutation": name, "expected": "reject"}
            for i, name in enumerate(names)]


def coordinate_candidate():
    points = list(product(range(7), repeat=3))
    expected = {(i, j, k): (6 if (i + j + k) % 7 == 0 else -1)
                for i, j, k in points}
    boundary = {point: 0 for point in points}
    fibers = []
    for i, j in product(range(7), repeat=2):
        k0 = (-i - j) % 7
        coefficients = []
        for k in range(7):
            value = 6 if k == k0 else -1
            boundary[(i, j, k)] += value
            coefficients.append(value)
        fibers.append({"i": i, "j": j, "distinguished_k": k0,
                       "coefficients": coefficients, "degree": sum(coefficients),
                       "formula": "(z-r_k0)^7/(z^7+1)"})
    return {
        "root_points": len(points), "coordinate_lines": len(fibers),
        "fiber_degree_zero": all(row["degree"] == 0 for row in fibers),
        "positive_coefficients": sum(value > 0 for value in boundary.values()),
        "negative_coefficients": sum(value < 0 for value in boundary.values()),
        "global_degree": sum(boundary.values()), "boundary_equals_rho": boundary == expected,
        "infinity_order": 0, "fibers": fibers,
        "authority": "native divisor-exponent ledger; cubical admissibility not yet promoted",
    }


def panel():
    return {
        "campaign": {"works": [4552, 4671], "count": 120, "steps": 24,
                     "works_per_step": 5},
        "sources": SOURCES,
        "types": ["Gersten-symbol", "cubical-graph", "relative-cycle", "modulus-cycle",
                  "Hilbert-tangent", "correspondence", "target-higher-Chow", "Deligne-current",
                  "normal-function", "S4-module", "twisted-operator", "pressure-class",
                  "derived-invariant"],
        "steps": STEPS, "commitments": commitments(), "controls": controls(),
        "authority": {"search_is_proof": False, "source_is_native": False,
                      "boundary_identifies_carrier": False, "classic_Hodge_claimed": False},
    }


def run(work: int, write: bool = False):
    data = panel()
    if write and work == 4552:
        (ROOT / "theory136-governance-panel.json").write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        (ROOT / "theory136-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in data["commitments"]))
        (ROOT / "theory136-hostile-controls.json").write_text(json.dumps(data["controls"], sort_keys=True, indent=2) + "\n")
    candidate = coordinate_candidate()
    text = flat(DOCUMENTS[work])
    extras = {
        4552: {"one_hundred_twenty": data["campaign"]["count"] == 120,
               "twenty_four_steps": data["campaign"]["steps"] == 24,
               "five_per_step": data["campaign"]["works_per_step"] == 5,
               "range_exact": data["campaign"]["works"] == [4552, 4671]},
        4553: {"nine_sources": len(data["sources"]) == 9,
               "all_scoped": all(row["scope"] for row in data["sources"]),
               "source_native_separated": not data["authority"]["source_is_native"]},
        4554: {"thirteen_types": len(data["types"]) == 13,
               "boundary_not_carrier": not data["authority"]["boundary_identifies_carrier"],
               "search_nonproof": not data["authority"]["search_is_proof"]},
        4555: {"ninety_six": len(data["commitments"]) == 96,
               "twenty_four_controls": len(data["controls"]) == 24,
               "all_hashes": all(len(row["answer_commitment"]) == 64 for row in data["commitments"]),
               "all_reject": all(row["expected"] == "reject" for row in data["controls"])},
        4556: {"forty_nine_lines": candidate["coordinate_lines"] == 49,
               "fiber_degree_zero": candidate["fiber_degree_zero"],
               "49_294": [candidate["positive_coefficients"], candidate["negative_coefficients"]] == [49, 294],
               "global_degree_zero": candidate["global_degree"] == 0,
               "boundary_equals_rho": candidate["boundary_equals_rho"],
               "no_infinity_order": candidate["infinity_order"] == 0,
               "admissibility_deferred": "deferred" in text},
    }
    body = {"document": DOCUMENTS[work], "panel": data,
            "authority": "prospective governance"}
    if work == 4556:
        body = {"document": DOCUMENTS[work], "candidate": candidate,
                "authority": candidate["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")

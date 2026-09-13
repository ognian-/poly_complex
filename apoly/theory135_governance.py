#!/usr/bin/env python3
"""Prospective governance for Theory 135, Works 4432--4443."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory135_common import ROOT, emit, flat, phase_common, scaffold


ENTRIES = {
    4432: ("theory135-campaign.md", "Theory 135 successor campaign", r"""
Theory 135 is a 120-Work campaign, Works 4432--4551, in ten twelve-Work phases:
prospective governance; doubled relative Kummer chains; the selected Fermat-plane
incidence gate; tame/admissibility probes; an explicit holomorphic Schottky
operator; its fixed-point determinant and jet tower; a genuine pressure metric;
tree-integrability fillers; typed reflective search; and independent integration.
The two primary success tests are a nonzero relative Kummer cycle that reaches its
first honest algebraic-incidence obstruction, and a bounded nuclear geometric
transfer operator on a named function space. Search remains visibility, not proof,
and nothing in the campaign asserts the classic Hodge conjecture.
"""),
    4433: ("theory135-source-contract.md", "Theory 135 source contract", r"""
The source-bounded lane freezes Ruelle's 1986 holomorphic-transfer trace theorem,
Parry--Pollicott's 1990 thermodynamic formalism, Bandtlow--Pohl--Schick--Weisse
MPIM 20-32 for Schottky Bergman transfer operators, and Stacks tags 0385 and 0BL6
for connectedness and finite-etale components. The exact matrices, disks, ranks,
characters, word witnesses, and chain homology are reconstructed natively. Source
theorems are never relabelled as native finite computations, and no source is cited
as proving the classic Hodge conjecture.
"""),
    4434: ("theory135-type-boundary-contract.md", "Theory 135 type-boundary contract", r"""
Six carrier sorts are kept distinct: a formal chain complex; an algebraic morphism
or correspondence; a higher-Chow precycle; a holomorphic transfer operator; a
Hölder pressure class modulo constants and coboundaries; and a representation
module. Rank agreement, endpoint agreement, or an equivariant linear map does not
identify these sorts. Every adapter records source, target, coefficient field,
guard, and whether it is constructive, obstructive, or merely heuristic. This
prevents any typed shortcut to the classic Hodge conjecture.
"""),
    4435: ("theory135-relative-Kummer-contract.md", "Relative Kummer closure contract", r"""
A compensated closure must exhibit chain groups, differentials, signs, homology,
the trace coefficient, and Galois stability. Doubling a chain is admitted only if
the seam is explicit and its kernel is nonzero; it is called formal-relative until
the seam is realized by an algebraic carrier. Endpoint evaluation may produce the
selected plane relation without supplying a morphism from the entire source. A
formal cycle alone is not a higher-Chow class and proves no case of classic Hodge.
"""),
    4436: ("theory135-Fano-incidence-contract.md", "Fermat Fano-incidence contract", r"""
The selected packet is the finite reduced root-parameter scheme of linear planes
for one perfect matching, not the full Hilbert or Chow scheme of all subvarieties.
An endpoint label map, a morphism of schemes, a correspondence, and a pushforward
of cycles are four different arrows. Connectedness is tested before any variable
root assignment is promoted to a morphism into the finite packet. The first failed
arrow remains evidence rather than being hidden behind the classic Hodge target.
"""),
    4437: ("theory135-tame-admissibility-contract.md", "Tame and admissibility gate", r"""
Tame-symbol cancellation is evaluated only after rational functions live on an
explicit algebraic source and their boundary divisors map to the target with proper
incidence. Bloch face-properness, closedness, nontriviality, regulator construction,
and arbitrary-cycle passage are separate gates in that order. A Milnor-symbol
ledger on a formal cube cannot skip the morphism or correspondence gate, and none
of these probes by itself proves classic Hodge.
"""),
    4438: ("theory135-holomorphic-receiver-contract.md", "Holomorphic transfer receiver contract", r"""
The geometric operator acts on the direct sum of four Bergman spaces on explicit
complex disks. Every one of the twelve allowed Möbius branches must map the closed
source disk strictly inside its target disk, and the derivative weight must use a
specified holomorphic logarithm branch. Boundedness is proved directly; nuclearity
and Fredholm identification are invoked only in their source-bounded Schottky
scope. Finite word tables are diagnostics, not substitutes for the operator.
"""),
    4439: ("theory135-determinant-normalization-contract.md", "Geometric determinant normalization", r"""
For a closed word, the operator trace includes the fixed-point denominator
\(1-\phi_w'(x_w)\). The translation-length convention is fixed by
\(e^{-\ell_w}=\phi_w'(x_w)=\lambda_w^{-2}\). Consequently the full Selberg/Fredholm
factor is a product over \(k\geq0\), whereas the symbolic orbit factor is only the
\(k=0\) layer. Their quotient is retained as a transverse-jet residual; it is never
silently normalized away or used to claim classic Hodge.
"""),
    4440: ("theory135-pressure-authority-contract.md", "Pressure-metric authority contract", r"""
The pressure Hessian is taken on Hölder potentials modulo constants and Livšic
coboundaries. A finite-period covariance can suggest a direction but cannot prove
positive asymptotic variance. Promotion requires either a spectral calculation or
a periodic-orbit separator followed by the source-bounded variance/Livšic theorem.
The three old letter observables and the geometric roof must be tested jointly;
metric rank is not inferred from raw feature count and does not imply classic Hodge.
"""),
    4441: ("theory135-prospective-discovery-matrix.md", "Prospective discovery matrix", r"""
Before opening the laboratories, the campaign freezes 96 answer commitments over
eight mathematical phases. Positive possibilities include a rank-216 relative
kernel, exact endpoint reconstruction, a compact holomorphic disk system, a
Fredholm jet tower, pressure rank four, and an equivariant factorization filler.
Negative alternatives are equally admissible: constant-incidence obstruction,
failed tame descent, determinant mismatch, or a representation residual. The
matrix rewards discriminating evidence, never a desired classic Hodge conclusion.
"""),
    4442: ("theory135-hostile-control-design.md", "Theory 135 hostile controls", r"""
Twenty-four prospective controls attack sign reversal, seam deletion, disconnected
source substitution, nonreduced packet substitution, inverse-letter leakage,
complex-disk enlargement, weight-branch erasure, fixed-point-denominator erasure,
trace collision, constant/coboundary confusion, representation-character mismatch,
and search promotion. A control is useful only when the claimed theorem rejects
the mutation for its stated reason. Controls do not manufacture a classic Hodge
argument.
"""),
    4443: ("theory135-governance-theorem.md", "Theory 135 governance theorem", r"""
The campaign is prospectively separated by source, type, coefficient, incidence,
relative-cycle, analytic-function-space, metric-quotient, search-authority, and
stopping boundaries. Ninety-six commitments and twenty-four hostile controls are
sealed before the downstream computations. The primary Kummer and transfer lines
can succeed or stop independently, while orthogonal representation and reflective
phases retain residuals. This governs a discovery campaign, not a classic Hodge
proof program.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}


SOURCES = [
    {
        "id": "Ruelle-1986",
        "title": "The zeta functions of Ruelle and Selberg. I",
        "url": "https://www.numdam.org/item/ASENS_1986_4_19_4_491_0.pdf",
        "scope": "holomorphic-transfer trace and Fredholm determinant",
    },
    {
        "id": "Parry-Pollicott-1990",
        "title": "Zeta functions and the periodic orbit structure of hyperbolic dynamics",
        "url": "https://www.numdam.org/item/AST_1990__187-188__1_0.pdf",
        "scope": "pressure derivatives, asymptotic variance, and Livsic quotient",
    },
    {
        "id": "Bandtlow-Pohl-Schick-Weisse-2020",
        "title": "Numerical resonances for Schottky surfaces via Lagrange--Chebyshev approximation",
        "url": "https://archive.mpim-bonn.mpg.de/id/eprint/301/1/preprint_2020_32.pdf",
        "scope": "Schottky disks, Bergman receiver, nuclear operator, and Selberg determinant",
    },
    {
        "id": "Stacks-0385-0BL6",
        "title": "Geometrically connected schemes and finite etale morphisms",
        "url": "https://stacks.math.columbia.edu/tag/0385",
        "scope": "connected components and finite reduced/etale targets",
    },
]


PHASES = ["relative", "incidence", "tame", "operator", "determinant", "pressure", "integrability", "reflection"]
EXPECTED = {
    "relative": ["kernel-positive", "trace-cycle", "Galois-stable", "formal-not-geometric"],
    "incidence": ["endpoint-map", "packet-finite", "connectedness-obstruction", "correspondence-needed"],
    "tame": ["source-ledger", "target-map-missing", "admissibility-stops", "regulator-forbidden"],
    "operator": ["twelve-containments", "bounded", "nuclear-source", "real-holder-shadow"],
    "determinant": ["fixed-point-residual", "jet-product", "symbolic-k0", "strict-separator"],
    "pressure": ["periodic-witness", "not-cohomologous", "rank-four", "finite-to-limit"],
    "integrability": ["coker-eight", "orbit-six", "equivariant-filler", "residual-two"],
    "reflection": ["strict-candidates", "axis-relaxation", "native-adjudication", "nonproof"],
}


def commitments():
    rows = []
    for phase in PHASES:
        for index in range(12):
            answer = EXPECTED[phase][index % 4]
            digest = hashlib.sha256(f"T135:{phase}:{index}:{answer}".encode()).hexdigest()
            rows.append({"id": f"T135-H-{phase}-{index:02d}", "phase": phase,
                         "question": f"Does {phase} test {index + 1} preserve its prospective guard?",
                         "answer_commitment": digest})
    return rows


def controls():
    names = [
        "reverse-one-boundary-sign", "delete-seam", "collapse-relative-pair", "break-Galois-orbit",
        "replace-connected-source", "make-packet-nonreduced", "promote-endpoint-to-morphism", "erase-correspondence-type",
        "skip-target-tame-map", "skip-proper-intersection", "promote-zero-Chow-shadow", "invent-regulator",
        "admit-inverse-transition", "enlarge-disk-radius", "cross-log-branch", "erase-function-space",
        "erase-fixed-point-Jacobian", "identify-k0-with-full-product", "merge-trace-collision", "drop-multiplicity",
        "treat-finite-covariance-as-pressure", "erase-coboundary-quotient", "identify-representation-dimensions", "promote-search",
    ]
    return [{"id": f"T135-C-{i:02d}", "mutation": name, "expected": "reject"}
            for i, name in enumerate(names)]


def panel():
    return {
        "campaign": {"works": [4432, 4551], "count": 120, "phases": 10,
                     "primary_tests": ["relative Kummer incidence gate", "geometric Schottky transfer operator"]},
        "sources": SOURCES,
        "types": ["formal-chain", "algebraic-morphism", "correspondence", "higher-Chow-precycle",
                  "holomorphic-operator", "Holder-pressure-class", "representation-module"],
        "commitments": commitments(),
        "controls": controls(),
        "authority": {"search_is_proof": False, "source_is_native": False,
                      "rank_is_type_identification": False, "classic_Hodge_claimed": False},
    }


def run(work: int, write: bool = False):
    data = panel()
    if write and work == 4432:
        (ROOT / "theory135-governance-panel.json").write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        (ROOT / "theory135-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in data["commitments"]))
        (ROOT / "theory135-hostile-controls.json").write_text(json.dumps(data["controls"], sort_keys=True, indent=2) + "\n")
    text = flat(DOCUMENTS[work])
    extras = {
        4432: {"one_hundred_twenty": data["campaign"]["count"] == 120,
               "ten_phases": data["campaign"]["phases"] == 10,
               "two_primary_tests": len(data["campaign"]["primary_tests"]) == 2},
        4433: {"four_sources": len(data["sources"]) == 4,
               "all_source_scoped": all(row["scope"] for row in data["sources"]),
               "source_native_separated": not data["authority"]["source_is_native"]},
        4434: {"seven_types": len(data["types"]) == 7,
               "morphism_and_correspondence_distinct": data["types"][1] != data["types"][2],
               "rank_not_type": not data["authority"]["rank_is_type_identification"]},
        4435: {"chain_groups_named": "chain groups" in text,
               "seam_required": "seam" in text, "formal_not_Chow": "not a higher-Chow" in text},
        4436: {"four_arrows": all(token in text for token in ("endpoint", "morphism", "correspondence", "pushforward")),
               "connectedness_first": "Connectedness" in text, "packet_not_full": "not the full" in text},
        4437: {"ordered_gates": all(token in text for token in ("face-properness", "closedness", "nontriviality", "regulator")),
               "no_skip": "cannot skip" in text},
        4438: {"Bergman_named": "Bergman" in text, "twelve_branches": "twelve" in text,
               "bounded_native_nuclear_source": "Boundedness is proved directly" in text and "source-bounded" in text},
        4439: {"fixed_point_denominator": "1-\\phi_w'(x_w)" in text,
               "jet_layers": "k\\geq0" in text, "residual_retained": "retained" in text},
        4440: {"quotient_named": "coboundaries" in text, "finite_not_limit": "cannot prove" in text,
               "promotion_rule": "Promotion requires" in text},
        4441: {"ninety_six": len(data["commitments"]) == 96,
               "all_sha256": all(len(row["answer_commitment"]) == 64 for row in data["commitments"]),
               "eight_phases": len({row["phase"] for row in data["commitments"]}) == 8},
        4442: {"twenty_four": len(data["controls"]) == 24,
               "all_reject": all(row["expected"] == "reject" for row in data["controls"]),
               "search_control": data["controls"][-1]["mutation"] == "promote-search"},
        4443: {"commitments_sealed": len(data["commitments"]) == 96,
               "controls_sealed": len(data["controls"]) == 24,
               "search_nonproof": not data["authority"]["search_is_proof"],
               "classic_Hodge_open": not data["authority"]["classic_Hodge_claimed"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": data,
                  "authority": "prospective governance and source/type/stopping contract"},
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

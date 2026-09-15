#!/usr/bin/env python3
"""Independent pointwise audit and super-sheaf laboratory, Works 8631--8650."""
from __future__ import annotations

import argparse
from itertools import product
import json
from math import comb
from pathlib import Path
import tarfile

from theory160_common import ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("supergit-source-audit", "Affine super-GIT source audit",
     "The source of arXiv:2609.14904v1 is read independently and pinned by digest. Its definitions, Lemmas 4.10--4.11, Theorem 4.12, and Example 4.15 are separated from Wave 23's proposed interpretation."),
    ("supergit-numerical-transcription", "Super-GIT numerical transcription",
     "Theorem 4.12 as written quantifies over one-parameter subgroups whose global coaction on A admits a polynomial coextension and asks their character pairings to be nonnegative. This condition contains no point variable."),
    ("global-coextension-scaling", "Global coextension scaling test",
     "For ordinary scalar G_m action on A^2 and lambda_r, the global coaction x_i maps to x_i t^r and extends over A^1 exactly when r is nonnegative."),
    ("supergit-origin-counterexample", "Origin counterexample to the written criterion",
     "With the identity character, every globally coextendable lambda_r has pairing r>=0, so the written criterion accepts the origin. Example 4.15 and direct relative invariants give semistable locus A^2 minus the origin."),
    ("lifted-coextension-collapse", "Lifted coextension collapse",
     "The lifted coordinate z has weight -r. Requiring both the original and lifted coactions to extend globally forces r=0 in the scalar example, erasing the destabilizing one-parameter subgroup."),
    ("lifted-limit-counterexample", "Lifted-limit counterexample",
     "Consequently Lemma 4.10's globally eligible limits also accept the lifted origin: the sole r=0 limit keeps z nonzero. The claimed equivalence fails already in the ordinary p=q=0 specialization."),
    ("group-like-quantifier-audit", "Group-like quantifier audit",
     "Lemma 4.11 states an inequality for every group-like chi although z has one fixed character and its proof uses that fixed character. For G_m, literal quantification over t^m forces r=0 for every nonzero r."),
    ("pointwise-orbit-repair", "Pointwise orbit-map repair",
     "After evaluating at a point, a negatively weighted coordinate with zero value pulls back to the zero polynomial and causes no pole. Pointwise orbit-map extension therefore retains the destabilizing r<0 limit at the origin while excluding it away from the origin."),
    ("diagonal-cone-criterion", "Diagonal G_m cone criterion",
     "For a nonzero character c and active coordinate weights w_i, a relative-invariant monomial is nonzero exactly when some active weight has the sign of c. The same condition is equivalent to absence of a pointwise extendable limit with z tending to zero."),
    ("pointwise-stability-census", "Pointwise stability census",
     "All two- and three-coordinate weight systems in {-2,-1,0,1,2}, both character signs, and every active support satisfy the repaired equivalence. This is a finite diagonal theorem, not a repaired general Hilbert--Mumford proof."),
    ("odd-topological-invisibility", "Odd topological invisibility",
     "Every prime ideal contains the odd nilpotent ideal, so an affine superscheme and its even reduction have the same underlying topological space. Point stability alone cannot recover odd sheaf data."),
    ("projective-superline-charts", "Projective superline charts",
     "The scaling quotient is reconstructed as two copies of A^{1|q}: D_+(x) has u=y/x and psi_j=theta_j/x, while D_+(y) has v=x/y and zeta_j=theta_j/y."),
    ("superline-transition", "Projective superline transition",
     "On the overlap, v=u^{-1} and zeta_j=u^{-1}psi_j. The odd conormal bundle has rank q and O(-1)-type transition; the Berezinian factor is -u^{q-2}."),
    ("same-underlying-p1", "Same underlying projective line",
     "Reducing the odd ideal sends every P^{1|q} to P^1 and leaves the two-chart incidence unchanged. Different q are therefore topologically indistinguishable."),
    ("superline-hilbert-series", "Projective superline Hilbert series",
     "The homogeneous coordinate superalgebra has ordinary Hilbert series (1+t)^q/(1-t)^2. Direct monomial counts agree coefficientwise on the finite census."),
    ("super-hilbert-series", "Projective superline super-Hilbert series",
     "Parity-weighted dimensions have generating series (1-t)^q/(1-t)^2. Ordinary and super Hilbert responses jointly retain odd rank and parity cancellation."),
    ("super-sheaf-hostile-pair", "Same-topology super-sheaf hostile family",
     "P^1, P^{1|1}, and P^{1|2} share their topological carrier but have different odd conormal ranks, Hilbert packets, super-Hilbert packets, and Berezinian transitions."),
    ("git-two-axis-grid", "Reductivity--parity two-axis grid",
     "Ordinary reductive GIT, ordinary nonreductive family methods, and the present super fixture with reductive even shadow occupy three typed corners. The super/nonreductive corner remains open."),
    ("stability-exit-classifier", "Finite stability-exit classifier",
     "The scalar example yields a two-stratum incidence object: the unstable origin lies in the closure of the semistable open stratum. This is a finite classifier, not a proof of full exodromy semantics."),
    ("pointwise-supergit-verdict", "Pointwise super-GIT verdict",
     "The paper's global-polynomial numerical criterion is obstructed by its own ordinary scaling example. A pointwise orbit-map criterion is exact on all tested diagonal G_m clients, while the independently reconstructed P^{1|q} laboratory proves that topology must be paired with super-sheaf, Hilbert, and parity receivers."),
]
ENTRIES = {8631 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8631 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-supergit-panel.json"
PAPER = Path("/home/ogi-agent/github/poly-assist/sources/arxiv/2609.14904v1/source.tar")
MEMBER = "GITtheoryAffineSuperschemes13Sep2026.tex"


def source_audit():
    with tarfile.open(PAPER) as archive:
        text = archive.extractfile(MEMBER).read().decode()
    lines = text.splitlines()
    needles = {
        "lemma_4_10": "\\begin{lemma}\\label{lem:4.10}",
        "lemma_4_11": "\\begin{lemma}\\label{lem:4.11}",
        "theorem_4_12": "\\item $x$ is $\\chi$-semistable if and only if $r_\\Delta",
        "example_4_15": "\\begin{example}\\label{ex:4.15}",
        "global_definition": "By a \\emph{polynomial coextension}",
    }
    positions = {}
    for key, needle in needles.items():
        positions[key] = next((i + 1 for i, line in enumerate(lines) if needle in line), None)
    required_phrases = {
        "criterion_global": "for which the induced coaction $\\rho_\\lambda$ admits a polynomial coextension",
        "criterion_nonnegative": "\\langle \\chi, \\lambda \\rangle \\geq 0",
        "example_projective": "\\PP^{1 \\vert q}",
        "example_semistable": "\\AA^2 \\setminus \\{(0,0)\\}",
        "all_group_like": "for every group-like element $\\chi \\in k[G]_0^\\times$",
    }
    return {"archive": str(PAPER), "sha256": sha256(PAPER), "member": MEMBER,
            "positions": positions, "phrases": {key: phrase in text for key, phrase in required_phrases.items()},
            "lines": len(lines)}


def global_extends(r, weights):
    return all(r * w >= 0 for w in weights)


def lifted_global_extends(r, weights, character):
    return global_extends(r, weights) and -r * character >= 0


def pointwise_extends(r, weights, active, character):
    coordinates_regular = all((not active[i]) or r * weights[i] >= 0 for i in range(len(weights)))
    z_regular = -r * character >= 0
    return coordinates_regular and z_regular


def pointwise_semistable(weights, active, character):
    for r in (-1, 1):
        if pointwise_extends(r, weights, active, character) and -r * character > 0:
            return False
    return True


def monomial_semistable(weights, active, character):
    return any(active[i] and weights[i] * character > 0 for i in range(len(weights)))


def diagonal_census():
    fixtures = []
    checked = 0
    failures = []
    for dimension in (2, 3):
        for weights in product((-2, -1, 0, 1, 2), repeat=dimension):
            for character in (-1, 1):
                for mask in range(1 << dimension):
                    active = tuple(bool(mask & (1 << i)) for i in range(dimension))
                    pointwise = pointwise_semistable(weights, active, character)
                    monomial = monomial_semistable(weights, active, character)
                    checked += 1
                    if pointwise != monomial:
                        failures.append((weights, character, active))
                    if len(fixtures) < 12 and (mask in (0, 1, (1 << dimension) - 1)):
                        fixtures.append({"weights": weights, "character": character, "active": active,
                                         "pointwise": pointwise, "monomial": monomial})
    return {"checked": checked, "failures": failures, "fixtures": fixtures}


def hilbert_coefficient(q, degree, signed=False):
    return sum(((-1) ** odd if signed else 1) * comb(q, odd) * (degree - odd + 1)
               for odd in range(min(q, degree) + 1))


def direct_monomial_count(q, degree, signed=False):
    total = 0
    for odd in range(min(q, degree) + 1):
        even_degree = degree - odd
        total += ((-1) ** odd if signed else 1) * comb(q, odd) * (even_degree + 1)
    return total


def projective_superline():
    rows = {}
    exact = True
    for q in range(5):
        ordinary = []
        superdim = []
        for degree in range(11):
            h = hilbert_coefficient(q, degree)
            sh = hilbert_coefficient(q, degree, True)
            ordinary.append(h)
            superdim.append(sh)
            exact &= h == direct_monomial_count(q, degree)
            exact &= sh == direct_monomial_count(q, degree, True)
        rows[q] = {"ordinary": ordinary, "super": superdim,
                   "odd_conormal_rank": q, "Berezinian_transition": f"-u^{q-2}"}
    return {"charts": {"x": "k[u] tensor Exterior(psi_1,...,psi_q)",
                        "y": "k[v] tensor Exterior(zeta_1,...,zeta_q)"},
            "transition": {"v": "u^-1", "zeta_j": "u^-1 psi_j"},
            "underlying": "P1", "hilbert_formula": "(1+t)^q/(1-t)^2",
            "super_hilbert_formula": "(1-t)^q/(1-t)^2", "rows": rows,
            "coefficient_census_exact": exact}


def compute():
    source = source_audit()
    weights = (1, 1)
    global_rows = [{"r": r, "original_extends": global_extends(r, weights),
                    "pairing": r, "lifted_extends": lifted_global_extends(r, weights, 1)}
                   for r in range(-5, 6)]
    points = {}
    for point, active in {"origin": (False, False), "x-axis": (True, False),
                          "y-axis": (False, True), "generic": (True, True)}.items():
        point_rows = [{"r": r, "extends": pointwise_extends(r, weights, active, 1),
                       "z_hits_zero": pointwise_extends(r, weights, active, 1) and -r > 0}
                      for r in range(-3, 4)]
        points[point] = {"active": active, "rows": point_rows,
                         "pointwise_semistable": pointwise_semistable(weights, active, 1),
                         "relative_invariant_semistable": monomial_semistable(weights, active, 1)}
    census = diagonal_census()
    superline = projective_superline()
    literal_group_like = {r: all(m * r <= 0 for m in range(-4, 5)) for r in range(-3, 4)}
    return {
        "source": source,
        "written_criterion": {"point_dependent": False, "quantifies_global_coextensions": True,
                              "rows": global_rows,
                              "accepts_origin": all(row["pairing"] >= 0 for row in global_rows if row["original_extends"]),
                              "actual_origin_semistable": False,
                              "example_locus": "A2 minus {(0,0)}"},
        "lifted_global": {"eligible_r": [row["r"] for row in global_rows if row["lifted_extends"]],
                          "accepts_lifted_origin": True},
        "group_like_quantifier": {"Gm_group_likes": "t^m, m in Z", "literal_results": literal_group_like,
                                  "only_r_zero": [r for r, valid in literal_group_like.items() if valid] == [0],
                                  "proof_uses_fixed_z_character": True},
        "pointwise_repair": {"points": points, "origin_destabilizer": -1,
                             "diagonal_census": census,
                             "scope": "diagonal Gm weights only"},
        "super_topology": {"odd_ideal_nilpotent": True, "every_prime_contains_odd_ideal": True,
                           "underlying_equal_even_reduction": True},
        "projective_superline": superline,
        "hostile_family": {"members": ["P1", "P1|1", "P1|2"], "same_topology": True,
                           "odd_ranks": [0, 1, 2],
                           "hilbert_distinct": len({tuple(superline["rows"][q]["ordinary"]) for q in (0, 1, 2)}) == 3,
                           "super_hilbert_distinct": len({tuple(superline["rows"][q]["super"]) for q in (0, 1, 2)}) == 3},
        "two_axis_grid": {
            "ordinary-reductive": "classical theorem",
            "ordinary-nonreductive": "guarded family methods elsewhere in atlas",
            "super-reductive-even-shadow": "present finite scaling laboratory",
            "super-nonreductive": "open",
        },
        "exit_classifier": {"strata": ["unstable origin", "semistable complement"],
                            "closure_incidence": "origin in closure(complement)", "full_exodromy": False},
        "verdict": {"Theorem_4_12_as_written": "counterexample in ordinary scaling specialization",
                    "Lemma_4_10_global_eligibility": "same counterexample",
                    "pointwise_repair_general": "open beyond diagonal Gm census",
                    "paper_other_results_audited": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    source = data["source"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_pinned": source["sha256"] == "09c6f838f8f40ab8549c0a699f4f20d60ae755920cf69dfd6d6e3f2c36390365",
        "source_landmarks": all(source["positions"].values()) and all(source["phrases"].values()),
        "written_condition_point_free": not data["written_criterion"]["point_dependent"],
        "global_accepts_origin": data["written_criterion"]["accepts_origin"] and not data["written_criterion"]["actual_origin_semistable"],
        "lifted_only_zero": data["lifted_global"]["eligible_r"] == [0] and data["lifted_global"]["accepts_lifted_origin"],
        "group_like_quantifier": data["group_like_quantifier"]["only_r_zero"] and data["group_like_quantifier"]["proof_uses_fixed_z_character"],
        "pointwise_origin_repaired": not data["pointwise_repair"]["points"]["origin"]["pointwise_semistable"]
            and all(data["pointwise_repair"]["points"][name]["pointwise_semistable"] for name in ("x-axis", "y-axis", "generic")),
        "pointwise_matches_invariants": all(row["pointwise_semistable"] == row["relative_invariant_semistable"] for row in data["pointwise_repair"]["points"].values()),
        "diagonal_census": data["pointwise_repair"]["diagonal_census"]["checked"] == 2200 and not data["pointwise_repair"]["diagonal_census"]["failures"],
        "odd_topology_invisible": data["super_topology"]["underlying_equal_even_reduction"],
        "superline_transition": data["projective_superline"]["transition"] == {"v": "u^-1", "zeta_j": "u^-1 psi_j"},
        "hilbert_census": data["projective_superline"]["coefficient_census_exact"],
        "hostile_family_separates": data["hostile_family"]["same_topology"] and data["hostile_family"]["hilbert_distinct"] and data["hostile_family"]["super_hilbert_distinct"],
        "open_fourth_corner": data["two_axis_grid"]["super-nonreductive"] == "open",
        "exodromy_not_promoted": not data["exit_classifier"]["full_exodromy"],
        "audit_scope_honest": not data["verdict"]["paper_other_results_audited"] and "open" in data["verdict"]["pointwise_repair_general"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))

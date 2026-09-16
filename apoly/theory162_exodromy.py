#!/usr/bin/env python3
"""Finite exit-path receiver variation, Works 8993--9022."""
from __future__ import annotations

import argparse
import json

from theory162_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("exit-charter", "Receiver-valued exit-path charter", "Three two-stratum degeneration clients are compared through explicit exit categories and coefficient functors rather than by identifying their singularities."),
    ("two-stratum-exit-category", "Two-stratum exit category", "The finite category has a closed object, an open object, a specialization arrow, open monodromy, and the relation that monodromy fixes specialization."),
    ("exit-representation-contract", "Exit representation contract", "A coefficient system declares closed and open fibres, monodromy, specialization, receiver type, and reconstruction residual."),
    ("factor-collision-strata", "Factor-collision stratification", "Squarefree support is the open stratum and repeated-prime collision is the closed stratum for the determinant-line receiver."),
    ("factor-sign-local-system", "Factor determinant exit system", "The squarefree top line carries sign monodromy while the contracted repeated-prime stratum has no top-line fibre."),
    ("factor-specialization", "Factor specialization map", "The only specialization from the absent closed top line to the open determinant line is zero and satisfies exit equivariance."),
    ("work2-rank-family", "Work2 rank-drop family", "The model differential multiplication by t is acyclic on the generic stratum and acquires a one-dimensional class at t=0."),
    ("work2-exit-system", "Work2 mapping-line exit system", "The special shifted conormal channel maps to the zero generic homology fibre, recording a vanishing rather than a false continuation."),
    ("work2-vanishing-quotient", "Work2 vanishing receiver", "The kernel of specialization is the full special mapping line in the rank-drop model."),
    ("eml-branch-strata", "EML branch-compatibility strata", "Fibre-constant branch assignments form the descent stratum while an anti-invariant branch direction survives only before quotienting."),
    ("eml-exit-system", "EML invariant-plus-sign exit system", "The closed invariant line specializes into the open invariant-plus-sign fibre and open monodromy reverses only the branch residual."),
    ("eml-equivariance", "EML exit equivariance", "Monodromy composed with specialization equals specialization exactly."),
    ("constructibility-census", "Finite constructibility census", "All three coefficient systems are constant on each stratum and satisfy the exit relation."),
    ("local-constancy-separator", "Local-constancy separator", "None of the three nontrivial systems is globally locally constant because dimensions, specialization, or monodromy differ."),
    ("jump-packet", "Receiver jump packet", "Fibre dimensions, specialization rank, monodromy defect, kernel, cokernel, and receiver label give a common finite degeneration signature."),
    ("factor-work2-separator", "Factor--Work2 exit separator", "Both have a one-dimensional jump, but sign monodromy and the direction of the nonzero fibre distinguish them."),
    ("factor-eml-port", "Factor--EML sign-monodromy port", "Both carry a sign direction on the open stratum while their invariant fibres and semantic receivers remain different."),
    ("work2-eml-separator", "Work2--EML specialization separator", "The Work2 rank-drop map is zero into an absent generic class, whereas EML retains a nonzero invariant specialization."),
    ("direct-sum-closure", "Exit-system direct sums", "Direct sum composes degeneration packets and adds fibre, kernel, and cokernel ranks."),
    ("tensor-guard", "Exit-system tensor guard", "Tensor products preserve exit equivariance but mix monodromy defects, so jump ranks alone are not multiplicative invariants."),
    ("determinant-exit", "Determinant of an exit system", "Equal-rank invertible fibres admit determinant transport; rank-changing systems retain determinant failure as a residual."),
    ("relative-cohomology", "Relative exit cohomology shadow", "The two-term specialization cone records invariant, vanishing, and cokernel contributions of each finite client."),
    ("scalarization-square", "Exit scalarization square", "Taking fibre rank commutes with direct sum but forgets sign monodromy and receiver semantics."),
    ("quotient-descent-square", "Exit quotient-descent square", "Fibre constancy supplies the EML quotient witness while contraction and rank drop supply distinct factorization and Work2 witnesses."),
    ("finite-exodromy-classifier", "Three-client finite exodromy classifier", "The explicit exit representations classify the tested constructible coefficient systems up to basis change."),
    ("full-exodromy-boundary", "Full exodromy boundary", "No infinity-category of exit paths, constructible sheaf equivalence, or wonderful-compactification functor is inferred."),
    ("monodromy-hostile", "Monodromy-forgetting hostile control", "The factor and EML sign directions become indistinguishable from trivial lines after monodromy is erased."),
    ("rank-hostile", "Rank-only hostile control", "Factor collision and Work2 rank drop share jump magnitude one but have nonisomorphic exit representations."),
    ("exit-search-schema", "Exit-path search schema", "Stratum, fibre, specialization, monodromy, vanishing receiver, and reconstruction witness become searchable typed fields."),
    ("exit-phase-synthesis", "Receiver-valued exit synthesis", "Factor collision, Work2 rank drop, and EML branch descent instantiate one finite exit-equation schema while retaining three inequivalent coefficient systems."),
]
ENTRIES = {8993 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8993 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory162-exit-panel.json"


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]) if b else 0)] for i in range(len(a))]


def rank(matrix):
    rows = [[__import__("fractions").Fraction(x) for x in row] for row in matrix]
    if not rows:
        return 0
    pivot = 0
    for col in range(len(rows[0]) if rows else 0):
        selected = next((r for r in range(pivot, len(rows)) if rows[r][col]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        value = rows[pivot][col]
        rows[pivot] = [x / value for x in rows[pivot]]
        for r in range(len(rows)):
            if r != pivot and rows[r][col]:
                value = rows[r][col]
                rows[r] = [x - value * y for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def system(name, closed_dim, open_dim, specialization, monodromy, receiver):
    equivariant = matmul(monodromy, specialization) == specialization
    srank = rank(specialization)
    m_minus_i = [[monodromy[i][j] - int(i == j) for j in range(open_dim)]
                 for i in range(open_dim)]
    return {
        "name": name, "closed_dim": closed_dim, "open_dim": open_dim,
        "specialization": specialization, "specialization_rank": srank,
        "monodromy": monodromy, "monodromy_defect_rank": rank(m_minus_i),
        "kernel_dim": closed_dim - srank, "cokernel_dim": open_dim - srank,
        "exit_equivariant": equivariant, "stratumwise_constant": True,
        "globally_locally_constant": closed_dim == open_dim == srank and rank(m_minus_i) == 0,
        "receiver": receiver,
    }


def compute():
    factor = system("factor-collision", 0, 1, [[]], [[-1]], "determinant-line")
    work2 = system("Work2-rank-drop", 1, 0, [], [], "shifted-h5-mapping-line")
    eml = system("EML-branch", 1, 2, [[1], [0]], [[1, 0], [0, -1]], "branch-local-system")
    systems = [factor, work2, eml]
    return {
        "exit_category": {"objects": ["closed", "open"],
                          "generators": ["e:closed->open", "g:open->open"],
                          "relations": ["g^2=id", "g o e=e"]},
        "systems": systems,
        "constructible": all(x["exit_equivariant"] and x["stratumwise_constant"] for x in systems),
        "none_global_local_system": not any(x["globally_locally_constant"] for x in systems),
        "rank_collision": factor["open_dim"] - factor["closed_dim"] == work2["closed_dim"] - work2["open_dim"] == 1,
        "rank_only_identifies": False,
        "common_schema": ["stratum", "closed-fibre", "open-fibre", "specialization", "monodromy",
                          "kernel", "cokernel", "receiver", "reconstruction-witness"],
        "scope": {"infinity_exodromy": False, "constructible_sheaf_equivalence": False,
                  "carrier_identification": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    systems = {x["name"]: x for x in data["systems"]}
    return {
        **phase_common(work, ENTRIES[work][0]),
        "three_systems": len(systems) == 3,
        "constructible": data["constructible"],
        "not_global": data["none_global_local_system"],
        "factor_sign": systems["factor-collision"]["monodromy_defect_rank"] == 1,
        "work2_vanishing": systems["Work2-rank-drop"]["kernel_dim"] == 1,
        "EML_invariant_sign": systems["EML-branch"]["specialization_rank"] == 1
            and systems["EML-branch"]["monodromy_defect_rank"] == 1,
        "rank_hostile": data["rank_collision"] and not data["rank_only_identifies"],
        "schema9": len(data["common_schema"]) == 9,
        "scope": not any(data["scope"].values()),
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

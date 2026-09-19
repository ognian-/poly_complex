#!/usr/bin/env python3
"""Jones targets, Kauffman loop cocycle, and a contractible bar receiver."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter

from theory200_math import identity_pairing, tl_multiply
from theory207_parabolic import action_data
from theory208_common import ROOT, digest, finalize_panel, load, seal, write_json


def multiplication_packet(n):
    action = action_data(n)
    diagrams = action["diagrams"]
    index = {diagram: position for position, diagram in enumerate(diagrams)}
    identity = index[identity_pairing(n)]
    targets, loops = [], []
    for left in diagrams:
        target_row, loop_row = [], []
        for right in diagrams:
            loop, target = tl_multiply(n, left, right)
            target_row.append(index[target])
            loop_row.append(loop)
        targets.append(target_row)
        loops.append(loop_row)
    target_associative = True
    cocycle = True
    failures = []
    for left, middle, right in itertools.product(range(len(diagrams)), repeat=3):
        lm = targets[left][middle]
        mr = targets[middle][right]
        target_ok = targets[lm][right] == targets[left][mr]
        cocycle_ok = (loops[left][middle] + loops[lm][right] ==
                      loops[middle][right] + loops[left][mr])
        if not target_ok or not cocycle_ok:
            failures.append([left, middle, right, target_ok, cocycle_ok])
            target_associative = target_associative and target_ok
            cocycle = cocycle and cocycle_ok
    normalized = all(loops[identity][value] == 0 and loops[value][identity] == 0
                     for value in range(len(diagrams)))
    extension_associative = True
    for left, middle, right in itertools.product(range(len(diagrams)), repeat=3):
        for a, b, c in ((-1, 0, 2), (0, 0, 0), (3, -2, 1)):
            lm = targets[left][middle]
            mr = targets[middle][right]
            left_degree = a + b + loops[left][middle] + c + loops[lm][right]
            right_degree = a + b + c + loops[middle][right] + loops[left][mr]
            extension_associative = extension_associative and (
                targets[lm][right] == targets[left][mr] and left_degree == right_degree)
    return {
        "n": n,
        "size": len(diagrams),
        "identity": identity,
        "target_table": targets,
        "loop_cocycle_table": loops,
        "target_table_digest": digest(targets),
        "loop_table_digest": digest(loops),
        "target_associative": target_associative,
        "cocycle_identity": cocycle,
        "normalized": normalized,
        "twisted_extension_associative": extension_associative,
        "triple_count": len(diagrams) ** 3,
        "failure_count": len(failures),
    }


def add_chain(target, source, scale=1):
    for basis, coefficient in source.items():
        target[basis] = target.get(basis, 0) + scale * coefficient
        if not target[basis]:
            del target[basis]
    return target


def boundary_basis(basis, target_table):
    """Augmented right bar B(M,M,*): basis has coefficient followed by bars."""
    if not basis:
        return {}
    if len(basis) == 1:
        return {(): 1}
    result = {}
    for face in range(len(basis)):
        if face == len(basis) - 1:
            image = basis[:-1]
        else:
            image = (basis[:face] +
                     (target_table[basis[face]][basis[face + 1]],) +
                     basis[face + 2:])
        result[image] = result.get(image, 0) + (-1) ** face
        if not result[image]:
            del result[image]
    return result


def boundary(chain, target_table):
    result = {}
    for basis, coefficient in chain.items():
        add_chain(result, boundary_basis(basis, target_table), coefficient)
    return result


def extra_degeneracy(chain, identity):
    return {(identity,) + basis: coefficient for basis, coefficient in chain.items()}


def bar_contraction(packet, maximum_degree=3):
    table, identity, size = (packet["target_table"], packet["identity"], packet["size"])
    checked, failures = 0, []
    for degree in range(-1, maximum_degree + 1):
        bases = [()] if degree == -1 else itertools.product(range(size), repeat=degree + 1)
        for basis in bases:
            basis = tuple(basis)
            chain = {basis: 1}
            dh = boundary(extra_degeneracy(chain, identity), table)
            hd = extra_degeneracy(boundary(chain, table), identity)
            total = add_chain(dict(dh), hd)
            checked += 1
            if total != chain:
                failures.append({"degree": degree, "basis": list(basis),
                                 "result": [[list(key), value]
                                            for key, value in sorted(total.items())]})
    return {
        "receiver": "augmented right two-sided bar B(M,M,*)",
        "maximum_checked_degree": maximum_degree,
        "basis_identities_checked": checked,
        "failure_count": len(failures),
        "identity": "d h + h d = id",
        "extra_degeneracy": "h(m0|...|mq)=1|m0|...|mq; h(*)=1",
        "scope_stop": "this contracts the free-ended bar receiver, not BM and not the reduced cube-theta receiver",
    }


def sphere_loop_pairing():
    planar = load("theory206-planar.json")
    coherence = load("theory207-coherence.json")
    relations = {str(row["address"]): row for row in planar["relation_cells"]}
    chain = coherence["exceptional_occurrence_sphere"]["chain"]
    contributions = []
    for address, coefficient in sorted(chain.items(), key=lambda row: int(row[0])):
        relation = relations[str(address)]
        contributions.append({
            "face": int(address), "coefficient": coefficient,
            "kind": relation["kind"], "scalar_defect": relation["scalar_defect"],
            "contribution": coefficient * relation["scalar_defect"],
        })
    return {
        "source_chain_digest": digest(chain),
        "contributions": contributions,
        "signed_loop_charge": sum(row["contribution"] for row in contributions),
        "quadratic_faces": sum(row["kind"] == "quadratic" for row in contributions),
        "nonzero_scalar_faces": sum(row["scalar_defect"] != 0 for row in contributions),
        "verdict": "the occurrence sphere is not the scalar loop-cocycle class",
        "candidate_only": "a coherence transgression requires a constructed chain comparison",
    }


def build(write=False):
    packets = [multiplication_packet(n) for n in range(3, 7)]
    local = packets[0]
    bar = bar_contraction(local)
    pairing = sphere_loop_pairing()
    j3 = {
        "carrier": "Jones monoid J3",
        "size": local["size"],
        "identity": local["identity"],
        "target_table": local["target_table"],
        "loop_cocycle_table": local["loop_cocycle_table"],
        "normal_form_labels": ["five planar pairings retained by diagram digest"],
    }
    sources = [
        {
            "title": "Kauffman Monoids",
            "authors": "M. Borisavljevic, K. Dosen, Z. Petric",
            "url": "https://arxiv.org/abs/math/0008187",
            "used_for": "source-authorized diagram/monoid isomorphism and normal forms",
            "not_used_for": "native cube-theta comparison",
        },
        {
            "title": "Higher-dimensional normalisation strategies for acyclicity",
            "authors": "Y. Guiraud, P. Malbos",
            "url": "https://arxiv.org/abs/1011.0558",
            "used_for": "source-scoped acyclic-polygraph comparison target",
            "not_used_for": "automatic completeness of this custom TL receiver",
        },
        {
            "title": "Convergent presentations and polygraphic resolutions of associative algebras",
            "authors": "Y. Guiraud, E. Hoffbeck, P. Malbos",
            "url": "https://arxiv.org/abs/1406.0815",
            "used_for": "source-scoped resolution architecture",
            "not_used_for": "a constructed deformation retract in Theory208",
        },
    ]
    result = seal({
        "schema": "Theory208-Kauffman-cocycle-bar-v1",
        "j3": j3,
        "finite_cocycle_audits": [
            {key: row[key] for key in (
                "n", "size", "identity", "target_table_digest", "loop_table_digest",
                "target_associative", "cocycle_identity", "normalized",
                "twisted_extension_associative", "triple_count", "failure_count")}
            for row in packets
        ],
        "twisted_extension": {
            "carrier": "J_n x Z",
            "multiplication": "(a,r)(b,s)=(ab,r+s+c(a,b))",
            "central_generator": "one deleted contractible circle",
            "associativity_witness": "normalized two-cocycle identity",
        },
        "augmented_bar": bar,
        "exceptional_sphere_loop_pairing": pairing,
        "coherence_transgression": {
            "status": "candidate",
            "needed_map": "bar/polygraphic chains -> addressed cube-theta chains",
            "guard": "zero scalar pairing is negative evidence, not a lift",
        },
        "source_contract": sources,
        "receiver_ladder": [
            "Jones target monoid", "Kauffman loop extension",
            "augmented free-ended bar", "coherent polygraphic resolution",
            "reduced addressed cube-theta receiver",
        ],
        "first_information_loss": "coherent normalization path -> reduced incidence chain",
        "automatic_promotions": 0,
    })
    checks = {
        "J3_has_five_elements": local["size"] == 5,
        "four_exact_clients": [row["n"] for row in packets] == [3, 4, 5, 6],
        "all_target_tables_associative": all(row["target_associative"] for row in packets),
        "all_loop_tables_are_cocycles": all(row["cocycle_identity"] for row in packets),
        "all_cocycles_normalized": all(row["normalized"] for row in packets),
        "all_twisted_extensions_associative": all(
            row["twisted_extension_associative"] for row in packets),
        "no_triple_failures": sum(row["failure_count"] for row in packets) == 0,
        "bar_contraction_through_degree_three": bar["maximum_checked_degree"] == 3 and
            bar["failure_count"] == 0,
        "sphere_has_four_quadratic_faces": pairing["quadratic_faces"] == 4,
        "sphere_loop_pairing_is_zero": pairing["signed_loop_charge"] == 0,
        "scalar_identification_rejected": "not the scalar" in pairing["verdict"],
        "comparison_not_constructed": result["coherence_transgression"]["status"] == "candidate",
    }
    panel = finalize_panel({
        "schema": "Theory208-Kauffman-cocycle-bar-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory208-cocycle.json", result)
        write_json(ROOT / "theory208-cocycle-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "cocycle_clients": result["finite_cocycle_audits"],
        "sphere_loop_charge": result["exceptional_sphere_loop_pairing"]["signed_loop_charge"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

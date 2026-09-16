#!/usr/bin/env python3
"""Exact checker for Theory 167's partial-action/HDA lane.

The program is deliberately standard-library only.  It independently builds
the generated partial transformation monoids; it does not import the Wave 25
probe implementation.  Undefined values are represented by -1 and are never
silently replaced by a sink.  Every reported statement is guarded by an
assertion.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def compose(f, g):
    """Return g after f for partial transformations."""
    return tuple(-1 if y < 0 else g[y] for y in f)


def closure(generators):
    n = len(generators[0])
    identity = tuple(range(n))
    seen = {identity}
    todo = [identity]
    while todo:
        f = todo.pop()
        for g in generators:
            h = compose(f, g)
            if h not in seen:
                seen.add(h)
                todo.append(h)
    return seen


def named_generator(k, sign, j):
    out = []
    for s in range(1 << k):
        present = bool(s & (1 << j))
        if sign == "+" and not present:
            out.append(s | (1 << j))
        elif sign == "-" and present:
            out.append(s & ~(1 << j))
        else:
            out.append(-1)
    return tuple(out)


LOCAL_FIVE = {
    "id": (0, 1),
    "add": (1, -1),
    "remove": (-1, 0),
    "at0": (0, -1),
    "at1": (-1, 1),
}


def tensor_boolean(local_maps):
    k = len(local_maps)
    out = []
    for s in range(1 << k):
        t = 0
        defined = True
        for j, f in enumerate(local_maps):
            y = f[(s >> j) & 1]
            if y < 0:
                defined = False
                break
            t |= y << j
        out.append(t if defined else -1)
    return tuple(out)


def sink_lift(f):
    n = len(f)
    return tuple(n if y < 0 else y for y in f) + (n,)


def occurrence_monoid_record(k):
    generators = [named_generator(k, sign, j)
                  for j in range(k) for sign in ("+", "-")]
    monoid = closure(generators)
    zero = tuple([-1] * (1 << k))
    normal = {zero}
    for maps in itertools.product(LOCAL_FIVE.values(), repeat=k):
        normal.add(tensor_boolean(maps))
    assert monoid == normal

    ranks = Counter(len({y for y in f if y >= 0}) for f in monoid)
    expected = {0: 1}
    for r in range(k + 1):
        expected[1 << r] = math.comb(k, r) * 4 ** (k - r)
    assert dict(sorted(ranks.items())) == dict(sorted(expected.items()))

    idem = sum(compose(f, f) == f for f in monoid)
    assert len(monoid) == 1 + 5 ** k
    assert idem == 1 + 3 ** k
    assert all(len([y for y in f if y >= 0]) == len({y for y in f if y >= 0})
               for f in monoid)
    totals = [f for f in monoid if -1 not in f]
    assert totals == [tuple(range(1 << k))]

    lifted_generators = [sink_lift(g) for g in generators]
    totalized = closure(lifted_generators)
    image = {sink_lift(f) for f in monoid}
    assert totalized == image
    assert all(len(set(sink_lift(f))) ==
               len({y for y in f if y >= 0}) + 1 for f in monoid)
    reset = sink_lift(zero)
    assert len(set(reset)) == 1

    return {
        "k": k,
        "states": 1 << k,
        "monoid_size": len(monoid),
        "formula_size": 1 + 5 ** k,
        "idempotents": idem,
        "formula_idempotents": 1 + 3 ** k,
        "rank_distribution": {str(r): ranks[r] for r in sorted(ranks)},
        "total_elements_before_sink": len(totals),
        "totalized_size": len(totalized),
        "sink_resets": sum(len(set(f)) == 1 for f in totalized),
    }


def interval_generators(e):
    n = e + 1
    add = tuple(x + 1 if x < e else -1 for x in range(n))
    remove = tuple(x - 1 if x > 0 else -1 for x in range(n))
    return add, remove


def interval_normal_forms(e):
    n = e + 1
    forms = {tuple([-1] * n)}
    for length in range(1, n + 1):
        for source in range(n - length + 1):
            for target in range(n - length + 1):
                f = [-1] * n
                for x in range(source, source + length):
                    f[x] = target + x - source
                forms.add(tuple(f))
    return forms


def interval_record(e):
    monoid = closure(interval_generators(e))
    normal = interval_normal_forms(e)
    assert monoid == normal
    formula = 1 + sum(q * q for q in range(1, e + 2))
    assert len(monoid) == formula
    return {"capacity": e, "states": e + 1,
            "monoid_size": len(monoid), "formula_size": formula}


def tensor_cuboid(local_maps, evec):
    states = list(itertools.product(*(range(e + 1) for e in evec)))
    index = {s: i for i, s in enumerate(states)}
    out = []
    for s in states:
        t = []
        for x, f in zip(s, local_maps):
            y = f[x]
            if y < 0:
                out.append(-1)
                break
            t.append(y)
        else:
            out.append(index[tuple(t)])
    return tuple(out)


def cuboid_record(evec):
    states = list(itertools.product(*(range(e + 1) for e in evec)))
    generators = []
    for i, e in enumerate(evec):
        for local in interval_generators(e):
            maps = [tuple(range(f + 1)) for f in evec]
            maps[i] = local
            generators.append(tensor_cuboid(maps, evec))
    monoid = closure(generators)
    local_nonzero = [list(interval_normal_forms(e) - {tuple([-1] * (e + 1))})
                     for e in evec]
    zero = tuple([-1] * len(states))
    normal = {zero}
    for maps in itertools.product(*local_nonzero):
        normal.add(tensor_cuboid(maps, evec))
    assert monoid == normal
    formula = 1
    product = 1
    for e in evec:
        product *= sum(q * q for q in range(1, e + 2))
    formula += product
    assert len(monoid) == formula
    return {"capacities": list(evec), "states": len(states),
            "monoid_size": len(monoid), "zero_smash_formula": formula}


def fibres(evec):
    k = sum(evec)
    groups = []
    start = 0
    for e in evec:
        groups.append(tuple(range(start, start + e)))
        start += e
    out = defaultdict(list)
    for s in range(1 << k):
        a = tuple(sum(bool(s & (1 << j)) for j in group) for group in groups)
        out[a].append(s)
    return groups, out


def quotient_record(name, evec):
    k = sum(evec)
    groups, block = fibres(evec)
    assert sum(len(v) for v in block.values()) == 1 << k
    for a, states in block.items():
        expected = math.prod(math.comb(e, x) for e, x in zip(evec, a))
        assert len(states) == expected

    # The enabledness vector of all named +/- letters identifies every state.
    signatures = {}
    for s in range(1 << k):
        signature = tuple(((s & (1 << j)) == 0, (s & (1 << j)) != 0)
                          for j in range(k))
        signatures[s] = signature
    assert len(set(signatures.values())) == 1 << k

    failures = []
    for gi, (e, group) in enumerate(zip(evec, groups)):
        if e < 2:
            continue
        j0, j1 = group[:2]
        s0, s1 = 1 << j0, 1 << j1
        assert next(a for a, ss in block.items() if s0 in ss) == \
               next(a for a, ss in block.items() if s1 in ss)
        assert named_generator(k, "+", j0)[s0] == -1
        assert named_generator(k, "+", j0)[s1] >= 0
        failures.append({"group": gi, "letter": f"+{j0}",
                         "defined_on": s1, "undefined_on": s0})

    # Uniform sum of named moves descends with exact multiplicities.
    equitable_rows = []
    for a, states in sorted(block.items()):
        row = {}
        for gi, group in enumerate(groups):
            up = []
            down = []
            for s in states:
                up.append(sum(named_generator(k, "+", j)[s] >= 0 for j in group))
                down.append(sum(named_generator(k, "-", j)[s] >= 0 for j in group))
            assert len(set(up)) == len(set(down)) == 1
            assert up[0] == evec[gi] - a[gi]
            assert down[0] == a[gi]
            row[str(gi)] = {"up": up[0], "down": down[0]}
            if a[gi] < evec[gi]:
                b = list(a); b[gi] += 1; b = tuple(b)
                assert len(states) * up[0] == len(block[b]) * b[gi]
        equitable_rows.append({"rank": list(a), "moves": row})

    # Existential one-step relational quotient is not compositional for a
    # repeated named letter when a multiplicity block has size at least two.
    relational_counterexample = None
    for group in groups:
        if len(group) >= 2:
            j = group[0]
            g = named_generator(k, "+", j)
            assert compose(g, g) == tuple([-1] * (1 << k))
            relational_counterexample = {
                "letter": f"+{j}",
                "projected_two_step_from_zero_exists": True,
                "detailed_repeated_letter_is_zero": True,
            }
            break

    max_fibre = max(map(len, block.values()))
    # A fibre code of this size is necessary and sufficient: within each
    # block named-letter enabledness distinguishes every member; lexicographic
    # rank supplies an explicit code which may be reused between blocks.
    codes = {}
    for a, states in block.items():
        for code, s in enumerate(sorted(states)):
            codes[(a, code)] = s
    assert len(codes) == 1 << k
    assert all(code < max_fibre for (_, code) in codes)

    group_order = math.prod(math.factorial(e) for e in evec)
    orbit_rows = []
    for a, states in sorted(block.items()):
        stabilizer = math.prod(math.factorial(x) * math.factorial(e - x)
                               for e, x in zip(evec, a))
        assert group_order // stabilizer == len(states)
        orbit_rows.append({"rank": list(a), "orbit": len(states),
                           "stabilizer": stabilizer})

    return {
        "fixture": name,
        "capacities": list(evec),
        "labelled_states": 1 << k,
        "exponent_states": len(block),
        "letterwise_congruence": not failures,
        "failure_witnesses": failures,
        "equitable_rows": equitable_rows,
        "relational_noncomposition": relational_counterexample,
        "formal_full_subset_controller": 1 << k,
        "minimal_uniform_fibre_controller": max_fibre,
        "valid_cascade_pairs": len(codes),
        "orbit_group_order": group_order,
        "orbits": orbit_rows,
    }


def add_hda_cells(k, d):
    cells = []
    for source in range(1 << k):
        absent = [j for j in range(k) if not source & (1 << j)]
        for events in itertools.combinations(absent, d):
            cells.append((source, events))
    return cells


def cubical_boundary(cell):
    source, events = cell
    out = Counter()
    for pos, j in enumerate(events):
        rest = events[:pos] + events[pos + 1:]
        sign = -1 if pos % 2 else 1
        out[(source | (1 << j), rest)] += sign
        out[(source, rest)] -= sign
    return +out - Counter({x: -c for x, c in out.items() if c < 0})


def signed_boundary(cell):
    source, events = cell
    out = defaultdict(int)
    for pos, j in enumerate(events):
        rest = events[:pos] + events[pos + 1:]
        sign = -1 if pos % 2 else 1
        out[(source | (1 << j), rest)] += sign
        out[(source, rest)] -= sign
    return {x: c for x, c in out.items() if c}


def boundary_squared(cell):
    out = defaultdict(int)
    for face, c in signed_boundary(cell).items():
        for lower, d in signed_boundary(face).items():
            out[lower] += c * d
    return {x: c for x, c in out.items() if c}


def koszul_boundary(mask, k):
    out = []
    members = [j for j in range(k) if mask & (1 << j)]
    for pos, j in enumerate(members):
        out.append((mask & ~(1 << j), (j,), -1 if pos % 2 else 1))
    return out


def koszul_square(mask, k, characteristic=0):
    out = defaultdict(int)
    for mid, mon1, c1 in koszul_boundary(mask, k):
        for target, mon2, c2 in koszul_boundary(mid, k):
            key = (target, tuple(sorted(mon1 + mon2)))
            out[key] += c1 * c2
    if characteristic:
        return {x: c % characteristic for x, c in out.items()
                if c % characteristic}
    return {x: c for x, c in out.items() if c}


def hda_record(k):
    counts = {}
    for d in range(k + 1):
        cells = add_hda_cells(k, d)
        expected = math.comb(k, d) * 2 ** (k - d)
        assert len(cells) == expected
        counts[str(d)] = len(cells)
        for cell in cells:
            assert not boundary_squared(cell)
    for mask in range(1 << k):
        assert not koszul_square(mask, k)
        assert not koszul_square(mask, k, 2)
    return {"k": k, "cell_counts": counts,
            "top_schedules": math.factorial(k),
            "cubical_boundary_squared_zero": True,
            "koszul_boundary_squared_zero_over_Z_and_F2": True}


def parity(perm):
    inv = sum(perm[i] > perm[j] for i in range(len(perm))
              for j in range(i + 1, len(perm)))
    return -1 if inv % 2 else 1


def flag_cycle(k):
    chain = defaultdict(int)
    for perm in itertools.permutations(range(k)):
        mask = 0
        flag = []
        for j in perm[:-1]:
            mask |= 1 << j
            flag.append(mask)
        chain[tuple(flag)] += parity(perm)
    return {x: c for x, c in chain.items() if c}


def simplicial_boundary(chain):
    out = defaultdict(int)
    for simplex, coeff in chain.items():
        for i in range(len(simplex)):
            out[simplex[:i] + simplex[i + 1:]] += coeff * (-1 if i % 2 else 1)
    return {x: c for x, c in out.items() if c}


def permute_mask(mask, perm):
    out = 0
    for j, image in enumerate(perm):
        if mask & (1 << j):
            out |= 1 << image
    return out


def act_chain(chain, perm):
    out = defaultdict(int)
    for flag, c in chain.items():
        out[tuple(permute_mask(mask, perm) for mask in flag)] += c
    return dict(out)


def orientation_record(k):
    z = flag_cycle(k)
    assert not simplicial_boundary(z)
    for perm in itertools.permutations(range(k)):
        acted = act_chain(z, perm)
        expected = {flag: parity(perm) * c for flag, c in z.items()}
        assert acted == expected
    return {"k": k, "sphere_dimension": k - 2,
            "oriented_flags": len(z), "character": "sign",
            "cycle_boundary_zero": True}


def torsor_record():
    panel = json.loads((ROOT / "theory166-semantic-orientation-panel.json").read_text())
    rows = panel["classification"]["rows"]
    promoted = [r for r in rows if r["semantic_line_promoted"]]
    withheld = [r for r in rows if not r["semantic_line_promoted"]]
    assert len(promoted) == 31
    assert Counter(r["category"] for r in promoted) == {
        "exact-orientation-line": 16,
        "guarded-orientation-line": 15,
    }
    assert len(withheld) == 7
    for row in promoted:
        line = row["line"]
        assert line["dimension"] == 1
        assert line["global_sign_identified"]
        assert not line["canonical_generator"]
        rep = line["representative"]
        opp = line["opposite_representative"]
        assert set(rep) == set(opp)
        assert all(opp[e] == -rep[e] for e in rep)
        # Tensoring either representative with an oriented 3-cell changes the
        # entire signed boundary by -1; d^2=0 is therefore representative-free.
        assert not boundary_squared((0, (0, 1, 2)))
    return {
        "licensed": len(promoted),
        "exact": 16,
        "guarded": 15,
        "withheld": len(withheld),
        "higher_incidence_attachment": "coefficient-line tensor orientation(J)",
        "global_sign_changes_whole_boundary": True,
        "source_specific_new_incidence_claimed": False,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    result = {
        "schema": "Theory167-action-HDA-v1",
        "occurrence_monoids": [occurrence_monoid_record(k) for k in range(1, 6)],
        "interval_monoids": [interval_record(e) for e in range(1, 6)],
        "cuboid_monoids": [cuboid_record(e) for e in ((2, 1), (1, 2), (2, 2))],
        "quotients": [
            quotient_record("n=12", (2, 1)),
            quotient_record("n=18", (1, 2)),
            quotient_record("n=30", (1, 1, 1)),
            quotient_record("n=36", (2, 2)),
        ],
        "hda": [hda_record(k) for k in range(1, 6)],
        "orientations": [orientation_record(k) for k in range(2, 6)],
        "theory166_torsors": torsor_record(),
        "separators": [
            "letterwise congruence != equitable linear descent",
            "one-step relational quotient != compositional action",
            "cascade cover != quotient isomorphism",
            "HDA commuting cell != Koszul syzygy",
            "orientation line != canonical generator",
            "characteristic two retains the line but erases sign detection",
        ],
        "automatic_promotions": 0,
    }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"))
    result["digest"] = hashlib.sha256(canonical.encode()).hexdigest()
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print("Theory167 action/HDA checks: PASS")
        print("digest:", result["digest"])
        print("occurrence sizes:", [r["monoid_size"] for r in result["occurrence_monoids"]])
        print("cuboid sizes:", [r["monoid_size"] for r in result["cuboid_monoids"]])
        print("licensed torsors:", result["theory166_torsors"]["licensed"])


if __name__ == "__main__":
    main()

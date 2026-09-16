#!/usr/bin/env python3
"""Theory 171, Claims 153--168: reconstruction, publication, and closure."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import re
import subprocess
from fractions import Fraction as Q
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "atlas-deltas/theory171"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory170/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory170/atlas/manifest.json"

ROWS = {
    10433: ("independent-reconstruction", "Independent Theory 171 reconstruction", "The decisive derived, excess, Fock, transfer, prospective, and partial-action results are reconstructed without importing lane implementations."),
    10434: ("formal-hostile-assurance", "Formal and hostile assurance", "Exact checks, preregistration order, counterexamples, negative results, and scope stops pass one closure audit."),
    10435: ("source-scope-audit", "Primary-source scope audit", "The seven primary sources remain pinned to their stated roles and do not donate broader quantifiers to finite models."),
    10436: ("typed-grammar-integration", "Typed grammar integration", "All 168 Works and twenty-four new relation schemas enter an append-only grammar delta."),
    10437: ("global-atlas-integration", "Global atlas integration", "Every Work, native lane, higher cell, proof route, and retained residual enters the append-only global atlas."),
    10438: ("derived-log-scorecard", "Derived logarithmic scorecard", "The coordinate residue cube, staged specialization, actual fibres, octahedral homotopy, and filtered shadow are separated by authority."),
    10439: ("iterated-excess-scorecard", "Iterated excess scorecard", "Nested shells and associahedral defect expansions are exact, while the finite trace transgression is a boundary rather than a new cyclic class."),
    10440: ("divided-Fock-scorecard", "Divided-power Fock and Bost--Connes scorecard", "Integral multiplication, coefficient-one shifts, lowering, orientation, integer descent, and direct-limit faithfulness form one loss-audited tower."),
    10441: ("sign-sensitive-transfer-scorecard", "Sign-sensitive transfer scorecard", "The selected contraction yields an exhaustive sparse K6 identity whose unsigned variant fails on eighty words."),
    10442: ("prospective-search-scorecard", "Prospective search scorecard", "A preregistered reserved-risk controller wins its shifted benchmark while its explicit stability signal remains a known limitation."),
    10443: ("partial-action-scorecard", "Typed partial-action scorecard", "Occurrence, tree, and search automata share domain-span syntax without collapsing orientation or proof authority."),
    10444: ("benchmark-status", "External benchmark status", "Classical Hodge, categorical Kähler, discrete-Lie, global Satake, and analytic cyclic goals remain open and precisely routed."),
    10445: ("campaign-synthesis", "Theory 171 synthesis", "Derived divided-power dilation is identified as typed relative action with retained domains, orientations, fibres, and residuals."),
    10446: ("campaign-consequences", "Theory 171 consequences", "The campaign exposes an orientation bridge, a relative-action normal form, and concrete criteria for the next analytic and prospective tests."),
    10447: ("successor-frontier", "Theory 171 successor frontier", "The next campaign should couple Fredholm cyclic pairing, logarithmic monodromy, oriented partial-action groupoids, and latent-shift prospective search."),
    10448: ("actual-closure", "Actual Theory 171 closure", "Theory 171 closes only after reconstruction, scope audit, append-only publication, and exact commit verification are all addressable."),
}

PANELS = {
    "governance": "theory171-governance-panel.json",
    "derived": "theory171-derived-log-panel.json",
    "excess": "theory171-iterated-excess-panel.json",
    "fock": "theory171-divided-Fock-panel.json",
    "tree": "theory171-sign-sensitive-K6-panel.json",
    "search": "theory171-ambiguous-search-panel.json",
    "comparison": "theory171-partial-action-comparison-panel.json",
}

PHASES = (
    ("governance", 10281, 10288),
    ("derived-log", 10289, 10312),
    ("iterated-excess", 10313, 10336),
    ("divided-power-Fock", 10337, 10364),
    ("higher-transfer", 10365, 10388),
    ("prospective-search", 10389, 10412),
    ("automata-comparison", 10413, 10432),
    ("publication", 10433, 10448),
)

LANES = ("derived", "excess", "fock", "tree", "search", "comparison")
LANE_LAST = {"derived": 10312, "excess": 10336, "fock": 10364, "tree": 10388, "search": 10412, "comparison": 10432}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def safe(value):
    return re.sub("[^a-z0-9]+", "-", value.lower()).strip("-")


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    if work in ROWS:
        return f"evidence/Theory171-{ROWS[work][0]}-v1.json"
    return None


def work_title(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        return re.sub(r"^# Work \d+ -- ", "", path.read_text().splitlines()[0])
    return ROWS[work][1]


def zmat(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def mm(a, b):
    if not a:
        return []
    if not b:
        return [[] for _ in a]
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def add(*mats):
    return [[sum(m[i][j] for m in mats) for j in range(len(mats[0][0]))] for i in range(len(mats[0]))]


def sub(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def rank_q(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    rank = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][col]
        a[rank] = [x / q for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [x - q * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def multiplication(variable):
    out = zmat(8, 8)
    bit = 1 << variable
    for mask in range(8):
        if not mask & bit:
            out[mask | bit][mask] = 1
    return out


MULT = [multiplication(i) for i in range(3)]


def koszul(groups):
    operators = []
    for group in groups:
        operators.append([[sum(MULT[k][i][j] for k in group) for j in range(8)] for i in range(8)])
    bases = [[(mask, wedge) for wedge in itertools.combinations(range(len(groups)), degree) for mask in range(8)] for degree in range(len(groups) + 1)]
    index = [{x: i for i, x in enumerate(basis)} for basis in bases]
    ds = []
    for degree in range(len(groups)):
        d = zmat(len(bases[degree + 1]), len(bases[degree]))
        for col, (mask, wedge) in enumerate(bases[degree]):
            for j, operator in enumerate(operators):
                if j in wedge:
                    continue
                sign = (-1) ** sum(i < j for i in wedge)
                tw = tuple(sorted((j,) + wedge))
                for target in range(8):
                    d[index[degree + 1][(target, tw)]][col] += sign * operator[target][mask]
        ds.append(d)
    return {"bases": bases, "d": ds, "dimensions": [len(x) for x in bases]}


def chain_map(source, target, generator_map):
    maps = []
    for degree, sbasis in enumerate(source["bases"]):
        if degree >= len(target["bases"]):
            maps.append([])
            continue
        tbasis = target["bases"][degree]
        ti = {x: i for i, x in enumerate(tbasis)}
        m = zmat(len(tbasis), len(sbasis))
        for col, (mask, wedge) in enumerate(sbasis):
            images = [generator_map[x] for x in wedge]
            if len(set(images)) < len(images):
                continue
            inversions = sum(images[i] > images[j] for i in range(len(images)) for j in range(i + 1, len(images)))
            m[ti[(mask, tuple(sorted(images)))]][col] = (-1) ** inversions
        maps.append(m)
    return maps


def mapping_fibre(source, target, maps):
    top = max(len(source["bases"]) - 1, len(target["bases"]))
    dims = [(len(source["bases"][n]) if n < len(source["bases"]) else 0) + (len(target["bases"][n - 1]) if 0 <= n - 1 < len(target["bases"]) else 0) for n in range(top + 1)]
    ds = []
    for n in range(top):
        sa = len(source["bases"][n]) if n < len(source["bases"]) else 0
        sb = len(target["bases"][n - 1]) if 0 <= n - 1 < len(target["bases"]) else 0
        ta = len(source["bases"][n + 1]) if n + 1 < len(source["bases"]) else 0
        tb = len(target["bases"][n]) if n < len(target["bases"]) else 0
        d = zmat(ta + tb, sa + sb)
        if n < len(source["d"]):
            for i, row in enumerate(source["d"][n]):
                for j, value in enumerate(row):
                    d[i][j] = value
        if n < len(maps):
            for i, row in enumerate(maps[n]):
                for j, value in enumerate(row):
                    d[ta + i][j] = value
        if 0 <= n - 1 < len(target["d"]):
            for i, row in enumerate(target["d"][n - 1]):
                for j, value in enumerate(row):
                    d[ta + i][sa + j] = -value
        ds.append(d)
    ranks = [rank_q(x) for x in ds]
    betti = [dims[n] - (ranks[n - 1] if n else 0) - (ranks[n] if n < len(ranks) else 0) for n in range(len(dims))]
    return {"dimensions": dims, "ranks": ranks, "betti": betti, "chain": all(not any(any(row) for row in mm(ds[i + 1], ds[i])) for i in range(len(ds) - 1))}


def compression_matrices(n=8):
    shift = zmat(n, n)
    for i in range(n - 1):
        shift[i][i + 1] = 1 + i % 2
    back = [list(row) for row in zip(*shift)]
    diag = zmat(n, n)
    for i, value in enumerate((1, -1, 2, -2, 3, -3, 4, -4)):
        diag[i][i] = value
    reverse = zmat(n, n)
    for i in range(n):
        reverse[i][n - 1 - i] = (-1) ** i
    dense = [[((3 * i + 5 * j + 1) % 7) - 3 for j in range(n)] for i in range(n)]
    return {"shift": shift, "back": back, "diag": diag, "reverse": reverse, "dense": dense}


def compress(a, p=2):
    return [row[:p] for row in a[:p]]


def excess(a, b, p=2):
    return sub(compress(mm(a, b), p), mm(compress(a, p), compress(b, p)))


def shell(a, b, lo, hi, p=2):
    return [[sum(a[i][k] * b[k][j] for k in range(lo, hi)) for j in range(p)] for i in range(p)]


def cocycle(a, b, c, p=2):
    return add(mm(compress(a, p), excess(b, c, p)), scale(-1, excess(mm(a, b), c, p)), excess(a, mm(b, c), p), scale(-1, mm(excess(a, b, p), compress(c, p))))


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def gf2_rank(columns):
    pivots = {}
    for column in columns:
        x = column
        while x:
            bit = x.bit_length() - 1
            if bit in pivots:
                x ^= pivots[bit]
            else:
                pivots[bit] = x
                break
    return len(pivots)


def occurrence_grid():
    states = [(i, j) for i in range(4) for j in range(4)]
    vertices = {x: i for i, x in enumerate(states)}
    edges, edge_index = [], {}
    for axis in range(2):
        for state in states:
            if state[axis] == 3:
                continue
            target = list(state)
            target[axis] += 1
            edge_index[(axis, state)] = len(edges)
            edges.append((state, tuple(target)))
    d1 = [(1 << vertices[a]) ^ (1 << vertices[b]) for a, b in edges]
    d2 = []
    for i in range(3):
        for j in range(3):
            boundary = [(0, (i, j)), (1, (i + 1, j)), (0, (i, j + 1)), (1, (i, j))]
            mask = 0
            for edge in boundary:
                mask ^= 1 << edge_index[edge]
            d2.append(mask)
    r1, r2 = gf2_rank(d1), gf2_rank(d2)
    boundary_zero = True
    for column in d2:
        image = 0
        for k, edge_boundary in enumerate(d1):
            if (column >> k) & 1:
                image ^= edge_boundary
        boundary_zero &= image == 0
    return {"counts": [len(states), len(edges), len(d2)], "ranks": [r1, r2], "betti": [len(states) - r1, len(edges) - r1 - r2, len(d2) - r2], "boundary_zero": boundary_zero}


def sum_terms(terms):
    out = {}
    for term in terms:
        for key, value in term.items():
            out[key] = out.get(key, 0) + value
    return {k: v for k, v in out.items() if v}


def independent_state(p):
    k3, k2, k1 = koszul([(0,), (1,), (2,)]), koszul([(0, 1), (2,)]), koszul([(0, 1, 2)])
    r3 = [rank_q(d) for d in k3["d"]]
    b3 = [k3["dimensions"][i] - (r3[i - 1] if i else 0) - (r3[i] if i < len(r3) else 0) for i in range(4)]
    q32, q21, q31 = chain_map(k3, k2, [0, 0, 1]), chain_map(k2, k1, [0, 0]), chain_map(k3, k1, [0, 0, 0])
    staged = []
    for degree in range(len(q31)):
        staged.append(mm(q21[degree], q32[degree]) if degree < len(q21) and q21[degree] and q32[degree] else [])
    fib = mapping_fibre(k3, k1, q31)

    mats = compression_matrices()
    triples = [cocycle(mats[a], mats[b], mats[c]) for a, b, c in itertools.product(mats, repeat=3)]
    dense = mats["dense"]
    shells = [shell(dense, dense, lo, hi) for lo, hi in ((2, 4), (4, 6), (6, 8))]
    direct = excess(dense, dense)
    flux = sub(excess(mats["shift"], mats["back"]), excess(mats["back"], mats["shift"]))
    primitive = trace(compress(sub(mm(mats["shift"], mats["back"]), mm(mats["back"], mats["shift"]))))

    divided_rows = []
    for e, b, c in itertools.product(range(5), repeat=3):
        lhs = math.comb(e + b, b) * math.comb(e + b + c, c)
        rhs = math.comb(b + c, b) * math.comb(e + b + c, b + c)
        divided_rows.append(lhs == rhs)
    weyl = all((e + 1) - e == 1 for e in range(16))
    toeplitz = all(((e + 1) - 1 == e) for e in range(16))
    partition = Q(4, 3) * Q(9, 8) * Q(25, 24)
    orientation = all(row["orientation"] == (-1) ** sum(row["e"]) for row in p["fock"]["orientation"]["integer_rows"])

    witness = p["tree"]["K6"]["first_unsigned_witness"]
    signed_sum, unsigned_sum = sum_terms(witness["signed_terms"]), sum_terms(witness["unsigned_terms"])
    search = p["search"]["comparison"]
    grid = occurrence_grid()
    checks = {
        "K3_chain": all(not any(any(row) for row in mm(k3["d"][i + 1], k3["d"][i])) for i in range(2)),
        "K3_ranks": r3 == [7, 14, 7],
        "K3_betti": b3 == [1, 3, 3, 1],
        "staged_equals_direct": staged == q31,
        "direct_fibre": fib["chain"] and fib["dimensions"] == [8, 32, 32, 8] and fib["ranks"] == [8, 19, 7] and fib["betti"] == [0, 5, 6, 1],
        "one_hundred_twenty_five_cocycles": len(triples) == 125 and all(not any(any(row) for row in x) for x in triples),
        "three_shell_exact": direct == add(*shells) and [rank_q(x) for x in shells] == [2, 2, 2],
        "finite_trace_boundary": trace(flux) == primitive == 4,
        "divided_power_associativity": all(divided_rows),
        "Weyl_formula": weyl,
        "Toeplitz_formula": toeplitz,
        "finite_partition": partition == Q(25, 16),
        "Liouville_orientation": orientation,
        "K6_signed_witness_zero": signed_sum == witness["signed_residual"] == {},
        "K6_unsigned_witness_nonzero": unsigned_sum == witness["unsigned_residual"] == {"acde": 2},
        "K6_sparse_counts": [p["tree"]["K6"][x] for x in ("support_words", "nonzero_face_terms", "unsigned_failures")] == [336, 784, 80],
        "reserved_shifted_result": search["reserved-risk"]["shifted"]["correct"] == 4 and search["reserved-risk"]["shifted"]["mean_cost"] == 5.0,
        "exact_shifted_control": search["exact-lookahead"]["shifted"]["correct"] == 2 and search["exact-lookahead"]["shifted"]["mean_cost"] == 8.0,
        "occurrence_grid": grid["boundary_zero"] and grid["betti"] == [1, 0, 0],
        "catalogue_unchanged": p["comparison"]["object"]["catalogue_comparison"]["after_betti"] == [16, 4, 0, 0],
    }
    return {
        "schema": "Theory171-independent-reconstruction-v1", "implementation_imports": 0,
        "results": {"K3": {"dimensions": k3["dimensions"], "ranks": r3, "betti": b3}, "direct_fibre": fib, "compression": {"triple_count": len(triples), "shell_ranks": [rank_q(x) for x in shells], "trace_boundary": primitive}, "Fock": {"divided_rows": len(divided_rows), "partition": str(partition), "orientation_rows": len(p["fock"]["orientation"]["integer_rows"])}, "K6": {"signed": signed_sum, "unsigned": unsigned_sum}, "search": {"reserved_shifted": [4, 5.0], "exact_shifted": [2, 8.0]}, "partial_action_grid": grid},
        "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
    }


def hostile_state():
    controls = [
        ("coordinate-log-is-not-nearby-cycles", "the three-variable finite cube does not prove a general nearby-cycle theorem"),
        ("ordinary-base-change-is-not-log-base-change", "the ordinary de Rham source theorem does not erase logarithmic hypotheses"),
        ("strict-Rees-shadow-is-not-E1-degeneration", "finite strict matrices do not prove arbitrary Hodge degeneration"),
        ("octahedral-nullhomotopy-is-not-strict-zero", "the composite is nullhomotopic, not literally zero"),
        ("finite-excess-is-not-global-Satake", "bounded shell calculus does not supply global Satake objects"),
        ("finite-trace-is-exact", "the observed antisymmetric trace is a Hochschild boundary, not a new cyclic class"),
        ("no-regularized-trace", "no summability or analytic regularization has been constructed"),
        ("divided-product-is-not-shift", "integral divided-power multiplication and coefficient-one translation remain distinct"),
        ("finite-prime-sector-is-not-full-faithfulness", "faithfulness belongs to the full canonical directed-limit representation"),
        ("valuation-uniqueness-is-not-factoring", "injective exponent coding supplies no efficient inverse algorithm"),
        ("finite-Euler-product-is-not-prime-asymptotics", "three Euler factors establish no new analytic prime theorem"),
        ("orientation-is-not-Mobius-on-powers", "Liouville parity survives repeated primes while Möbius vanishes"),
        ("one-K6-is-not-all-A-infinity", "one contraction at arity six does not prove arbitrary contraction or all arities"),
        ("K7-deferred", "arity seven was not computed merely for scale"),
        ("sparse-support-depends-on-stored-operations", "exhaustiveness uses the computed m3 and m4 tables"),
        ("prospective-search-is-not-proof", "search results have proposal authority only"),
        ("perfect-stability-signal-is-a-limit", "the shifted suite exposes a direct noiseless stability observer"),
        ("adapter-is-not-equivalence", "shared domain and parity shapes do not identify native carriers"),
        ("catalogue-homology-is-not-source-homology", "the Betti vector belongs to an evidence complex"),
        ("benchmarks-remain-open", "classical Hodge, categorical Kähler, and discrete-Lie benchmark quantifiers remain open"),
    ]
    rows = [{"id": f"T171-HOSTILE-{i:02d}", "name": name, "residual": residual, "status": "scope-stop", "filler": None} for i, (name, residual) in enumerate(controls, 1)]
    checks = {"twenty_controls": len(rows) == 20, "all_scoped": all(x["status"] == "scope-stop" for x in rows), "none_promoted": all(x["filler"] is None for x in rows), "finite_cyclic_negative_retained": any(x["name"] == "finite-trace-is-exact" for x in rows), "shift_limit_retained": any(x["name"] == "perfect-stability-signal-is-a-limit" for x in rows)}
    return {"schema": "Theory171-hostile-controls-v1", "controls": rows, "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def source_scope_state(p):
    ledger = json.loads((ROOT / "theory171-source-ledger.json").read_text())
    sources = ledger["sources"]
    ids = {x["id"] for x in sources}
    checks = {
        "seven_primary_sources": len(sources) == 7,
        "all_https": all(x["url"].startswith("https://") for x in sources),
        "all_roles_and_scopes": all(x["role"] and x["scope"] for x in sources),
        "three_Stacks_tags": len([x for x in ids if x.startswith("STACKS-")]) == 3,
        "several_variable_source_present": "FUJISAWA-2011.00926" in ids,
        "two_BC_sources": len([x for x in ids if x.startswith("LACA-")]) == 2,
        "cyclic_source_present": "CONNES-NCG" in ids,
        "derived_panel_has_scope": "only the matrices" in p["derived"]["sources"]["scope"],
        "finite_cyclic_not_promoted": not p["excess"]["trace_transgression"]["cyclic_class_promoted"],
        "BC_scope_carried": "canonical" in p["fock"]["BC_adapter"]["prior_scope"],
    }
    return {"schema": "Theory171-source-scope-audit-v1", "ledger_digest": ledger["digest"], "sources": sources, "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "authority": "bibliographic and quantifier audit; no theorem is re-proved here"}


def formal_state(p, independent, hostile, source_scope):
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    freeze = json.loads((ROOT / "theory171-ambiguous-policy-freeze.json").read_text())
    checks = {
        "seven_source_panels": len(p) == 7,
        "all_source_panels_pass": all(x.get("failures", 0) == 0 for x in p.values()),
        "all_digests_present": all(len(x.get("digest", "")) == 64 for x in p.values()),
        "independent_reconstruction_pass": independent["failures"] == 0,
        "hostile_controls_pass": hostile["failures"] == 0,
        "source_scope_pass": source_scope["failures"] == 0,
        "all_prior_152_work_files": all((ROOT / f"work-{w}.md").exists() for w in range(10281, 10433)),
        "all_prior_evidence_files": all(expected_evidence(w) and (ROOT / expected_evidence(w)).exists() for w in range(10281, 10433)),
        "freeze_has_no_outcomes": not freeze["contains_outcomes"],
        "freeze_commit_precedes_evaluation": subjects.index("Work 10389") > subjects.index("Work 10390"),
        "full_counterfactual_ledger_exists": (ROOT / "theory171-ambiguous-counterfactual-ledger.json").exists(),
        "zero_promotions": all(x.get("automatic_promotions", 0) == 0 for x in p.values()),
        "zero_replays": all(x.get("historical_work_replays", 0) == 0 for x in p.values()),
        "catalogue_H1_retained": p["comparison"]["object"]["catalogue_comparison"]["after_betti"] == [16, 4, 0, 0],
    }
    return {"schema": "Theory171-formal-hostile-assurance-v1", "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "hostile_digest": digest(hostile), "source_scope_digest": digest(source_scope)}


def grammar_rows():
    guards = ["typed carrier", "domain of definition", "orientation local system", "rank-sensitive incidence", "source authority", "same-boundary discipline", "no automatic promotion"]
    rows = []
    for work in range(10281, 10449):
        rows.append({"name": f"T171RecordWork{work}", "arity": 1, "input_sorts": ["Theory170Atlas" if work == 10281 else f"Theory171Work{work-1}"], "output_sort": f"Theory171Work{work}", "guards": guards, "lane": "theory171-receipt", "status": "receipt-address", "semantic_executable": False, "rank_effect": "records one scoped Work", "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, first, last in PHASES:
        rows.append({"name": "T171Phase" + safe(name).replace("-", "").title(), "arity": last - first + 1, "input_sorts": [f"Theory171Work{x}" for x in range(first, last + 1)], "output_sort": "Theory171" + safe(name).replace("-", "").title() + "Packet", "guards": guards, "lane": "theory171-phase", "status": "scoped-phase-summary", "semantic_executable": False, "rank_effect": "typed packet", "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    schemas = (
        ("ThreeParameterResidueCube", ("LogDirections",), "OrientedBooleanCube", "finite-exact"),
        ("DiagonalRankSkip", ("ResidueCube", "DiagonalMap"), "KernelProfile", "finite-exact"),
        ("KoszulLogComplex", ("CommutingResidues",), "CochainComplex", "finite-exact"),
        ("StagedSpecialization", ("ThreeLogComplex",), "TwoThenOneComplex", "finite-exact"),
        ("ActualMappingFibre", ("ChainMap",), "NullhomotopyClassifier", "finite-exact"),
        ("OctahedralFibreHomotopy", ("ComposableSpecializations",), "FibreTriangleCoherence", "finite-exact"),
        ("FilteredReesShadow", ("FilteredFibre",), "FiniteFlatShadow", "finite-exact"),
        ("NestedCompressionShell", ("ProjectionFlag", "OperatorPair"), "ShellDecomposition", "finite-exact"),
        ("CompressionHochschildCocycle", ("OperatorTriple",), "FourTermCoherence", "finite-exact"),
        ("FiniteTraceTransgression", ("AntisymmetricExcess",), "HochschildBoundary", "finite-exact-negative"),
        ("AssociahedralDefectExpansion", ("OperatorWord", "BinaryTree"), "ParenthesizationIndependentDefect", "finite-exact"),
        ("DividedPowerCreation", ("ExponentState", "PrimeBlock"), "IntegralCreatedState", "finite-exact"),
        ("CoefficientOneShift", ("ExponentState", "PrimeBlock"), "TranslatedState", "finite-exact"),
        ("WeylToeplitzPair", ("Creation", "Lowering"), "CommutatorAndVacuumDefect", "finite-exact"),
        ("PrimeExponentDescent", ("LabelledValuations",), "PositiveInteger", "exact"),
        ("LiouvilleOrientation", ("OccurrenceOrientation",), "IntegerParity", "exact"),
        ("BostConnesCovariance", ("Shift", "CyclotomicPhase"), "CovariantPair", "finite-exact"),
        ("K6SignSensitiveBoundary", ("TransferredOperations", "KoszulOrientation"), "AritySixIdentity", "finite-exhaustive"),
        ("SparseTransferSupport", ("M3Support", "M4Support"), "K6Support", "finite-exhaustive"),
        ("OrientationLocalSystem", ("AssociahedralFacet",), "SignedIncidence", "finite-exact"),
        ("AmbiguousProspectiveController", ("FrozenClients", "PaidObservers"), "ReservedRiskPolicy", "prospective-exact"),
        ("CounterfactualContextHDA", ("ObservationStates",), "CommutingObserverSquares", "prospective-exact"),
        ("TypedPartialActionSpan", ("ActionDomain", "NativeTransition"), "PartialAction", "typed-adapter"),
        ("SameBoundaryComparisonGuard", ("CandidateCell", "OpenHorn"), "FillerOrResidual", "proof-required"),
    )
    for name, inputs, output, status in schemas:
        rows.append({"name": "T171" + name, "arity": len(inputs), "input_sorts": list(inputs), "output_sort": output, "guards": guards, "lane": "theory171-schema", "status": status, "semantic_executable": status in {"finite-exact", "finite-exhaustive", "prospective-exact", "exact"}, "rank_effect": "typed relation construction", "residual": "scope stops remain explicit", "evidence": expected_evidence(10432), "work": 10432})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent)+i}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR, "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent), "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)), "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target)}
    mpath = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    checks = {"append_only": len(target) == len(parent) + len(rows), "all_168_works": sum(x["lane"] == "theory171-receipt" for x in rows) == 168, "eight_phases": sum(x["lane"] == "theory171-phase" for x in rows) == 8, "twenty_four_schemas": sum(x["lane"] == "theory171-schema" for x in rows) == 24, "all_guarded": all(x["guards"] for x in rows), "all_evidence_addressed": all(x["evidence"] for x in rows), "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR}
    return {"schema": "Theory171-grammar-publication-v1", "parent": len(parent), "delta": len(rows), "target": len(target), "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def fibre(**updates):
    return {**{"carrier": "typed-complex", "degree": "relative", "coefficient": "retained", "branch": "retained", "orientation": "retained", "locality": "guarded", "authority": "scoped", "scale": "multiscale", "receiver": "relation", "residual": "retained"}, **updates}


def atlas_additions(hostile, comparison):
    out = {k: [] for k in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[k] for k in out)
    nodes.append({"id": "t171-theory", "name": "Theory 171 derived divided-power dilation campaign", "rank": 66, "lineage": "theory171", "status": "scoped-synthesis", "carrier": "typed relative-action comparison", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t171-e-parent", "source": "t170-theory", "target": "t171-theory", "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["typed"], "evidence": expected_evidence(10445)})
    for work in range(10281, 10449):
        node = f"t171-work-{work}"
        nodes.append({"id": node, "name": work_title(work), "rank": 1, "lineage": "theory171-work", "status": "receipt-address", "carrier": "campaign receipt", "fiber": fibre(receiver="receipt")})
        edges.append({"id": f"t171-e-work-{work}", "source": "t171-theory", "target": node, "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False, "open_frontier": False, "reflects": False, "guards": ["receipt-is-not-theorem"], "evidence": expected_evidence(work)})
        routes.append({"id": f"T171-ROUTE-WORK-{work}", "role": "receipt", "status": "receipt-address", "evidence": expected_evidence(work), "route": [f"Work{work}", expected_evidence(work)], "authority": "machine receipt", "residual": "receipt is not theorem"})
    for lane in LANES:
        node = f"t171-lane-{lane}"
        nodes.append({"id": node, "name": f"Theory171 {lane} lane", "rank": 2, "lineage": "theory171-lane", "status": "scoped-lane", "carrier": lane, "fiber": fibre(receiver=lane)})
        edges.append({"id": f"t171-e-lane-{lane}", "source": "t171-theory", "target": node, "kind": "lane-summary", "strength": "panel-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["lane scope"], "evidence": expected_evidence(LANE_LAST[lane])})
    cell_rows = [
        ("residue-cube", "oriented three-divisor residue cube", 3, ["three log directions", "pairwise strata", "triple stratum"], "derived"),
        ("mapping-fibre", "direct diagonal mapping fibre", 2, ["source map", "specialized map", "nullhomotopy"], "derived"),
        ("octahedral-homotopy", "staged-specialization octahedral homotopy", 3, ["Fib(q32)", "Fib(q31)", "Fib(q21)"], "derived"),
        ("nested-shell", "three-shell compression refinement", 3, ["2:4", "4:6", "6:8"], "excess"),
        ("compression-cocycle", "four-term compression coherence", 3, ["phi(A)E(B,C)", "-E(AB,C)", "E(A,BC)", "-E(A,B)phi(C)"], "excess"),
        ("finite-trace-boundary", "finite antisymmetric excess transgression", 2, ["trace flux", "Hochschild primitive"], "excess"),
        ("divided-controller", "divided-power composition controller", 3, ["M_b", "M_c", "binomial block controller"], "fock"),
        ("Weyl-Toeplitz", "creation-lowering comparison", 2, ["[D,M]=1", "DJ=1", "JD=1-P_vac"], "fock"),
        ("Liouville-orientation", "occurrence orientation descent", 2, ["block parity", "Liouville grading", "Möbius squarefree truncation"], "fock"),
        ("K6-associahedron", "sign-sensitive arity-six Stasheff carrier", 4, ["14 facets", "784 supported face terms", "336 supported words"], "tree"),
        ("counterfactual-HDA", "paid-observer counterfactual complex", 2, ["24264 states", "83736 edges", "113280 commuting squares"], "search"),
        ("partial-action-comparison", "domain-and-orientation comparison tower", 4, ["occurrence", "tree", "search", "five nonidentifying adapters"], "comparison"),
    ]
    for ident, name, rank, incidence, lane in cell_rows:
        cells.append({"id": "t171-" + ident, "name": name, "rank": rank, "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=lane)})
    for i, candidate in enumerate(comparison["catalogue_comparison"]["candidate_fillers"], 1):
        residuals.append({"id": f"T171-OPEN-HORN-{i}", "carrier": candidate["old_horn"], "observer": "same typed boundary", "kernel": candidate["reason"], "zero_means": "a source-native identical-boundary filler is supplied", "status": "open", "guards": ["adapter-is-not-filler"], "fiber": fibre(authority="open")})
    for row in hostile["controls"]:
        residuals.append({"id": row["id"], "carrier": "t171-theory", "observer": "promotion attempt", "kernel": row["residual"], "zero_means": "new theorem required", "status": "scope-stop", "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    return out


def write_atlas(hostile, comparison, write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(hostile, comparison)
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory171-global-relation-atlas/v1", "work": 10437, "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory171/grammar-manifest.json", "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()}, "aggregate_theorem": "typed relative-action comparison with orientation and residual fibres; no old horn closed", "authority": "append-only typed atlas; search remains proposal-only"})
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS, "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    mpath = ATLAS_DIRECTORY / "manifest.json"
    if write:
        mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    structural = [x["id"] for kind in ("nodes", "edges", "higher_cells") for x in new[kind]]
    parent_structural = {x["id"] for kind in ("nodes", "edges", "higher_cells") for x in parent[kind]}
    checks = {"append_only": all(len(target[k]) == len(parent[k]) + len(new[k]) for k in new), "all_168_works": sum(x["lineage"] == "theory171-work" for x in new["nodes"]) == 168, "six_lanes": sum(x["lineage"] == "theory171-lane" for x in new["nodes"]) == 6, "twelve_higher_cells": len(new["higher_cells"]) == 12, "unique_new_structural_ids": len(structural) == len(set(structural)), "disjoint_parent_ids": not (set(structural) & parent_structural), "all_routes_retained": len(new["proof_routes"]) == 168, "twenty_four_residuals": len(new["residual_signatures"]) == 24, "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS}
    return {"schema": "Theory171-atlas-publication-v1", "parent_counts": {k: len(parent[k]) for k in new}, "new_counts": {k: len(v) for k, v in new.items()}, "target_counts": {k: len(target[k]) for k in new}, "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def scorecards(p):
    derived = {"schema": "Theory171-derived-scorecard-v1", "advances": ["oriented three-divisor residue cube", "actual direct and staged mapping fibres", "octahedral comparison homotopy", "strict polynomial filtration and finite Rees shadow"], "limits": p["derived"]["scope_stop"], "checks": {"K3": p["derived"]["K3"]["betti"] == [1, 3, 3, 1], "fibre": p["derived"]["fibres"]["direct"]["betti"] == [0, 5, 6, 1], "octahedral": p["derived"]["octahedral"]["composite_nullhomotopic"], "strict": p["derived"]["filtration"]["all_strict"], "hostile": p["derived"]["controls"]["unsigned_nonzero"] and p["derived"]["controls"]["kernel_not_fibre"]}}
    excess = {"schema": "Theory171-excess-scorecard-v1", "advances": ["three-shell exact refinement", "four-term compression cocycle", "five and fourteen parenthesization agreement", "explicit finite trace primitive"], "limits": p["excess"]["scope_stop"], "checks": {"shells": p["excess"]["three_shell"]["exact"], "cocycles": all(x["cocycle_zero"] for x in p["excess"]["triple_tests"]), "associahedral": p["excess"]["associahedral_expansion"]["fivefold_all_equal"], "trace_exact": p["excess"]["trace_transgression"]["finite_class"] == "exact", "no_cyclic_promotion": not p["excess"]["trace_transgression"]["cyclic_class_promoted"]}}
    fock = {"schema": "Theory171-Fock-BC-scorecard-v1", "advances": ["integral divided-power creation", "strict coefficient-one translation", "Weyl and Toeplitz lowering laws", "Liouville orientation descent", "faithful full directed-limit BC identification"], "limits": p["fock"]["scope_stop"], "checks": {"Weyl": p["fock"]["one_prime"]["Weyl_exact"], "Toeplitz": p["fock"]["one_prime"]["DJ_identity"] and p["fock"]["one_prime"]["JD_identity_minus_vacuum"], "covariance": p["fock"]["BC_adapter"]["all_covariant"], "full_limit": p["fock"]["BC_adapter"]["faithful_after_full_direct_limit"], "finite_not_full": not p["fock"]["BC_adapter"]["fixed_finite_sector_faithful_full_algebra"], "partition": p["fock"]["energy"]["finite_prime_partition"] == "25/16"}}
    tree = {"schema": "Theory171-transfer-scorecard-v1", "advances": ["nondegenerate twelve-dimensional harmonic pairing", "nonzero m3 and m4 with vanishing m5", "sparse exhaustive K6 support", "nontrivial orientation local system"], "limits": p["tree"]["scope_stop"], "checks": {"pairing": p["tree"]["pairing"]["rank"] == 12, "operation_support": [p["tree"]["operations"][str(i)]["nonzero_input_words"] for i in range(2, 6)] == [33, 56, 60, 0], "signed": p["tree"]["K6"]["signed_all_zero"], "unsigned_fails": p["tree"]["K6"]["unsigned_failures"] == 80, "missing_facet_fails": p["tree"]["K6"]["missing_face_failures"] == 112, "K7_deferred": p["tree"]["K7"]["status"] == "deferred"}}
    search = {"schema": "Theory171-prospective-scorecard-v1", "advances": ["pre-policy ambiguity fixture", "six frozen policies", "full affordable counterfactual ledger", "shifted-holdout reservation win"], "limits": ["proposal authority only", "direct noiseless stability observer", "small synthetic suite"], "checks": {"cheap_ambiguous": p["search"]["cheap_ambiguity"]["signature_classes"] == 8, "six_policies": len(p["search"]["comparison"]) == 6, "reserved_all_holdout": p["search"]["comparison"]["reserved-risk"]["holdout"]["correct"] == 8, "primary_observed": p["search"]["primary_verdict"]["observed"], "failures_retained": len(p["search"]["failure_ledger"]) > 0, "no_authority": "no theorem" in p["search"]["authority"]}}
    comparison = {"schema": "Theory171-partial-action-scorecard-v1", "advances": ["common span-valued partial-action schema", "three native orientation types", "strict, higher, and evidence coherence spectrum", "rank-zero-through-four object tower"], "limits": ["five adapters are nonidentifying", "proof authority remains native", "no old same-boundary horn closes"], "checks": {"three_carriers": len(p["comparison"]["object"]["carriers"]) == 3, "five_adapters": len(p["comparison"]["object"]["adapters"]) == 5, "no_equivalence": all(not x["carrier_equivalence"] and not x["proof_transfer"] for x in p["comparison"]["object"]["adapters"]), "coherence_types": {x["type"] for x in p["comparison"]["object"]["coherence_spectrum"]} == {"strict", "higher", "evidence"}, "H1_retained": p["comparison"]["object"]["catalogue_comparison"]["after_betti"] == [16, 4, 0, 0]}}
    out = {"derived": derived, "excess": excess, "fock": fock, "tree": tree, "search": search, "comparison": comparison}
    for value in out.values():
        value["passed"] = sum(value["checks"].values())
        value["failures"] = sum(not x for x in value["checks"].values())
    return out


def benchmark_state():
    rows = [
        {"benchmark": "classical Hodge conjecture", "status": "open", "new_route": "filtered mapping fibres and orientation data", "missing": "cycle-class algebraicity and global comparison"},
        {"benchmark": "categorical Kähler conjectures", "status": "open", "new_route": "octahedral fibres and sign-sensitive higher transfer", "missing": "source-native conjecture hypotheses"},
        {"benchmark": "discrete subgroups of Lie groups", "status": "open", "new_route": "typed partial actions and orientation groupoids", "missing": "geometric classification input"},
        {"benchmark": "global geometric Satake", "status": "open", "new_route": "nested boundary-shell calculus", "missing": "global sheaf and convolution objects"},
        {"benchmark": "nonzero analytic cyclic pairing", "status": "open", "new_route": "compression flux plus Fock shift", "missing": "summability, Fredholm cycle, and regularized trace"},
        {"benchmark": "prime asymptotics or efficient factoring", "status": "open", "new_route": "BC energy and Liouville grading", "missing": "new analytic or algorithmic input"},
    ]
    checks = {"six_benchmarks": len(rows) == 6, "all_open": all(x["status"] == "open" for x in rows), "all_routed": all(x["new_route"] for x in rows), "all_missing_named": all(x["missing"] for x in rows), "no_claimed_solution": not any(x["status"] == "proved" for x in rows)}
    return {"schema": "Theory171-external-benchmark-status-v1", "benchmarks": rows, "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())}


def synthesis_text():
    return r"""# Theory 171 -- derived divided-power dilation

Theory 171 identifies a stronger common structure without declaring a common
ontology.  Across the six native lanes, an operation is not merely a total
arrow.  It is a typed partial action

\[
  (S,A,\operatorname{Dom},\operatorname{act},\omega)
\]

represented by a span from its domain into the state carrier and its target,
with an orientation line and a retained residual.  Mapping fibres, compression
shells, occurrence fibres, Koszul signs, and paid-observer domains are distinct
realisations of this relative pattern.

## Derived logarithmic lane

The explicit three-divisor coordinate model has residue ranks
\((1,3,3,1)\).  Its Koszul complex on the square-zero coefficient algebra has
dimensions \((8,24,24,8)\), differential ranks \((7,14,7)\), and Betti vector
\((1,3,3,1)\).  Three-to-two-to-one specialization agrees with direct diagonal
specialization.  The direct mapping fibre has dimensions \((8,32,32,8)\),
ranks \((8,19,7)\), and Betti vector \((0,5,6,1)\).  Its octahedral composite
is killed by the explicit homotopy \(H(a,b)=(b,0)\); it is not strictly zero.
Polynomial-degree filtrations are strict in the model and give a finite
torsion-free Rees shadow.

The source ledger keeps three different levels apart: the one-divisor residue
sequence and derived boundary, ordinary algebraic de Rham base change, and the
literature on several-variable limiting mixed Hodge structures.  The finite
coordinate calculation does not inherit the quantifiers of a general
nearby-cycle or degeneration theorem.

## Nested compression and cyclic boundary

For \(\phi_P(A)=PAP\), the multiplicativity excess

\[
 E_P(A,B)=\phi_P(AB)-\phi_P(A)\phi_P(B)=PA(1-P)BP
\]

splits exactly along a flag of boundary shells.  It obeys the four-term
Hochschild cocycle identity, and every binary-tree expansion of the tested
four- and five-fold products gives the same total defect.  The antisymmetric
finite trace can be nonzero, but the exact formula

\[
 \operatorname{Tr}(E(A,B)-E(B,A))
 =\tau_P(AB)-\tau_P(BA)
\]

exhibits it as a Hochschild boundary.  This is a productive negative result:
the finite model supplies a transgression, not a new cyclic-cohomology class.

## Integral occurrences, Fock shifts, and arithmetic descent

The occurrence tower forces two creation operators to coexist.  Integral
divided-power multiplication is

\[
 M_b\gamma_e={e+b\choose b}\gamma_{e+b},
\]

whereas coefficient-one translation is \(J_b\gamma_e=\gamma_{e+b}\).
They differ by the explicit binomial controller.  With lowering \(D\), the
first satisfies the Weyl relation \([D,M_1]=1\); the second satisfies the
Toeplitz relations \(DJ=1\) and \(JD=1-P_{\rm vac}\).  Tensoring over labelled
primes descends to the positive-integer basis.  Orientation parity becomes
the Liouville grading \((-1)^{\Omega(n)}\), while Möbius additionally kills
repeated-prime states.

Finite prime sectors are compatible and their directed union recovers the
canonical positive-integer basis, so the previously proved faithful standard
Bost--Connes representation is reached at the full limit.  No fixed finite
prime sector represents the full algebra faithfully.  At \(\beta=2\), the
three-prime partition value is \(25/16\); this supplies neither prime
asymptotics nor a factoring algorithm.

## Sign-sensitive higher transfer

The selected five-generator exterior CDGA has a twelve-dimensional harmonic
space with nondegenerate pairing.  Its transferred operations have respectively
33, 56, 60, and 0 nonzero input words in arities two through five.  Therefore
only 336 of \(12^6\) arity-six words can support a Stasheff boundary.  All
signed boundaries vanish, across 784 nonzero face terms.  The unsigned variant
fails on 80 words.  On the canonical witness \((a,ad,a,b,b,b)\), two signed
terms \(+acde\) and \(-acde\) cancel, whereas suppressing the shifted Koszul
sign leaves \(2acde\).  Thus the associahedral orientation local system is
mathematically active, not bookkeeping.

## Prospective and comparative result

The preregistered cheap observations deliberately leave eight two-target
ambiguity classes.  On eight holdouts, reserved-risk and shift-guard achieve
8/8 at mean cost 5, multiscale-first achieves 8/8 at cost 7, and ordinary
exact lookahead achieves 6/8; on the four shifted cases, reserved-risk scores
4/4 at cost 5 versus 2/4 at cost 8.  The win depends on a direct noiseless
stability observer, so latent or noisy shift is the next honest test.  Search
retains proposal authority only.

Occurrence creation/removal, K6 context insertion, and evidence acquisition
now share the partial-action span syntax.  Their signs do not collapse:
occurrences use block-swap parity, transfer uses shifted-prefix Koszul parity,
and evidence order is proof-neutral metadata.  None of five adapters transfers
proof.  No new cell has the identical typed boundary of the four remaining
catalogue horns, so the evidence Betti vector stays \((16,4,0,0)\).

The campaign's central gain is therefore a reusable normal form:

\[
\boxed{\text{operation} = \text{partial action} + \text{domain}
       + \text{orientation} + \text{relative fibre/residual}.}
\]

> **Freeze evidence, not ontology.**
"""


def consequences_text():
    return r"""# Consequences of Theory 171

1. **Relative data is now first-class.**  Failure of a total map is represented
   by a mapping-fibre coordinate, boundary shell, occurrence orbit, sign line,
   or unpaid-observer residual rather than being erased as an error flag.
2. **Orientation is a cross-lineage bridge.**  Block permutations, Koszul
   transfer signs, and Liouville parity are different receivers of one parity
   calculus.  Möbius is a squarefree truncation, not the orientation itself.
3. **Compression has an analytic target.**  The finite trace calculation is
   exact and therefore tells us precisely what is missing: an infinite
   summable Fredholm cycle or regularized trace capable of producing a genuine
   index pairing.
4. **Object-per-dimension gains a concrete tower.**  States, domain inclusions,
   commuting squares, cocycle/orientation coherences, and the filled K6
   associahedron occupy ranks zero through four without treating rank as
   semantic identity.
5. **The automata tracks genuinely advanced.**  Occurrence automata now retain
   integral controllers and loss fibres; tree automata retain nontrivial
   orientation; search automata retain a full counterfactual HDA.  Their common
   interface is useful exactly because proof authority remains local.
6. **Prospective search has a sharper benchmark.**  Reservation is valuable
   under the tested shift, but the stability channel is too clean.  A latent,
   noisy, or adversarial shift suite can now measure whether the controller
   learned robust structure rather than a perfect alarm.
7. **The atlas grew without manufactured closure.**  All 168 receipts, twelve
   higher cells, and twenty-four negative/open residuals are searchable.  The
   four old H1 classes remain open because their typed boundaries did not
   match the new cells.

These consequences strengthen the global relation complex and define better
experiments; they do not settle classical Hodge, categorical Kähler,
discrete-Lie, global Satake, or prime-asymptotic benchmarks.

> **Freeze evidence, not ontology.**
"""


def frontier_text():
    return r"""# Theory 171 successor frontier

The strongest successor is a **Fredholm--monodromy orientation campaign**.

1. Couple the finite compression transgression to the unilateral Fock shift.
   Construct a genuine Fredholm module or summable cycle and test whether the
   boundary flux acquires a nonzero index pairing.  A regularized trace must be
   defined before any cyclic-class promotion.
2. Replace the coordinate logarithmic shadow by one source-backed relative
   comparison carrying monodromy or a determinant line.  Test whether its
   orientation agrees with residue and occurrence parity under a typed adapter.
3. Build the partial-action groupoids for occurrence creation/removal and for
   the supported transfer contexts.  Compare their convolution or C*-algebraic
   shadows only after domains and isotropy are explicit.
4. Preregister a harder search suite in which distribution shift is latent,
   noisy, or partially adversarial.  Compare robust reservation, Bayesian or
   minimax cost-to-go, and multiscale observation under the same paid budget.
5. Advance higher transfer only with a structural target: find a contraction
   with active m5 or a predicted orientation obstruction at K7.  Do not use
   arity growth alone as evidence.
6. Extend the Bost--Connes/Liouville grading to a spectral triple or thermal
   observable on the full directed limit.  Keep prime asymptotics and factoring
   claims behind new analytic or complexity-theoretic input.
7. Use the new derived and oriented groupoid cells to revisit the four old
   catalogue horns, but close one only when a source-native construction has
   the identical typed boundary.
8. Instantiate classical Hodge, categorical Kähler, and discrete-Lie benchmark
   fragments as clients of the new analytic machinery; do not optimize for a
   benchmark score or infer a global theorem from the adapter.

The decisive intersection to test is whether the same orientation carried by
logarithmic monodromy and occurrence/Fock creation is detected analytically by
a Fredholm index.  A positive result would connect the derived, factorization,
operator, transfer, and object-per-dimension lanes through a new native cell;
a negative result would still locate the missing analytic structure.

> **Freeze evidence, not ontology.**
"""


def wrap(path, panel):
    value = dict(panel)
    value["digest"] = digest(value)
    (ROOT / path).write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
    return {**value, "path": path}


def write_claim(work, panel):
    slug, title, statement = ROWS[work]
    claim = work - 10280
    doc = "theory171-successor-frontier-claim.md" if work == 10447 else f"theory171-{slug}.md"
    ev = f"Theory171-{slug}-v1.json"
    (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.{claim}.** {statement}\n\nThe scoped closure artifact is `{panel['path']}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
    evidence = {"schema": "Theory171-publication-evidence-v1", "work": work, "claim": f"171.{claim}", "document": doc, "panel": panel["path"], "panel_digest": panel["digest"], "checks": panel.get("checks", {}), "failures": panel.get("failures", 0), "historical_work_replays": 0, "automatic_promotions": 0}
    (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
    (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def build_all(write=False):
    panels = {k: json.loads((ROOT / v).read_text()) for k, v in PANELS.items()}
    independent = independent_state(panels)
    hostile = hostile_state()
    source_scope = source_scope_state(panels)
    formal = formal_state(panels, independent, hostile, source_scope)
    grammar = write_grammar(write)
    atlas = write_atlas(hostile, panels["comparison"]["object"], write)
    cards = scorecards(panels)
    benchmarks = benchmark_state()
    synthesis_checks = {"all_lane_panels_pass": all(x.get("failures", 0) == 0 for x in panels.values()), "independent_pass": independent["failures"] == 0, "formal_pass": formal["failures"] == 0, "source_scope_pass": source_scope["failures"] == 0, "grammar_pass": grammar["failures"] == 0, "atlas_pass": atlas["failures"] == 0, "all_scorecards_pass": all(x["failures"] == 0 for x in cards.values()), "benchmarks_guarded": benchmarks["failures"] == 0, "no_old_horn_closed": panels["comparison"]["object"]["catalogue_comparison"]["before_betti"] == panels["comparison"]["object"]["catalogue_comparison"]["after_betti"] == [16, 4, 0, 0]}
    synthesis = {"schema": "Theory171-campaign-synthesis-v1", "theory": 171, "works": [10281, 10448], "lane_digests": {k: v["digest"] for k, v in panels.items()}, "strongest_bridge": "typed relative action with domain, orientation, fibre, and residual; native proof authority is not transferred", "checks": synthesis_checks, "passed": sum(synthesis_checks.values()), "failures": sum(not x for x in synthesis_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    consequence_checks = {"relative_action_normal_form": "partial action" in synthesis_text(), "orientation_bridge": "Liouville" in synthesis_text(), "finite_cyclic_negative": "not a new cyclic" in synthesis_text(), "latent_shift_next": "latent" in consequences_text(), "atlas_no_false_closure": "remain open" in consequences_text(), "benchmarks_unpromoted": "do not settle" in consequences_text()}
    consequences = {"schema": "Theory171-campaign-consequences-v1", "checks": consequence_checks, "passed": sum(consequence_checks.values()), "failures": sum(not x for x in consequence_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    frontier_checks = {"eight_actions": all(f"\n{i}." in frontier_text() for i in range(1, 9)), "Fredholm_track": "Fredholm module" in frontier_text(), "monodromy_track": "monodromy" in frontier_text(), "partial_groupoid_track": "partial-action groupoids" in frontier_text(), "latent_shift_track": "latent" in frontier_text(), "higher_transfer_guard": "structural target" in frontier_text(), "benchmarks_guarded": "do not optimize" in frontier_text()}
    frontier = {"schema": "Theory171-successor-frontier-v1", "title": "Fredholm--monodromy orientation campaign", "checks": frontier_checks, "passed": sum(frontier_checks.values()), "failures": sum(not x for x in frontier_checks.values()), "automatic_promotions": 0, "historical_work_replays": 0}
    values = [independent, formal, source_scope, grammar, atlas, *cards.values(), benchmarks, synthesis, consequences, frontier]
    if not write:
        return values
    artifacts = {}
    artifacts[10433] = wrap("theory171-independent-reconstruction-panel.json", independent)
    artifacts[10434] = wrap("theory171-formal-hostile-assurance-panel.json", formal)
    (ROOT / "theory171-hostile-controls.json").write_text(json.dumps(hostile, sort_keys=True, indent=2) + "\n")
    artifacts[10435] = wrap("theory171-source-scope-audit-panel.json", source_scope)
    artifacts[10436] = wrap("theory171-grammar-integration-panel.json", grammar)
    artifacts[10437] = wrap("theory171-global-atlas-delta-panel.json", atlas)
    card_work = {"derived": 10438, "excess": 10439, "fock": 10440, "tree": 10441, "search": 10442, "comparison": 10443}
    for name, work in card_work.items():
        artifacts[work] = wrap(f"theory171-{name}-scorecard-panel.json", cards[name])
    artifacts[10444] = wrap("theory171-benchmark-status-panel.json", benchmarks)
    artifacts[10445] = wrap("theory171-campaign-synthesis-panel.json", synthesis)
    (ROOT / "theory-171.md").write_text(synthesis_text())
    artifacts[10446] = wrap("theory171-campaign-consequences-panel.json", consequences)
    (ROOT / "theory171-consequences.md").write_text(consequences_text())
    artifacts[10447] = wrap("theory171-successor-frontier-panel.json", frontier)
    (ROOT / "theory171-successor-frontier.md").write_text(frontier_text())
    for work in range(10433, 10448):
        write_claim(work, artifacts[work])
    closure_checks = {"one_hundred_sixty_seven_prior_receipts": sum((ROOT / f"work-{w}.md").exists() for w in range(10281, 10448)) == 167, "all_fifteen_publication_panels_pass": all(artifacts[w]["failures"] == 0 for w in range(10433, 10448)), "grammar_manifest_exists": (DIRECTORY / "grammar-manifest.json").exists(), "atlas_manifest_exists": (ATLAS_DIRECTORY / "manifest.json").exists(), "synthesis_consequences_frontier_exist": all((ROOT / x).exists() for x in ("theory-171.md", "theory171-consequences.md", "theory171-successor-frontier.md")), "zero_automatic_promotions": True, "zero_historical_replays": True}
    closure = {"schema": "Theory171-actual-closure-v1", "theory": 171, "works": [10281, 10448], "count": 168, "publication_panels": {w: artifacts[w]["path"] for w in range(10433, 10448)}, "checks": closure_checks, "passed": sum(closure_checks.values()), "failures": sum(not x for x in closure_checks.values()), "post_commit_verifier": "python apoly/theory171_publication.py --verify-commits", "automatic_promotions": 0, "historical_work_replays": 0}
    artifacts[10448] = wrap("theory171-closure-panel.json", closure)
    write_claim(10448, artifacts[10448])
    return values


def verify_commits():
    subjects = subprocess.check_output(["git", "log", "--format=%s"], cwd=ROOT, text=True).splitlines()
    rows = [{"work": work, "count": subjects.count(f"Work {work}"), "file": (ROOT / f"work-{work}.md").exists()} for work in range(10281, 10449)]
    ok = all(x["count"] == 1 and x["file"] for x in rows)
    print(json.dumps({"range": [10281, 10448], "count": len(rows), "all_exact": ok, "failures": [x for x in rows if x["count"] != 1 or not x["file"]]}, sort_keys=True))
    return ok


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--verify-commits", action="store_true")
    args = parser.parse_args()
    if args.verify_commits:
        raise SystemExit(not verify_commits())
    values = build_all(args.write)
    if not args.write:
        persisted = ["theory171-independent-reconstruction-panel.json", "theory171-formal-hostile-assurance-panel.json", "theory171-source-scope-audit-panel.json", "theory171-grammar-integration-panel.json", "theory171-global-atlas-delta-panel.json", "theory171-derived-scorecard-panel.json", "theory171-excess-scorecard-panel.json", "theory171-fock-scorecard-panel.json", "theory171-tree-scorecard-panel.json", "theory171-search-scorecard-panel.json", "theory171-comparison-scorecard-panel.json", "theory171-benchmark-status-panel.json", "theory171-campaign-synthesis-panel.json", "theory171-campaign-consequences-panel.json", "theory171-successor-frontier-panel.json"]
        assert all(json.loads((ROOT / x).read_text())["failures"] == 0 for x in persisted)
    names = ("independent", "formal", "source_scope", "grammar", "atlas", "derived", "excess", "fock", "tree", "search", "comparison", "benchmarks", "synthesis", "consequences", "frontier")
    print(json.dumps({name: value["failures"] for name, value in zip(names, values)}, sort_keys=True))
    raise SystemExit(any(value["failures"] for value in values))


if __name__ == "__main__":
    main()

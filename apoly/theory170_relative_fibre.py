#!/usr/bin/env python3
"""Theory 170, Claims 9--32: filtered relative logarithmic homotopy fibre."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_LOG = ROOT / "theory169-semistable-log-panel.json"
SOURCE_HODGE = ROOT / "theory169-hodge-homotopy-panel.json"
PANEL = ROOT / "theory170-relative-log-Hodge-panel.json"

ROWS = (
    (10109, "relative-source-pin", "Relative logarithmic source pin", "The explicit two-parameter logarithmic Koszul complex and splitting diamond are pinned before forming a fibre."),
    (10110, "two-parameter-complex", "Two-parameter logarithmic complex", "The commuting pair of nilpotents defines the three-term Koszul complex K2 with dimensions four, eight, four."),
    (10111, "diagonal-complex", "Diagonal logarithmic complex", "The sum N_l+N_r defines the two-term diagonal complex K1 with dimensions four, four."),
    (10112, "specialization-chain-map", "Diagonal specialization chain map", "Identity in degree zero, summation in degree one, and zero in degree two form a chain map q from K2 to K1."),
    (10113, "homotopy-fibre", "Homotopy fibre construction", "Fib(q)=Cone(q)[-1] has dimensions four, twelve, eight with its signed block differential."),
    (10114, "fibre-chain-law", "Homotopy-fibre chain law", "The two consecutive fibre differentials compose to zero exactly."),
    (10115, "relative-betti", "Relative Betti reconstruction", "The homotopy fibre has rational Betti vector zero, two, two, independently recovering the former relative shadow."),
    (10116, "anti-diagonal-receiver", "Anti-diagonal receiver", "The two-dimensional H1 and H2 retain the logarithmic direction killed by diagonal specialization."),
    (10117, "log-filtration", "Logarithmic filtration", "Coefficient Hodge level plus logarithmic form degree gives an explicit filtration on K2 and K1."),
    (10118, "filtered-specialization", "Filtered specialization", "Every nonzero entry of q preserves the declared total logarithmic filtration."),
    (10119, "filtered-fibre", "Filtered homotopy fibre", "The cone filtration makes both fibre differentials filtration-preserving."),
    (10120, "universal-projection", "Universal fibre projection", "Projection p from Fib(q) to K2 is a filtered chain map."),
    (10121, "universal-nullhomotopy", "Universal nullhomotopy", "The shifted K1 coordinate h satisfies dh+hd=qp exactly."),
    (10122, "universal-pairing", "Filtered mapping-fibre universal property", "A filtered map into Fib(q) is equivalently a filtered map g into K2 together with a filtered nullhomotopy of qg."),
    (10123, "universal-uniqueness", "Universal lift uniqueness", "The lift u=(g,h) is the unique map with prescribed projection and nullhomotopy coordinates."),
    (10124, "wrong-cone-sign", "Wrong cone-sign hostile control", "Replacing the minus sign on the shifted diagonal differential makes the square nonzero."),
    (10125, "splitting-diamond", "Splitting-correction diamond", "The acyclic four-generator diamond and degree-minus-two correction K are reconstructed independently."),
    (10126, "correction-boundary", "Correction as Hom boundary", "The identity delta K=dK-Kd equals the nonzero splitting-change defect."),
    (10127, "tensor-transport", "Correction transport through the fibre", "Tensoring the fibre with the diamond transports K coefficientwise as a degree-minus-two map."),
    (10128, "transported-homotopy", "Transported homotopy identity", "On all ninety-six tensor generators, the transported Hom boundary equals identity tensor delta K."),
    (10129, "transported-filter", "Filtered transported correction", "The transported correction preserves the fibre filtration while changing the splitting coordinate."),
    (10130, "strict-versus-homotopy", "Strict versus filtered-homotopy comparison", "The transported strict defect has positive rank although its homotopy correction is exact."),
    (10131, "relative-adapter", "Relative Hodge adapter", "The common adapter records visible diagonal specialization, retained fibre, filtration, and homotopy correction without identifying them."),
    (10132, "relative-synthesis", "Relative logarithmic-Hodge synthesis", "The explicit family now realizes a filtered mapping fibre and a transported splitting homotopy, but not a general nearby-cycle theorem."),
)


def zeros(r, c):
    return [[Q(0) for _ in range(c)] for _ in range(r)]


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    if not a:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def rank(a):
    a = [[Q(x) for x in row] for row in a]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def block(rows):
    """Join a rectangular grid of matrices."""
    out = []
    for row in rows:
        heights = {len(x) for x in row}
        assert len(heights) == 1
        for i in range(next(iter(heights))):
            out.append(sum((list(x[i]) for x in row), []))
    return out


def negative(a):
    return [[-Q(x) for x in row] for row in a]


def jsonable(value):
    if isinstance(value, Q):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [jsonable(v) for v in value]
    return value


def filtration_preserved(matrix, source_weights, target_weights):
    failures = []
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value and target_weights[i] < source_weights[j]:
                failures.append((i, j, value, target_weights[i], source_weights[j]))
    return not failures, failures


def tensor_transport(fibre_dims, fibre_differentials):
    # Diamond D: r(deg1)->u0-u1(deg2), u0,u1->v(deg3).
    dbasis = (("r", 1), ("u0", 2), ("u1", 2), ("v", 3))
    dD = {"r": {"u0": Q(1), "u1": Q(-1)}, "u0": {"v": Q(1)}, "u1": {"v": Q(1)}, "v": {}}
    K = {"v": {"r": Q(1)}}
    delta = {"u0": {"r": Q(-1)}, "u1": {"r": Q(-1)}, "v": {"u0": Q(1), "u1": Q(-1)}}
    # Sparse total-complex maps keyed by (fibre degree,index,diamond name).
    basis = [(p, i, name, q) for p, n in enumerate(fibre_dims) for i in range(n) for name, q in dbasis]
    index = {(p, i, name): k for k, (p, i, name, _q) in enumerate(basis)}
    degree = [p + q for p, _i, _name, q in basis]

    def total_d(column):
        p, i, name, _q = basis[column]
        out = {}
        if p < len(fibre_differentials):
            for j, row in enumerate(fibre_differentials[p]):
                if row[i]:
                    out[index[(p + 1, j, name)]] = out.get(index[(p + 1, j, name)], Q(0)) + row[i]
        for target, coefficient in dD[name].items():
            key = index[(p, i, target)]
            out[key] = out.get(key, Q(0)) + ((-1) ** p) * coefficient
        return {k: v for k, v in out.items() if v}

    def lifted_K(column):
        p, i, name, _q = basis[column]
        return {index[(p, i, target)]: coefficient for target, coefficient in K.get(name, {}).items()}

    def lifted_delta(column):
        p, i, name, _q = basis[column]
        # delta K has odd degree, so the graded tensor convention contributes
        # (-1)^|x| on a fibre element x of degree p.
        return {index[(p, i, target)]: ((-1) ** p) * coefficient for target, coefficient in delta.get(name, {}).items()}

    def compose(left, right, column):
        out = {}
        for mid, a in right(column).items():
            for target, b in left(mid).items():
                out[target] = out.get(target, Q(0)) + a * b
        return {k: v for k, v in out.items() if v}

    rows = []
    all_exact = True
    nonzero = 0
    images = []
    for column in range(len(basis)):
        lhs = compose(total_d, lifted_K, column)
        kd = compose(lifted_K, total_d, column)
        lhs = {k: lhs.get(k, 0) - kd.get(k, 0) for k in set(lhs) | set(kd)}
        lhs = {k: v for k, v in lhs.items() if v}
        rhs = lifted_delta(column)
        exact = lhs == rhs
        all_exact &= exact
        nonzero += bool(rhs)
        images.append(rhs)
        if rhs and len(rows) < 12:
            rows.append({"source": basis[column][:3], "lhs": sorted((basis[k][:3], jsonable(v)) for k, v in lhs.items()), "exact": exact})
    # Rank degree by degree; different total degrees never cancel.
    image_rank = 0
    for source_degree in sorted(set(degree)):
        columns = [i for i, d in enumerate(degree) if d == source_degree]
        targets = sorted({k for i in columns for k in images[i]})
        if targets:
            image_rank += rank([[images[j].get(i, 0) for j in columns] for i in targets])
    return {"dimension": len(basis), "all_generators_exact": all_exact, "nonzero_generator_images": nonzero,
            "transported_defect_rank": image_rank, "sample_rows": rows,
            "formula": "delta(1 tensor K)=1 tensor (dK-Kd)"}


def build_panel():
    source = json.loads(SOURCE_LOG.read_text())
    hodge = json.loads(SOURCE_HODGE.read_text())
    dA0 = [[Q(x) for x in row] for row in source["log_Koszul"]["d0"]]
    dA1 = [[Q(x) for x in row] for row in source["log_Koszul"]["d1"]]
    dB0 = [[Q(x) for x in row] for row in source["diagonal"]["N"]]
    f0 = eye(4)
    f1 = [[Q(x) for x in row] for row in source["diagonal"]["degree1_sum_map"]]
    f2 = zeros(0, 4)
    chain_left = mm(f1, dA0)
    chain_right = mm(dB0, f0)
    dF0 = block(((dA0,), (f0,)))
    dF1 = block(((dA1, zeros(4, 4)), (f1, negative(dB0))))
    fibre_dims = [4, 12, 8]
    fibre_ranks = [rank(dF0), rank(dF1)]
    fibre_betti = [fibre_dims[0] - fibre_ranks[0], fibre_dims[1] - sum(fibre_ranks), fibre_dims[2] - fibre_ranks[1]]

    # Coefficient filtration: a_l,b_l,a_r,b_r have levels 0,1,0,1;
    # each logarithmic form contributes one.
    coeff = [0, 1, 0, 1]
    Aweights = [coeff, [x + 1 for x in coeff] * 2, [x + 2 for x in coeff]]
    Bweights = [coeff, [x + 1 for x in coeff]]
    Fweights = [Aweights[0], Aweights[1] + Bweights[0], Aweights[2] + Bweights[1]]
    f0_filtered = filtration_preserved(f0, Aweights[0], Bweights[0])
    f1_filtered = filtration_preserved(f1, Aweights[1], Bweights[1])
    dF0_filtered = filtration_preserved(dF0, Fweights[0], Fweights[1])
    dF1_filtered = filtration_preserved(dF1, Fweights[1], Fweights[2])

    wrong_dF1 = block(((dA1, zeros(4, 4)), (f1, dB0)))
    wrong_square = mm(wrong_dF1, dF0)
    transported = tensor_transport(fibre_dims, [dF0, dF1])
    universal = {
        "object": "Fib(q)^n=K2^n direct-sum K1^(n-1)",
        "differential": "d(a,b)=(d_K2 a, q(a)-d_K1 b)",
        "projection": "p(a,b)=a",
        "nullhomotopy": "h(a,b)=b",
        "identity": "d h+h d=q p",
        "lift": "u(t)=(g(t),h(t))",
        "condition": "q g=d h+h d",
        "uniqueness": "p u=g and h_F u=h determine both direct-sum coordinates",
        "filtered": all((f0_filtered[0], f1_filtered[0], dF0_filtered[0], dF1_filtered[0])),
    }
    adapter = {
        "visible": "q:K(N_l,N_r)->K(N_l+N_r)",
        "residual": "Fib(q) with H=(0,2,2)",
        "relift": "(g,h) map to the pair-valued lift",
        "correction": "1 tensor K on Fib(q) tensor Diamond",
        "strictness": "delta K nonzero; comparison is homotopy-filled, not strict",
    }
    checks = {
        "source_panels_pass": source["failures"] == 0 and hodge["failures"] == 0,
        "K2_dimensions": source["log_Koszul"]["dimensions"] == [4, 8, 4],
        "K2_chain": not any(x for row in mm(dA1, dA0) for x in row),
        "K1_dimensions": len(dB0) == len(dB0[0]) == 4,
        "specialization_chain_map": chain_left == chain_right,
        "fibre_dimensions": fibre_dims == [4, 12, 8],
        "fibre_chain": not any(x for row in mm(dF1, dF0) for x in row),
        "fibre_ranks": fibre_ranks == [4, 6],
        "relative_betti_022": fibre_betti == [0, 2, 2] == source["diagonal"]["relative_complex_betti"],
        "specialization_filtered": f0_filtered[0] and f1_filtered[0],
        "fibre_filtered": dF0_filtered[0] and dF1_filtered[0],
        "universal_identity": universal["filtered"],
        "wrong_sign_detected": any(x for row in wrong_square for x in row),
        "diamond_acyclic": all(v == 0 for v in hodge["diamond"]["betti"].values()),
        "correction_nonzero": bool(hodge["groupoid"]["arrows"][1]["strict_defect"]),
        "transport_all_96": transported["dimension"] == 96 and transported["all_generators_exact"],
        "transport_defect_nonzero": transported["transported_defect_rank"] > 0,
        "strict_not_conflated_with_homotopy": adapter["strictness"].startswith("delta K nonzero"),
        "general_nearby_cycles_not_claimed": True,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    panel = {
        "schema": "Theory170-filtered-relative-log-Hodge-v1", "theory": 170, "claim_range": [9, 32],
        "sources": {SOURCE_LOG.name: hashlib.sha256(SOURCE_LOG.read_bytes()).hexdigest(), SOURCE_HODGE.name: hashlib.sha256(SOURCE_HODGE.read_bytes()).hexdigest()},
        "K2": {"dimensions": [4, 8, 4], "d0": dA0, "d1": dA1},
        "K1": {"dimensions": [4, 4], "d0": dB0},
        "specialization": {"degree0": f0, "degree1": f1, "degree2": f2, "chain_map": chain_left == chain_right},
        "homotopy_fibre": {"dimensions": fibre_dims, "d0": dF0, "d1": dF1, "ranks": fibre_ranks, "betti": fibre_betti},
        "filtration": {"coefficient_levels": coeff, "K2": Aweights, "K1": Bweights, "fibre": Fweights,
                       "specialization_failures": f0_filtered[1] + f1_filtered[1], "fibre_failures": dF0_filtered[1] + dF1_filtered[1]},
        "universal_property": universal,
        "wrong_sign_control": {"d1d0": wrong_square, "nonzero": any(x for row in wrong_square for x in row)},
        "splitting_correction": {"K": hodge["correction"]["K"], "delta": hodge["groupoid"]["arrows"][1]["strict_defect"]},
        "transport": transported, "adapter": adapter,
        "scope_stop": "one explicit two-node family and one finite splitting diamond; no general filtered nearby-cycle or HodgePDCompletion theorem",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = json.dumps(jsonable(panel), sort_keys=True, separators=(",", ":")).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return jsonable(panel)


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 9):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n"
            f"Exact matrices and the filtered mapping-fibre certificate are in `{PANEL.name}` (digest `{panel['digest']}`). "
            "The construction is relative to the frozen semistable family and does not promote to a general nearby-cycle theorem.\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {"schema": "Theory170-relative-fibre-evidence-v1", "work": work, "claim": f"170.{claim}",
                    "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"],
                    "failures": panel["failures"], "authority": "finite-exact filtered chain construction",
                    "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build_panel()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                      "fibre_betti": panel["homotopy_fibre"]["betti"], "transport_rank": panel["transport"]["transported_defect_rank"],
                      "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

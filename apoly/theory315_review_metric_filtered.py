"""Independent review: a one-dimensional Schur search, not the producer's box.

No production constructor is imported and no files are written.
"""
import json
from math import isqrt
from pathlib import Path
from hashlib import sha256

from sage.all import QQ, matrix, vector, floor, ceil


def check(root=None, metric_name="theory315-metric-v4.json"):
    root = Path(root) if root else Path(__file__).resolve().parents[1]
    metric = json.loads((root / metric_name).read_text())
    A = matrix(QQ, [[48, -16, 16], [-16, 20, -10], [16, -10, 25]])
    assert A.det() == 12800 and A[:2, :2].det() == 704
    for family in metric["families"]:
        b = vector(QQ, family["covector"])
        U = matrix(QQ, family["unimodular_basis"])
        assert abs(U.det()) == 1 and b*U == vector(QQ, [1, 0, 0])
        assert all(c in QQ and c.denominator() == 1 for c in U.inverse().list())
        v = A.inverse()*b / (b*A.inverse()*b)
        assert [str(c) for c in v] == family["continuous_minimizer"]
        assert QQ(family["alpha"]) == 1/(b*A.inverse()*b)
        p = family["period"]
        assert all((p*c).denominator() == 1 for c in v)
        from math import lcm
        assert p == lcm(*(int(c.denominator()) for c in v))
    f = next(x for x in metric["families"] if x["covector"] == [2, 3, 5])
    # Solve directly: (x,y,z)=(t,-3n-4t-5k,2n+2t+3k).
    U = matrix(QQ, [[0, 1, 0], [-3, -4, -5], [2, 2, 3]])
    assert U.det() == -1 and vector(QQ, [2, 3, 5])*U == vector(QQ, [1, 0, 0])
    B = U[:, 1:]
    H = B.transpose()*A*B
    schur = H[0, 0]-H[0, 1]**2/H[1, 1]
    v = vector(QQ, [45, 277, 242])/2131
    c = U.inverse()*v
    assert c[0] == 1 and schur > 0
    alpha = QQ(800)/2131
    scanned = ties = max_solutions = 0
    for row in f["residues"]:
        n = row["residue"]
        ct, ck = n*c[1], n*c[2]
        def candidates_at(t):
            kc = ck-H[0, 1]/H[1, 1]*(t-ct)
            result = []
            for k in set((int(floor(kc)), int(ceil(kc)))):
                state = U*vector(QQ, [n, t, k])
                value = state*A*state
                result.append((value, tuple(int(z) for z in state)))
            return result
        seeds = [z for t in set((int(floor(ct)), int(ceil(ct)))) for z in candidates_at(t)]
        upper = min(z[0] for z in seeds)-alpha*n*n
        radius = isqrt(int((upper/schur).floor()))
        if radius*radius < upper/schur:
            radius += 1
        best, states = None, set()
        for t in range(int(floor(ct))-radius-1, int(ceil(ct))+radius+2):
            if schur*(t-ct)**2 > upper:
                continue
            scanned += 1
            for value, state in candidates_at(t):
                if best is None or value < best:
                    best, states = value, {state}
                elif value == best:
                    states.add(state)
        assert best == row["minimum"], (n, best, row["minimum"])
        assert best-alpha*n*n == QQ(row["correction"])
        assert states == {tuple(x) for x in row["minimizers"]}, (n, states, row["minimizers"])
        ties += len(states) > 1
        max_solutions = max(max_solutions, len(states))
    # Independent enumeration of spectral multiplicities.
    filtered = json.loads((root / "theory315-filtered.json").read_text())
    for row in filtered["initial_mean_zero_spectrum"]:
        lam = row["eigenvalue"]
        pairs = {(n, k) for n in range(1, lam+1) for k in range(lam+1) if n*(2*k+1) == lam}
        assert pairs == {tuple(x) for x in row["positive_modes"]}
        assert row["multiplicity"] == 2*len(pairs)
    pins = ["theory315-metric.md", "apoly/theory315_metric.py", metric_name,
            "theory315-filtered.md", "apoly/theory315_filtered.py", "theory315-filtered.json"]
    return {"schema": "Theory315IndependentMetricFilteredReview-v1",
            "production_constructors_imported": False, "families_saturation_checked": 5,
            "alternate_affine_basis": [[int(z) for z in row] for row in U.rows()],
            "alternate_kernel_Gram": [[int(z) for z in row] for row in H.rows()],
            "Schur_complement": str(schur), "all_residues_compared": 2131,
            "one_dimensional_slices_scanned": scanned, "residues_with_ties": ties,
            "maximum_minimizer_count": max_solutions, "all_minimizer_sets_match": True,
            "mean_zero_multiplicities_checked": len(filtered["initial_mean_zero_spectrum"]),
            "pins": [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()} for p in pins],
            "automatic_promotions": 0}


if __name__ == "__main__":
    import sys
    print(json.dumps(check(metric_name=sys.argv[1] if len(sys.argv)>1 else "theory315-metric-v4.json"), indent=2))

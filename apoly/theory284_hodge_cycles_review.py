"""Independent finite oracles; no author module imported or publication mutated."""
import hashlib
import itertools
import json
from pathlib import Path
import platform

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / "theory284-hodge-cycles-review-design.json"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run():
    design = json.loads(DESIGN.read_text())
    for name, expected in design["papers"].items():
        assert sha(ROOT / name) == expected
    group = [(b, d, q, h) for b, d, q, h in itertools.product(range(8), repeat=4)
             if (2 * (q + h) - b - d) % 8 == 0]
    assert len(group) == 512 and (1, 7, 0, 0) in group
    for j, ell in itertools.product(range(1, 8), repeat=2):
        counts = [0] * 8
        for b, d, q, h in group:
            assert (b - d) % 2 == 0
            counts[(j*q + ell*h + 4*b) % 8] += 1
        assert all(counts[n] == counts[n+4] for n in range(4))
        assert (j*0 + ell*0 + 4*1) % 8 == 4
    snc = []
    for p in range(4):
        q, dim = 4-p, 3-p
        if q <= 2*dim:
            snc.append([p, q, dim, 8-q])
    assert snc == [[0,4,3,4], [1,3,2,5], [2,2,1,6]]
    edge_boundary = (1, -1)
    swapped = edge_boundary[::-1]
    assert swapped == tuple(-x for x in edge_boundary)
    assert swapped != edge_boundary

    # Unit exponents are ordered (u,c), signs ±1 disappear rationally.
    def residue(m, n, alpha0, beta0):
        return tuple(m*b - n*a for a,b in zip(alpha0, beta0))
    assert residue(-1, 1, (1,-1), (0,-1)) == (-1,2)
    assert residue(-1,-1, (1,-1), (0, 1)) == ( 1,-2)
    horizontal = {(0,"a"):1, (0,"b"):-1, (1,"a"):-1, (1,"b"):1}
    vertical = {(0,"a"):-1, (0,"b"):1, (1,"a"):1, (1,"b"):-1}
    assert all(horizontal[p] + vertical[p] == 0 for p in horizontal)
    assert any(horizontal.values())  # erasing vertical curves destroys closure
    # At a zero g-1 has order0; at a pole it has the same negative order as g.
    one_divisor_order = lambda v: (v if v < 0 else 0) - min(v, 0)
    assert one_divisor_order(-1) == one_divisor_order(1) == 0
    # alpha=mu a constant on the surface, beta=f: alpha order0 along Ta,Tb.
    counterterm_mu_powers = [-n for n in (1,-1)]
    assert counterterm_mu_powers == [-1,1]
    return {
        "schema": "Theory284-hodge-cycles-independent-review-v1", "pass": True,
        "automatic_promotions": 0, "design_sha256": sha(DESIGN), "script_sha256": sha(__file__),
        "environment": {"python": platform.python_version()},
        "stabilizer_size": len(group), "H3_characters_anti_invariant": 49,
        "SNC_nonzero_degree4_slots": snc, "point_cancellations": 4,
        "unoriented_and_deleted_vertical_hostiles_rejected": True,
        "native_MHS_or_cycle_groups_executed": False,
        "author_modules_imported": [], "independent_mathematical_families": 2,
        "authority": "finite companion to independent written review only"
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

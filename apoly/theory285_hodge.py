"""Exact finite companions for the explicit Theory285 boundary resolution.

This computes a fan and group congruences, not a geometric resolution functor,
cohomology, or a proof of the Hodge conjecture. It prints and never writes.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def determinant(columns):
    n = len(columns)
    a = [[F(columns[j][i]) for j in range(n)] for i in range(n)]
    answer = F(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            answer = -answer
        value = a[j][j]
        answer *= value
        a[j] = [x / value for x in a[j]]
        for i in range(j + 1, n):
            scale = a[i][j]
            a[i] = [x - scale * y for x, y in zip(a[i], a[j])]
    return answer


def coordinates(columns, vector):
    denominator = determinant(columns)
    assert denominator
    return tuple(determinant(columns[:j] + [vector] + columns[j+1:]) /
                 denominator for j in range(len(columns)))


def in_lattice(vector):
    generator = (1, 3, 3, 3)
    return any(all((F(x) - F(k*g, 4)).denominator == 1
                   for x, g in zip(vector, generator)) for k in range(4))


def resolution_fan():
    rays = {f"e{i+1}": tuple(F(int(i == j)) for j in range(4))
            for i in range(4)}
    rays.update({"v3": tuple(F(x, 4) for x in (3, 1, 1, 1)),
                 "v2": tuple(F(x, 4) for x in (2, 2, 2, 2)),
                 "v1": tuple(F(x, 4) for x in (1, 3, 3, 3))})
    assert all(in_lattice(v) for v in rays.values())
    cones = [tuple(f"e{i}" for i in range(1, 5))]
    stages = []
    for new_ray in ("v3", "v2", "v1"):
        fresh, affected = [], []
        for cone in cones:
            coeffs = coordinates([rays[r] for r in cone], rays[new_ray])
            if all(x > 0 for x in coeffs):
                affected.append({"cone": list(cone),
                                 "coordinates": [str(x) for x in coeffs]})
                fresh.extend(cone[:j] + (new_ray,) + cone[j+1:]
                             for j in range(4))
            else:
                fresh.append(cone)
        assert len(affected) == 1
        cones = fresh
        indices = [4 * abs(determinant([rays[r] for r in cone]))
                   for cone in cones]
        assert all(x.denominator == 1 for x in indices)
        stages.append({"insert": new_ray, "affected": affected,
                       "cone_indices_in_N": [int(x) for x in indices]})
    assert len(cones) == 10
    assert all(4 * abs(determinant([rays[r] for r in cone])) == 1
               for cone in cones)
    stars = {}
    for name in ("v1", "v2", "v3"):
        adjacent = sorted({r for cone in cones if name in cone
                           for r in cone if r != name})
        stars[name] = {"adjacent_rays": adjacent,
                       "toric_picard_rank": len(adjacent) - 3}
    assert [stars[v]["toric_picard_rank"] for v in ("v1", "v2", "v3")] == [1, 2, 2]
    assert {v for c in cones if "e1" in c for v in c if v.startswith("v")} == {"v3"}
    return rays, cones, stages, stars


def pin(path):
    return {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}


def run():
    group = [g for g in product(range(8), repeat=4)
             if (2*(g[2]+g[3])-g[0]-g[1]) % 8 == 0]
    tau, sigma, eta = (0, 0, 2, 0), (2, 2, 2, 2), (2, 2, 0, 0)
    assert len(group) == 512
    coset = lambda x: tuple((a-b) % 8 for a, b in zip(x, tau)) in group
    assert coset(sigma) and coset(eta)
    assert sigma not in group and eta not in group
    rays, cones, stages, stars = resolution_fan()
    block_columns = [(F(1), F(-1, 4), F(-1, 4)),
                     (F(0), F(1), F(0)), (F(0), F(0), F(1))]
    assert determinant(block_columns) == 1
    assert 4*rays["v3"][3] == 1
    # Projection of v3 to N / Z e1 has equal positive remaining entries:
    # the strict-E star is the scalar 1/4(1,1,1) resolution, with P2 zero section.
    assert rays["v3"][1:] == (F(1, 4),)*3
    # A weight-four chart has quotient weights (1,-1,-1,-1) mod 4.
    assert tuple(x % 4 for x in (1, -1, -1, -1)) == (1, 3, 3, 3)
    # Cartier T^4, not the non-Cartier coordinate T, measures the B multiplicity.
    return {
        "campaign": "Theory285", "lane": "hodge", "status": "advisory",
        "baseline": "4363af2c3", "automatic_promotions": 0,
        "authority": "exact finite fan/group checks accompanying separate receiver-local proof",
        "group_order": len(group), "tau": list(tau), "sigma": list(sigma),
        "eta": list(eta), "sigma_and_eta_in_tau_G": True,
        "quotient_lattice": "Z^4 + Z(1,3,3,3)/4",
        "rays": {k: [str(x) for x in v] for k, v in rays.items()},
        "star_subdivision_stages": stages,
        "smooth_maximal_cones": [list(c) for c in cones],
        "exceptional_toric_stars": stars,
        "boundary_components": {"strict_D0": 1, "strict_weighted_exceptional_E": 4,
                                "toric_exceptional_F": 24, "total": 29},
        "each_E_Picard_basis": ["H=pi*O_E(4)/4", "B_plus", "B_minus"],
        "each_E_incidence_columns": [[str(x) for x in c] for c in block_columns],
        "each_E_incidence_determinant": "1",
        "projection_conclusion_requires_written_geometry": "eP=0 on the specified resolution",
        "source_pins": [dict(pin(MIRROR / "2007.13786/source/gauss.tex"), lines="124-129")],
        "pins": [pin(ROOT / x) for x in ["theory285-hodge-design.md",
                 "theory285-hodge-design-addendum.md", "theory285-hodge.md",
                 "theory284-hodge.md", "theory283-hodge.md", "apoly/theory285_hodge.py"]],
        "not_executed": ["cohomology functors", "algebraic global blowup backend",
                         "arbitrary-resolution I_e", "full unprojected Hodge conjecture"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

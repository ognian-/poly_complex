"""Finite companions only: not an implementation of MHS, resolution or Chow.

Run: python apoly/theory284_hodge.py
Written mathematics: theory284-hodge.md; designs precede this execution.
"""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def pin(path):
    return {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}


def run():
    group = [(b, d, q, h) for b, d, q, h in product(range(8), repeat=4)
             if (2 * (q + h) - b - d) % 8 == 0]
    gamma = (1, 7, 0, 0)
    assert len(group) == 512 and gamma in group
    assert (4 * gamma[0]) % 8 == (4 * gamma[1]) % 8 == 4
    assert gamma[2:] == (0, 0)
    # From the inherited equivariant TS representation, NOT a fresh TS proof.
    inventories = []
    for j, k in product(range(1, 8), repeat=2):
        counts = Counter((4 * b + j * q + k * h) % 8 for b, d, q, h in group)
        assert all(counts[r] == counts[(r + 4) % 8] for r in range(4))
        assert (4 * gamma[0] + j * gamma[2] + k * gamma[3]) % 8 == 4
        inventories.append({"q_character": j, "h_character": k,
                            "phase_counts": [counts[r] for r in range(8)],
                            "invariant": counts[0] == 512})
    assert not any(row["invariant"] for row in inventories)

    diagonal = []
    for p in range(4):
        q = 4 - p
        dimension = 3 - p
        diagonal.append({"p": p, "q": q, "stratum_dimension": dimension,
                         "homology_weight": -q, "support_weight": 8 - q,
                         "forced_zero_by_dimension": q > 2 * dimension})
    assert [row["support_weight"] for row in diagonal
            if not row["forced_zero_by_dimension"]] == [4, 5, 6]
    differential_weights = []
    for p in range(4):
        for q in range(7):
            for r in range(2, p + 1):
                target_q = q + r - 1
                assert -q != -target_q
                differential_weights.append([p, q, r, -q, -target_q])
    # Source of d1 into (0,4): pair surfaces. Into (1,3) and (2,2)
    # the respective triple-curve and quadruple-point groups vanish.
    assert 4 == 2 * 2 and 3 > 2 * 1 and 2 > 2 * 0

    # Cech orientation hostile: the pair changes sign under component swap.
    delta = (1, -1)
    swapped_delta = delta[::-1]
    signed_source_image = tuple(-v for v in delta)
    assert swapped_delta == signed_source_image
    assert swapped_delta != delta  # Wrong unoriented-pair action fails.
    # Exact abstract incidence/assembly fixture; not an actual geometric matrix.
    relation = (1, -1, 0)
    g = ((1, 1, 0), (0, 0, 1))
    assert [sum(x * y for x, y in zip(row, relation)) for row in g] == [0, 0]
    assert g[0][0] * g[1][2] - g[0][2] * g[1][0] == 1
    # Rank(g)=2, rank(delta)=1 gives ker(g)=im(delta) in Q^3.
    # Non-Tate labels illustrate why purity alone is not the Hodge conjecture.
    possible_shifted_types = [(3, 1), (2, 2), (1, 3)]
    assert [(p + 1, q + 1) for p, q in [(2, 0), (1, 1), (0, 2)]] == possible_shifted_types

    sources = [
        ("1907.01699v2/source/20190509.tex", "371-398; 655-683"),
        ("0810.4896v3/source/main.tex", "503-519"),
        ("2509.03700v2/source/clemens-schmid.tex", "291-314"),
        ("0907.3535v3/source/coniveau11.tex", "534-544"),
        ("1107.2600v1/source/main.tex", "247-263"),
        ("2605.05782v1/source/TS0n.tex", "691-699; inherited Theory278 adapter"),
    ]
    return {
        "campaign": "Theory284", "lane": "hodge", "status": "advisory",
        "automatic_promotions": 0,
        "baseline": "98e56028ecf097520d1746e9d0a3da106a7d81a4",
        "authority": "Exact finite companions to a separate written geometric proof",
        "receiver": "Theory283 actual equivariant SNC projective completion; all boundary components",
        "pins": [pin(ROOT / name) for name in [
            "theory284-hodge-design.md", "theory284-hodge-design-addendum.md",
            "theory278-hodge.md", "theory278-main-integration.md",
            "theory279-hodge.md", "theory283-hodge.md", "theory283-main-integration.md",
            "theory284-hodge.md", "apoly/theory284_hodge.py"]],
        "source_pins": [dict(pin(MIRROR / path), lines=lines) for path, lines in sources],
        "checks": {
            "group_order": len(group), "component_swap": list(gamma),
            "H3_character_count": len(inventories), "H3_G_invariant_count": 0,
            "H3_character_inventory": inventories,
            "support_diagonal": diagonal,
            "higher_differential_weight_checks": differential_weights,
            "signed_pair_relation": list(delta),
            "unoriented_pair_hostile_rejected": True,
            "abstract_incidence_matrix": [list(row) for row in g],
            "abstract_kernel_generator": list(relation),
            "possible_non_Tate_types_are_not_actual_inventory": possible_shifted_types,
        },
        "written_conclusions_pending_review": [
            "eH3(X)=0 from the actual global component-swap symmetry",
            "I_e=eH4_D(Ytilde), pure weight four",
            "I_e is the signed full-boundary incidence cokernel eR -> eP",
            "rational Hodge classes of I_e are boundary divisor cycle classes",
            "rational cycle class is surjective onto Hdg4 of the specified eH4(Ytilde)",
        ],
        "not_executed": ["resolution charts", "actual boundary Picard groups",
                         "actual Gysin matrix", "dimension of I_e", "MHS functors",
                         "Chow groups", "formal proof of support algebraicity"],
        "open": ["full unprojected Hodge target", "integral saturation", "effectivity",
                 "Chow eigenrelations", "old support-pushforward kernel", "explicit boundary cycle basis"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

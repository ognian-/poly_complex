"""Independent finite ratio-count and pairwise-independence review checks."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial
from pathlib import Path
import hashlib
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]


def exact_ratio_counts(k, n):
    pairs = list(combinations(range(k), 2))
    counts = {pair: Counter() for pair in pairs}
    rank = 0
    for tail in permutations(range(1, n), k-1):
        points = (0,) + tail
        rank += 1
        for i, j in pairs:
            counts[i, j][(points[j]-points[i]) % n] += 1
    return rank, counts


class IndependentRootReviewTests(unittest.TestCase):
    def test_every_pair_ratio_multiplicity(self):
        for k in range(2, 7):
            for n in range(2, 9):
                rank, counts = exact_ratio_counts(k, n)
                expected = 0 if n < k else factorial(n-1)//factorial(n-k)
                self.assertEqual(rank, expected)
                multiplicity = 0 if n < k else factorial(n-2)//factorial(n-k)
                for frequencies in counts.values():
                    self.assertEqual(frequencies.get(0, 0), 0)
                    self.assertEqual([frequencies.get(a, 0) for a in range(1, n)],
                                     [multiplicity] * (n-1))

    def test_pairwise_independent_jointly_dependent(self):
        for n in range(2, 20):
            triples = [(a, b, (a+b) % n) for a, b in product(range(n), repeat=2)]
            for i, j in combinations(range(3), 2):
                self.assertEqual(Counter((x[i], x[j]) for x in triples),
                                 Counter(product(range(n), repeat=2)))
            self.assertEqual(len(set(triples)), n*n)
            self.assertLess(len(set(triples)), n**3)

    def test_falling_rank_nullity_a2(self):
        for n in range(2, 15):
            rank, counts = exact_ratio_counts(3, n)
            self.assertEqual(n*n-rank, 3*n-2)
            self.assertEqual(sum(sum(c.values()) for c in counts.values()), 3*rank)


def build():
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(IndependentRootReviewTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    paths = ["theory276-spectral.md", "theory276-spectral-initial-draft.md",
             "theory276-spectral.json", "apoly/theory276_spectral.py",
             "apoly/theory276_spectral_review.py", "theory276-spectral-review.md"]
    packet = {"schema": "Theory276IndependentSpectralReview-v1", "automatic_promotions": 0,
              "verdict": "accepted scoped derivations after pairwise/joint dependence prose correction",
              "authority": "independent mathematical reconstruction, exact bounded ratio counts, source-verified classical input",
              "source": {"url": "https://arxiv.org/pdf/0710.3981v1",
                         "inspected": ["1.10", "1.12", "1.13", "1.17", "1.18"],
                         "domain": "a=b=0 in (1.18) gives Re gamma > -1/k",
                         "historical_proof_reaudited": False},
              "review_correction": {"old": "pairwise dependent as a family",
                                    "new": "jointly dependent but pairwise independent",
                                    "formulas_changed": False,
                                    "old_draft_retained": "theory276-spectral-initial-draft.md"},
              "exact_checks": {"independent_tests": result.testsRun,
                               "ratio_count_k": [2, 6], "ratio_count_N": [2, 8],
                               "pairwise_independence_N": [2, 19],
                               "main_companion_tests_rerun": 7,
                               "main_companion_runtime_seconds": 1.582},
              "guards": ["fixed k>=2", "normalized Haar trace", "real t>0", "0<c<1/k",
                         "two-term chain, not torus cellular chain", "pdet is not determinant",
                         "law factorization, not native operator factorization"],
              "not_claimed": ["formal analytic proof", "new Dyson theorem", "arbitrary group determinant approximation",
                              "nonabelian building or subfactor adapter", "search-first origin"],
              "files": {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
    target = ROOT / "theory276-spectral-review.json"
    with target.open("x") as stream:
        json.dump(packet, stream, indent=2, sort_keys=True)
        stream.write("\n")


if __name__ == "__main__":
    build()

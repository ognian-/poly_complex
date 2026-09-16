from fractions import Fraction as Q

from theory163_rank_calculus import (
    binomial_value,
    compute,
    fold_defect,
    diagonal,
    identity,
)


def test_theory163_rank_panel_exact():
    panel = compute()
    assert all(row["exact"] for row in panel["commutators"].values())
    assert panel["vandermonde_checks"]["all_exact"]
    assert panel["lagrange"]["exact"]
    assert panel["P3"]["wedge_exact"]
    assert all(row["translated_exact"] for row in panel["P3"]["Schouten_shift_rows"])


def test_binomial_interaction_thresholds():
    assert [binomial_value(r, 2) for r in range(4)] == [0, 0, 1, 3]
    assert [binomial_value(r, 3) for r in range(4)] == [0, 0, 0, 1]


def test_fold_defect_telescope_exact_and_losing():
    source = diagonal([0, 1, 2, 3])
    target = diagonal([0, 1, 2, 3])
    residual, direct, propagated = fold_defect(target, identity(4), source, 6)
    assert direct == propagated
    assert all(x == 0 for row in residual for x in row)

    quotient = [[Q(1), 0, 0, 0], [0, Q(1), Q(1), 0], [0, 0, 0, Q(1)]]
    residual, direct, propagated = fold_defect(diagonal([0, 1, 2]), quotient, source, 6)
    assert direct == propagated
    assert any(x != 0 for row in residual for x in row)


if __name__ == "__main__":
    test_theory163_rank_panel_exact()
    test_binomial_interaction_thresholds()
    test_fold_defect_telescope_exact_and_losing()
    print("theory163 rank calculus: 3 tests passed")

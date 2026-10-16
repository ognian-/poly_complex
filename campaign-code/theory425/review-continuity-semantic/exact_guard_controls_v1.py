"""Small exact hostile controls for semantic applicability, not new receiver proofs.

These controls distinguish hypotheses that the current producers do not supply.
They are deliberately not counted as original Work2, Fermat, RDIC, or machine
constructions. The actual campaign proofs are inputs to the semantic review.
"""
import json
from fractions import Fraction as Q
from pathlib import Path


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def magnus(word, degree):
    out = {"": 1}
    for letter in word:
        new = dict(out)
        for monomial, coefficient in out.items():
            if len(monomial) < degree:
                k = monomial + letter
                new[k] = new.get(k, 0) + coefficient
        out = new
    return out


def main():
    tests = []
    shear = [[1, 1], [0, 1]]
    gram = matmul(list(map(list, zip(*shear))), shear)
    assert shear[0][0]*shear[1][1]-shear[0][1]*shear[1][0] == 1
    assert gram == [[1, 1], [1, 2]] and gram != [[1, 0], [0, 1]]
    tests.append(dict(id="unit-Jacobian-does-not-preserve-metric-or-H1-marking", determinant=1, shear=shear, pulled_back_Euclidean_metric=gram))

    m = 4
    f, g = [0, 1]+[0]*m, [0, 1]+[0]*(m-1)+[1]
    assert f[:m+1] == g[:m+1]
    df = [(i+1)*f[i+1] for i in range(m+1)]
    dg = [(i+1)*g[i+1] for i in range(m+1)]
    assert df != dg and dg[m]-df[m] == m+1
    tests.append(dict(id="fixed-jet-equality-not-differential-congruence", jet_order=m, same_jet=f[:m+1], differentiated_f=df, differentiated_g=dg))

    e = [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]]
    b = [[1, 0]]
    be = matmul(b, e)
    assert be == [[Q(1, 2), Q(1, 2)]] and be != b
    tests.append(dict(id="general-boundary-need-not-commute-with-cylinder-average", boundary=b, boundary_after_average=[[str(x) for x in row] for row in be], target_average="identity", actual_RDIC_attachment=False))

    unnormalized = [[1, 1], [1, -1]]
    assert unnormalized[0][0]*unnormalized[1][1]-unnormalized[0][1]*unnormalized[1][0] == -2
    assert matmul(unnormalized, [[1], [0]]) == [[1], [1]]
    tests.append(dict(id="Haar-average-detail-retains-integral-index", unnormalized_determinant=-2, unnormalized_image="sum and difference have the same parity", normalized_matrix_preserves_integral_lattice=False))

    a, c = magnus("xyyx", 3), magnus("yxxy", 3)
    lower_a = {k:v for k,v in a.items() if len(k)<=2}
    lower_c = {k:v for k,v in c.items() if len(k)<=2}
    assert lower_a == lower_c and a != c
    delta = {k: a.get(k,0)-c.get(k,0) for k in sorted(set(a)|set(c)) if a.get(k,0)!=c.get(k,0)}
    assert all(len(k)==3 for k in delta)
    tests.append(dict(id="ordered-word-detail-survives-class-two-forgetting", words=["xyyx", "yxxy"], equal_through_degree=2, degree_three_difference=delta, original_admitted_recorder_states_supplied=False))

    assert Q(1,2) != Q(5,12)
    tests.append(dict(id="same-event-density-tilt-needs-normalization", carrier="abstract unit interval control, not original Fermat cube", event="[0,1/2]", uniform_probability="1/2", density="1+x", normalization="3/2", tilted_probability="5/12"))

    assert 320-2*2*16+4*8 == 288
    assert 288-32 == 256
    tests.append(dict(id="selected-octic-projection-does-not-determine-original-class", original_square=320, primitive_square=288, selected_primitive_square=32, unselected_square=256, evidence_origin="Root425 independently reviewed original-Z calculation; arithmetic cross-check only"))

    # An invertible ambient affine map does not make an inconsistent fibre nonempty.
    assert not any(Q(n, 2) <= 0 and Q(n, 2) >= 1 for n in range(-4, 5))
    tests.append(dict(id="ambient-invertibility-not-constrained-fibre-nonemptiness", map="identity", constraints=["x<=0", "x>=1"], exact_inconsistency="1<=x<=0 contradicts 1>0", original_14592_branch_checks=False))

    output = dict(schema="Theory425SemanticExactGuardControls-v1", status="PASS", controls=tests, original_receiver_constructions=0, source_execution_credit=0, automatic_promotions=0)
    Path(__file__).with_name("exact-guard-controls-v1.json").write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(dict(status="PASS", controls=len(tests), original_receiver_constructions=0, automatic_promotions=0)))


if __name__ == "__main__":
    main()

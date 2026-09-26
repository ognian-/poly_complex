"""Bounded exact rational-angle stability census, separate from frozen proof."""
import json


def sign_sine(a):
    a %= 256
    return (a > 0 and a < 128) - (a > 128)


def wedge(a, b, target):
    signs = [sign_sine(b-a), sign_sine(b-target), sign_sine(target-a)]
    assert 0 not in signs, (a, b, target)
    return signs[0] if len(set(signs)) == 1 else 0


def evaluate(eps_b, eps_d, q_shift, k_shift, push_angle):
    a1 = 0
    boundary = 0
    for h in range(2):
        for b in range(2):
            for d in range(2):
                for q in range(2):
                    first = 64*(q_shift+q)
                    second = 160+eps_b+eps_d+64*(b+d-h+k_shift)
                    a1 += (-1)**(b+d+q+h)*wedge(first, second, 16)
        for branch in range(8):
            tangent = sum((-1)**(b+h)*wedge(
                16+eps_b+64*b, 144+32*(branch+h), 128+push_angle)
                for b in range(2))
            normal = sum((-1)**(d+q)*wedge(
                -16+eps_d+64*d,
                80+32*(h-branch+2*(q_shift+q))-64*k_shift, 0)
                for d in range(2) for q in range(2))
            boundary += tangent*normal
    return {"q_shift": q_shift, "k_shift": k_shift,
            "A1": a1, "T": boundary, "total": a1+boundary}


def main():
    phases = [(1, 2), (1, 3), (2, 3), (1, 4)]
    pushes = [0, 8, 32, 64, 96, 128, 160, 192, 224]
    target = [-1, -1, 1, 1]
    rows = []
    for eb, ed in phases:
        # Exact integer implications for the geometric proof's angle guards.
        assert 0 < eb < 8 and 0 < ed < 8
        assert eb+ed+2*max(eb, ed) < 32
        for push in pushes:
            cases = [evaluate(eb, ed, j, k, push)
                     for k in range(4) for j in range(4)]
            assert all(c["total"] == target[(c["q_shift"]-c["k_shift"])%4]
                       for c in cases)
            assert [c["A1"] for c in cases[:4]] == [-3, 3, -1, 1]
            assert [c["T"] for c in cases[:4]] == [2, -4, 2, 0]
            # Explicit degree reversal is linear in the fundamental chain.
            assert [-c["total"] for c in cases[:4]] == [1, 1, -1, -1]
            rows.append({"eps_b": eb, "eps_d": ed, "push_angle": push,
                         "cases": cases})
    print(json.dumps({
        "schema": "Theory282HodgeStability-v1",
        "automatic_promotions": 0,
        "authority": "exact finite stability census; no topology execution",
        "phase_units": "pi/128",
        "phase_pairs": phases,
        "push_angles": pushes,
        "case_count": len(rows)*16,
        "floating_point_operations": 0,
        "geometric_guards": {
            "positive_sin_8eps_and_sin_16eps": True,
            "odd_phase_gap_eps_b_plus_eps_d_plus_2max_less_pi4": True,
            "all_requested_cone_determinants_nonzero": True,
            "zero_coordinate_strata_preserved_by_phase_map": "manual proof",
            "global_compact_pushoff_exclusion": "manual proof, not executed"
        },
        "all_576_cases_match_branch_covariance": True,
        "base_A1_contributions": [-3, 3, -1, 1],
        "base_T_contributions": [2, -4, 2, 0],
        "base_values": target,
        "rows": rows,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

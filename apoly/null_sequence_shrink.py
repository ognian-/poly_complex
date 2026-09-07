"""Work 1738: a countable null family reduced to finite PL shrinking."""
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1738-null-sequence-shrink/v1"
ARCHIVE="evidence/null-sequence-shrink-v1.json"


def interval(n):
    c=Q(1,2**n); r=Q(1,2**(n+3)); return (c-r,c+r)


def support(n):
    c=Q(1,2**n); s=Q(1,2**(n+2)); return (c-s,c+s)


def diameter(n): return Q(1,2**(n+2))


def active_indices(epsilon, limit=100):
    return tuple(n for n in range(1,limit+1) if diameter(n)>=epsilon)


def build(write=False):
    rows=[]
    for epsilon in (Q(1,16),Q(1,64),Q(1,256),Q(1,1024)):
        active=active_indices(epsilon)
        rows.append({
            "epsilon":epsilon,"active":active,"active_count":len(active),
            "target_halfwidth":epsilon/Q(4),
            "tail_first_diameter":diameter(len(active)+1),
        })
    intervals=tuple(interval(n) for n in range(1,10))
    supports=tuple(support(n) for n in range(1,10))
    checks={
        "nine_disjoint_model_intervals": all(intervals[i+1][1]<intervals[i][0] for i in range(8)),
        "nine_disjoint_supports": all(supports[i+1][1]<supports[i][0] for i in range(8)),
        "fibres_inside_supports": all(supports[i][0]<intervals[i][0]<intervals[i][1]<supports[i][1] for i in range(9)),
        "diameters_form_null_sequence": all(diameter(n+1)<diameter(n) for n in range(1,20)),
        "four_epsilon_panels":len(rows)==4,
        "only_finitely_many_active":all(r["active_count"]<20 for r in rows),
        "inactive_tail_already_small":all(r["tail_first_diameter"]<r["epsilon"] for r in rows),
        "targets_smaller_than_epsilon":all(2*r["target_halfwidth"]<r["epsilon"] for r in rows),
        "active_count_grows_by_two_per_quartering":all(rows[i+1]["active_count"]==rows[i]["active_count"]+2 for i in range(3)),
        "accumulation_point_fixed":all(lo>0 for lo,_ in supports),
    }
    body={
        "fibres_formula":"D_n=[(7/8)2^-n,(9/8)2^-n], n>=1, plus singleton complement",
        "support_formula":"W_n=((3/4)2^-n,(5/4)2^-n)",
        "panels":rows,
        "construction":(
            "for epsilon, alter only finitely many D_n with diameter >= epsilon; "
            "apply the Work 1737 PL map in pairwise-disjoint saturated collars W_n; leave the null tail fixed"
        ),
        "inverse_limit":(
            "finite truncations retain the same earlier local maps; the untouched tail has diameter and maximal possible motion tending to zero"
        ),
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

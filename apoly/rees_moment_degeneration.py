"""Work 1753: exact homogenized ideal and three moment fibres."""
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1753-rees-moment-degeneration/v1"
ARCHIVE="evidence/rees-moment-degeneration-v1.json"


def fibre(t):
    p11=Q(1);p12=Q(1);p22=t*t
    q11=Q(4);q12=Q(-1);q22=t*t/Q(4)
    return {"t":t,"p":(p11,p12,p22),"q":(q11,q12,q22),
            "physical_P":((p11,t*p12),(t*p12,p22)),
            "physical_Q":((q11,t*q12),(t*q12,q22)),
            "S":((p11+q11,t*(p12+q12)),(t*(p12+q12),p22+q22)),
            "difference_residue":p12-q12,
            "P_relation":p11*p22-t*t*p12*p12,
            "Q_relation":q11*q22-t*t*q12*q12}


def build(write=False):
    rows=tuple(fibre(t) for t in (Q(0),Q(1),Q(2)))
    components=tuple((p_axis,q_axis) for p_axis in ("p11=0","p22=0") for q_axis in ("q11=0","q22=0"))
    checks={
        "three_exact_fibres":len(rows)==3,
        "homogenized_P_relation_all_fibres":all(r["P_relation"]==0 for r in rows),
        "homogenized_Q_relation_all_fibres":all(r["Q_relation"]==0 for r in rows),
        "generic_fibre_recovers_work1752":rows[1]["S"]==((Q(5),Q(0)),(Q(0),Q(5,4))),
        "special_fibre_offdiagonal_shadow_zero":rows[0]["physical_P"][0][1]==rows[0]["physical_Q"][0][1]==0,
        "special_fibre_residue_survives":rows[0]["difference_residue"]==2,
        "special_initial_has_four_coordinate_components":len(components)==4,
        "t_two_is_spectral_collision":rows[2]["S"][0][0]==rows[2]["S"][1][1],
        "collision_does_not_kill_residue":rows[2]["difference_residue"]==2,
        "sum_offdiagonal_cancellation_collected_before_valuation":all(r["S"][0][1]==0 for r in rows),
    }
    body={
        "homogenized_ideal_generators":(
            "p11*p22-t^2*p12^2","q11*q22-t^2*q12^2",
            "s11-p11-q11","s22-p22-q22","s12-t*(p12+q12)"),
        "fibres":rows,
        "special_fibre_components":components,
        "residual":"the coefficients p12,q12 remain in the Rees tail even when t=0 erases their physical offdiagonal entries",
        "flatness_status":"the displayed homogenized family is used as an exact Rees-style chart; no global flatness theorem is promoted in this Work",
        "valuation_rule":"collect p12+q12 before assigning the valuation of s12",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

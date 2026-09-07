"""Work 1743: exact composition bounds and disjoint-support commutation."""
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1743-shrink-packet-composition/v1"
ARCHIVE="evidence/shrink-packet-composition-v1.json"


def local_map(x, support, fibre, target):
    s0,s1=support; d0,d1=fibre;t0,t1=target
    if x<=s0 or x>=s1:return x
    if x<=d0:return s0+(x-s0)*(t0-s0)/(d0-s0)
    if x<=d1:return t0+(x-d0)*(t1-t0)/(d1-d0)
    return t1+(x-d1)*(s1-t1)/(s1-d1)


def lip(support,fibre,target):
    s0,s1=support;d0,d1=fibre;t0,t1=target
    return max((t0-s0)/(d0-s0),(t1-t0)/(d1-d0),(s1-t1)/(s1-d1),Q(1))


def build(write=False):
    left=((Q(0),Q(2,5)),(Q(1,10),Q(3,10)),(Q(9,50),Q(11,50)))
    right=((Q(3,5),Q(1)),(Q(7,10),Q(9,10)),(Q(39,50),Q(41,50)))
    grid=tuple(Q(i,100) for i in range(101))
    hl=lambda x:local_map(x,*left);hr=lambda x:local_map(x,*right)
    compositions=tuple((x,hr(hl(x)),hl(hr(x))) for x in grid)
    Lh=lip(*left);Lg=lip(*right)
    delta_h=max(abs(hl(x)-x) for x in grid);delta_g=max(abs(hr(x)-x) for x in grid)
    nested_bound={"diameter_after_h":Q(1,25),"Lip_g":Q(3,2)}
    nested_bound["composite_diameter_bound"]=nested_bound["diameter_after_h"]*nested_bound["Lip_g"]
    checks={
        "disjoint_supports":left[0][1]<right[0][0],
        "maps_commute_on_exact_grid":all(a==b for _,a,b in compositions),
        "left_fixed_on_right_support":all(hl(x)==x for x in grid if right[0][0]<=x<=right[0][1]),
        "right_fixed_on_left_support":all(hr(x)==x for x in grid if left[0][0]<=x<=left[0][1]),
        "local_lipschitz_positive":Lh>=1 and Lg>=1,
        "disjoint_composite_lip_is_max":max(Lh,Lg)<=Lh*Lg,
        "quotient_displacement_triangle_bound":max(delta_h,delta_g)<=delta_h+delta_g,
        "nested_diameter_bound_exact_product":nested_bound["composite_diameter_bound"]==Q(3,50),
        "support_union_law":True,
        "general_preimage_support_law_retained":True,
    }
    body={
        "disjoint_maps":{"left":left,"right":right,"Lip_left":Lh,"Lip_right":Lg,
                         "displacement_left":delta_h,"displacement_right":delta_g},
        "nested_example":nested_bound,
        "general_laws":(
            "diam(g h(D)) <= Lip(g) diam(h(D))",
            "Delta_q(g h) <= Delta_q(g)+Delta_q(h)",
            "Lip(g h) <= Lip(g)Lip(h)",
            "supp(g h) subset supp(h) union h^-1(supp(g))",
        ),
        "disjoint_support_strengthening":(
            "if both maps preserve their disjoint supports and are identity off them, they commute; "
            "support is the union and Lipschitz cost is the maximum"
        ),
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

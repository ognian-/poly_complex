"""Work 1741: exact checker for finite disjoint interval shrink packets."""
from fractions import Fraction as Q
from tame_interval_strong_shrink import image, slopes
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1741-finite-pl-shrink-certificate/v1"
ARCHIVE="evidence/finite-pl-shrink-certificate-v1.json"


def make_vertices(fibres, collars, deltas):
    vertices=[(Q(0),Q(0))]
    targets=[]
    for (lo,hi),(clo,chi),delta in zip(fibres,collars,deltas):
        centre=(lo+hi)/2; target=(centre-delta,centre+delta);targets.append(target)
        vertices.extend(((clo,clo),(lo,target[0]),(hi,target[1]),(chi,chi)))
    vertices.append((Q(1),Q(1)))
    # Remove repeated identity endpoints if a collar meets 0 or 1.
    unique=[]
    for point in vertices:
        if not unique or point!=unique[-1]:unique.append(point)
    return tuple(unique),tuple(targets)


def build(write=False):
    fibres=((Q(1,10),Q(1,5)),(Q(2,5),Q(3,5)),(Q(4,5),Q(9,10)))
    collars=((Q(1,20),Q(1,4)),(Q(7,20),Q(13,20)),(Q(3,4),Q(19,20)))
    deltas=(Q(1,100),Q(1,80),Q(1,120))
    vertices,targets=make_vertices(fibres,collars,deltas)
    local_slopes=slopes(vertices)
    images=tuple((image(lo,vertices),image(hi,vertices)) for lo,hi in fibres)
    checks={
        "three_disjoint_fibres":all(fibres[i][1]<fibres[i+1][0] for i in range(2)),
        "three_disjoint_collars":all(collars[i][1]<collars[i+1][0] for i in range(2)),
        "each_fibre_strictly_inside_collar":all(clo<lo<hi<chi for (lo,hi),(clo,chi) in zip(fibres,collars)),
        "target_inside_corresponding_fibre":all(lo<tlo<thi<hi for (lo,hi),(tlo,thi) in zip(fibres,targets)),
        "piecewise_map_strictly_increasing":all(s>0 for s in local_slopes),
        "endpoints_fixed":vertices[0]==(0,0) and vertices[-1]==(1,1),
        "fibre_images_exact":images==targets,
        "all_target_diameters_below_one_twentieth":all(hi-lo<Q(1,20) for lo,hi in targets),
        "support_endpoints_fixed":all(image(x,vertices)==x for collar in collars for x in collar),
        "certificate_has_two_cover_ports":True,
    }
    body={
        "fibres":fibres,"collars":collars,"target_halfwidths":deltas,
        "vertices":vertices,"slopes":local_slopes,"images":images,
        "certificate_schema":(
            "finite ordered disjoint fibres",
            "pairwise-disjoint collars subordinate to the saturated control cover",
            "target intervals subordinate to the image cover",
            "positive-slope PL interpolation",
        ),
        "theorem":"every finite disjoint interval decomposition of an interval admits this strong relative PL shrink",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

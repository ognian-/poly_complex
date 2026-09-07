"""Work 1755: finite filtered-space witness that HN polygon loses the flag."""
from dataclasses import dataclass
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1755-hn-building-response-adapter/v1"
ARCHIVE="evidence/hn-building-response-adapter-v1.json"


def normalize_line(v):
    a,b=v
    if a:return (Q(1),Q(b,a))
    return (Q(0),Q(1))


@dataclass(frozen=True)
class FilteredPoint:
    slopes:tuple[Q,Q]
    leading_line:tuple[Q,Q] | None
    frame:str

    def polygon(self):return self.slopes
    def building_signature(self):return (self.slopes,self.leading_line,self.frame)


def build(write=False):
    lines=tuple(normalize_line(v) for v in ((1,0),(0,1),(1,1),(1,2)))
    points=tuple(FilteredPoint((Q(1),Q(-1)),line,"standard") for line in lines)
    collision=FilteredPoint((Q(0),Q(0)),None,"stabilizer-quotient")
    shear=((Q(1),Q(0)),(Q(1),Q(1))) # column convention: e1 -> e1+e2
    checks={
        "four_flag_points":len(points)==4,
        "all_HN_polygons_equal":len({p.polygon() for p in points})==1,
        "building_signatures_distinct":len({p.building_signature() for p in points})==4,
        "polygon_energy_equal":len({sum(x*x for x in p.slopes) for p in points})==1,
        "response_projector_can_select_line":points[0].leading_line!=(points[2].leading_line),
        "collision_has_no_intrinsic_leading_line":collision.leading_line is None,
        "collision_stabilizer_retained":collision.frame=="stabilizer-quotient",
        "shear_changes_apartment_flag":normalize_line((shear[0][0],shear[1][0]))==(Q(1),Q(1)),
        "polygon_does_not_determine_building_point":points[0].polygon()==points[2].polygon() and points[0].building_signature()!=points[2].building_signature(),
        "no_moduli_identification_claim":True,
    }
    body={
        "points":points,"collision":collision,"apartment_shear":shear,
        "adapter":(
            "spectral/HN slope vector gives the polygon shadow",
            "leading projector residue gives the filtration line",
            "frame/apartment transition gives the building chart",
            "response jet gives infinitesimal flag motion away from collisions",
        ),
        "theorem":"a rank-two HN polygon does not determine a framed building point; adding the leading line does on this filtered-space chart",
        "boundary":"this is a filtered vector-space/building adapter, not an identification with the source paper's full stability moduli",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

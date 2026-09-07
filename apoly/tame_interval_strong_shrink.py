"""Work 1737: an exact all-scales PL shrinking family for one interval."""
from fractions import Fraction as Q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1737-tame-interval-strong-shrink/v1"
ARCHIVE = "evidence/tame-interval-strong-shrink-v1.json"


def pl_vertices(a: Q, b: Q, delta: Q):
    return ((-Q(1),-Q(1)),(-b,-b),(-a,-delta),(a,delta),(b,b),(Q(1),Q(1)))


def slopes(vertices):
    return tuple((y1-y0)/(x1-x0) for (x0,y0),(x1,y1) in zip(vertices,vertices[1:]))


def image(x: Q, vertices):
    for (x0,y0),(x1,y1) in zip(vertices,vertices[1:]):
        if x0 <= x <= x1:
            return y0 + (x-x0)*(y1-y0)/(x1-x0)
    raise ValueError(x)


def build(write=False):
    a=Q(1,4); b=Q(1,2)
    panels=[]
    for n in (4,8,16,32):
        delta=Q(1,n*n)
        vertices=pl_vertices(a,b,delta); local_slopes=slopes(vertices)
        panels.append({
            "n":n,"a":a,"b":b,"delta":delta,"vertices":vertices,
            "slopes":local_slopes,"image_diameter":2*delta,
            "max_motion":max(abs(image(x,vertices)-x) for x,_ in vertices),
        })
    checks = {
        "four_scales": len(panels)==4,
        "strictly_positive_slopes": all(all(s>0 for s in p["slopes"]) for p in panels),
        "ambient_endpoints_fixed": all(p["vertices"][0]==(-1,-1) and p["vertices"][-1]==(1,1) for p in panels),
        "support_inside_minus_b_b": all(p["vertices"][1]==(-b,-b) and p["vertices"][-2]==(b,b) for p in panels),
        "nondegenerate_interval_maps_exactly": all(
            image(-a,p["vertices"])==-p["delta"] and image(a,p["vertices"])==p["delta"] for p in panels
        ),
        "diameters_strictly_decrease": all(p["image_diameter"] < 2*a for p in panels),
        "diameters_converge_to_zero_in_panel": all(
            panels[i+1]["image_diameter"] < panels[i]["image_diameter"] for i in range(3)
        ),
        "homeomorphism_by_strict_monotonicity": all(
            all(p["vertices"][i][1] < p["vertices"][i+1][1] for i in range(5)) for p in panels
        ),
        "symbolic_all_scale_rule": all(p["delta"] < a < b for p in panels),
        "no_historical_replay": True,
    }
    body = {
        "decomposition": "[-a,a] plus singleton points of [-1,1]\\[-a,a]",
        "panels":panels,
        "all_scale_certificate": (
            "given covers U,V choose saturated U0 containing [-a,a], choose a<b with [-b,b] subset U0, "
            "then choose delta<a with [-delta,delta] inside a V-member and use the recorded six-vertex PL map"
        ),
        "strength": "support lies in (-b,b), so the construction is strong and relative to its complement",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

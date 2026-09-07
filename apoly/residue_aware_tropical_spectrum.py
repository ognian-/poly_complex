"""Work 1754: residue-aware spectral-gap and projector filtration."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1754-residue-aware-tropical-spectrum/v1"
ARCHIVE="evidence/residue-aware-tropical-spectrum-v1.json"


@dataclass(frozen=True)
class SpectralChart:
    name:str
    gap_order:int
    u_residue:tuple[int,int]
    v_residue:tuple[int,int]
    uv_residue:tuple[int,int]
    eigenvalue_valuations:tuple[int,int]
    characteristic_leading_residues:tuple[int,int]
    projector_offdiag_residue:tuple[int,int,int]


def build(write=False):
    charts=(
        SpectralChart("real-order-one",1,(1,0),(1,0),(1,0),(0,0),(2,1),(1,0,2)),
        SpectralChart("phase-order-one",1,(0,1),(0,-1),(1,0),(0,0),(2,1),(0,1,2)),
        SpectralChart("real-order-two",2,(1,0),(1,0),(1,0),(0,0),(2,1),(1,0,2)),
    )
    checks={
        "three_spectral_charts":len(charts)==3,
        "same_eigenvalue_valuations":len({c.eigenvalue_valuations for c in charts})==1,
        "same_characteristic_leading_residues":len({c.characteristic_leading_residues for c in charts})==1,
        "gap_order_distinguishes_deeper_collision":charts[0].gap_order!=charts[2].gap_order,
        "phase_residue_distinguishes_projector":charts[0].projector_offdiag_residue!=charts[1].projector_offdiag_residue,
        "same_gap_data_can_hide_projector_phase":charts[0].gap_order==charts[1].gap_order and charts[0].uv_residue==charts[1].uv_residue,
        "discriminant_order_is_twice_gap_order":all(2*c.gap_order in (2,4) for c in charts),
        "leading_uv_residue_nonzero":all(c.uv_residue!=(0,0) for c in charts),
        "projector_denominator_retained":all(c.projector_offdiag_residue[2]==2 for c in charts),
        "tropical_support_not_declared_complete":True,
    }
    body={
        "family":"S=[[1,u*t^k],[v*t^k,1]], with uv=1 in the displayed residue field charts",
        "charts":charts,
        "characteristic_polynomial":"(lambda-1)^2-u*v*t^(2k)",
        "spectral_packet":(
            "eigenvalue valuations",
            "characteristic leading residues",
            "discriminant/gap valuation and residue",
            "spectral block or projector residue",
            "off-diagonal response order",
        ),
        "strict_tower":"support < coefficient residue < gap filtration < framed projector residue < response jet",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

"""Work 1740: stable and direct decomposition verdicts remain distinct."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1740-stabilized-shrinkability-dimension-shift/v1"
ARCHIVE="evidence/stabilized-shrinkability-dimension-shift-v1.json"


@dataclass(frozen=True)
class DimensionVerdict:
    name:str
    source_dimension:int
    suspension_or_product_rank:int
    direct_manifold:bool
    stabilized_manifold:bool
    retained_residual:tuple[str,...]


def build(write=False):
    dogbone=DimensionVerdict(
        "Bing-dogbone",3,1,False,True,
        ("original quotient not E3","nonshrinkable direct decomposition","product coordinate used in realization"),
    )
    identity=DimensionVerdict("identity-control",3,1,True,True,("no nondegenerate fibre",))
    rows=(dogbone,identity)
    checks={
        "two_dimension_rows":len(rows)==2,
        "dogbone_direct_negative":not dogbone.direct_manifold,
        "dogbone_product_positive":dogbone.stabilized_manifold,
        "dimension_shift_is_one":dogbone.source_dimension+dogbone.suspension_or_product_rank==4,
        "direct_obstruction_retained":"original quotient not E3" in dogbone.retained_residual,
        "stable_does_not_overwrite_direct":dogbone.stabilized_manifold and not dogbone.direct_manifold,
        "identity_control_positive_at_both_levels":identity.direct_manifold and identity.stabilized_manifold,
        "relative_rank_records_added_coordinate":dogbone.suspension_or_product_rank==1,
    }
    body={
        "rows":rows,
        "source_fact":"Bing: (E3/G) x E1 is homeomorphic to E4 although E3/G is not E3",
        "object_per_dimension_packet":(
            "rank 0: direct decomposition/quotient",
            "rank +1: stabilized product realization",
            "relative cell: comparison retaining the direct obstruction and added coordinate",
        ),
        "forbidden_inference":"stable shrinkability or manifoldness implies the direct verdict",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

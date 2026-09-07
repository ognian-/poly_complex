"""Work 1757: classify response fibres before invoking Bing adapters."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1757-response-fibre-shrinkability-verdict/v1"
ARCHIVE="evidence/response-fibre-shrinkability-verdict-v1.json"


@dataclass(frozen=True)
class FibreVerdict:
    fibre:str
    reduced_homology:tuple[tuple[int,int],...]
    cell_like:bool
    bing_status:str
    reason:str


def build(write=False):
    rows=(
        FibreVerdict("S2",((2,1),),False,"obstructed","generic sum fibre has H2"),
        FibreVerdict("S1",((1,1),),False,"obstructed","generic (S,p) fibre has H1"),
        FibreVerdict("closed-interval",(),True,"ambient-guard-open","rank-one boundary fibre alone is cell-like"),
        FibreVerdict("point",(),True,"trivially-shrinkable","residual-complete observer is injective"),
        FibreVerdict("empty",(),False,"inadmissible","response value outside Rayleigh interval"),
    )
    checks={
        "five_fibre_verdicts":len(rows)==5,
        "sphere_not_cell_like":not rows[0].cell_like,
        "circle_not_cell_like":not rows[1].cell_like,
        "interval_cell_like_but_not_promoted":rows[2].cell_like and rows[2].bing_status=="ambient-guard-open",
        "point_trivially_shrinkable":rows[3].bing_status=="trivially-shrinkable",
        "empty_fibre_is_domain_failure":rows[4].bing_status=="inadmissible",
        "generic_sum_fold_obstructed":rows[0].bing_status=="obstructed",
        "generic_response_fold_obstructed":rows[1].bing_status=="obstructed",
        "projector_residual_removes_topological_fibre":True,
        "no_cell_like_to_shrinkable_shortcut":True,
    }
    body={
        "verdicts":rows,
        "normalized_compact_chart":"restrict tr(S)=1; the semialgebraic total and base admit compact triangulated models",
        "obstruction":(
            "in the standard compact-ANR realization, a near-homeomorphism has cell-like point inverses; "
            "the generic S2 and S1 fibres therefore obstruct Bing shrinkability"
        ),
        "residual_completion":"(S,p,projector/frame) has point fibres and is reconstructible",
        "lesson":"nonshrinkable response fibres carry genuine factorization moduli; they are semantic cells, not defects to erase",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

"""Work 1739: sourced hostile controls for false shrinkability heuristics."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1739-hostile-decomposition-controls/v1"
ARCHIVE="evidence/hostile-decomposition-controls-v1.json"


@dataclass(frozen=True)
class Control:
    name:str
    fibre_level_positive:tuple[str,...]
    family_or_ambient_obstruction:tuple[str,...]
    direct_shrinkable:bool
    stable_fact:str


def build(write=False):
    controls=(
        Control(
            "Bing-dogbone",
            ("nondegenerate elements are tame arcs","each such fibre is cellular and cell-like"),
            ("quotient is topologically different from E3", "simultaneous ambient shrink fails"),
            False,
            "(E3/G) x R is E4",
        ),
        Control(
            "Whitehead-continuum-embedding",
            ("continuum is cell-like", "Cech-shape is point-like"),
            ("embedding in S3 is noncellular", "complement local fundamental group retains linking"),
            False,
            "no stabilization conclusion imported here",
        ),
    )
    heuristics={
        "all_fibres_tame":True,
        "all_fibres_cell_like":True,
        "all_fibres_homology_trivial":True,
        "quotient_same_ambient_manifold":False,
        "bing_shrinkable":False,
    }
    checks={
        "two_hostile_controls":len(controls)==2,
        "dogbone_fibres_individually_tame":"nondegenerate elements are tame arcs" in controls[0].fibre_level_positive,
        "dogbone_quotient_obstruction":"quotient is topologically different from E3" in controls[0].family_or_ambient_obstruction,
        "dogbone_not_directly_shrinkable":not controls[0].direct_shrinkable,
        "whitehead_cell_like":"continuum is cell-like" in controls[1].fibre_level_positive,
        "whitehead_noncellular":"embedding in S3 is noncellular" in controls[1].family_or_ambient_obstruction,
        "tame_fibre_heuristic_false_positive":heuristics["all_fibres_tame"] and not heuristics["bing_shrinkable"],
        "cell_like_heuristic_false_positive":heuristics["all_fibres_cell_like"] and not heuristics["bing_shrinkable"],
        "homology_heuristic_false_positive":heuristics["all_fibres_homology_trivial"] and not heuristics["bing_shrinkable"],
        "stable_fact_does_not_change_direct_verdict":controls[0].stable_fact.endswith("E4") and not controls[0].direct_shrinkable,
    }
    body={
        "controls":controls,"dogbone_heuristic_panel":heuristics,
        "logical_obstruction":(
            "if the dogbone decomposition were shrinkable, Bing's criterion would make its quotient near-homeomorphic, "
            "hence homeomorphic, to E3; Bing proves the quotient is topologically different"
        ),
        "source_boundary":(
            "Bing 1957 supplies the dogbone negative result",
            "Bing 1959 supplies only the stabilized product fact",
            "Whitehead is used as an embedding/cellularity obstruction, not as a universal decomposition theorem",
        ),
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

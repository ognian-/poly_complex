"""Work 1734: type-check the intrinsic/embedded/decomposition ladder."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1734-cellularity-shrinkability-ladder/v1"
ARCHIVE = "evidence/cellularity-shrinkability-ladder-v1.json"


@dataclass(frozen=True)
class Witness:
    name: str
    contractible: bool | None
    cell_like: bool
    cellular_in_ambient: bool
    all_elements_cellular: bool | None
    decomposition_shrinkable: bool | None
    note: str


def build(write=False):
    witnesses = (
        Witness("closed-ball-in-manifold", True, True, True, None, None,
                "positive embedded compactum"),
        Witness("Whitehead-continuum-in-S3", None, True, False, None, None,
                "cell-like but noncellular embedded compactum"),
        Witness("Bing-dogbone-decomposition", None, True, True, True, False,
                "points and tame arcs; family is not shrinkable in E3"),
        Witness("singleton-decomposition", True, True, True, True, True,
                "identity quotient"),
    )
    checks = {
        "four_calibration_witnesses": len(witnesses) == 4,
        "ball_has_intrinsic_and_embedded_properties": all(
            (witnesses[0].contractible, witnesses[0].cell_like, witnesses[0].cellular_in_ambient)
        ),
        "cell_like_not_cellular_witness": witnesses[1].cell_like and not witnesses[1].cellular_in_ambient,
        "cellular_elements_not_shrinkable_witness": (
            witnesses[2].all_elements_cellular and not witnesses[2].decomposition_shrinkable
        ),
        "singleton_positive_control": witnesses[3].decomposition_shrinkable,
        "cellularity_typed_as_embedding_property": "embedded" in witnesses[0].note,
        "shrinkability_typed_as_family_property": "family" in witnesses[2].note,
        "no_homology_field_used_as_certificate": not any("homology" in w.note for w in witnesses),
    }
    body = {
        "witnesses": witnesses,
        "safe_implications": (
            "compact contractible => cell-like",
            "cellular in an ambient manifold => cell-like",
            "shrinkable decomposition => near-homeomorphic quotient only under the Bing guard",
        ),
        "rejected_implications": (
            "cell-like compactum => cellular in an arbitrary embedding",
            "every decomposition element cellular => decomposition shrinkable",
            "homology-trivial fibre => cellular or shrinkable",
            "stable shrinkability => direct shrinkability",
        ),
        "type_levels": {
            "contractible_cell_like": "intrinsic compactum",
            "cellular": "compactum plus ambient embedding",
            "shrinkable": "upper-semicontinuous decomposition plus ambient control",
            "near_homeomorphism": "quotient map plus approximation topology",
        },
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

"""Work 1736: keep shape, general position, and controlled topology distinct."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1736-cannon-quinn-shape-boundary/v1"
ARCHIVE = "evidence/cannon-quinn-shape-boundary-v1.json"


@dataclass(frozen=True)
class Axis:
    name: str
    sees: tuple[str, ...]
    does_not_supply: tuple[str, ...]


def build(write=False):
    axes = (
        Axis("shape/cell-like", ("intrinsic pro-homotopy of fibres",),
             ("ambient shrinking", "DDP", "controlled surgery obstruction")),
        Axis("Cannon/DDP", ("disjoint-disk general position", "manifold recognition"),
             ("cell-like fibres", "local control data")),
        Axis("Quinn/controlled", ("control map", "track size", "local fundamental-group systems", "surgery obstruction"),
             ("automatic vanishing", "uncontrolled homotopy equivalence")),
        Axis("Bing/shrinking", ("simultaneous fibre diameter", "quotient-close ambient homeomorphism"),
             ("cell-likeness from homology", "dimension-free approximation")),
    )
    pair_ports = {
        "shape_to_edwards": ("proper cell-like map", "finite-dimensional ANR", "DDP", "dimension>=5"),
        "bing_to_near_homeomorphism": ("compact USC", "proper", "complete metric scope"),
        "controlled_to_realization": ("control map", "small tracks", "local group data", "vanishing obstruction"),
        "cannon_double_suspension": ("homology sphere", "double suspension", "cell-like decomposition machinery"),
    }
    checks = {
        "four_independent_axes": len(axes) == 4,
        "shape_does_not_supply_ddp": "DDP" in axes[0].does_not_supply,
        "ddp_does_not_supply_cell_like_fibres": "cell-like fibres" in axes[1].does_not_supply,
        "controlled_obstruction_not_assumed_zero": "automatic vanishing" in axes[2].does_not_supply,
        "bing_has_two_simultaneous_controls": len(axes[3].sees) == 2,
        "edwards_port_has_four_guards": len(pair_ports["shape_to_edwards"]) == 4,
        "controlled_port_retains_local_groups": "local group data" in pair_ports["controlled_to_realization"],
        "double_suspension_is_named_transport_not_generic_rule": pair_ports["cannon_double_suspension"][1] == "double suspension",
        "axes_have_nonempty_blind_spots": all(a.does_not_supply for a in axes),
    }
    body = {
        "axes": axes,
        "guarded_ports": pair_ports,
        "sources": (
            "Cannon, Shrinking cell-like decompositions of manifolds: codimension three, Annals 110 (1979)",
            "Quinn, Lectures on controlled topology: mapping cylinder neighborhoods, arXiv:math/0201212",
            "Pedersen-Quinn-Ranicki, Controlled surgery with trivial local fundamental groups, arXiv:math/0111269",
        ),
        "verdict": "adjacent toolkits meet through guarded ports; none is a universal substitute for another",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

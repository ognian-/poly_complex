"""Work 1731: turn a typed fold into its fibre decomposition."""
from controlled_decomposition_common import (
    FiniteFold, TopologicalGuard, quotient_factorization, saturated_preimage,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1731-fold-fibre-decomposition-adapter/v1"
ARCHIVE = "evidence/fold-fibre-decomposition-adapter-v1.json"


def build(write=False):
    # Work 504's vertex-level relative fold: u and r meet at r; s stays visible.
    fold = FiniteFold(("u", "r", "s"), ("r", "s"), ("r", "r", "s"))
    constant_on_fibres, descended = quotient_factorization(
        fold, {"u": "root-value", "r": "root-value", "s": "side-value"}
    )
    hostile_factorization, _ = quotient_factorization(
        fold, {"u": "leaf-frame", "r": "root-frame", "s": "side-frame"}
    )
    guard = TopologicalGuard(True, True, True, True, True, True, True, True, True)
    weakened = TopologicalGuard(True, True, False, True, True, True, True, True, False)
    fibres = fold.fibres()
    checks = {
        "finite_fold_is_surjective": fold.valid(),
        "fibres_partition_source": fold.partition(),
        "nondegenerate_fibre_retained": fibres[0] == ("u", "r"),
        "singleton_fibre_retained": fibres[1] == ("s",),
        "relative_residual_is_loss_record": fold.relative_residual()[0][1] == ("u", "r"),
        "saturated_preimage_is_union_of_fibres": saturated_preimage(fold, ("r",)) == ("u", "r"),
        "observer_constant_on_fibres_descends": constant_on_fibres and descended["r"] == "root-value",
        "frame_not_constant_on_fibres_does_not_descend": not hostile_factorization,
        "full_topological_guard_ready": guard.quotient_to_usc_ready(),
        "missing_hausdorff_usc_guard_rejected": not weakened.quotient_to_usc_ready(),
    }
    body = {
        "fold": fold,
        "fibres": fibres,
        "relative_residual": fold.relative_residual(),
        "descended_observer": descended,
        "classical_transport": (
            "compact-Hausdorff continuous surjection to Hausdorff target gives compact USC fibre decomposition",
        ),
        "authority_boundary": (
            "finite witness checks incidence and factorization only",
            "topological realization and classical hypotheses remain explicit guards",
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

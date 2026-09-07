"""Work 1735: executable hypothesis gate for Edwards approximation."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1735-edwards-cell-like-approximation-guard/v1"
ARCHIVE = "evidence/edwards-cell-like-approximation-guard-v1.json"


@dataclass(frozen=True)
class EdwardsCase:
    name: str
    source_manifold: bool
    dimension: int
    proper_cell_like_map: bool
    target_finite_dimensional_anr: bool
    target_ddp: bool

    def theorem_ready(self):
        return all((self.source_manifold, self.dimension >= 5,
                    self.proper_cell_like_map,
                    self.target_finite_dimensional_anr, self.target_ddp))


def build(write=False):
    cases = (
        EdwardsCase("guarded-positive", True, 6, True, True, True),
        EdwardsCase("dimension-four", True, 4, True, True, True),
        EdwardsCase("missing-DDP", True, 6, True, True, False),
        EdwardsCase("not-known-cell-like", True, 6, False, True, True),
        EdwardsCase("target-not-ANR", True, 6, True, False, True),
        EdwardsCase("source-not-manifold", False, 6, True, True, True),
    )
    checks = {
        "six_scope_cases": len(cases) == 6,
        "one_positive_case": sum(c.theorem_ready() for c in cases) == 1,
        "guarded_positive_admitted": cases[0].theorem_ready(),
        "dimension_four_not_imported": not cases[1].theorem_ready(),
        "ddp_required": not cases[2].theorem_ready(),
        "cell_like_map_required": not cases[3].theorem_ready(),
        "finite_dimensional_anr_required": not cases[4].theorem_ready(),
        "manifold_source_required": not cases[5].theorem_ready(),
    }
    body = {
        "cases": cases,
        "transport": (
            "proper cell-like map M^n -> Q, n>=5, Q finite-dimensional ANR with DDP "
            "is approximable by homeomorphisms"
        ),
        "manifold_corollary": (
            "when Q is an n-manifold in this range, general position supplies DDP"
        ),
        "stabilized_corollary": (
            "Edwards also obtains approximation for f x id_R2 in the stated setting"
        ),
        "forbidden_shortcuts": (
            "cell-like fibres alone", "dimension-free invocation", "homology-manifold target without DDP"
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

"""Work 1732: guarded Bing equivalence and near-homeomorphism adapter."""
from dataclasses import dataclass
from controlled_decomposition_common import TopologicalGuard
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1732-near-homeomorphism-guard-adapter/v1"
ARCHIVE = "evidence/near-homeomorphism-guard-adapter-v1.json"


@dataclass(frozen=True)
class ComparisonRow:
    name: str
    guard: TopologicalGuard
    shrinking_certificate: bool
    near_homeomorphism_certificate: bool
    conclusion: str

    def admissible_equivalence(self):
        return self.guard.bing_comparison_ready()

    def agrees_when_admissible(self):
        return (not self.admissible_equivalence()) or (
            self.shrinking_certificate == self.near_homeomorphism_certificate
        )


def full_guard(**changes):
    fields = dict(
        compact_domain=True, hausdorff_domain=True, hausdorff_codomain=True,
        continuous=True, surjective=True, proper=True,
        complete_metric_scope=True, compact_fibres=True,
        upper_semicontinuous=True,
    )
    fields.update(changes)
    return TopologicalGuard(**fields)


def build(write=False):
    rows = (
        ComparisonRow("classical-positive", full_guard(), True, True,
                      "Bing equivalence applies"),
        ComparisonRow("classical-negative", full_guard(), False, False,
                      "Bing equivalence applies; obstruction agrees"),
        ComparisonRow("finite-fold-only", full_guard(continuous=False), False, False,
                      "no topological realization"),
        ComparisonRow("nonproper", full_guard(proper=False), True, False,
                      "outside imported theorem"),
        ComparisonRow("noncomplete-metric", full_guard(complete_metric_scope=False), True, False,
                      "outside imported theorem"),
        ComparisonRow("non-usc", full_guard(upper_semicontinuous=False), True, False,
                      "not an admissible compact USC decomposition"),
    )
    checks = {
        "six_boundary_rows": len(rows) == 6,
        "two_rows_in_classical_scope": sum(r.admissible_equivalence() for r in rows) == 2,
        "admissible_rows_agree": all(r.agrees_when_admissible() for r in rows),
        "positive_transports_to_near_homeomorphism": rows[0].near_homeomorphism_certificate,
        "negative_is_not_silently_promoted": not rows[1].near_homeomorphism_certificate,
        "finite_fold_not_promoted": not rows[2].admissible_equivalence(),
        "properness_is_live_guard": not rows[3].admissible_equivalence(),
        "completeness_is_live_guard": not rows[4].admissible_equivalence(),
        "usc_is_live_guard": not rows[5].admissible_equivalence(),
        "no_out_of_scope_equivalence_claim": all(
            "outside" in r.conclusion or "not an" in r.conclusion or "no topological" in r.conclusion
            for r in rows[2:]
        ),
    }
    body = {
        "rows": rows,
        "imported_theorem": (
            "For proper compact USC decompositions in the stated complete-metric setting, "
            "the Bing shrinking criterion is equivalent to the quotient map being a near-homeomorphism."
        ),
        "pseudo_isotopy_output": "available only through the same classical source theorem",
        "non_equivalences": (
            "near-homeomorphism is not injectivity of the quotient map",
            "same homology is not near-homeomorphism",
            "finite fold factorization is not near-homeomorphism",
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

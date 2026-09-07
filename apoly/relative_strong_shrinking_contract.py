"""Work 1733: relative and strong versions of the shrinking contract."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1733-relative-strong-shrinking-contract/v1"
ARCHIVE = "evidence/relative-strong-shrinking-contract-v1.json"


@dataclass(frozen=True)
class ShrinkMode:
    name: str
    small_images: bool
    quotient_control: bool
    fixes_relative_set: bool
    support_in_requested_neighbourhood: bool

    def ordinary(self):
        return self.small_images and self.quotient_control

    def relative(self):
        return self.ordinary() and self.fixes_relative_set

    def strong(self):
        return self.ordinary() and self.support_in_requested_neighbourhood


def build(write=False):
    rows = (
        ShrinkMode("ordinary", True, True, False, False),
        ShrinkMode("relative-A", True, True, True, False),
        ShrinkMode("strong-support", True, True, False, True),
        ShrinkMode("relative-strong", True, True, True, True),
        ShrinkMode("small-only", True, False, True, True),
        ShrinkMode("controlled-only", False, True, True, True),
    )
    checks = {
        "six_modes": len(rows) == 6,
        "ordinary_requires_two_controls": rows[0].ordinary(),
        "ordinary_not_relative": not rows[0].relative(),
        "ordinary_not_strong": not rows[0].strong(),
        "relative_does_not_assert_support": rows[1].relative() and not rows[1].strong(),
        "strong_implies_ordinary": rows[2].strong() and rows[2].ordinary(),
        "strong_need_not_fix_declared_A": not rows[2].relative(),
        "combined_mode_has_all_controls": rows[3].relative() and rows[3].strong(),
        "small_without_quotient_control_rejected": not rows[4].ordinary(),
        "control_without_shrinking_rejected": not rows[5].ordinary(),
        "support_and_fixing_are_independent_fields": (
            rows[1].fixes_relative_set != rows[1].support_in_requested_neighbourhood
            and rows[2].fixes_relative_set != rows[2].support_in_requested_neighbourhood
        ),
    }
    body = {
        "modes": rows,
        "strong_definition": (
            "for every open W containing the nondegenerate elements, choose the "
            "Bing shrinking homeomorphism with support in W"
        ),
        "relative_definition": (
            "for a declared closed/control set A, require every shrinking homeomorphism to restrict to id_A"
        ),
        "compatibility_guard": (
            "if A is disjoint from a requested support neighbourhood W, a W-supported shrinking automatically fixes A",
        ),
        "retained_fields": (
            "small-image cover", "saturated quotient-motion cover", "relative fixed set", "support neighbourhood"
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--write",action="store_true")
    build(p.parse_args().write)

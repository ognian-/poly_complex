"""Work 1840: finite chain-homotopy choice fibre and no invariant selector."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1840-composition-homotopy-choice-fibre/v1"
ARCHIVE = "evidence/composition-homotopy-choice-fibre-v1.json"
P = 3


def translate(c, h):
    return (h + c) % P


def compose(h, k):
    return (h + k) % P


def homotopy_equation(h):
    differential = 0
    f_minus_g = 0
    return f_minus_g == (differential * h + h * differential) % P


def build(write=False):
    choices = tuple(range(P))
    action_arrows = tuple((h, c, translate(c, h)) for h, c in product(choices, repeat=2))
    fixed = tuple(h for h in choices if all(translate(c, h) == h for c in choices))
    endpoint_fibres = {value: tuple((h, k) for h, k in product(choices, repeat=2) if compose(h, k) == value) for value in choices}
    checks = {
        "three_homotopy_choices": len(choices) == 3,
        "every_choice_satisfies_chain_homotopy_equation": all(homotopy_equation(h) for h in choices),
        "translation_action_closes": all(target in choices for _, _, target in action_arrows),
        "translation_action_is_free": all(translate(c, h) != h for h in choices for c in choices if c),
        "translation_action_is_transitive": all(any(translate(c, h) == k for c in choices) for h, k in product(choices, repeat=2)),
        "no_invariant_selector": fixed == (),
        "homotopy_composition_associative": all(compose(compose(h, k), l) == compose(h, compose(k, l)) for h, k, l in product(choices, repeat=3)),
        "each_endpoint_has_three_histories": all(len(fibre) == 3 for fibre in endpoint_fibres.values()),
        "coarse_endpoint_loses_history": endpoint_fibres[0][0] != endpoint_fibres[0][1],
        "paper_homotopy_type_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "equal chain maps can have a nonempty three-element homotopy-choice fibre with no translation-invariant selector; homotopy histories remain extra data",
        "field": "F_3", "complex": "F_3 --0--> F_3",
        "choice_fibre": choices, "action_arrows": len(action_arrows),
        "endpoint_history_counts": {str(value): len(fibre) for value, fibre in endpoint_fibres.items()},
        "logical_ladder": ("endpoint equality", "nonempty comparison fibre", "chosen comparison", "coherent family"),
        "boundary": "toy chain-homotopy torsor; no claim about the homotopy type of prismatic or THH transfer choices",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)


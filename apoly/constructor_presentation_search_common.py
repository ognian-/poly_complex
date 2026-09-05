"""Constructor-only presentation corpus for held-out reflective search."""
from __future__ import annotations

import hashlib

from presentation_residual_core import (
    Presentation, exponent_vector, fox_derivative, reduce_word,
)


def commutator(left, right):
    return (left, right, -left, -right)


def recipe_rows():
    train = (
        ("free", ((2,), 1, 0)), ("free", ((1, 2), 2, 1)),
        ("free", ((1, -2), 1, 2)), ("free", ((2, 1, -2), 2, 0)),
        ("swap", ((), 1, 2, ())), ("swap", ((1,), 1, 2, (-1,))),
        ("conjugate", ((2,), 1)), ("commutator-order", (1, 2)),
        ("block-swap", (commutator(1, 2), (1,))),
        ("block-swap", ((1, 2), (-1, -2))),
    )
    holdout = (
        ("free", ((3,), 1, 0)), ("free", ((1, 3), 2, 1)),
        ("free", ((1, -3, 2), 3, 2)), ("free", ((2, 3, -2), 1, 3)),
        ("swap", ((3,), 1, 2, (-3,))), ("swap", ((1,), 2, 3, (-1,))),
        ("conjugate", ((2, 3), 1)), ("commutator-order", (1, 3)),
        ("commutator-order", (2, 3)),
        ("block-swap", (commutator(1, 2), commutator(2, 3))),
    )
    rows = []
    for split, generators, source in (("train", 2, train), ("holdout", 3, holdout)):
        for index, (constructor, parameters) in enumerate(source):
            rows.append({"id": f"{split}-presentation-{index}", "split": split,
                         "generators": generators, "constructor": constructor,
                         "parameters": parameters})
    return tuple(rows)


def construct(recipe):
    kind = recipe["constructor"]; parameters = recipe["parameters"]
    if kind == "free":
        base, generator, position = parameters
        return base, base[:position] + (generator, -generator) + base[position:]
    if kind == "swap":
        prefix, left, right, suffix = parameters
        return prefix + (left, right) + suffix, prefix + (right, left) + suffix
    if kind == "conjugate":
        base, generator = parameters
        return (generator,) + base + (-generator,), (-generator,) + base + (generator,)
    if kind == "commutator-order":
        left, right = parameters
        return commutator(left, right), commutator(right, left)
    if kind == "block-swap":
        left, right = parameters
        return left + right, right + left
    raise ValueError(kind)


def fox_signature(word, generator):
    return tuple(sorted(fox_derivative(word, generator).items()))


def observer_rows(left, right, generators):
    rows = [
        ("reduced-length", len(left), len(right)),
        ("Fox-term-counts",
         tuple(len(fox_derivative(left, value)) for value in range(1, generators + 1)),
         tuple(len(fox_derivative(right, value)) for value in range(1, generators + 1))),
    ]
    rows.extend((f"Fox-{generator}", fox_signature(left, generator), fox_signature(right, generator))
                for generator in range(1, generators + 1))
    rows.append(("based-word", left, right))
    return tuple(rows)


def value_digest(value):
    return hashlib.sha256(repr(value).encode()).hexdigest()[:16]


def evaluate_recipe(recipe):
    raw_left, raw_right = construct(recipe)
    left, right = reduce_word(raw_left), reduce_word(raw_right)
    generators = recipe["generators"]
    presentation_left = Presentation("left", tuple(chr(ord("a") + index) for index in range(generators)), ((1, 1), left))
    presentation_right = Presentation("right", presentation_left.generators, ((1, 1), right))
    observers = observer_rows(left, right, generators)
    selected = next(((name, lvalue, rvalue) for name, lvalue, rvalue in observers if lvalue != rvalue), None)
    return {
        **recipe,
        "left_word": left, "right_word": right,
        "same_exponent_vector": exponent_vector(left, generators) == exponent_vector(right, generators),
        "same_exponent_matrix": presentation_left.exponent_matrix() == presentation_right.exponent_matrix(),
        "same_ordinary_betti": presentation_left.ordinary_betti() == presentation_right.ordinary_betti(),
        "search_candidate": selected is not None,
        "selected_observer": selected[0] if selected else None,
        "selected_value_digests": (value_digest(selected[1]), value_digest(selected[2])) if selected else None,
        "observers_tested": tuple(name for name, _, _ in observers),
    }

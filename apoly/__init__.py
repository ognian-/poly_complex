"""Arithmetic polyhedral complexes — Stage I scalar-face theory (theory-1.md §1–§13).

Labels
------
A vertex label is either a Python ``int`` in {-1, 0, 1} (the "strategic
constants") or a :class:`sympy.Symbol` (a variable).  Constants -1 / 0 / 1 are
treated as elements of the coefficient ring; 0 kills any face it touches, -1
flips the face sign, 1 is invisible to the monomial, and a Symbol contributes
one factor of that variable.

Signature and evaluation
------------------------
For an external boundary 2-face F the *face monomial* is

    m(F) = prod_{v in V(F)} ell(v)   in  ZZ[X],

with the convention that a 0-vertex forces m(F) = 0.  The *signed monomial
signature* (theory-1.md eq. 2) is

    c_K(alpha) = sum_{F : alpha_F = alpha} eps_F,    eps_F = (-1)^{#(-1)-vertices}.

The polynomial value of the complex is (eq. 3)

    Phi(K) = sum_alpha c_K(alpha) X^alpha.
"""

from .core import (
    Label,
    Mono,
    ArithComplex,
    face_value,
    signature,
    phi,
    normal_form,
    coeff_l1_norm,
    is_valid_move,
    defect,
    make_vars,
)
from .moves import (
    stellar_subdivide,
    stellar_defect,
    barycentric_subdivide_face,
    valid_subdivision_examples,
    check_conservation,
    enumerate_disk_patches,
    patch_signature,
    Move,
    discover_moves,
)
from .construct import (
    monomial_pyramid,
    realize_disjoint,
    realize_glued,
    disjoint_union,
    glue_faces,
    zero_port_glue,
    convolve,
    multiply,
    negate,
    find_zero_port,
    glue_chain,
)

__all__ = [
    "Label",
    "Mono",
    "ArithComplex",
    "face_value",
    "signature",
    "phi",
    "normal_form",
    "coeff_l1_norm",
    "is_valid_move",
    "defect",
    "make_vars",
    "stellar_subdivide",
    "stellar_defect",
    "valid_subdivision_examples",
    "check_conservation",
    "patch_signature",
    "Move",
    "discover_moves",
    "monomial_pyramid",
    "realize_disjoint",
    "realize_glued",
    "disjoint_union",
    "glue_faces",
    "zero_port_glue",
    "convolve",
    "multiply",
    "negate",
    "find_zero_port",
]

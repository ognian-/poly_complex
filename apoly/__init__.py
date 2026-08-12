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
from .circuit import (
    Circuit,
    Node,
    var,
    const,
    add,
    mul,
    neg,
    copy,
    delete,
    from_polynomial,
    explicit_copies,
    eval_circuit,
    fully_expand,
    expand_once,
    apply_unit_laws,
    apply_annihilation,
    apply_neg_cancellation,
    frobenius_copy_add,
    frobenius_copy_mul,
    fuse_copies,
    canon_key,
    size_report,
    all_rewrites_sound,
)
from .critical import (
    Redex,
    find_redexes,
    apply_redex,
    reduce_circuit,
    reduce_completed,
    one_step_reducts,
    is_normal_form,
    joinable,
    critical_pair_joinable,
    enumerate_critical_pairs,
    local_confluence_check,
    local_confluence_check_completed,
    SHRINK_RULES,
    EXPAND_RULES,
    ALL_RULES,
    COMPLETION_RULES,
    POSITIVE_SEED_BUILDERS as CRITICAL_POSITIVE_SEEDS,
    NEG_SEED_BUILDERS as CRITICAL_NEG_SEEDS,
)
from .squier import (
    SquierComplex,
    reduce_path,
    build_squier_complex,
    chain_boundaries,
    homology as squier_homology,
    betti1,
    is_simply_connected,
    three_cell_boundaries,
    check_chain_complex,
    homology3 as squier_homology3,
    betti2,
    is_contractible,
    cell_tower,
    verify_chain_complex,
    critical_triples,
    homology_of_seeds,
    homology3_of_seeds,
    SYZYGY_SEEDS,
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
    # Stage III — circuit layer
    "Circuit",
    "Node",
    "var",
    "const",
    "add",
    "mul",
    "neg",
    "copy",
    "delete",
    "from_polynomial",
    "explicit_copies",
    "eval_circuit",
    "fully_expand",
    "expand_once",
    "apply_unit_laws",
    "apply_annihilation",
    "apply_neg_cancellation",
    "frobenius_copy_add",
    "frobenius_copy_mul",
    "fuse_copies",
    "canon_key",
    "size_report",
    "all_rewrites_sound",
    # Stage III — critical-pair / confluence analysis (work-3)
    "Redex",
    "find_redexes",
    "apply_redex",
    "reduce_circuit",
    "reduce_completed",
    "one_step_reducts",
    "is_normal_form",
    "joinable",
    "critical_pair_joinable",
    "enumerate_critical_pairs",
    "local_confluence_check",
    "local_confluence_check_completed",
    "SHRINK_RULES",
    "EXPAND_RULES",
    "ALL_RULES",
    "COMPLETION_RULES",
    "CRITICAL_POSITIVE_SEEDS",
    "CRITICAL_NEG_SEEDS",
    # Stage III — categorified confluence / Squier π₁ analysis (work-4)
    "SquierComplex",
    "reduce_path",
    "build_squier_complex",
    "chain_boundaries",
    "squier_homology",
    "betti1",
    "is_simply_connected",
    # Stage III — π₂ / contractibility / Anick tower (work-5)
    "three_cell_boundaries",
    "check_chain_complex",
    "squier_homology3",
    "betti2",
    "is_contractible",
    "cell_tower",
    "verify_chain_complex",
    "homology3_of_seeds",
    "critical_triples",
    "SYZYGY_SEEDS",
]

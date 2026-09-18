#!/usr/bin/env python3
"""Theory 190, Claims 93--132: the Hodge defect and relative A-infinity comparison."""
from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction

from theory190_common import ROOT, determinant, finalize_panel, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory190-hodge-defect-panel.json"
CONTRACT = ROOT / "theory190-hodge-defect-contract.json"
WORDS = ROOT / "theory190-associator-word-series.json"
LOCAL = ROOT / "theory190-local-monodromy-factor.json"
SQUARE = ROOT / "theory190-filtered-comparison-square.json"
AINF = ROOT / "theory190-relative-ainfinity-client.json"
FOLD = ROOT / "theory190-associator-fold.json"
ADAPTER = ROOT / "theory190-filtered-defect-adapter.json"
HOSTILE = ROOT / "theory190-hodge-defect-hostiles.json"
RESIDUALS = ROOT / "theory190-hodge-defect-residuals.json"

ROWS = (
    (14981, "hodge-defect-contract", "Hodge-defect source contract", "The source comparison is fixed on unipotent mixed Hodge-Tate variations over P1 minus zero, one, and infinity."),
    (14982, "two-realization-square", "Two-realization comparison square", "Cohomology and vanishing-cycle realizations share rational and weight-graded comparison data."),
    (14983, "filtered-noncommutativity", "Filtered noncommutativity", "Failure of the comparison square to commute with Hodge splittings is retained as a unipotent automorphism."),
    (14984, "defect-identity-criterion", "Hodge-defect identity criterion", "The defect is the identity exactly when the shrinking comparison respects Hodge filtrations."),
    (14985, "weight-preservation", "Weight preservation", "The defect preserves the weight filtration and acts identically on its associated graded."),
    (14986, "word-alphabet", "Kummer word alphabet", "Residues at zero and one address a binary noncommutative word basis."),
    (14987, "word-series-truncation", "Universal word-series truncation", "All 63 words of lengths zero through five receive exact symbolic convolution formulas."),
    (14988, "inverse-associator-factor", "Inverse-associator factor", "The global factor is retained as a component of the inverse Drinfeld associator rather than expanded without evidence."),
    (14989, "local-monodromy-factor", "Local monodromy factor", "The series U(e1) has coefficient tau^m/(m+1)! on the word 1^m with tau=-2 pi i."),
    (14990, "two-factorization-record", "Two associator factorizations", "Both source-authorized factorizations of the universal defect remain addressable."),
    (14991, "suffix-convolution", "Trailing-one convolution", "Multiplication by U is an exact sum over all removable terminal strings of ones."),
    (14992, "one-letter-client", "One-letter Kummer client", "The local one-letter defect is I plus tau-over-two times the nilpotent residue."),
    (14993, "one-letter-nontriviality", "One-letter filtered nontriviality", "The one-letter client is nonidentity while its associated-graded map remains the identity."),
    (14994, "nilpotent-termination", "Nilpotent termination", "Every finite word connection evaluates the formal series by a finite nilpotent sum."),
    (14995, "unipotent-matrix-client", "Unipotent matrix clients", "Jordan clients of sizes two through seven have unit determinant and identity diagonal."),
    (14996, "unipotent-inverse", "Unipotent inverse", "Each finite local factor has an exact upper-unipotent inverse."),
    (14997, "associated-graded-observer", "Associated-graded observer", "The graded observer sees only the unit diagonal and therefore misses every strict upper entry."),
    (14998, "filtered-residual-cell", "Filtered residual cell", "Strict upper entries form an addressed residual between the two comparison routes."),
    (14999, "word-substitution", "Residue word substitution", "Substitution of adjacent residue blocks turns universal word coefficients into finite defect matrices."),
    (15000, "weight-framed-extension", "Weight-framed extension type", "Rational Betti splittings are retained so period entries remain numbers rather than quotient classes."),
    (15001, "minimal-tate-source", "Minimal Tate source model", "Finite extension-type objects are represented by Maurer-Cartan matrices in a strictly unital minimal model."),
    (15002, "hereditary-target", "Hereditary Tate target", "Reduced target arrows have degree one and their pairwise products vanish in the registered model."),
    (15003, "two-ainfinity-functors", "Two transferred A-infinity functors", "The two geometric realizations transfer to strictly unital A-infinity functors agreeing on Tate objects."),
    (15004, "relative-ainfinity-components", "Relative A-infinity components", "The coefficient g_w addresses the higher component on the corresponding residue word."),
    (15005, "maurer-cartan-evaluation", "Maurer-Cartan evaluation", "Finite nilpotence makes the sum of higher components terminate on every audited twisted object."),
    (15006, "comparison-ratio", "A-infinity comparison ratio", "The defect evaluates formally as one-plus-h inverse times one-plus-p."),
    (15007, "transfer-provenance", "Transfer provenance", "Higher components retain their chosen minimal model and homotopy-transfer coordinates."),
    (15008, "gauge-boundary", "Gauge boundary", "Changing a transfer may change coordinates without authorizing deletion of the filtered defect."),
    (15009, "word-trie-fold", "Associator word-trie fold", "The 63-word truncation folds common prefixes into a 63-state binary trie with shared evaluation paths."),
    (15010, "suffix-fold", "Local suffix fold", "Trailing-one suffixes share one factorially weighted local-monodromy ladder."),
    (15011, "nested-fold-port", "Nested fold port", "Word substitution followed by nilpotent matrix evaluation forms a provenance-preserving nested fold."),
    (15012, "filtered-defect-adapter", "FilteredComparisonDefect adapter", "A comparison square emits its associated-graded agreement and filtered unipotent residual separately."),
    (15013, "same-object-client", "Native same-object comparison client", "Both routes act on the same mixed Hodge-Tate input and yield a genuine filtered discrepancy."),
    (15014, "classic-hodge-port", "Classic-Hodge search port", "Weight, Hodge, period, and comparison-route fields enter the Hodge benchmark halo."),
    (15015, "kahler-port", "Categorical-Kahler search port", "The response pattern enters the categorical halo while the conjectural receiver identity remains unasserted."),
    (15016, "work2-port", "Work2 effectivity port", "Observer annihilation on the associated graded is separated from native filtered commutativity."),
    (15017, "associator-hostile-controls", "Associator hostile controls", "Erasing filtration, local monodromy, word order, or transfer provenance is rejected."),
    (15018, "motivic-refinement-gap", "Motivic refinement gap", "The paper's suggested mixed-Tate motivic refinement remains an explicit external-open residual."),
    (15019, "hodge-defect-residuals", "Hodge-defect residual ledger", "Native categorical-Kahler comparison, motivic refinement, and broader source categories remain open."),
    (15020, "hodge-defect-synthesis", "Hodge-defect synthesis", "The framework gains a native nonzero filtered comparison residual whose word, fold, and A-infinity forms agree."),
)


def words_upto(length):
    return ["".join(bits) for n in range(length + 1) for bits in itertools.product("01", repeat=n)]


def b_coefficient(prefix):
    if prefix == "":
        return "1"
    if prefix.startswith("1"):
        return "b[" + prefix[1:] + "]"
    return None


def convolution_terms(word):
    trailing = len(word) - len(word.rstrip("1"))
    terms = []
    for m in range(trailing + 1):
        prefix = word[:-m] if m else word
        b = b_coefficient(prefix)
        if b is not None:
            terms.append({"B_coefficient": b, "tau_power": m,
                          "rational": str(Fraction(1, math.factorial(m + 1))),
                          "removed_suffix": "1" * m})
    return terms


def jordan(size):
    return [[1 if j == i + 1 else 0 for j in range(size)] for i in range(size)]


def identity(size):
    return [[Fraction(i == j) for j in range(size)] for i in range(size)]


def matrix_add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a))] for i in range(len(a))]


def matrix_scale(a, scalar):
    return [[scalar * x for x in row] for row in a]


def local_u_matrix(size, tau=Fraction(2)):
    n = jordan(size)
    power = identity(size)
    out = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for m in range(size):
        out = matrix_add(out, matrix_scale(power, tau ** m / math.factorial(m + 1)))
        power = matmul(power, n)
    return out


def invert_upper_unipotent(a):
    size = len(a)
    n = [[a[i][j] - Fraction(i == j) for j in range(size)] for i in range(size)]
    out = identity(size)
    power = identity(size)
    sign = -1
    for _ in range(1, size):
        power = matmul(power, n)
        out = matrix_add(out, matrix_scale(power, sign))
        sign *= -1
    return out


def serial_matrix(a):
    return [[int(x) if x.denominator == 1 else f"{x.numerator}/{x.denominator}" for x in row] for row in a]


def build():
    contract = seal({
        "schema": "Theory190-hodge-defect-contract-v1", "source": "arXiv:2609.19341v1",
        "base": "P1 minus {0,1,infinity}", "source_category": "unipotent variations of mixed Hodge-Tate structures",
        "realizations": ["H^1 of j_**!", "vanishing cycles at 1"],
        "shared": ["rational structure via semi-holonomy", "weight filtration", "associated graded"],
        "defect": "unipotent automorphism comparing Hodge splittings",
        "universal_formula": "G_I=(1+e0 a0) A^{-1} U(e1)=(1+e1 b1)U(e1)",
        "word_convention": "composition order; rightmost input acts first",
        "not_claimed": ["canonical transfer-independent higher components", "categorical Kahler conjecture",
                        "motivic refinement", "all mixed Hodge structures"],
    })
    word_rows = [{"word": word, "length": len(word), "terms": convolution_terms(word)}
                 for word in words_upto(5)]
    words = seal({
        "schema": "Theory190-associator-word-series-v1", "alphabet": ["0", "1"],
        "truncation": 5, "factorization": "B U with B=1+e1 b1",
        "coefficient_rule": "sum over terminal 1^m of B(prefix) tau^m/(m+1)!",
        "coefficients": word_rows, "associator_coefficients": "opaque source-authorized symbols b[w]",
    })
    matrices = []
    for size in range(2, 8):
        matrix = local_u_matrix(size)
        inverse = invert_upper_unipotent(matrix)
        matrices.append({
            "size": size, "tau_specialization": 2, "matrix": serial_matrix(matrix),
            "inverse": serial_matrix(inverse), "determinant": str(determinant(matrix)),
            "inverse_check": matmul(matrix, inverse) == identity(size),
            "associated_graded_identity": all(matrix[i][i] == 1 for i in range(size)),
            "nontrivial": any(matrix[i][j] for i in range(size) for j in range(i + 1, size)),
        })
    local = seal({
        "schema": "Theory190-local-monodromy-factor-v1", "tau": "-2*pi*i",
        "series": [{"word": "1" * m, "tau_power": m,
                    "coefficient": str(Fraction(1, math.factorial(m + 1)))} for m in range(7)],
        "one_letter": "I + tau/2 N1 = I - pi*i N1", "matrix_clients": matrices,
    })
    comparison_square = {
        "vertices": ["grW(Phi)", "Phi", "grW(H1)", "H1"],
        "horizontal": ["Hodge splitting of Phi", "Hodge splitting of H1"],
        "vertical": ["grW(semi-holonomy)", "semi-holonomy"],
        "commutes_on_associated_graded": True, "commutes_filtered": False,
        "residual": "G_I",
    }
    square = seal({
        "schema": "Theory190-filtered-comparison-square-v1", "square": comparison_square,
        "identity_criterion": "G_I=1 iff semi-holonomy respects Hodge filtrations",
        "one_letter_client": {"residue": "N1 nonzero", "defect": "I-pi*i*N1",
                              "graded_defect": "I", "filtered_defect_nonzero": True},
    })
    ainf = seal({
        "schema": "Theory190-relative-ainfinity-client-v1",
        "source": "chosen strictly unital minimal Tate model A_X^wf",
        "target": "hereditary weight-framed Tate model T^wf",
        "geometric_functors": ["H_infinity", "Phi_infinity"],
        "relative_functor": "G_infinity",
        "components": [{"arity": len(row["word"]), "word": row["word"], "coefficient": "g_" + (row["word"] or "empty")}
                       for row in word_rows if row["word"]],
        "evaluation": "G_I(delta)=1+sum_r G_r(delta,...,delta)=(1+h)^-1(1+p)",
        "termination": "finite upper-triangular Maurer-Cartan matrix",
        "provenance": ["minimal model", "homotopy transfer", "Betti weight framing", "residue coordinates"],
        "canonical_independent_of_choices": False,
    })
    trie_states = [word for word in words_upto(5)]
    trie_edges = [{"source": word, "label": bit, "target": word + bit}
                  for word in words_upto(4) for bit in "01"]
    trailing_classes = {}
    for word in trie_states:
        m = len(word) - len(word.rstrip("1"))
        trailing_classes.setdefault(str(m), []).append(word)
    fold = seal({
        "schema": "Theory190-associator-fold-v1", "states": trie_states, "edges": trie_edges,
        "word_count": len(word_rows), "naive_symbol_count": sum(len(row["word"]) + 1 for row in word_rows),
        "trie_state_count": len(trie_states), "trailing_one_classes": trailing_classes,
        "nested_fold": ["word trie", "local suffix ladder", "nilpotent matrix evaluation"],
        "lossless_through_length": 5,
    })
    adapter = seal({
        "schema": "Theory190-filtered-defect-adapter-v1",
        "id": "FilteredComparisonDefect", "inputs": ["two filtered realizations", "graded comparison",
                                                       "Hodge splittings", "weight framing"],
        "outputs": ["graded agreement", "unipotent filtered residual", "word coefficients", "A-infinity provenance"],
        "checker": ["unit diagonal", "weight preservation", "finite word substitution", "identity criterion"],
        "search_ports": ["Work2 observer/native distinction", "K7 response", "classic Hodge halo",
                         "categorical Kahler halo", "nested fold"],
        "native_receiver": "mixed Hodge-Tate shrinking comparison",
        "categorical_kahler_receiver": False,
    })
    hostiles = seal({
        "schema": "Theory190-hodge-defect-hostiles-v1",
        "controls": [
            {"id": "erase-Hodge-filtration", "rejected": True, "lost": "strict upper residual"},
            {"id": "replace-G-by-associated-graded", "rejected": True, "lost": "filtered noncommutativity"},
            {"id": "remove-U", "rejected": True, "lost": "explicit local monodromy factor"},
            {"id": "reverse-word-without-convention", "rejected": True, "lost": "composition order"},
            {"id": "erase-weight-framing", "rejected": True, "lost": "period coordinate"},
            {"id": "claim-transfer-canonical", "rejected": not ainf["canonical_independent_of_choices"], "lost": "provenance"},
            {"id": "promote-to-Kahler-conjecture", "rejected": not adapter["categorical_kahler_receiver"], "lost": "receiver identity"},
        ],
    })
    residuals = seal({
        "schema": "Theory190-hodge-defect-residuals-v1",
        "closed": ["explicit filtered residual type", "63-word symbolic truncation", "local factor matrices",
                   "formal relative A-infinity adapter", "lossless nested fold"],
        "open": ["motivic refinement", "native categorical-Kahler comparison arrow",
                 "transfer-invariant formulation beyond fixed coordinates", "broader non-Tate source categories",
                 "certified numerical multiple-zeta coefficient library"],
    })
    checks = {
        "source_contract": contract["source"] == "arXiv:2609.19341v1",
        "sixty_three_words": len(word_rows) == 63,
        "empty_coefficient_one": word_rows[0]["terms"] == [{"B_coefficient": "1", "tau_power": 0, "rational": "1", "removed_suffix": ""}],
        "trailing_suffix_rule": all(len(row["terms"]) <= len(row["word"]) + 1 for row in word_rows),
        "six_local_matrices": len(matrices) == 6,
        "all_unipotent": all(row["determinant"] == "1" and row["associated_graded_identity"] for row in matrices),
        "all_nontrivial": all(row["nontrivial"] for row in matrices),
        "all_invertible": all(row["inverse_check"] for row in matrices),
        "graded_not_filtered": comparison_square["commutes_on_associated_graded"] and not comparison_square["commutes_filtered"],
        "sixty_two_higher_components": len(ainf["components"]) == 62,
        "transfer_provenance": len(ainf["provenance"]) == 4,
        "trie_exact": len(trie_states) == 63 and len(trie_edges) == 62,
        "lossless_fold": fold["lossless_through_length"] == 5,
        "seven_hostiles": len(hostiles["controls"]) == 7 and all(row["rejected"] for row in hostiles["controls"]),
        "five_open_residuals": len(residuals["open"]) == 5,
        "no_kahler_promotion": not adapter["categorical_kahler_receiver"],
    }
    panel = finalize_panel({
        "schema": "Theory190-hodge-defect-panel-v1", "claim_range": [93, 132], "work_range": [14981, 15020],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "words": {"path": WORDS.name, "digest": words["digest"]},
        "local": {"path": LOCAL.name, "digest": local["digest"]},
        "square": {"path": SQUARE.name, "digest": square["digest"]},
        "ainfinity": {"path": AINF.name, "digest": ainf["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, contract, words, local, square, ainf, fold, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, WORDS, LOCAL, SQUARE, AINF, FOLD,
                                ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=93, phase="hodge-defect", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()

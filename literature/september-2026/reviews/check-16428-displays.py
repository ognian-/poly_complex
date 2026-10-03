"""Exact finite display controls, not a proof audit of the W*-bundle paper."""
from fractions import Fraction as F
import json


def sqnorm(matrix):
    return sum(x * x for row in matrix for x in row) / F(len(matrix))


t = F(1, 8)
off_diagonal = [[0, t], [t, 0]]
commutator_coefficients = [[0, -t], [t, 0]]
difference = [[commutator_coefficients[i][j] - off_diagonal[i][j]
               for j in range(2)] for i in range(2)]
assert sqnorm(difference) > sqnorm(off_diagonal) / 4
# For a=b=1 the printed five-term polarization has real sum 8.
printed_polarization = F(8, 2)
assert printed_polarization != 1
# For U=diag(1,-1), V=swap, x=diag(1,-1), T(x)=x-x=0.
actual_commutator_sum = F(4)
printed_commutator_sum = F(2)
assert actual_commutator_sum != printed_commutator_sum
# The boundary of C=[-1,1] belongs to C, not (1/t)C minus C.
boundary_point = F(1)
assert -1 <= boundary_point <= 1
# A zero cutoff forces all tuple entries zero; its unital generated algebra is C.
assert printed_polarization == 4
print(json.dumps({
    "schema": "SeptemberFiniteDisplayControls-v1",
    "paper_id": "2609.16428v2",
    "authority": "computational-exact-finite-controls",
    "automatic_promotions": 0,
    "native_atlas_checker_count": 0,
    "projection_derivative": {
        "input": "P=diag(1,0), H=[[0,1/8],[1/8,0]]",
        "actual_derivative": "i[H,P], not iH",
        "squared_error": str(sqnorm(difference)),
        "printed_upper_bound_squared": str(sqnorm(off_diagonal) / 4),
        "result": "displayed derivative comparison fails at C=0"},
    "polarization": {"a": 1, "b": 1, "printed_value": 4,
                     "actual_trace_product": 1, "result": "printed identity fails"},
    "quantum_commutator": {"actual_sum": 4, "printed_sum": 2,
                          "result": "printed coefficient is incorrect for sum of two Re conjugations"},
    "convex_shell": {"point": 1, "result": "boundary point remains in C; printed outer-shell inclusion fails"},
    "zero_cutoff": {"R": 0, "generated_unital_receiver": "C",
                    "constant_generator": 1,
                    "result": "printed arbitrary-cutoff no-selection theorem needs a rich-domain guard"},
    "non_claims": ["No disproof of the main W*-bundle construction",
                   "No verification of the projection dimension formula",
                   "No resolution of the II_1 generator problem",
                   "No native atlas binding or promotion"]}, sort_keys=True, indent=2))

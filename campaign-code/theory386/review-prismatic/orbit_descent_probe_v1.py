"""Bounded integral descent test for the five retained CM11 curve functionals.

This is a local advisory checker. It has no atlas registration or native port.
The geometric identification is supplied in surprise-proof-v1.md.
"""
from sage.all import ZZ, QQ, CyclotomicField, matrix, vector
import argparse
import json
import sys


def run(data):
    if type(data) is not dict or set(data) != {'schema', 'zeta_power', 'coefficients', 'coefficient_ring', 'receiver'}:
        raise ValueError('exact input keys required')
    if data['schema'] != 'CM11OrbitDescentInput-v1':
        raise ValueError('wrong schema')
    if data['coefficient_ring'] != 'Z':
        raise ValueError('integral coefficient ring Z required')
    if data['receiver'] != 'retained-five-curve-cohomology-lattice':
        raise ValueError('only the declared retained curve-class lattice is supported')
    k = data['zeta_power']
    c = data['coefficients']
    if type(k) is not int or not 1 <= k <= 10:
        raise ValueError('zeta_power must be an integer in1..10')
    if type(c) is not list or len(c) != 5 or any(type(v) is not int or abs(v) > 10**6 for v in c):
        raise ValueError('five bounded integer coefficients required')
    K = CyclotomicField(11)
    z = K.gen()
    orbit = [k * pow(3, j, 11) % 11 for j in range(5)]
    elements = [-(z**a + z**(-a)) for a in orbit]
    # Independent faithful coordinates in the full CM field, rather than
    # importing the candidate's 45-coordinate exterior implementation.
    B = matrix(QQ, 10, 5, lambda i, j: elements[j][i])
    assert B.rank() == 5 and sum(elements) == 1
    assert [x.trace()/2 for x in elements] == [1]*5
    sigma = K.hom([z**3], K)
    assert all(sigma(elements[j]) == elements[(j+1) % 5] for j in range(5))
    T = matrix(ZZ, 5, 5, lambda i, j: int(i == (j+1) % 5))
    assert (T - 1).right_kernel().basis_matrix() == matrix(ZZ, [[1]*5])
    x = sum(c[j]*elements[j] for j in range(5))
    invariant = sigma(x) == x
    assert invariant == (len(set(c)) == 1)
    degree = sum(c)
    assert x.trace()/2 == degree
    # The augmentation ideal basis is e_j-e_4, j=0..3. The image of
    # sigma-1 in this basis is obtained by keeping the first four entries.
    I = matrix(ZZ, 5, 4, lambda i, j: int(i == j) - int(i == 4))
    action = ((T - 1)*I)[:4, :]
    smith = action.smith_form()[0]
    assert list(smith.diagonal()) == [1, 1, 1, 5]
    return {
        'schema': 'CM11OrbitDescentOutput-v1', 'status': 'PASS',
        'automatic_promotions': 0, 'native_ports': 0,
        'orbit': orbit, 'coefficients': c, 'independent_class_rank': 5,
        'invariant': bool(invariant), 'theta_degree': degree,
        'invariant_degree_ideal': '5Z',
        'degree_one_and_invariant': bool(invariant and degree == 1),
        'augmentation_coboundary_smith_diagonal': [int(v) for v in smith.diagonal()],
        'H1_C5_augmentation_ideal': 'Z/5',
        'norm_of_single_degree_one_class': [1]*5,
        'norm_theta_degree': 5,
        'integral_descent_obstruction_class': int(degree % 5),
        'scope': 'Five retained curve cohomology classes only; no full Chow nonexistence or native geometric construction.',
    }


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--input', required=True)
    args = p.parse_args()
    try:
        result = run(json.load(open(args.input)))
        code = 0
    except (ValueError, TypeError, KeyError) as err:
        result = {'status': 'rejected', 'reason': str(err), 'automatic_promotions': 0}
        code = 2
    print(json.dumps(result, indent=2))
    sys.exit(code)

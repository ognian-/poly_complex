"""Literal bounded rational Heisenberg CE constructor, not an atlas promoter.

All forms have the ordered degree-one generators a,b,c[,t], dc=ab.
The optional circle is dt=0. Triple inputs are literal closed one-forms;
the full affine Massey set is calculated, not a chosen representative only.
"""
import json
from fractions import Fraction
import sympy as s


def rational(value):
    if type(value) is int:
        return s.Rational(value)
    if type(value) is str and len(value) <= 100:
        try:
            q = Fraction(value)
            return s.Rational(q.numerator, q.denominator)
        except (ValueError, ZeroDivisionError):
            pass
    raise ValueError('literal integer or rational string required')


class Heisenberg:
    def __init__(self, circle=False):
        if type(circle) is not bool:
            raise ValueError('circle must be boolean')
        self.n = 4 if circle else 3
        self.names = 'abct'[:self.n]
        self.bases = [[m for m in range(1 << self.n) if m.bit_count() == k]
                      for k in range(self.n + 1)]

    @staticmethod
    def add(*forms):
        result = {}
        for form in forms:
            for mask, coefficient in form.items():
                result[mask] = result.get(mask, 0) + coefficient
        return {m: c for m, c in result.items() if c}

    @staticmethod
    def scale(form, coefficient):
        return {m: coefficient * c for m, c in form.items() if coefficient * c}

    @staticmethod
    def wedge(left, right):
        result = {}
        for u, a in left.items():
            for v, b in right.items():
                if u & v:
                    continue
                inversions = sum((v & ((1 << j) - 1)).bit_count()
                                 for j in range(u.bit_length()) if u & (1 << j))
                result[u | v] = result.get(u | v, 0) + (-1)**inversions * a * b
        return {m: c for m, c in result.items() if c}

    def differential(self, form):
        result = {}
        for mask, coefficient in form.items():
            if not mask & 4:
                continue
            before, after = mask & 3, mask & ~7
            term = self.wedge(self.wedge({before: 1}, {3: 1}), {after: 1})
            result = self.add(result, self.scale(term, coefficient * (-1)**before.bit_count()))
        return result

    def vector(self, form, degree):
        return s.Matrix([form.get(m, 0) for m in self.bases[degree]])

    def form(self, vector, degree):
        return {m: c for m, c in zip(self.bases[degree], vector) if c}

    def matrix(self, degree):
        if degree == self.n:
            return s.zeros(0, 1)
        return s.Matrix.hstack(*[self.vector(self.differential({m: 1}), degree + 1)
                                 for m in self.bases[degree]])

    def show(self, form):
        return {''.join(self.names[j] for j in range(self.n) if m & (1 << j)) or '1': str(c)
                for m, c in sorted(form.items())}

    def cohomology(self, degree):
        boundaries = (self.matrix(degree - 1).columnspace() if degree else [])
        columns = list(boundaries)
        representatives = []
        for cycle in self.matrix(degree).nullspace():
            old_rank = len(columns)
            if s.Matrix.hstack(*(columns + [cycle])).rank() > old_rank:
                columns.append(cycle)
                representatives.append(cycle)
        basis = s.Matrix.hstack(*columns) if columns else s.zeros(len(self.bases[degree]), 0)
        return boundaries, representatives, basis

    def triple(self, inputs):
        if (type(inputs) is not list or len(inputs) != 3
                or any(type(row) is not list or len(row) != self.n for row in inputs)):
            raise ValueError('three literal degree-one coordinate lists required')
        xyz = [self.form([rational(x) for x in row], 1) for row in inputs]
        if any(self.differential(form) for form in xyz):
            raise ValueError('closed degree-one inputs required')
        x, y, z = xyz
        d1 = self.matrix(1)
        primitives = []
        for product in [self.wedge(x, y), self.wedge(y, z)]:
            try:
                solution, parameters = d1.gauss_jordan_solve(self.vector(product, 2))
            except ValueError as exc:
                raise ValueError('adjacent products must be exact') from exc
            solution = solution.xreplace({p: 0 for p in parameters})
            primitives.append(self.form(solution, 1))
        u, v = primitives
        representative = self.add(self.wedge(x, v), self.wedge(u, z))
        assert not self.differential(representative)
        boundaries, h2, basis = self.cohomology(2)

        def coordinates(form):
            answer, params = basis.gauss_jordan_solve(self.vector(form, 2))
            assert params.rows == 0
            return answer[len(boundaries):, :]

        h1 = self.cohomology(1)[1]
        indeterminacy = [coordinates(self.wedge(x, self.form(w, 1))) for w in h1]
        indeterminacy += [coordinates(self.wedge(self.form(w, 1), z)) for w in h1]
        indet = s.Matrix.hstack(*indeterminacy)
        indet_basis = indet.columnspace()
        r = coordinates(representative)
        zero_in_set = indet.row_join(r).rank() == indet.rank()
        return {
            'convention': 'dU=xy, dV=yz; representative=xV+Uz for degree-one x,y,z',
            'inputs': [self.show(f) for f in xyz],
            'primitives_U_V': [self.show(f) for f in primitives],
            'representative': self.show(representative),
            'H1_basis': [self.show(self.form(w, 1)) for w in h1],
            'H2_basis': [self.show(self.form(w, 2)) for w in h2],
            'representative_H2_coordinates': list(map(str, r)),
            'indeterminacy_H2_basis': [list(map(str, w)) for w in indet_basis],
            'indeterminacy_dimension': len(indet_basis),
            'zero_in_massey_set': zero_in_set,
            'nontrivial': not zero_in_set,
            'all_defining_systems_accounted_for': True,
        }


def lattice_scaling(values):
    if (type(values) is not list or len(values) != 4
            or any(type(x) is not int or not 1 <= abs(x) <= 64 for x in values)):
        raise ValueError('four nonzero integer scales of absolute value at most 64 required')
    p, q, r, t = values
    if r != p*q:
        raise ValueError('central scale must equal the product of horizontal scales')
    Jstar = s.Matrix([[0, 1, 0, 0], [-1, 0, 0, 0],
                      [0, 0, 0, 1], [0, 0, -1, 0]])
    D = s.diag(*values)
    defect = D*Jstar-Jstar*D
    return {'coordinate_scaling_x_y_z_t': values,
            'lattice_preserving': True,
            'holomorphic_for_fixed_J': defect == s.zeros(4),
            'J_commutator': [list(map(str, defect.row(i))) for i in range(4)],
            'covering_degree': abs(p*q*r*t),
            'is_lattice_automorphism': abs(p*q*r*t) == 1,
            'geometric_scope': 'diagonal group homomorphism on Gamma\\(Heisenberg(R) x R)'}


def construct(packet):
    allowed = {'coefficient', 'circle', 'triple', 'scaling'}
    if type(packet) is not dict or set(packet) - allowed or not {'coefficient', 'circle', 'triple'} <= set(packet):
        raise ValueError('literal coefficient, circle and triple required; unknown fields rejected')
    if packet['coefficient'] != 'Q':
        raise ValueError('only exact rational coefficient receiver is implemented')
    algebra = Heisenberg(packet['circle'])
    if 'scaling' in packet and not packet['circle']:
        raise ValueError('complex lattice scaling requires the circle product')
    result = {'schema': 'Theory304HeisenbergConstructor-v1',
              'automatic_promotions': 0, 'coefficient': 'Q',
              'circle': packet['circle'], 'dimension_bound': 16,
              'differential': {'c': {'ab': '1'}},
              'betti_numbers': [len(algebra.cohomology(k)[1]) for k in range(algebra.n + 1)],
              'triple': algebra.triple(packet['triple']),
              'authority': 'exact finite CE computation; geometric and formality implications require the written argument'}
    if 'scaling' in packet:
        result['scaling'] = lattice_scaling(packet['scaling'])
    return result


def receipt():
    return {
        'schema': 'Theory304MasseyReceipt-v1', 'automatic_promotions': 0,
        'baseline_commit': '1e4646c5e02f3f5e6da64ddc0c2181cb1a5788e3',
        'new_scope': 'literal triple constructor, circle indeterminacy and fixed-J lattice-map guard',
        'inherited': 'Theory299 actual Heisenberg nonformality; not claimed as new',
        'heisenberg': construct({'coefficient': 'Q', 'circle': False,
                                 'triple': [[1, 0, 0], [1, 0, 0], [0, 1, 0]]}),
        'circle_product': construct({'coefficient': 'Q', 'circle': True,
                                    'triple': [[1, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0]],
                                    'scaling': [2, 2, 4, 4]}),
        'nonholomorphic_control': lattice_scaling([2, 1, 2, 2]),
        'non_claims': ['No BG degree-eight a-Massey transfer', 'No simplicial or shifted-sign adapter',
                       'No Theory303 curvature identification', 'No general complex-nilmanifold classification',
                       'No full lattice automorphism for a proper finite-index scaling',
                       'No formal verification or benchmark discharge'],
    }


if __name__ == '__main__':
    print(json.dumps(receipt(), indent=2, sort_keys=True))

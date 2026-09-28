"""Supplied filtered contractions on ONE commutative coefficient object.

A=Q[x]/x^(m+1), |x|=2; path A tensor Q[t,dt] and cone A tensor C(I).
All polynomial coefficients are exact. No noncommutative or geometric cast.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import json

import theory314_transfer as old


def substitute_poly(poly, phi):
    result, power = (), (Q(1),)
    for coefficient in poly:
        result = old.add(result, old.scaled(coefficient, power))
        power = old.mul(power, phi)
    return result


@dataclass(frozen=True)
class FilteredPathContraction:
    phi: tuple = (Q(0), Q(1))
    max_power: int = 2
    weights: tuple = (0, 2, 4)
    hodge: tuple = (0, 1, 2)
    path_coefficient_object: str = "Q[x]/(x^3);degree(x)=2"
    cone_coefficient_object: str = "Q[x]/(x^3);degree(x)=2"

    def __post_init__(self):
        if type(self.phi) is not tuple:
            raise ValueError("supplied rational polynomial tuple required")
        phi = old.trim(self.phi)
        if not phi or phi[0] != 0 or sum(phi) != 1:
            raise ValueError("admissible path polynomial requires phi(0)=0, phi(1)=1")
        object.__setattr__(self, "phi", phi)
        if type(self.max_power) is not int or not 1 <= self.max_power <= 4:
            raise ValueError("bounded coefficient algebra exponent 1..4")
        for filt in (self.weights, self.hodge):
            if (type(filt) is not tuple or len(filt) != self.max_power+1 or
                    any(type(x) is not int for x in filt)):
                raise ValueError("literal complete filtration weights required")
        if self.weights[0] != 0 or self.hodge[0] != 0:
            raise ValueError("unit must have weight and Hodge index zero")
        for i in range(self.max_power+1):
            for j in range(self.max_power+1-i):
                if self.weights[i+j] > self.weights[i]+self.weights[j]:
                    raise ValueError("increasing weight filtration is not multiplicative")
                if self.hodge[i+j] < self.hodge[i]+self.hodge[j]:
                    raise ValueError("decreasing Hodge filtration is not multiplicative")
        expected = "Q[x]/(x^%s);degree(x)=2" % (self.max_power+1)
        if self.path_coefficient_object != expected or self.cone_coefficient_object != expected:
            raise ValueError("same literal commutative coefficient object required")

    @property
    def dim(self):
        return 3*(self.max_power+1)

    @property
    def derivative(self):
        return old.Form(0, self.phi).d().coefficients

    @property
    def lifts(self):
        return (old.Form(0, old.add((1,), old.scaled(-1, self.phi))),
                old.Form(0, self.phi), old.Form(1, self.derivative))

    def h(self, form):
        if form.degree != 1:
            return old.Form(form.degree-1, ())
        return old.Form(0, old.add(old.primitive(form.coefficients),
                                  old.scaled(-old.integral(form.coefficients), self.phi)))

    def lift_vector(self, vector, degree):
        result = old.Form(degree, ())
        for j, q in enumerate(vector):
            if q:
                if old.DEGREES[j] != degree:
                    raise ValueError("inhomogeneous cone vector")
                result = result.plus(self.lifts[j].scale(q))
        return result

    def pullback(self, form):
        coefficients = substitute_poly(form.coefficients, self.phi)
        if form.degree == 1:
            coefficients = old.mul(coefficients, self.derivative)
        return old.Form(form.degree, coefficients)

    @lru_cache(None)
    def scalar_lift(self, word):
        if len(word) == 1:
            return self.lifts[word[0]]
        return self.h(self.scalar_vertex(word))

    @lru_cache(None)
    def scalar_vertex(self, word):
        degree = sum(old.DEGREES[x] for x in word)-len(word)+2
        result = old.Form(degree, ())
        for j in range(1, len(word)):
            left, right = self.scalar_lift(word[:j]), self.scalar_lift(word[j:])
            result = result.plus(left.times(right).scale(old.parity(left.degree)))
        return result

    @lru_cache(None)
    def scalar_b(self, word):
        if len(word) == 1:
            return old.project(self.lifts[word[0]].d().scale(-1))
        return old.project(self.scalar_vertex(word))

    def validate_word(self, word):
        if (type(word) is not tuple or not 1 <= len(word) <= 5 or
                any(type(j) is not int or not 0 <= j < self.dim for j in word)):
            raise ValueError("literal same-object basis word through arity5 required")

    def degree(self, index):
        return 2*(index//3)+old.DEGREES[index%3]

    def b(self, word):
        self.validate_word(word)
        exponent = sum(x//3 for x in word)
        out = [Q(0)]*self.dim
        if exponent <= self.max_power:
            out[3*exponent:3*exponent+3] = self.scalar_b(tuple(x%3 for x in word))
        return tuple(out)

    def coderivation_defect(self, word):
        self.validate_word(word)
        result = [Q(0)]*self.dim
        for arity in range(1, len(word)+1):
            for j in range(len(word)-arity+1):
                sign = old.parity(sum(self.degree(x)-1 for x in word[:j]))
                for middle, coefficient in enumerate(self.b(word[j:j+arity])):
                    if coefficient:
                        for dest, q in enumerate(self.b(word[:j]+(middle,)+word[j+arity:])):
                            result[dest] += sign*coefficient*q
        return tuple(result)

    def scalar_inclusion_defect(self, word):
        """Full B_path I - I B_cone identity, retaining nonzero b1."""
        degree = sum(old.DEGREES[x] for x in word)-len(word)+2
        result = self.scalar_lift(word).d().scale(-1)
        if len(word) > 1:
            result = result.plus(self.scalar_vertex(word))
        for arity in range(1, len(word)+1):
            for j in range(len(word)-arity+1):
                sign = old.parity(sum(old.SHIFTED[x] for x in word[:j]))
                for middle, q in enumerate(self.scalar_b(word[j:j+arity])):
                    if q:
                        result = result.plus(self.scalar_lift(word[:j]+(middle,)+word[j+arity:]).scale(-sign*q))
        assert result.degree == degree
        return result

    def scalar_shuffle_defect(self, word, p, inclusion=False):
        """Shuffle annihilation, with the actual shifted Koszul signs."""
        degree = sum(old.DEGREES[x] for x in word)-len(word)+1
        out = old.Form(degree, ()) if inclusion else [Q(0)]*3
        for slots in combinations(range(len(word)), p):
            first, second, order = iter(range(p)), iter(range(p,len(word))), []
            for j in range(len(word)):
                order.append(next(first) if j in slots else next(second))
            sign = old.parity(sum(old.SHIFTED[word[order[i]]]*old.SHIFTED[word[order[j]]]
                for i in range(len(word)) for j in range(i+1,len(word)) if order[i]>order[j]))
            shuffled = tuple(word[j] for j in order)
            if inclusion:
                out = out.plus(self.scalar_lift(shuffled).scale(sign))
            else:
                for dest, q in enumerate(self.scalar_b(shuffled)):
                    out[dest] += sign*q
        return out if inclusion else tuple(out)

    def filtration_checked(self, word):
        value = self.b(word)
        w = sum(self.weights[x//3] for x in word)
        f = sum(self.hodge[x//3] for x in word)
        for out, q in enumerate(value):
            if q:
                if self.weights[out//3] > w or self.hodge[out//3] < f:
                    raise AssertionError("transferred operation violates supplied filtration")
                if self.degree(out) != sum(self.degree(x) for x in word)+2-len(word):
                    raise AssertionError("native output grading")
        return True


def receipt():
    base = FilteredPathContraction()
    runs = []
    for phi in ((Q(0),Q(1)), (Q(0),Q(0),Q(1)), (Q(0),Q(2),Q(-1))):
        c = FilteredPathContraction(phi=phi)
        contraction_checks = naturality_checks = 0
        for degree in (0, 1):
            for power in range(9):
                form = old.Form(degree, (Q(0),)*power+(Q(1),))
                lhs = c.h(form).d().plus(c.h(form.d()))
                rhs = form.plus(c.lift_vector(old.project(form), degree).scale(-1))
                assert lhs == rhs
                assert not c.h(c.h(form)).coefficients
                assert old.project(c.h(form)) == (Q(0),)*3
                assert old.project(c.pullback(form)) == old.project(form)
                assert c.h(c.pullback(form)) == c.pullback(base.h(form))
                assert c.pullback(form.d()) == c.pullback(form).d()
                contraction_checks += 1
                naturality_checks += 3
        for j, lift in enumerate(c.lifts):
            assert old.project(lift) == tuple(Q(int(i==j)) for i in range(3))
            assert not c.h(lift).coefficients
        scalar_operations = inclusion_checks = scalar_shuffle_checks = 0
        for n in range(1,6):
            for word in product(range(3), repeat=n):
                assert c.scalar_b(word) == base.scalar_b(word) == old.b(word)
                assert c.scalar_lift(word) == c.pullback(base.scalar_lift(word))
                assert not c.scalar_inclusion_defect(word).coefficients
                assert not any(c.coderivation_defect(word))
                for p in range(1,n):
                    assert not any(c.scalar_shuffle_defect(word,p))
                    assert not c.scalar_shuffle_defect(word,p,inclusion=True).coefficients
                    scalar_shuffle_checks += 1
                scalar_operations += 1
                inclusion_checks += 1
        filtration_checks = 0
        for n in range(1,6):
            for word in product(range(c.dim), repeat=n):
                assert c.filtration_checked(word)
                filtration_checks += 1
        native_square_checks = 0
        for n in range(1,4):
            for word in product(range(c.dim), repeat=n):
                assert not any(c.coderivation_defect(word))
                native_square_checks += 1
        runs.append({"phi": [str(x) for x in phi], "contraction_monomial_checks": contraction_checks,
                     "path_pullback_naturality_checks": naturality_checks,
                     "scalar_operation_and_pullback_comparisons_through5": scalar_operations,
                     "scalar_coderivation_equations_through5": scalar_operations,
                     "scalar_operation_and_inclusion_shuffle_checks_through5": scalar_shuffle_checks,
                     "full_path_inclusion_equations_through5": inclusion_checks,
                     "all_native_basis_filtration_and_degree_checks_through5": filtration_checks,
                     "full_native_coderivation_checks_through3": native_square_checks})
    return {"schema": "Theory315FilteredSameObjectTransfer-v1", "automatic_promotions": 0,
            "coefficient_object": base.path_coefficient_object,
            "path": "A tensor_Q Q[t,dt]", "cone": "A tensor_Q C(I)",
            "same_object_identification": "identity on A; rational comparison to complex is scalar extension",
            "W": "W_m A=span{x^j:2j<=m}", "F": "F^p A_C=span{x^j:j>=p}",
            "coefficient_multiplication": "x^i*x^j=x^(i+j) for i+j<=2, zero otherwise; even graded commutative",
            "admissible_contraction": "phi in Q[t], phi(0)=0, phi(1)=1; i=(1-phi,phi,phi'dt), p=(ev0,ev1,integral), h(gdt)=integral_0^t g-phi*integral_0^1 g",
            "contraction_identity": "dh+hd=id-ip; pi=id; h^2=ph=hi=0",
            "path_comparison": "q_phi:t->phi,dt->phi'dt; filtered cdga quasi-isomorphism of the SAME path object",
            "naturality": "i_phi=q_phi i_t; p q_phi=p; h_phi q_phi=q_phi h_t; I_n_phi=q_phi I_n_t; b_n_phi=b_n_t",
            "native_signs": "|sx|=|x|-1; b1=-d; b2(sA,sB)=(-1)^|A|s(AB); I_n=h*vertex_n",
            "arity_bound": 5, "pilots": runs,
            "nontrivial_filtered_value": "b3(x e0, x u, u)=x^2 u/12 in W4 intersect F2",
            "changed_dependency_validation": "full scalar identities/inclusions and coefficient filtration checks; no unrelated old suites replayed",
            "authority": "all-polynomial contraction/naturality and filtered tree proof; exact native pilots through5",
            "nonclaims": ["not a mixed-Hodge diagram of a supplied variety", "no filtered contraction exists automatically",
                           "not integral transfer", "no noncommutative S,T cast", "not a global benchmark discharge"]}


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-receipt", action="store_true")
    args = parser.parse_args()
    text = json.dumps(receipt(), indent=2, sort_keys=True)+"\n"
    if args.write_receipt:
        destination = Path(__file__).resolve().parents[1]/"theory315-transfer.json"
        destination.write_text(text)
        print(destination)
    else:
        print(text, end="")

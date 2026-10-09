"""Endpoint-constrained filtered transfer with a nonzero coefficient differential.

A=Q[x]/x^3 tensor Lambda(y), |x|=2, |y|=1, dy=x. Both endpoints
land in the actual sub-CDGA B=Q[x]/x^3. All arithmetic is rational.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import json

import theory314_transfer as poly
from theory315_transfer import substitute_poly


COEFFICIENT_ID = "Q[x]/(x^3) tensor Lambda(y);deg(x)=2;deg(y)=1;d(y)=x"
ENDPOINT_ID = "B=Q[x]/(x^3) included literally into A at both endpoints"
COEFF = tuple((j, e) for j in range(3) for e in range(2))
BASIS = tuple((j, 0, s) for j in range(3) for s in range(3)) + tuple((j, 1, 2) for j in range(3))
INDEX = {v: i for i, v in enumerate(BASIS)}
LABELS = tuple(("1" if j == e == 0 else ("x" if j == 1 else "x^2" if j == 2 else "") + ("y" if e else "")) + " " + ("e0", "e1", "u")[s] for j, e, s in BASIS)
ZERO = (Q(0),) * len(BASIS)


def sign(n):
    return -1 if n % 2 else 1


def degree(i):
    j, e, s = BASIS[i]
    return 2*j + e + int(s == 2)


def add_vector(left, right, factor=1):
    return tuple(a + factor*b for a, b in zip(left, right))


def cone_d(vector):
    """Independent endpoint-cone differential, not computed through the lift."""
    out = [Q(0)]*len(BASIS)
    for (j,e,s),q in zip(BASIS,vector):
        if q:
            if e and j < 2:
                out[INDEX[j+1,0,s]] += q
            if s < 2:
                out[INDEX[j,e,2]] += q*sign(e)*(-1 if s == 0 else 1)
    return tuple(out)


def cohomology_representatives():
    values = ({0:1,1:1},{3:1,9:1},{4:1,9:-1},
              {6:1,10:1},{7:1,10:-1},{11:1})
    return tuple(tuple(Q(v.get(i,0)) for i in range(12)) for v in values)


@dataclass(frozen=True)
class Path:
    """Coefficient-first forms; parts[2*(2*j+e)+r] is x^j y^e f(t)dt^r."""
    parts: tuple = ((),)*12

    def __post_init__(self):
        if type(self.parts) is not tuple or len(self.parts) != 12:
            raise ValueError("literal twelve-component polynomial path required")
        object.__setattr__(self, "parts", tuple(poly.trim(p) for p in self.parts))

    @classmethod
    def monomial(cls, j, e, r, polynomial=(1,)):
        if any(type(v) is not int for v in (j,e,r)) or not 0 <= j < 3 or e not in (0,1) or r not in (0,1):
            raise ValueError("literal coefficient/form basis required")
        parts = [()]*12
        parts[2*(2*j+e)+r] = polynomial
        return cls(tuple(parts))

    def __bool__(self):
        return any(self.parts)

    def plus(self, other):
        return Path(tuple(poly.add(a,b) for a,b in zip(self.parts,other.parts)))

    def scale(self, q):
        return Path(tuple(poly.scaled(q,p) for p in self.parts))

    def terms(self):
        for i, p in enumerate(self.parts):
            if p:
                j, e = COEFF[i//2]
                yield j, e, i%2, p

    def times(self, other):
        result = Path()
        for j,e,r,p in self.terms():
            for k,f,s,q in other.terms():
                if j+k < 3 and e+f < 2 and r+s < 2:
                    result = result.plus(Path.monomial(j+k,e+f,r+s,
                        poly.scaled(sign(r*f),poly.mul(p,q))))
        return result

    def d(self):
        result = Path()
        for j,e,r,p in self.terms():
            if e and j < 2:
                result = result.plus(Path.monomial(j+1,0,r,p))
            if r == 0:
                derivative = tuple(k*p[k] for k in range(1,len(p)))
                result = result.plus(Path.monomial(j,e,1,poly.scaled(sign(e),derivative)))
        return result

    def admissible(self):
        return all(not e or r or ((not p or p[0] == 0) and sum(p) == 0)
                   for j,e,r,p in self.terms())


@dataclass(frozen=True)
class DifferentialFilteredTransfer:
    phi: tuple = (0,1)
    path_coefficient_object: str = COEFFICIENT_ID
    cone_coefficient_object: str = COEFFICIENT_ID
    endpoint_object: str = ENDPOINT_ID
    weights: tuple = (0,2,2,4,4,6)
    hodge: tuple = (0,1,1,2,2,3)

    def __post_init__(self):
        if type(self.phi) is not tuple or len(self.phi) > 7:
            raise ValueError("literal endpoint polynomial of degree at most six required")
        phi = poly.trim(self.phi)
        if not phi or phi[0] != 0 or sum(phi) != 1:
            raise ValueError("phi(0)=0 and phi(1)=1 required")
        if any(q.numerator.bit_length() > 128 or q.denominator.bit_length() > 128 for q in phi):
            raise ValueError("polynomial coefficient exceeds 128-bit cap")
        object.__setattr__(self,"phi",phi)
        if self.path_coefficient_object != COEFFICIENT_ID or self.cone_coefficient_object != COEFFICIENT_ID:
            raise ValueError("same literal coefficient CDGA with its actual differential required")
        if self.endpoint_object != ENDPOINT_ID:
            raise ValueError("actual supplied endpoint sub-CDGA required")
        for filt in (self.weights,self.hodge):
            if type(filt) is not tuple or len(filt) != 6 or any(type(w) is not int for w in filt):
                raise ValueError("six literal filtration indices required")
            if filt[0] != 0:
                raise ValueError("unit filtration index must be zero")
        for a,(j,e) in enumerate(COEFF):
            if e and j < 2:
                dest = 2*(j+1)
                if self.weights[dest] > self.weights[a] or self.hodge[dest] < self.hodge[a]:
                    raise ValueError("nonzero coefficient differential does not preserve filtrations")
            for b,(k,f) in enumerate(COEFF):
                if j+k < 3 and e+f < 2:
                    dest = 2*(j+k)+e+f
                    if self.weights[dest] > self.weights[a]+self.weights[b] or self.hodge[dest] < self.hodge[a]+self.hodge[b]:
                        raise ValueError("coefficient multiplication does not preserve filtrations")

    @property
    def derivative(self):
        return tuple(k*self.phi[k] for k in range(1,len(self.phi)))

    @property
    def dim(self):
        return len(BASIS)

    def validate_word(self, word):
        if type(word) is not tuple or not 1 <= len(word) <= 5 or any(type(i) is not int or not 0 <= i < self.dim for i in word):
            raise ValueError("literal native basis word through arity five required")

    def h(self, path, koszul=True):
        result = Path()
        for j,e,r,p in path.terms():
            if r:
                primitive = poly.add(poly.primitive(p),poly.scaled(-poly.integral(p),self.phi))
                result = result.plus(Path.monomial(j,e,0,poly.scaled(sign(e) if koszul else 1,primitive)))
        return result

    def project(self,path):
        if not path.admissible():
            raise ValueError("path endpoints do not lie in the actual even sub-CDGA B")
        result = [Q(0)]*self.dim
        for j,e,r,p in path.terms():
            if r:
                result[INDEX[j,e,2]] += poly.integral(p)
            elif not e:
                result[INDEX[j,0,0]] += p[0] if p else 0
                result[INDEX[j,0,1]] += sum(p)
        return tuple(result)

    def include(self,vector):
        if type(vector) is not tuple or len(vector) != self.dim or any(type(q) not in (int,Q) for q in vector):
            raise ValueError("literal rational native cone vector required")
        result = Path()
        for (j,e,s),q in zip(BASIS,vector):
            if q:
                p = (poly.add((1,),poly.scaled(-1,self.phi)), self.phi, self.derivative)[s]
                result = result.plus(Path.monomial(j,e,int(s == 2),poly.scaled(q,p)))
        return result

    def pullback(self,path):
        result = Path()
        for j,e,r,p in path.terms():
            substituted = substitute_poly(p,self.phi)
            if r:
                substituted = poly.mul(substituted,self.derivative)
            result = result.plus(Path.monomial(j,e,r,substituted))
        return result

    @lru_cache(None)
    def lift(self,word):
        self.validate_word(word)
        if len(word) == 1:
            return self.include(tuple(Q(int(k == word[0])) for k in range(self.dim)))
        return self.h(self.vertex(word))

    @lru_cache(None)
    def vertex(self,word):
        result = Path()
        for split in range(1,len(word)):
            left = self.lift(word[:split])
            right = self.lift(word[split:])
            left_degree = sum(degree(k) for k in word[:split])-split+1
            result = result.plus(left.times(right).scale(sign(left_degree)))
        return result

    @lru_cache(None)
    def b(self,word):
        self.validate_word(word)
        return self.project(self.lift(word).d().scale(-1) if len(word) == 1 else self.vertex(word))

    def coderivation_defect(self,word):
        result = ZERO
        for n in range(1,len(word)+1):
            for start in range(len(word)-n+1):
                prefix_sign = sign(sum(degree(k)-1 for k in word[:start]))
                for k,q in enumerate(self.b(word[start:start+n])):
                    if q:
                        result = add_vector(result,self.b(word[:start]+(k,)+word[start+n:]),prefix_sign*q)
        return result

    def inclusion_defect(self,word):
        result = self.lift(word).d().scale(-1)
        if len(word) > 1:
            result = result.plus(self.vertex(word))
        for n in range(1,len(word)+1):
            for start in range(len(word)-n+1):
                prefix_sign = sign(sum(degree(k)-1 for k in word[:start]))
                for k,q in enumerate(self.b(word[start:start+n])):
                    if q:
                        result = result.plus(self.lift(word[:start]+(k,)+word[start+n:]).scale(-prefix_sign*q))
        return result

    def shuffle_defect(self,word,p,inclusion=False):
        result = Path() if inclusion else ZERO
        for slots in combinations(range(len(word)),p):
            a,b = iter(range(p)),iter(range(p,len(word)))
            order = [next(a) if j in slots else next(b) for j in range(len(word))]
            koszul = sign(sum((degree(word[order[i]])-1)*(degree(word[order[j]])-1)
                for i in range(len(word)) for j in range(i+1,len(word)) if order[i] > order[j]))
            reordered = tuple(word[j] for j in order)
            result = result.plus(self.lift(reordered).scale(koszul)) if inclusion else add_vector(result,self.b(reordered),koszul)
        return result

    def check_filtration(self,word):
        weights = sum(self.weights[2*BASIS[k][0]+BASIS[k][1]] for k in word)
        hodge = sum(self.hodge[2*BASIS[k][0]+BASIS[k][1]] for k in word)
        output_degree = sum(degree(k) for k in word)+2-len(word)
        for k,q in enumerate(self.b(word)):
            if q:
                j,e,_ = BASIS[k]
                assert self.weights[2*j+e] <= weights and self.hodge[2*j+e] >= hodge
                assert degree(k) == output_degree
        for j,e,r,p in self.lift(word).terms():
            assert self.weights[2*j+e] <= weights and self.hodge[2*j+e] >= hodge
            assert 2*j+e+r == output_degree-1
        return True

    def product(self,left,right):
        """Unshifted binary product on arbitrary literal native vectors."""
        result = ZERO
        for i,a in enumerate(left):
            for j,b in enumerate(right):
                if a and b:
                    result = add_vector(result,self.b((i,j)),sign(degree(i))*a*b)
        return result


def fixture():
    return {"receiver":"endpoint-constrained-differential-filtered-transfer", "coefficient":"Q",
            "coefficient_object":COEFFICIENT_ID,"endpoint_object":ENDPOINT_ID,
            "phi":[0,0,1],"word":[9,0,2]}


def projective_bundle_certificate(phi=(0,1)):
    """Actual K->P generator map; geometric de Rham realization is a separate proof.

    K=Q[X,C] tensor Lambda(a5,b3), da=X^3, db=C^2-XC.
    Every displayed identity is in the SAME endpoint-constrained path algebra.
    """
    c = DifferentialFilteredTransfer(phi=phi)
    x = t_x = Path.monomial(1,0,0)
    endpoint_r = Path.monomial(1,0,0,(1,-1)).plus(Path.monomial(0,1,1))
    endpoint_s = t_x.plus(endpoint_r.scale(-1))
    b = Path.monomial(1,1,0,(0,-1,1))
    images = {"X":c.pullback(x),"C":c.pullback(endpoint_r),"a":Path(),"b":c.pullback(b)}
    assert all(path.admissible() for path in images.values())
    assert not images["X"].d() and not images["C"].d()
    assert images["a"].d() == images["X"].times(images["X"]).times(images["X"])
    assert images["b"].d() == images["C"].times(images["C"]).plus(images["X"].times(images["C"]).scale(-1))
    # Alternate proof path in generators r=C,s=X-C, v=-b,
    # w=a-3Xv: dv=rs, dw=r^3+s^3.
    v = b.scale(-1)
    w = x.times(v).scale(-3)
    assert v.d() == endpoint_r.times(endpoint_s)
    assert w.d() == endpoint_r.times(endpoint_r).times(endpoint_r).plus(endpoint_s.times(endpoint_s).times(endpoint_s))
    return {"source_cdga":"K=Q[X,C] tensor Lambda(a5,b3);d(a)=X^3;d(b)=C^2-XC",
            "images":{name:[[str(q) for q in p] for p in value.parts] for name,value in images.items()},
            "checked_generator_differentials":True,
            "native_authority":"explicit rational filtered CDGA map and written regular-sequence/cohomology proof",
            "geometric_authority":"separate source-backed real de Rham comparison; not runtime-verified geometric DB",
            "geometric_DB_identification":False}


def _rational(value):
    if type(value) is int:
        result = Q(value)
    elif type(value) is str and len(value) <= 80:
        parts = value.split("/")
        if len(parts) not in (1,2) or any(not p.lstrip("-").isdigit() or p.count("-") > 1 or ("-" in p and not p.startswith("-")) for p in parts):
            raise ValueError("literal integer or rational string required")
        try:
            result = Q(value)
        except (ValueError,ZeroDivisionError) as exc:
            raise ValueError("valid nonzero-denominator rational required") from exc
    else:
        raise ValueError("literal integer or rational string required")
    if result.numerator.bit_length() > 128 or result.denominator.bit_length() > 128:
        raise ValueError("rational exceeds 128-bit cap")
    return result


def receive_packet(packet):
    expected = set(fixture())
    if type(packet) is not dict or set(packet) != expected:
        raise ValueError("exact native packet fields required; derived assertions not accepted")
    baseline = fixture()
    for field in ("receiver","coefficient","coefficient_object","endpoint_object"):
        if packet[field] != baseline[field]:
            raise ValueError("wrong "+field)
    if (type(packet["phi"]) is not list or not 1 <= len(packet["phi"]) <= 7 or
            type(packet["word"]) is not list or not 1 <= len(packet["word"]) <= 5):
        raise ValueError("literal phi and native word lists required")
    c = DifferentialFilteredTransfer(phi=tuple(_rational(q) for q in packet["phi"]))
    word = tuple(packet["word"])
    c.validate_word(word)
    value = c.b(word)
    assert not any(c.coderivation_defect(word)) and not c.inclusion_defect(word)
    c.check_filtration(word)
    return {"schema":"Theory316EndpointFilteredTransferPacket-v1", "automatic_promotions":0,
            "input":json.loads(json.dumps(packet)),"basis":list(LABELS),
            "operation":[str(q) for q in value],
            "path_inclusion":[[str(q) for q in p] for p in c.lift(word).parts],
            "coefficient_differential":"d(y)=x;d(x)=0", "checked_equations":True,
            "authority":"native exact constructor; endpoint and coefficient guards checked",
            "geometric_DB_identification":False}


def receipt():
    base = DifferentialFilteredTransfer()
    one,r,s,rr,ss,z = cohomology_representatives()
    for v in cohomology_representatives():
        assert cone_d(v) == ZERO
    assert base.product(r,r) == rr and base.product(s,s) == ss
    assert base.product(r,s) == ZERO
    assert base.product(r,rr) == z
    assert base.product(s,ss) == tuple(-q for q in z)
    runs = []
    for phi in ((0,1),(0,0,1),(0,2,-1)):
        c = DifferentialFilteredTransfer(phi=phi)
        contractions = operations = shuffles = 0
        # Spanning polynomial families: all 1-forms; even 0-forms; odd
        # 0-forms must be divisible by t(1-t) to satisfy both endpoints.
        for j,e in COEFF:
            for r in (0,1):
                for k in range(5):
                    p = (Q(0),)*k+(Q(1),)
                    if e and not r:
                        p = poly.mul(p,(0,1,-1))
                    a = Path.monomial(j,e,r,p)
                    assert a.admissible() and a.d().admissible()
                    assert c.h(a).d().plus(c.h(a.d())) == a.plus(c.include(c.project(a)).scale(-1))
                    assert not c.h(c.h(a)) and c.project(c.h(a)) == ZERO
                    assert c.pullback(a.d()) == c.pullback(a).d()
                    assert c.project(c.pullback(a)) == base.project(a)
                    assert c.h(c.pullback(a)) == c.pullback(base.h(a))
                    contractions += 1
        for n in range(1,4):
            for word in product(range(c.dim),repeat=n):
                assert not any(c.coderivation_defect(word)) and not c.inclusion_defect(word)
                assert c.b(word) == base.b(word)
                assert c.lift(word) == c.pullback(base.lift(word))
                assert c.check_filtration(word)
                for split in range(1,n):
                    assert not any(c.shuffle_defect(word,split))
                    assert not c.shuffle_defect(word,split,inclusion=True)
                    shuffles += 1
                operations += 1
        for k in range(c.dim):
            unit_vector = tuple(Q(int(j == k)) for j in range(c.dim))
            assert c.project(c.include(unit_vector)) == unit_vector
            assert not c.h(c.include(unit_vector))
            assert c.include(cone_d(unit_vector)) == c.include(unit_vector).d()
        # Higher arity deliberately selects coefficient-differential-active
        # words plus the scalar endpoint/interval sector, not all 12^5 words.
        higher = set()
        for n in (4,5):
            higher.update(product(range(3),repeat=n))
            for odd in (9,10,11):
                for position in range(n):
                    for scalar in product((0,2),repeat=n-1):
                        higher.add(scalar[:position]+(odd,)+scalar[position:])
        for word in sorted(higher):
            assert not any(c.coderivation_defect(word)) and not c.inclusion_defect(word)
            assert c.b(word) == base.b(word)
            assert c.lift(word) == c.pullback(base.lift(word))
            assert c.check_filtration(word)
        runs.append({"phi":list(phi),"contraction_and_naturality_spanning_monomials":contractions,
                     "all_native_words_through3":operations,"operation_and_inclusion_shuffle_checks":shuffles,
                     "selected_native_words_at4_and5":len(higher)})
    odd = Path.monomial(0,1,1,(0,1))
    wrong = base.h(odd,koszul=False).d().plus(base.h(odd.d(),koszul=False))
    correct = odd.plus(base.include(base.project(odd)).scale(-1))
    assert wrong != correct
    nonzero = base.b((9,0,2))
    assert any(nonzero)
    return {"schema":"Theory316DifferentialEndpointTransfer-v1","automatic_promotions":0,
            "baseline":"09d57415f6b1b75cc084197b85fd40bf785db37b",
            "coefficient_object":COEFFICIENT_ID,"endpoint_object":ENDPOINT_ID,
            "basis":list(LABELS),"degrees":[degree(i) for i in range(12)],
            "cohomology":{"degrees":[0,2,2,4,4,6],"ring":"Q[r,s]/(rs,r^3+s^3); degree(r)=degree(s)=2",
                          "representatives":[[str(q) for q in v] for v in cohomology_representatives()],
                          "endpoint_inclusion_not_quasi_isomorphism":"B->A kills x and x^2 on cohomology"},
            "W":list(base.weights),"F":list(base.hodge),"runs":runs,
            "higher_value_word":[9,0,2],"higher_value":[str(q) for q in nonzero],
            "odd_homotopy_sign_hostile":"omitting (-1)^|a| from H(a omega) fails DH+HD=id-ip on y t dt",
            "proof_scope":"all-polynomial contraction and endpoint preservation; all-arity transfer/naturality by signed tree induction",
            "nonclaims":["not a geometric DB realization","not a noncommutative Hom comparison",
                         "not integral coefficients","not all 12^5 native words exhaustively tested"],
            "formal_model":projective_bundle_certificate(),
            "sample_packet":receive_packet(fixture())}


if __name__ == "__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))

"""Strict infinite rational-cochain interpretations of pinned ETP laws.

Alexander--Whitney and the transferred Whitney product are distinct operations.
Every positive receiver law is an exact polynomial identity, not sampling.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from hashlib import sha256
import json
import re

import theory290_etp as etp
from theory290_coherence import associator, cochain_basis
from theory291_coherence import Complex


class Polynomial:
    def __init__(self, terms=None):
        self.terms = {tuple(sorted(k)): Q(v) for k, v in (terms or {}).items() if v}

    @classmethod
    def variable(cls, name):
        return cls({(name,): 1})

    def __add__(self, other):
        out = dict(self.terms)
        for key, value in other.terms.items():
            out[key] = out.get(key, Q(0))+value
        return Polynomial(out)

    def __neg__(self):
        return Polynomial({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self+-other

    def __mul__(self, other):
        out = {}
        for a, x in self.terms.items():
            for z, y in other.terms.items():
                key = tuple(sorted(a+z))
                out[key] = out.get(key, Q(0))+x*y
        return Polynomial(out)

    def evaluate(self, assignment):
        value = Q(0)
        for monomial, coefficient in self.terms.items():
            for variable in monomial:
                coefficient *= Q(assignment.get(variable, 0))
            value += coefficient
        return value


def all_faces(k):
    return tuple(s for d in range(k.n+1) for s in k.faces(d))


def aw(k, left, right):
    """Closed binary operation on total C*(K;Q), forgetting grading only for ETP."""
    faces = all_faces(k)
    if len(left) != len(faces) or len(right) != len(faces):
        raise ValueError("named total-cochain carrier required")
    if any(type(v) not in (int, Q, Polynomial) for v in (*left, *right)):
        raise ValueError("exact rational or polynomial coefficients required")
    lookup = {f: i for i, f in enumerate(faces)}
    out = []
    for sigma in faces:
        terms = [left[lookup[sigma[:p+1]]]*right[lookup[sigma[p:]]]
                 for p in range(len(sigma))]
        value = terms[0]
        for term in terms[1:]:
            value = value+term
        out.append(value)
    return tuple(out)


def law_certificate(k, law_id):
    law = etp.laws()[etp.law_id(law_id)-1]
    left, right = map(etp.parse_term, law.split('='))
    variables = sorted(set(re.findall(r'[a-z]+', law)))
    faces = all_faces(k)
    env = {v: tuple(Polynomial.variable(v+'_'+str(i)) for i in range(len(faces)))
           for v in variables}
    def value(term):
        return env[term] if isinstance(term, str) else aw(k, value(term[0]), value(term[1]))
    residual = tuple(a-z for a, z in zip(value(left), value(right)))
    nonzero = [(i, p) for i, p in enumerate(residual) if p.terms]
    return {"law_id": law_id, "law": law, "holds_for_all_rational_cochains": not nonzero,
            "coordinate_polynomials": len(faces), "independent_variables": len(faces)*len(variables),
            "nonzero_residual_coordinates": len(nonzero),
            "first_nonzero_polynomial": None if not nonzero else {
                "face": list(faces[nonzero[0][0]]),
                "terms": [{"monomial": list(m), "coefficient": str(q)}
                          for m, q in sorted(nonzero[0][1].terms.items())]},
            "authority": "exact polynomial normal-form identity on the declared Q-vector space"}


def interpreted_implication(k, premise, conclusion, model_class="general"):
    if model_class != "general":
        raise ValueError("Q-cochain carrier is infinite; finite-magma transport is forbidden")
    p = law_certificate(k, premise)
    if not p["holds_for_all_rational_cochains"]:
        raise ValueError("receiver does not satisfy the premise law")
    q = etp.query(premise, conclusion, model_class)
    if q["truth"] is not True:
        raise ValueError("no positive pinned general-magma implication")
    c = law_certificate(k, conclusion)
    if not c["holds_for_all_rational_cochains"]:
        raise AssertionError("source/receiver contradiction")
    return {"source_query": q, "actual_receiver": {"facets": k.facets,
                "carrier": "total rational cochains", "dimension": len(all_faces(k)),
                "underlying_set": "infinite", "operation": "Alexander-Whitney ordered-front/back product"},
            "premise_certificate": p, "conclusion_certificate": c,
            "native_interpretation": True, "automatic_promotions": 0}


def service(value):
    """Polynomial-law query on two actual named infinite Q-cochain carriers."""
    if not isinstance(value, dict) or set(value) != {"receiver", "law_id", "model_class"}:
        raise ValueError("exact receiver/law_id/model_class fields required")
    carriers = {"interval-aw": Complex(((0, 1),)),
                "two-triangles-aw": Complex(((0, 1, 2), (1, 2, 3)))}
    if not isinstance(value["receiver"], str) or value["receiver"] not in carriers:
        raise ValueError("named Alexander-Whitney receiver required; no Whitney-product cast")
    if value["model_class"] != "general":
        raise ValueError("infinite Q carrier requires general-magma scope")
    allowed = (1, 2, 3, 4, 5, 43, 4380, 4396, 4435, 4473, 4512)
    if type(value["law_id"]) is not int or value["law_id"] not in allowed:
        raise ValueError("law lies outside frozen eleven-law neighborhood")
    k = carriers[value["receiver"]]
    return {"schema": "Theory291ETPPolynomialCertificate-v1", "receiver": value["receiver"],
            "model_class": "general", "underlying_set": "infinite Q-vector space",
            "source_manifest_sha256": sha256((etp.DATA/'manifest.json').read_bytes()).hexdigest(),
            "certificate": law_certificate(k, value["law_id"]), "automatic_promotions": 0,
            "native_binding": "named ordered simplicial cochain product only"}


def build_report():
    k = Complex(((0, 1, 2), (1, 2, 3)))
    selected = (1, 2, 3, 4, 5, 43, 4380, 4396, 4435, 4473, 4512)
    checks = [law_certificate(k, i) for i in selected]
    transport = [interpreted_implication(k, 4512, i) for i in (4380, 4396, 4435, 4473)]
    e0, _, edge = cochain_basis(1)
    hostile = associator(e0, e0, edge)
    assert hostile.values == (Q(1, 4),)
    faces = all_faces(k)
    ev = tuple(Q(f == (0,)) for f in faces)
    eu = tuple(Q(f == (0, 1)) for f in faces)
    assert aw(k, ev, eu) == eu and not any(aw(k, eu, ev))
    errors = []
    for premise, conclusion, scope in ((63, 1692, "finite"), (3, 4512, "general")):
        try:
            interpreted_implication(k, premise, conclusion, scope)
        except ValueError as exc:
            errors.append(str(exc))
        else:
            raise AssertionError("hostile interpretation accepted")
    return {"schema": "Theory291ETPInterpretation-v1", "automatic_promotions": 0,
            "source_manifest_sha256": sha256((etp.DATA/'manifest.json').read_bytes()).hexdigest(),
            "selected_law_checks": checks, "interpreted_general_implications": transport,
            "local_lean_replayed": False, "graph_not_added_to_atlas": True,
            "strict_whitney_associativity_rejected": {"input": ["e0", "e0", "u01"],
                "residual": list(map(str, hostile.values)), "higher_homotopy_is_not_equality": True},
            "aw_commutativity_rejected": "e0 cup u01=u01; u01 cup e0=0",
            "hostile_guard_rejections": errors,
            "geometric_scope": "actual ordered simplicial cochains, not algebraic zero-set or Hodge realization"}


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))

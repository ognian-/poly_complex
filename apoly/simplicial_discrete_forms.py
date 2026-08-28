"""Work 277: discrete forms and the Alexander--Whitney cup DGA."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json


WORK277_IDENTIFIER = "Coh_poly/work277-simplicial-discrete-forms/v1"
EXPECTED_REPORT_DIGEST = "c7b044bb48cbee337f535a279c397923249110b4b6498fab639708a2b476ec5d"
VERTICES = (0, 1, 2, 3)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {k: _canonical(v) for k, v in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(v) for v in value]
    if type(value) is dict:
        return {str(k): _canonical(v) for k, v in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def simplices(degree: int) -> tuple[tuple[int, ...], ...]:
    if degree < 0 or degree > 3:
        return ()
    return tuple(itertools.combinations(VERTICES, degree + 1))


def zero(degree: int) -> tuple[int, ...]:
    return (0,) * len(simplices(degree))


def basis_form(degree: int, index: int) -> tuple[int, ...]:
    values = [0] * len(simplices(degree)); values[index] = 1
    return tuple(values)


def form_dict(form: tuple[int, ...], degree: int) -> dict[tuple[int, ...], int]:
    if len(form) != len(simplices(degree)):
        raise ValueError("form rank does not match degree")
    return dict(zip(simplices(degree), form))


def coboundary(form: tuple[int, ...], degree: int) -> tuple[int, ...]:
    if degree >= 3:
        return ()
    values = form_dict(form, degree)
    result = []
    for simplex in simplices(degree + 1):
        result.append(sum((-1) ** i * values[simplex[:i] + simplex[i+1:]]
                          for i in range(len(simplex))))
    return tuple(result)


def cup(alpha: tuple[int, ...], p: int,
        beta: tuple[int, ...], q: int) -> tuple[int, ...]:
    if p + q > 3:
        return ()
    left, right = form_dict(alpha, p), form_dict(beta, q)
    return tuple(left[sigma[:p+1]] * right[sigma[p:]]
                 for sigma in simplices(p + q))


def add(*forms: tuple[int, ...]) -> tuple[int, ...]:
    if not forms:
        return ()
    return tuple(sum(entries) for entries in zip(*forms))


def scale(value: int, form: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(value * x for x in form)


def exhaustive_d_squared() -> tuple[int, int]:
    checks = failures = 0
    for degree in range(3):
        for i in range(len(simplices(degree))):
            checks += 1
            if coboundary(coboundary(basis_form(degree, i), degree), degree+1) != zero(degree+2):
                failures += 1
    return checks, failures


def exhaustive_leibniz() -> tuple[int, int]:
    checks = failures = 0
    for p in range(3):
        for q in range(3):
            if p + q > 2:
                continue
            for i in range(len(simplices(p))):
                for j in range(len(simplices(q))):
                    a, b = basis_form(p, i), basis_form(q, j)
                    lhs = coboundary(cup(a,p,b,q), p+q)
                    rhs = add(cup(coboundary(a,p),p+1,b,q),
                              scale((-1)**p, cup(a,p,coboundary(b,q),q+1)))
                    checks += 1
                    if lhs != rhs:
                        failures += 1
    return checks, failures


def exhaustive_associativity() -> tuple[int, int]:
    checks = failures = 0
    for p in range(4):
        for q in range(4):
            for r in range(4):
                if p+q+r > 3:
                    continue
                for i in range(len(simplices(p))):
                    for j in range(len(simplices(q))):
                        for k in range(len(simplices(r))):
                            a,b,c=basis_form(p,i),basis_form(q,j),basis_form(r,k)
                            lhs=cup(cup(a,p,b,q),p+q,c,r)
                            rhs=cup(a,p,cup(b,q,c,r),q+r)
                            checks += 1
                            if lhs != rhs: failures += 1
    return checks, failures


@dataclass(frozen=True, slots=True)
class Work277Report:
    identifier: str
    cochain_ranks: tuple[int, int, int, int]
    operator: str
    product: str
    d_squared_checks: int
    d_squared_failures: int
    leibniz_checks: int
    leibniz_failures: int
    associativity_checks: int
    associativity_failures: int
    unit_checks: int
    unit_failures: int
    noncommuting_alpha_beta: tuple[int, ...]
    noncommuting_beta_alpha: tuple[int, ...]
    strict_graded_commutativity_refuted: bool
    dense_alpha: tuple[int, ...]
    dense_beta: tuple[int, ...]
    dense_product: tuple[int, ...]
    dense_leibniz_exact: bool
    orientation_convention: str
    object_per_dimension: tuple[tuple[int, str], ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work277_report() -> Work277Report:
    ds = exhaustive_d_squared(); leib = exhaustive_leibniz(); assoc = exhaustive_associativity()
    unit = (1,1,1,1); unit_checks = unit_failures = 0
    for degree in range(4):
        for i in range(len(simplices(degree))):
            form = basis_form(degree,i); unit_checks += 2
            unit_failures += int(cup(unit,0,form,degree) != form)
            unit_failures += int(cup(form,degree,unit,0) != form)
    alpha = basis_form(1,0)  # edge 01
    beta = basis_form(1,5)   # edge 23: replace below with edge 12 for triangle witness
    beta = basis_form(1,3)   # lexicographic edge 12
    ab, ba = cup(alpha,1,beta,1), cup(beta,1,alpha,1)
    dense_a=(1,2,4,8); dense_b=(3,-1,2,5,0,-2)
    dense_product=cup(dense_a,0,dense_b,1)
    dense_lhs=coboundary(dense_product,1)
    dense_rhs=add(cup(coboundary(dense_a,0),1,dense_b,1),
                  cup(dense_a,0,coboundary(dense_b,1),2))
    return _seal(Work277Report(
        WORK277_IDENTIFIER, (4,6,4,1), "simplicial coboundary delta:C^p->C^(p+1)",
        "Alexander-Whitney cup product", ds[0],ds[1],leib[0],leib[1],
        assoc[0],assoc[1],unit_checks,unit_failures,ab,ba,ab != scale(-1,ba),
        dense_a,dense_b,dense_product,dense_lhs==dense_rhs,
        "increasing simplex orientation; odd vertex permutations reverse evaluation",
        ((0,"discrete functions"),(1,"edge 1-forms"),(2,"face 2-forms"),(3,"volume 3-forms")),
        ("the Alexander-Whitney product is not strictly graded-commutative on cochains",
         "this finite simplicial DGA is not an unrestricted smooth de Rham model",
         "no Hodge star, metric codifferential, or antiderivative is supplied"), ""
    ))


def verify_work277_report(report: Work277Report, *, freeze_digest: bool = True) -> bool:
    return (
        report.identifier == WORK277_IDENTIFIER and report.cochain_ranks==(4,6,4,1)
        and report.d_squared_checks==14 and report.d_squared_failures==0
        and report.leibniz_checks>0 and report.leibniz_failures==0
        and report.associativity_checks>0 and report.associativity_failures==0
        and report.unit_checks==30 and report.unit_failures==0
        and report.noncommuting_alpha_beta != report.noncommuting_beta_alpha
        and report.strict_graded_commutativity_refuted and report.dense_leibniz_exact
        and report.digest == _digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work277Report:
    report=build_work277_report()
    if not verify_work277_report(report,freeze_digest=freeze_digest):
        raise AssertionError("Work-277 discrete forms failed")
    return report


if __name__=="__main__":
    print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))

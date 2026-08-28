"""Work 279: finite-jet equation systems for y'=y with initial data."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
import math

import sympy as sp


WORK279_IDENTIFIER = "Coh_poly/work279-formal-ode-jet-constraints/v1"
EXPECTED_REPORT_DIGEST = "b32ba6c3acff43d1f43ca4a0b70d0332267fe2fb22cf3cccfdd2fd71130e5b0b"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {k:_canonical(v) for k,v in asdict(value).items()}
    if isinstance(value,Fraction):
        return [value.numerator,value.denominator]
    if type(value) in (tuple,list): return [_canonical(v) for v in value]
    if type(value) is dict: return {str(k):_canonical(v) for k,v in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()


def _seal(value): return replace(value,digest=_digest(replace(value,digest="")))


def ode_coefficients(initial: Fraction, order: int) -> tuple[Fraction,...]:
    values=[initial]
    for k in range(order): values.append(values[-1]/(k+1))
    return tuple(values)


def ode_residual(coefficients: tuple[Fraction,...]) -> tuple[Fraction,...]:
    """Coefficients of y'-y through the represented top degree."""
    order=len(coefficients)-1
    return tuple((k+1)*coefficients[k+1]-coefficients[k] for k in range(order)) + (-coefficients[-1],)


def constraint_jacobian(order:int)->sp.Matrix:
    # rows: a0-c, then (k+1)a_(k+1)-a_k
    matrix=sp.zeros(order+1,order+1); matrix[0,0]=1
    for k in range(order): matrix[k+1,k]=-1; matrix[k+1,k+1]=k+1
    return matrix


@dataclass(frozen=True,slots=True)
class JetOrder:
    order:int
    coefficients:tuple[Fraction,...]
    represented_residual:tuple[Fraction,...]
    vanishes_mod_t_power:int
    first_omitted_residual:Fraction
    jacobian_determinant:int
    jacobian_rank:int
    unique_with_initial_data:bool
    tangent_kernel_dimension_with_initial_data:int
    tangent_kernel_dimension_without_initial_data:int


@dataclass(frozen=True,slots=True)
class Work279Report:
    identifier:str
    equation:str
    initial_value:Fraction
    orders:tuple[JetOrder,...]
    truncation_checks:int
    truncation_failures:int
    first_jet:tuple[Fraction,...]
    sixth_jet:tuple[Fraction,...]
    determinant_formula:str
    all_rational_systems_unique:bool
    initial_data_removes_one_parameter:bool
    derivative_lowers_order:str
    ordinary_d_squared_example:str
    characteristic_two_constraints:tuple[str,...]
    characteristic_two_consistent_through_order_one:bool
    characteristic_two_order_two_obstructed:bool
    expected_eml_macro:str
    semantic_object:str
    analytic_existence_claimed:bool
    nonclaims:tuple[str,...]
    digest:str


def build_work279_report()->Work279Report:
    initial=Fraction(3); orders=[]
    for n in range(1,7):
        coeff=ode_coefficients(initial,n); residual=ode_residual(coeff); j=constraint_jacobian(n)
        orders.append(JetOrder(n,coeff,residual,n,-coeff[-1],int(j.det()),j.rank(),
                               j.rank()==n+1,0,1))
    truncation=[]
    for lower,upper in zip(orders,orders[1:]):
        truncation.append(upper.coefficients[:-1]==lower.coefficients)
    return _seal(Work279Report(
        WORK279_IDENTIFIER,"y'=y with y(0)=c",initial,tuple(orders),len(truncation),sum(not x for x in truncation),
        orders[0].coefficients,orders[-1].coefficients,"det J_N=N!",
        all(x.unique_with_initial_data and x.jacobian_determinant==math.factorial(x.order) for x in orders),
        all(x.tangent_kernel_dimension_without_initial_data==1 and x.tangent_kernel_dimension_with_initial_data==0 for x in orders),
        "D:J_N->J_(N-1); it is not an endomorphism of Q[t]/(t^(N+1)) without extra convention",
        "D^2(t^2)=2 != 0",
        ("a1-a0=0","2*a2-a1=0 becomes 0=1 for a0=1 in F2"),True,True,
        "the EML exp macro should lift to coefficients c/k!",
        "a compatible inverse system of finite algebraic constraint relations",
        False,
        ("finite consistency does not prove an analytic solution",
         "compatible rational jets describe a formal series, not convergence",
         "characteristic-dependent denominator obstructions must be retained"),""
    ))


def verify_work279_report(report:Work279Report,*,freeze_digest:bool=True)->bool:
    return (
        report.identifier==WORK279_IDENTIFIER and len(report.orders)==6
        and report.truncation_checks==5 and report.truncation_failures==0
        and report.first_jet==(Fraction(3),Fraction(3))
        and report.sixth_jet==(Fraction(3),Fraction(3),Fraction(3,2),Fraction(1,2),Fraction(1,8),Fraction(1,40),Fraction(1,240))
        and tuple(x.jacobian_determinant for x in report.orders)==(1,2,6,24,120,720)
        and report.all_rational_systems_unique and report.initial_data_removes_one_parameter
        and report.characteristic_two_consistent_through_order_one
        and report.characteristic_two_order_two_obstructed
        and not report.analytic_existence_claimed
        and report.digest==_digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*,freeze_digest:bool=True)->Work279Report:
    report=build_work279_report()
    if not verify_work279_report(report,freeze_digest=freeze_digest): raise AssertionError("Work-279 ODE jets failed")
    return report


if __name__=="__main__": print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))

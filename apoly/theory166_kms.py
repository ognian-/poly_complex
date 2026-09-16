#!/usr/bin/env python3
"""Exact finite KMS toy and factor-independent virtual arithmetic core."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q

from theory163_mobius import factor_integer
from theory166_common import digest


BETAS=(1,2,3)


def partition(limit,beta):return sum((Q(1,n**beta) for n in range(1,limit+1)),Q(0))


def gibbs_matrix_unit(limit,beta,a,b):
    return Q(1,a**beta)/partition(limit,beta) if a==b else Q(0)


def multiply_units(a,b,c,d):
    return (a,d) if b==c else None


def sigma_imaginary(beta,a,b):
    """Coefficient of sigma_(i beta)(E_ab) for H|n>=log(n)|n>."""
    return Q(b**beta,a**beta)


def matrix_unit_kms(limit=12,betas=BETAS):
    rows=[];checks=0
    for beta in betas:
        failures=0
        for a in range(1,limit+1):
            for b in range(1,limit+1):
                for c in range(1,limit+1):
                    for d in range(1,limit+1):
                        product=multiply_units(a,b,c,d)
                        lhs=(gibbs_matrix_unit(limit,beta,*product) if product else Q(0))
                        reverse=multiply_units(c,d,a,b)
                        rhs=sigma_imaginary(beta,a,b)*(gibbs_matrix_unit(limit,beta,*reverse) if reverse else Q(0))
                        failures+=lhs!=rhs;checks+=1
        rows.append({"beta":beta,"partition":partition(limit,beta),"failures":failures})
    return {"limit":limit,"rows":rows,"checks":checks,"all_exact":all(row["failures"]==0 for row in rows),
            "identity":"phi_beta(AB)=phi_beta(B sigma_(i beta)(A))"}


def shift_kms(limit=60,multipliers=(2,3,5),betas=BETAS):
    rows=[]
    for beta in betas:
        z=partition(limit,beta)
        for m in multipliers:
            bound=limit//m
            lhs=sum((Q(1,(m*n)**beta)/z for n in range(1,bound+1)),Q(0))
            rhs=Q(1,m**beta)*sum((Q(1,n**beta)/z for n in range(1,bound+1)),Q(0))
            rows.append({"beta":beta,"multiplier":m,"active_domain":bound,
                         "phi_UUstar":lhs,"phi_Ustar_sigmaU":rhs,"exact":lhs==rhs,
                         "boundary_defect":limit-bound})
    return {"rows":rows,"all_exact":all(row["exact"] for row in rows),
            "partial_isometry":True,"finite_shift_isometry":False}


@dataclass(frozen=True)
class VirtualIndex:
    value:int
    factor_queries:int=0
    def __post_init__(self):
        if self.value<1:raise ValueError("positive index required")
    @property
    def bits(self):return self.value.bit_length()
    def shift(self,multiplier):
        if multiplier<1:raise ValueError(multiplier)
        return VirtualIndex(self.value*multiplier,self.factor_queries)
    def phase(self,residue,modulus):
        return (residue*self.value)%modulus
    def formal_energy(self):return ("log",self.value)


def mobius_observer(index:VirtualIndex):
    factors=factor_integer(index.value)
    value=0 if any(exponent>1 for _prime,exponent in factors) else (-1)**len(factors)
    return {"value":value,"factors":factors,"factor_queries":index.factor_queries+1}


def virtual_packet(max_bits=256):
    examples=[]
    for bits in (8,32,128,max_bits):
        n=(1<<bits)-1;m=3
        source=VirtualIndex(n);target=source.shift(m)
        examples.append({"input_bits":source.bits,"multiplier_bits":m.bit_length(),
                         "output_bits":target.bits,"factor_queries":target.factor_queries,
                         "phase":target.phase(17,257),"energy":target.formal_energy(),
                         "grade_school_bit_bound":(source.bits+m.bit_length())**2})
    semigroup=[]
    for n in (1,7,97,65537):
        for a,b in ((2,3),(3,5),(6,7)):
            source=VirtualIndex(n)
            semigroup.append(source.shift(a).shift(b)==source.shift(a*b))
    phases=[]
    for n in (1,7,97):
        for m in (2,3,5):
            source=VirtualIndex(n)
            phases.append(source.shift(m).phase(11,60)==source.phase(11*m,60))
    return {
        "representation":"one positive integer in binary; no enumerated cutoff basis",
        "examples":examples,"semigroup_exact":all(semigroup),"phase_covariance":all(phases),
        "energy_law":"log(mn)-log(n)=log(m), retained as a formal multiplicative-log relation",
        "factor_queries_in_core":sum(row["factor_queries"] for row in examples),
        "cost_model":{"shift":"grade-school integer multiplication polynomial in operand bit lengths",
                      "phase":"multiply and reduce modulo Q","storage":"O(log n) bits",
                      "energy":"formal log atom plus multiplication relation"},
        "claims":{"succinct_schema":True,"Cstar_representation":False,"numeric_log_error_bound":False,
                  "integer_factorization":False,"Mobius_without_factoring":False},
    }


def factor_sidecar(limit=48):
    rows=[]
    for n in range(1,limit+1):
        index=VirtualIndex(n);observed=mobius_observer(index)
        rows.append({"n":n,**observed})
    return {"rows":rows,"factor_queries":sum(row["factor_queries"] for row in rows),
            "attached_to_core":False,"observer_optional":True}


def full_panel():
    matrix=matrix_unit_kms();shifts=shift_kms();virtual=virtual_packet();factors=factor_sidecar()
    panel={
        "finite_KMS":{"algebra":"M_12(C) with formal diagonal Hamiltonian H_n=log n",
                      "state":"normalized Gibbs state with weights n^(-beta)",
                      "matrix_units":matrix,"shifts":shifts,
                      "analytic_strip":"entire in finite dimension"},
        "virtual_core":virtual,"factor_observer":factors,
        "separation_theorem":{"shift_phase_energy_factor_queries":virtual["factor_queries_in_core"],
                              "Mobius_sidecar_factor_queries":factors["factor_queries"],
                              "core_survives_without_sidecar":True,
                              "factor_dependent_outputs":["Mobius","prime support","factor-complex topology"]},
        "scope_guards":{"finite_matrix_KMS":True,"Bost_Connes_Cstar_completion":False,
                        "thermodynamic_limit":False,"KMS_phase_transition":False,
                        "zeta_analytic_continuation":False,"prime_asymptotics":False,
                        "polynomial_time_factoring":False},
        "historical_work_replays":0,"automatic_promotions":0,
    }
    panel["digest"]=digest(panel);return panel


__all__=["BETAS","partition","gibbs_matrix_unit","multiply_units","sigma_imaginary",
         "matrix_unit_kms","shift_kms","VirtualIndex","mobius_observer","virtual_packet",
         "factor_sidecar","full_panel"]

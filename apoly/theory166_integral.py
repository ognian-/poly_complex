#!/usr/bin/env python3
"""Integral and modular Young-augmentation kernel theory.

For every exponent flag ``a``, its labelled lifts form one transitive
``G_e``-set ``X_a``.  Over a coefficient ring R the orbit summand is

    0 -> Aug_R(X_a) -> R[X_a] -> R -> 0.

An equivariant section exists exactly when ``|X_a|`` is a unit in R.  The
integral kernel complex nevertheless has torsion-free determinant homology:
this follows from the short exact sequence of free augmented chain complexes,
the Boolean-sphere source, and the closure contraction of a repeated-exponent
target.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from math import prod

from theory163_mobius import (
    boolean_flags, boundary, closure_contraction, exponent_flags, pi_flag,
)
from theory165_equivariant import degree_decomposition, orbit_size
from theory166_common import digest


PATTERNS=((2,),(3,),(4,),(2,2),(3,1),(2,1,1),(3,2),(2,2,1),(1,1,1,1))
PRIMES=(2,3,5,7)


def rank_mod(matrix, prime: int) -> int:
    if not matrix or not matrix[0]:
        return 0
    a=[[int(value)%prime for value in row] for row in matrix]
    rows=len(a); cols=len(a[0]); rank=0
    for col in range(cols):
        pivot=next((r for r in range(rank,rows) if a[r][col]),None)
        if pivot is None:continue
        a[rank],a[pivot]=a[pivot],a[rank]
        inverse=pow(a[rank][col],-1,prime)
        a[rank]=[(value*inverse)%prime for value in a[rank]]
        for r in range(rows):
            if r!=rank and a[r][col]:
                factor=a[r][col]
                a[r]=[(a[r][j]-factor*a[rank][j])%prime for j in range(cols)]
        rank+=1
        if rank==rows:break
    return rank


def orbit_basis(exponents, degree):
    source=tuple(flag for flag in boolean_flags(sum(exponents)) if len(flag)-1==degree)
    fibres=defaultdict(list)
    for flag in source:
        fibres[pi_flag(flag,exponents)].append(flag)
    fibres={target:tuple(sorted(rows)) for target,rows in fibres.items()}
    basis=[]
    for target,rows in sorted(fibres.items()):
        basis.extend((target,row,rows[-1]) for row in rows[:-1])
    return fibres,tuple(basis)


def kernel_boundary_matrix(exponents, degree):
    """Matrix ``K_degree -> K_(degree-1)`` in orbit-difference bases."""
    _upper_fibres,upper=orbit_basis(exponents,degree)
    if degree==0:
        return [],upper,()
    lower_fibres,lower=orbit_basis(exponents,degree-1)
    lower_index={(target,row):i for i,(target,row,_anchor) in enumerate(lower)}
    matrix=[[0 for _ in upper] for _ in lower]
    for j,(_target,row,anchor) in enumerate(upper):
        chain=boundary(Counter({row:1,anchor:-1}))
        fibre_sums=Counter()
        for face,coefficient in chain.items():
            target=pi_flag(face,exponents)
            fibre_sums[target]+=coefficient
            rows=lower_fibres[target]
            if face!=rows[-1]:
                matrix[lower_index[(target,face)]][j]+=coefficient
        if any(fibre_sums.values()):
            raise AssertionError("chain-map kernel was not preserved")
    return matrix,upper,lower


def modular_homology(exponents, prime):
    top=sum(exponents)-2
    dimensions={}
    boundaries={}
    for degree in range(top+1):
        matrix,upper,_lower=kernel_boundary_matrix(exponents,degree)
        dimensions[degree]=len(upper)
        boundaries[degree]=rank_mod(matrix,prime)
    boundaries[top+1]=0
    betti={degree:dimensions[degree]-boundaries[degree]-boundaries[degree+1]
           for degree in range(top+1)}
    return {"prime":prime,"dimensions":dimensions,"boundary_ranks":boundaries,
            "betti":betti,"expected":{degree:int(degree==top and any(e>1 for e in exponents))
                                        for degree in range(top+1)},
            "exact":all(betti[d]==int(d==top and any(e>1 for e in exponents))
                        for d in range(top+1))}


def orbit_splitting(exponents):
    top=sum(exponents)-2
    rows=[]
    for degree in range(top+1):
        flags=tuple(flag for flag in exponent_flags(tuple(exponents)) if len(flag)-1==degree)
        for flag in flags:
            size=orbit_size(flag,tuple(exponents))
            rows.append({
                "degree":degree,"flag":flag,"orbit_size":size,
                "integral_split":size==1,
                "integral_obstruction_group":f"Z/{size}Z" if size>1 else "0",
                "modular_split":{p:size%p!=0 for p in PRIMES},
            })
    return rows


def pattern_packet(exponents):
    exponents=tuple(exponents); repeated=any(e>1 for e in exponents); top=sum(exponents)-2
    orbit_rows=orbit_splitting(exponents)
    modular=[modular_homology(exponents,p) for p in PRIMES]
    closure=closure_contraction(exponents)
    degree_summary=[]
    for degree in range(top+1):
        subset=[row for row in orbit_rows if row["degree"]==degree]
        degree_summary.append({
            "degree":degree,"orbits":len(subset),
            "integrally_split":sum(row["integral_split"] for row in subset),
            "nonsplit":sum(not row["integral_split"] for row in subset),
            "modular_all_split":{p:all(row["modular_split"][p] for row in subset) for p in PRIMES},
        })
    sign={p:("trivial" if p==2 else "product-sign") for p in PRIMES}
    return {
        "exponents":exponents,"top_degree":top,"repeated":repeated,
        "orbit_rows":orbit_rows,"degrees":degree_summary,
        "source_reduced_homology":{"degree":top,"rank":1,"module":"product-sign"},
        "target_contractible":bool(closure.get("contractible")) if repeated else False,
        "kernel_integral_homology":({"degree":top,"rank":1,"torsion":[],"module":"product-sign"}
                                    if repeated else {"degree":top,"rank":0,"torsion":[],"module":"zero"}),
        "modular_homology":modular,"modular_sign":sign,
        "base_change_exact":all(row["exact"] for row in modular),
        "squarefree_kernel_zero":not repeated and all(degree_decomposition(exponents,d)["kernel_dimension"]==0 for d in range(top+1)),
    }


def full_panel():
    packets=[pattern_packet(pattern) for pattern in PATTERNS]
    orbit_rows=[row for packet in packets for row in packet["orbit_rows"]]
    panel={
        "scope":{"coefficient_rings":["Z",*[f"F_{p}" for p in PRIMES]],"patterns":PATTERNS},
        "orbit_extension_theorem":{
            "sequence":"0 -> Aug_R(G/H) -> R[G/H] -> R -> 0",
            "splitting_criterion":"G-equivariantly split iff [G:H] is a unit in R",
            "integral_obstruction":"H^1(G,Aug_Z(G/H)) = Z/[G:H]Z for a transitive finite orbit",
            "proof":"a G-fixed lift is a times the orbit sum and has augmentation a[G:H]",
        },
        "chain_theorem":{
            "sequence":"0 -> K_Z -> C_Z(Boolean proper part) -> C_Z(exponent proper part) -> 0",
            "quotient_free":"degreewise free on exponent flags",
            "source":"integral sphere of degree Omega-2",
            "repeated_target":"contractible by an ascending closure operator",
            "homology":"product-sign Z in degree Omega-2 for repeated exponents; zero if squarefree",
            "torsion_free":True,
            "base_change":"H(K_Z) tensor F_p -> H(K_Fp) is an isomorphism for every p",
        },
        "packets":packets,
        "census":{
            "orbits":len(orbit_rows),
            "integrally_split":sum(row["integral_split"] for row in orbit_rows),
            "integrally_nonsplit":sum(not row["integral_split"] for row in orbit_rows),
            "modular_nonsplit":{p:sum(not row["modular_split"][p] for row in orbit_rows) for p in PRIMES},
        },
        "scope_guards":{
            "integral_semisimplicity":False,"modular_Specht_decomposition_claimed":False,
            "extension_classes_erased":False,"characteristic_two_sign_distinguished":False,
        },
        "historical_work_replays":0,"automatic_promotions":0,
    }
    panel["digest"]=digest(panel)
    return panel


__all__=["PATTERNS","PRIMES","rank_mod","orbit_basis","kernel_boundary_matrix",
         "modular_homology","orbit_splitting","pattern_packet","full_panel"]

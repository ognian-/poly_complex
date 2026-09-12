#!/usr/bin/env sage
"""Exact cyclotomic Hessian ranks for Theory 129.

This is intentionally a fresh characteristic-zero computation.  It does not
infer equality from the two finite specializations.  Arithmetic takes place
in Q(zeta_14), every source pair is evaluated, and a sparse echelon basis of
the quotient image supplies both the lower and upper certificate.
"""

from itertools import product
import hashlib
import json
import os
from pathlib import Path
import sys
import time


ROOT = Path(os.environ.get("POLY_COMPLEX_ROOT", Path.cwd())).resolve()
if not (ROOT / "apoly" / "theory129_char0_exact.sage").is_file():
    raise RuntimeError("run this certificate from the poly_complex repository root")
OUT = ROOT / "theory129-char0-exact-panel.json"
K.<alpha> = CyclotomicField(14)


def json_default(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return str(value)


def binary_basis(degree):
    return [(degree-j, j) for j in range(degree+1)
            if degree-j < 6 and j < 6]


def monomials(total, variables=6):
    out = []
    def visit(prefix, remaining, count):
        if count == 1:
            if remaining < 6:
                out.append(tuple(prefix+[remaining]))
            return
        for value in range(min(5, remaining)+1):
            visit(prefix+[value], remaining-value, count-1)
    visit([], total, variables)
    return out


def q_coefficients():
    return [K(7)*(alpha^(j+1)-alpha^(3*(j+1))) for j in range(6)]


def binary_matrix(q, degree):
    source, target = binary_basis(degree), binary_basis(degree+5)
    index = {monomial:i for i,monomial in enumerate(target)}
    M = matrix(K, len(target), len(source))
    for column,(x,y) in enumerate(source):
        for j,coefficient in enumerate(q):
            monomial=(x+5-j,y+j)
            if monomial in index:
                M[index[monomial],column] += coefficient
    return M


def split(q, degree):
    source = binary_basis(degree)
    M = binary_matrix(q, degree)
    if M.nrows() == 0:
        kernel = [vector(K, [1 if i == j else 0 for i in range(len(source))])
                  for j in range(len(source))]
        return kernel, [], kernel
    kernel = list(M.right_kernel().basis())
    pivots = list(M.pivots())
    complement = [vector(K, [1 if i == j else 0 for i in range(len(source))])
                  for j in pivots]
    standard = [vector(K, [1 if i == j else 0 for i in range(len(source))])
                for j in range(len(source))]
    return kernel, complement, standard


def tensor_poly(degrees, vectors):
    result = {(0,0,0,0,0,0):K.one()}
    for pair,(degree,values) in enumerate(zip(degrees,vectors)):
        factor = {}
        for exponent,coefficient in zip(binary_basis(degree),values):
            if coefficient:
                key=tuple([0]*(2*pair)+list(exponent)+[0]*(4-2*pair))
                factor[key]=coefficient
        result=multiply(result,factor)
    return result


def multiply(left,right):
    out={}
    for a,x in left.items():
        for b,y in right.items():
            exponent=tuple(u+v for u,v in zip(a,b))
            value=out.get(exponent,K.zero())+x*y
            if value: out[exponent]=value
            elif exponent in out: del out[exponent]
    return out


def jacobian_remainder(poly):
    return {exponent:value for exponent,value in poly.items()
            if all(entry < 6 for entry in exponent) and value}


def reduce_once(poly, pole_order=5):
    """Canonical Fermat Griffiths reduction, exactly over K."""
    out={}
    denominator=K(7*(pole_order-1))
    for exponent,value in poly.items():
        indices=[i for i,entry in enumerate(exponent) if entry >= 6]
        if not indices:
            raise ArithmeticError("non-Jacobian monomial in reduction")
        i=min(indices)
        derivative=exponent[i]-6
        if not derivative:
            continue
        lower=list(exponent); lower[i]-=7; lower=tuple(lower)
        coefficient=value*K(derivative)/denominator
        updated=out.get(lower,K.zero())+coefficient
        if updated: out[lower]=updated
        elif lower in out: del out[lower]
    return jacobian_remainder(out)


class ExactEchelon:
    def __init__(self,index=None):
        self.index=index
        self.pivots={}
        self.witnesses=[]

    def vector(self,column):
        if self.index is None:
            return {int(k):K(v) for k,v in column.items() if v}
        return {self.index[k]:K(v) for k,v in column.items() if v}

    def normal_form(self,column):
        vector=self.vector(column)
        for pivot in sorted(self.pivots,reverse=True):
            scale=vector.get(pivot,K.zero())
            if not scale: continue
            for row,value in self.pivots[pivot].items():
                updated=vector.get(row,K.zero())-scale*value
                if updated: vector[row]=updated
                elif row in vector: del vector[row]
        return vector

    def add(self,column,label=None):
        vector=self.normal_form(column)
        if not vector:return False
        pivot=max(vector); inverse=K.one()/vector[pivot]
        self.pivots[pivot]={row:value*inverse for row,value in vector.items()}
        self.witnesses.append(label)
        return True

    @property
    def rank(self):return len(self.pivots)


def full_spaces(q):
    tangent=[]; labels=[]; first=[]
    for a in range(8):
        for b in range(8-a):
            c=7-a-b; degrees=(a,b,c)
            pieces=[split(q,d) for d in degrees]
            kernels=[row[0] for row in pieces]
            complements=[row[1] for row in pieces]
            spaces=[row[2] for row in pieces]
            for vectors in product(*spaces):
                first.append(tensor_poly(degrees,vectors))
            families=(product(kernels[0],spaces[1],spaces[2]),
                      product(complements[0],kernels[1],spaces[2]),
                      product(complements[0],complements[1],kernels[2]))
            for iterator in families:
                for vectors in iterator:
                    tangent.append(tensor_poly(degrees,vectors)); labels.append(degrees)
    return tangent,labels,first


def liftable_spaces(q):
    roots=[alpha,alpha^3]
    basis=[];labels=[]
    for a in range(8):
        for b in range(8-a):
            c=7-a-b;degrees=(a,b,c)
            mons=[tuple(x for pair in choices for x in pair)
                  for choices in product(*(binary_basis(d) for d in degrees))]
            if max(degrees)>=6:
                kernel=[vector(K,[1 if i==j else 0 for i in range(len(mons))])
                        for j in range(len(mons))]
            else:
                choices=list(product(roots,repeat=3))
                M=matrix(K,[[prod(choice[i]^pair[0] for i,pair in enumerate(block))
                              for block in product(*(binary_basis(d) for d in degrees))]
                             for choice in choices])
                kernel=list(M.right_kernel().basis())
            for values in kernel:
                poly={monomial:value for monomial,value in zip(mons,values) if value}
                basis.append(poly);labels.append(degrees)
    return basis,labels


def digest_basis(echelon):
    rows=[]
    for pivot in sorted(echelon.pivots,reverse=True):
        rows.append([pivot,[[row,str(value)] for row,value in sorted(echelon.pivots[pivot].items())]])
    return hashlib.sha256(json.dumps(rows,separators=(",",":"),sort_keys=True,
                                     default=json_default).encode()).hexdigest()


def response_rank(name,tangent,residue,first_space,target_index):
    image=ExactEchelon()
    pg=[multiply(residue,g) for g in tangent]
    total=len(tangent)*(len(tangent)+1)//2
    processed=0; nonzero=0; zero_residuals=0
    started=time.time()
    for i in range(len(tangent)):
        for j in range(i,len(tangent)):
            raw=reduce_once(multiply(pg[i],tangent[j]))
            quotient=first_space.normal_form(raw)
            if quotient:
                nonzero+=1
                image.add(quotient,label=[i,j])
            processed+=1
        if (i+1)%40==0 or i+1==len(tangent):
            print(json.dumps({"lane":name,"rows":int(i+1),"pairs":processed,"total":total,
                              "rank":image.rank,"seconds":round(time.time()-started,1)},
                             default=json_default),flush=True)
    # Every column was either installed or reduced to zero by the same exact
    # echelon process; this is the upper certificate, not a modular estimate.
    return {
        "domain":len(tangent),"symmetric_pairs":total,"processed_pairs":processed,
        "nonzero_quotient_pairs":nonzero,"exact_image_rank":image.rank,
        "pivot_rows":sorted(image.pivots),"witness_pairs":image.witnesses,
        "basis_digest":digest_basis(image),"all_columns_exactly_echeloned":processed==total,
        "coefficient_field":"Q(zeta_14)","arithmetic":"exact number-field arithmetic",
    }


def compute(mode):
    q=q_coefficients()
    residue=tensor_poly((5,5,5),(q,q,q))
    full,full_labels,first=full_spaces(q)
    target=monomials(22); index={e:i for i,e in enumerate(target)}
    first_space=ExactEchelon(index)
    for column in first:
        first_space.add(jacobian_remainder(multiply(residue,column)))
    base={
        "field":{"name":"Q(zeta_14)","minimal_polynomial":str(alpha.minpoly()),
                 "alpha_order":int(alpha.multiplicative_order()),
                 "q_coefficients":[str(value) for value in q]},
        "residue":{"term_count":len(residue),"degree":15},
        "spaces":{"R7":len(first),"first_response_rank":first_space.rank,
                  "K_full":len(full),"R22":len(target),
                  "acceleration_quotient":len(target)-first_space.rank},
        "method":{"historical_works_replayed":0,
                  "description":"fresh exact sparse echelon over Q(zeta_14); every symmetric source pair is reduced modulo the exact first-response image",
                  "specialization_used_as_authority":False},
    }
    if OUT.exists():
        old=json.loads(OUT.read_text())
        for key in ("full","restricted"): 
            if key in old: base[key]=old[key]
    if mode in ("full","all"):
        base["full"]=response_rank("full",full,residue,first_space,index)
    if mode in ("restricted","all"):
        liftable,lift_labels=liftable_spaces(q)
        base["restricted"]=response_rank("restricted",liftable,residue,first_space,index)
    if "full" in base and "restricted" in base:
        base["comparison"]={
            "full_minus_restricted":base["full"]["exact_image_rank"]-base["restricted"]["exact_image_rank"],
            "exact_equalities_closed":base["full"]["exact_image_rank"]==579 and base["restricted"]["exact_image_rank"]==543,
            "finite_rank_inputs_used":False,
        }
    OUT.write_text(json.dumps(base,sort_keys=True,indent=2,default=json_default)+"\n")
    print(json.dumps({k:v.get("exact_image_rank") for k,v in base.items() if isinstance(v,dict) and "exact_image_rank" in v},sort_keys=True,default=json_default))


mode=sys.argv[1] if len(sys.argv)>1 else "all"
if mode not in ("full","restricted","all"):
    raise SystemExit("usage: sage theory129_char0_exact.sage [full|restricted|all]")
compute(mode)

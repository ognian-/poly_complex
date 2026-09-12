#!/usr/bin/env sage
"""Exact selected radical cubic period chart for Theory 130.

This consumes the frozen Theory 129 witness-pair certificate, but performs a
new exact radical and cubic calculation over Q(zeta_14).  It does not replay
the exhaustive parent Hessian enumeration.
"""
from itertools import combinations_with_replacement, product, permutations
import hashlib
import json
import os
from pathlib import Path


ROOT = Path(os.environ.get("POLY_COMPLEX_ROOT", Path.cwd())).resolve()
OUT = ROOT / "theory130-period-exact-panel.json"
PARENT = json.loads((ROOT / "theory129-char0-exact-panel.json").read_text())
K.<alpha> = CyclotomicField(14)


def binary_basis(degree):
    return [(degree-j, j) for j in range(degree+1)
            if degree-j < 6 and j < 6]


def monomials(total, variables=6):
    out=[]
    def visit(prefix, remaining, count):
        if count == 1:
            if remaining < 6: out.append(tuple(prefix+[remaining]))
            return
        for value in range(min(5,remaining)+1):
            visit(prefix+[value],remaining-value,count-1)
    visit([],total,variables)
    return out


def multiply(left,right):
    out={}
    for a,x in left.items():
        for b,y in right.items():
            exponent=tuple(u+v for u,v in zip(a,b))
            value=out.get(exponent,K.zero())+x*y
            if value: out[exponent]=value
            elif exponent in out: del out[exponent]
    return out


def tensor_poly(degrees,vectors):
    out={(0,0,0,0,0,0):K.one()}
    for pair,(degree,values) in enumerate(zip(degrees,vectors)):
        factor={}
        for exponent,coefficient in zip(binary_basis(degree),values):
            if coefficient:
                key=tuple([0]*(2*pair)+list(exponent)+[0]*(4-2*pair))
                factor[key]=coefficient
        out=multiply(out,factor)
    return out


def q_coefficients():
    return [K(7)*(alpha^(j+1)-alpha^(3*(j+1))) for j in range(6)]


def binary_matrix(q,degree):
    source,target=binary_basis(degree),binary_basis(degree+5)
    index={monomial:i for i,monomial in enumerate(target)}
    M=matrix(K,len(target),len(source))
    for column,(x,y) in enumerate(source):
        for j,coefficient in enumerate(q):
            monomial=(x+5-j,y+j)
            if monomial in index:M[index[monomial],column]+=coefficient
    return M


def split(q,degree):
    source=binary_basis(degree);M=binary_matrix(q,degree)
    if M.nrows()==0:
        standard=[vector(K,[1 if i==j else 0 for i in range(len(source))])
                  for j in range(len(source))]
        return standard,[],standard
    kernel=list(M.right_kernel().basis());pivots=list(M.pivots())
    complement=[vector(K,[1 if i==j else 0 for i in range(len(source))])
                for j in pivots]
    standard=[vector(K,[1 if i==j else 0 for i in range(len(source))])
              for j in range(len(source))]
    return kernel,complement,standard


def build_spaces(q):
    tangent=[];labels=[];first=[]
    for a in range(8):
        for b in range(8-a):
            c=7-a-b;degrees=(a,b,c);pieces=[split(q,d) for d in degrees]
            kernels=[row[0] for row in pieces];complements=[row[1] for row in pieces]
            spaces=[row[2] for row in pieces]
            for vectors in product(*spaces):first.append(tensor_poly(degrees,vectors))
            families=(product(kernels[0],spaces[1],spaces[2]),
                      product(complements[0],kernels[1],spaces[2]),
                      product(complements[0],complements[1],kernels[2]))
            for iterator in families:
                for vectors in iterator:
                    tangent.append(tensor_poly(degrees,vectors));labels.append(degrees)
    return tangent,labels,first


def jacobian_remainder(poly):
    return {exponent:value for exponent,value in poly.items()
            if all(entry<6 for entry in exponent) and value}


def reduction_split(poly,pole_order):
    """Return the current-pole remainder and next-pole divergence."""
    remainder=jacobian_remainder(poly); coefficients=[{} for _ in range(6)]
    denominator=K(7*(pole_order-1))
    for exponent,value in poly.items():
        indices=[i for i,entry in enumerate(exponent) if entry>=6]
        if not indices:continue
        i=min(indices); lower=list(exponent); lower[i]-=6; lower=tuple(lower)
        coefficients[i][lower]=coefficients[i].get(lower,K.zero())+value/K(7)
    divergence={}
    for i,part in enumerate(coefficients):
        for exponent,value in part.items():
            if not exponent[i]:continue
            lower=list(exponent);coefficient=value*K(exponent[i])/K(pole_order-1)
            lower[i]-=1;lower=tuple(lower)
            updated=divergence.get(lower,K.zero())+coefficient
            if updated:divergence[lower]=updated
            elif lower in divergence:del divergence[lower]
    return remainder,divergence


class ExactEchelon:
    def __init__(self,index=None,provenance=False):
        self.index=index;self.provenance=provenance
        self.pivots={};self.pivot_combinations={};self.witnesses=[];self.dependencies=[]
    def vector(self,column):
        if self.index is None:return {int(k):K(v) for k,v in column.items() if v}
        return {self.index[k]:K(v) for k,v in column.items() if v}
    def normal_form(self,column):
        value=self.vector(column)
        for pivot in sorted(self.pivots,reverse=True):
            scale=value.get(pivot,K.zero())
            if not scale:continue
            for row,entry in self.pivots[pivot].items():
                updated=value.get(row,K.zero())-scale*entry
                if updated:value[row]=updated
                elif row in value:del value[row]
        return value
    def add(self,column,label=None,source_index=None):
        value=self.vector(column)
        combination={source_index:K.one()} if self.provenance else None
        while value:
            pivot=max(value)
            if pivot not in self.pivots:break
            scale=value[pivot]
            for row,entry in self.pivots[pivot].items():
                updated=value.get(row,K.zero())-scale*entry
                if updated:value[row]=updated
                elif row in value:del value[row]
            if combination is not None:
                for row,entry in self.pivot_combinations[pivot].items():
                    updated=combination.get(row,K.zero())-scale*entry
                    if updated:combination[row]=updated
                    elif row in combination:del combination[row]
        if not value:
            if combination is not None:self.dependencies.append(combination)
            return False
        pivot=max(value);inverse=K.one()/value[pivot]
        self.pivots[pivot]={row:entry*inverse for row,entry in value.items()}
        if combination is not None:
            self.pivot_combinations[pivot]={row:entry*inverse for row,entry in combination.items()}
        self.witnesses.append(label);return True
    @property
    def rank(self):return len(self.pivots)


def linear_combination(polynomials,coefficients):
    out={}
    for index,coefficient in coefficients.items():
        for exponent,value in polynomials[index].items():
            updated=out.get(exponent,K.zero())+coefficient*value
            if updated:out[exponent]=updated
            elif exponent in out:del out[exponent]
    return out


def permute_pairs(poly,permutation):
    out={}
    for exponent,value in poly.items():
        pairs=[exponent[2*i:2*i+2] for i in range(3)]
        target=tuple(x for i in permutation for x in pairs[i])
        out[target]=value
    return out


def digest_vectors(vectors):
    serial="\n".join(
        ";".join(f"{tuple(int(x) for x in row) if isinstance(row,tuple) else int(row)}:{value}"
                 for row,value in sorted(vector.items()))
        for vector in vectors)
    return hashlib.sha256(serial.encode()).hexdigest()


q=q_coefficients();residue=tensor_poly((5,5,5),(q,q,q))
tangent,labels,first=build_spaces(q)
target22=monomials(22);index22={e:i for i,e in enumerate(target22)}
first_space=ExactEchelon(index22)
for deformation in first:
    first_space.add(jacobian_remainder(multiply(residue,deformation)))

# Solve the radical exactly in one (0,1,6) block against every tangent
# direction. Pair permutation then supplies its five conjugate blocks.
representative=(0,1,6)
block_indices=[i for i,label in enumerate(labels) if label==representative]
flattened=[]
for block_index in block_indices:
    row={};pg=multiply(residue,tangent[block_index])
    for j,h in enumerate(tangent):
        raw=multiply(pg,h);rem,div=reduction_split(raw,5)
        if rem:raise ArithmeticError("kernel pair acquired pole-five remainder")
        quotient=first_space.normal_form(jacobian_remainder(div))
        for coordinate,value in quotient.items():row[j*len(target22)+coordinate]=value
    flattened.append(row)
radical_solver=ExactEchelon(provenance=True)
for i,row in enumerate(flattened):radical_solver.add(row,source_index=i)
representative_radical=[linear_combination(
    [tangent[i] for i in block_indices],dependency) for dependency in radical_solver.dependencies]

radical=[];radical_labels=[]
for permutation in permutations(range(3)):
    degree=tuple(representative[i] for i in permutation)
    for polynomial in representative_radical:
        radical.append(permute_pairs(polynomial,permutation));radical_labels.append(degree)

# Rebuild only the certified parent image basis, never the exhaustive pair set.
lower=ExactEchelon(index22)
for deformation in first:lower.add(jacobian_remainder(multiply(residue,deformation)))
witness_pairs=PARENT["full"]["witness_pairs"]
for i,j in witness_pairs:
    raw=multiply(multiply(residue,tangent[i]),tangent[j]);rem,div=reduction_split(raw,5)
    if rem:raise ArithmeticError("parent Hessian witness acquired pole-five remainder")
    lower.add(jacobian_remainder(div),label=[i,j])

target29=monomials(29);index29={e:i for i,e in enumerate(target29)}
cubic=ExactEchelon();cubic_columns=0;pole5_nonzero=0
for i,j,k in combinations_with_replacement(range(len(radical)),3):
    raw=multiply(multiply(multiply(residue,radical[i]),radical[j]),radical[k])
    impossible,stage5=reduction_split(raw,6)
    if impossible:raise ArithmeticError("degree-36 Jacobian socle bound failed")
    pole5,stage4=reduction_split(stage5,5)
    r29={index29[e]:value for e,value in pole5.items()}
    q22=lower.normal_form(jacobian_remainder(stage4))
    column=dict(r29)
    for row,value in q22.items():column[len(target29)+row]=value
    pole5_nonzero+=int(bool(r29));cubic_columns+=1
    cubic.add(column,label=[i,j,k])

# A two-coordinate slice with the first two independent cubic witnesses.
first_witness=cubic.witnesses[0] if cubic.witnesses else None
second_witness=next((w for w in cubic.witnesses[1:] if len(set(w))==2),None)

panel={
  "field":{"name":"Q(zeta_14)","alpha_order":int(14)},
  "spaces":{"full_kernel":int(len(tangent)),"first_rank":int(first_space.rank),
            "lower_first_plus_Hessian_rank":int(lower.rank),"R22":int(len(target22)),"R29":int(len(target29))},
  "exact_radical_chart":{"representative_multidegree":[int(x) for x in representative],
        "representative_source_dimension":int(len(block_indices)),"representative_curried_rank":int(radical_solver.rank),
        "representative_radical_dimension":int(len(representative_radical)),"S3_blocks":int(6),
        "selected_radical_dimension":int(len(radical)),"labels":[[int(y) for y in x] for x in radical_labels],
        "basis_digest":digest_vectors(radical)},
  "cubic_chart":{"source":"Sym3(R_selected_24)","source_columns":int(cubic_columns),
        "target":"R29 plus R22/(first,Hessian)","pole5_nonzero_columns":int(pole5_nonzero),
        "exact_image_rank":int(cubic.rank),"witnesses":cubic.witnesses,
        "witness_count":int(len(cubic.witnesses)),"first_witness":first_witness,
        "two_coordinate_second_witness":second_witness,
        "Taylor_scalar":"-60 before the fixed Griffiths reductions"},
  "method":{"historical_work_replays":int(0),"parent_columns_consumed":int(len(witness_pairs)),
        "parent_exhaustive_pairs_recomputed":int(0),"all_selected_cubic_columns_processed":True,
        "arithmetic":"exact cyclotomic number-field arithmetic"},
}
OUT.write_text(json.dumps(panel,sort_keys=True,indent=2,default=str)+"\n")
print(json.dumps({"radical":int(len(radical)),"lower_rank":int(lower.rank),
                  "cubic_columns":int(cubic_columns),"cubic_rank":int(cubic.rank),
                  "pole5_nonzero":int(pole5_nonzero)},sort_keys=True))

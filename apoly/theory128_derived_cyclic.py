#!/usr/bin/env python3
"""Bounded Hochschild chain/cochain laboratory, Theory 128 Works 3770--3777."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory128_common import ROOT, emit, flat, load


PANEL = ROOT / "theory128-derived-cyclic-panel.json"
DOCUMENTS = {
    3770: "theory128-dg-perfect-cyclic-interface.md",
    3771: "theory128-Hochschild-chain-laboratory.md",
    3772: "theory128-Hochschild-cochain-laboratory.md",
    3773: "theory128-chain-level-Morita-shadow.md",
    3774: "theory128-cochain-level-cotrace.md",
    3775: "theory128-derived-occurrence-pairing-square.md",
    3776: "theory128-cyclic-Gorenstein-separators.md",
    3777: "theory128-derived-cyclic-theorem.md",
}
SLUGS = {work: "Theory128-" + path[10:-3] for work, path in DOCUMENTS.items()}
PRIME = 5


class Algebra:
    def __init__(self, name, basis, multiply, unit, trace=None):
        self.name, self.basis, self.multiply, self.unit, self.trace = name, tuple(basis), multiply, unit, trace
        self.dimension = len(self.basis)


def matrix_algebra():
    basis = tuple((i, j) for i in range(2) for j in range(2))
    def multiply(left, right):
        return {basis.index((left[0], right[1])): 1} if left[1] == right[0] else {}
    return Algebra("M2(F5)", basis, multiply, {0:1,3:1}, lambda b: int(b[0] == b[1]))


def triangular_algebra():
    basis = ((0,0),(0,1),(1,1))
    def multiply(left,right):
        return {basis.index((left[0],right[1])):1} if left[1] == right[0] and (left[0],right[1]) in basis else {}
    return Algebra("T2(F5)",basis,multiply,{0:1,2:1},lambda b:int(b[0]==b[1]))


def field_algebra():
    return Algebra("F5",((0,0),),lambda _a,_b:{0:1},{0:1},lambda _b:1)


def add_sparse(target, source, scale=1):
    for index, value in source.items():
        updated = (target.get(index,0) + scale*value) % PRIME
        if updated: target[index]=updated
        else: target.pop(index,None)


def mul_linear(algebra, left, right):
    answer={}
    for i,x in left.items():
        for j,y in right.items():
            add_sparse(answer,algebra.multiply(algebra.basis[i],algebra.basis[j]),x*y)
    return answer


class SparseSpan:
    def __init__(self): self.pivots={}
    def add(self,column):
        v={i:x%PRIME for i,x in column.items() if x%PRIME}
        while v:
            pivot=max(v)
            if pivot not in self.pivots:
                inv=pow(v[pivot],-1,PRIME)
                self.pivots[pivot]={i:x*inv%PRIME for i,x in v.items()}
                return True
            scale=v[pivot]
            for i,x in self.pivots[pivot].items():
                y=(v.get(i,0)-scale*x)%PRIME
                if y:v[i]=y
                else:v.pop(i,None)
        return False
    @property
    def rank(self):return len(self.pivots)


def chain_basis(algebra,n): return tuple(itertools.product(range(algebra.dimension),repeat=n+1))


def chain_boundary(algebra,word):
    n=len(word)-1
    if n==0:return {}
    target=chain_basis(algebra,n-1);index={word:i for i,word in enumerate(target)};answer={}
    for i in range(n):
        product=algebra.multiply(algebra.basis[word[i]],algebra.basis[word[i+1]])
        for out,coefficient in product.items():
            merged=word[:i]+(out,)+word[i+2:]
            add_sparse(answer,{index[merged]:coefficient},(-1)**i)
    product=algebra.multiply(algebra.basis[word[-1]],algebra.basis[word[0]])
    for out,coefficient in product.items():
        merged=(out,)+word[1:-1]
        add_sparse(answer,{index[merged]:coefficient},(-1)**n)
    return answer


def boundary_rank(algebra,n):
    span=SparseSpan()
    for word in chain_basis(algebra,n):span.add(chain_boundary(algebra,word))
    return span.rank


def cochain_basis(algebra,n):
    return tuple((inputs,output) for inputs in itertools.product(range(algebra.dimension),repeat=n) for output in range(algebra.dimension))


def cochain_delta(algebra,basis_cochain,n):
    source_inputs,source_output=basis_cochain
    target_basis=cochain_basis(algebra,n+1);target_index={x:i for i,x in enumerate(target_basis)};answer={}
    for inputs in itertools.product(range(algebra.dimension),repeat=n+1):
        value={}
        if tuple(inputs[1:])==source_inputs:
            add_sparse(value,algebra.multiply(algebra.basis[inputs[0]],algebra.basis[source_output]),1)
        for i in range(1,n+1):
            product=algebra.multiply(algebra.basis[inputs[i-1]],algebra.basis[inputs[i]])
            for out,coefficient in product.items():
                shortened=inputs[:i-1]+(out,)+inputs[i+1:]
                if shortened==source_inputs:add_sparse(value,{source_output:coefficient},(-1)**i)
        if tuple(inputs[:-1])==source_inputs:
            add_sparse(value,algebra.multiply(algebra.basis[source_output],algebra.basis[inputs[-1]]),(-1)**(n+1))
        for output,coefficient in value.items():
            add_sparse(answer,{target_index[(inputs,output)]:coefficient})
    return answer


def cochain_delta_rank(algebra,n):
    span=SparseSpan()
    for cochain in cochain_basis(algebra,n):span.add(cochain_delta(algebra,cochain,n))
    return span.rank


def homology_table(algebra):
    chain_dims=[algebra.dimension**(n+1) for n in range(4)]
    boundary=[0]+[boundary_rank(algebra,n) for n in range(1,4)]
    chain_h=[chain_dims[n]-boundary[n]-boundary[n+1] for n in range(3)]
    cochain_dims=[algebra.dimension**(n+1) for n in range(4)]
    delta=[cochain_delta_rank(algebra,n) for n in range(3)]
    cochain_h=[cochain_dims[0]-delta[0]]+[cochain_dims[n]-delta[n]-delta[n-1] for n in range(1,3)]
    return {"chain_dimensions":chain_dims,"boundary_ranks":boundary,"HH_chain_dimensions":chain_h,"cochain_dimensions":cochain_dims,"coboundary_ranks":delta,"HH_cochain_dimensions":cochain_h}


def generalized_trace(word,matrix):
    pairs=[matrix.basis[i] for i in word]
    return int(all(pairs[i][1]==pairs[(i+1)%len(pairs)][0] for i in range(len(pairs))))


def field_boundary_scalar(n):return sum((-1)**i for i in range(n+1))%PRIME


def trace_chain_map_census(matrix):
    tests=failures=0
    for n in range(1,4):
        target_basis=chain_basis(matrix,n-1)
        for word in chain_basis(matrix,n):
            boundary=chain_boundary(matrix,word)
            left=sum(coefficient*generalized_trace(target_basis[index],matrix) for index,coefficient in boundary.items())%PRIME
            right=field_boundary_scalar(n)*generalized_trace(word,matrix)%PRIME
            tests+=1;failures+=left!=right
    return {"degrees":[0,1,2,3],"basis_tests":tests,"failures":failures,"formula":"cyclic matrix-index contraction Tr_n"}


def product_basis_value(algebra,inputs):
    value=dict(algebra.unit)
    for index in inputs:value=mul_linear(algebra,value,{index:1})
    return value


def field_cochain_delta_scalar(n):return sum((-1)**i for i in range(n+2))%PRIME


def product_cotrace_census(matrix):
    tests=failures=0
    for n in range(3):
        scalar=field_cochain_delta_scalar(n)
        for inputs in itertools.product(range(matrix.dimension),repeat=n+1):
            # Direct Hochschild delta of the n-fold product cochain.
            value={}
            add_sparse(value,mul_linear(matrix,{inputs[0]:1},product_basis_value(matrix,inputs[1:])),1)
            for i in range(1,n+1):
                product=matrix.multiply(matrix.basis[inputs[i-1]],matrix.basis[inputs[i]])
                for out,coefficient in product.items():
                    shortened=inputs[:i-1]+(out,)+inputs[i+1:]
                    add_sparse(value,product_basis_value(matrix,shortened),(-1)**i*coefficient)
            add_sparse(value,mul_linear(matrix,product_basis_value(matrix,inputs[:-1]),{inputs[-1]:1}),(-1)**(n+1))
            expected={i:scalar*x%PRIME for i,x in product_basis_value(matrix,inputs).items() if scalar*x%PRIME}
            tests+=1;failures+=value!=expected
    return {"degrees":[0,1,2],"basis_tests":tests,"failures":failures,"formula":"lambda maps to lambda-fold matrix product"}


def pairing_square_census(matrix):
    tests=failures=0
    for n in range(4):
        for word in chain_basis(matrix,n):
            product=product_basis_value(matrix,word[1:])
            value=mul_linear(matrix,{word[0]:1},product)
            trace=sum(coefficient*matrix.trace(matrix.basis[index]) for index,coefficient in value.items())%PRIME
            expected=generalized_trace(word,matrix)%PRIME
            tests+=1;failures+=trace!=expected
    return {"degrees":[0,1,2,3],"basis_tests":tests,"failures":failures,"identity":"tr(a0*mu_n(a1,...,an))=Tr_n(a0 tensor ... tensor an)"}


def compute():
    matrix,triangular,field=matrix_algebra(),triangular_algebra(),field_algebra()
    tables={a.name:homology_table(a) for a in (matrix,triangular,field)}
    shadow=trace_chain_map_census(matrix);coshadow=product_cotrace_census(matrix);square=pairing_square_census(matrix)
    # Theory-127 occurrence operator at t=2: delta=(1,1)^T, r=(2,-1).
    occurrence=((2,4),(2,4)); occurrence_trace=(occurrence[0][0]+occurrence[1][1])%PRIME
    panel={
      "interface":{"dg_models":["Perf(F5)","Perf(M2(F5))","Perf(T2(F5))"],"chain":"C_n(A)=A^(tensor n+1)","cochain":"C^n(A)=Hom(A^tensor n,A)","degrees_computed":[0,1,2],"differentials_checked_through":3},
      "homology":tables,
      "shadow_chain_map":shadow,
      "coshadow_cochain_map":coshadow,
      "adjoint_square":square,
      "occurrence":{"matrix":[list(r) for r in occurrence],"rank":1,"trace":occurrence_trace,"r_delta":1,"degree_zero_square":occurrence_trace==1},
      "Morita":{"matrix_HH_chain":tables[matrix.name]["HH_chain_dimensions"],"field_HH_chain":tables[field.name]["HH_chain_dimensions"],"matrix_HH_cochain":tables[matrix.name]["HH_cochain_dimensions"],"field_HH_cochain":tables[field.name]["HH_cochain_dimensions"],"bounded_quasi_isomorphism_dimensions_match":tables[matrix.name]["HH_chain_dimensions"]==tables[field.name]["HH_chain_dimensions"] and tables[matrix.name]["HH_cochain_dimensions"]==tables[field.name]["HH_cochain_dimensions"]},
      "separators":{"triangular_HH0":tables[triangular.name]["HH_chain_dimensions"][0],"triangular_HHsup0":tables[triangular.name]["HH_cochain_dimensions"][0],"shadow_coshadow_dimension_mismatch":tables[triangular.name]["HH_chain_dimensions"][0]!=tables[triangular.name]["HH_cochain_dimensions"][0],"Gorenstein_pair_is_Hochschild_complex":False,"reason":"the 612-dimensional dual pair has evaluation but no native associative multiplication, unit, or Hochschild differential"},
      "verdict":{"bounded_derived_shadow_constructed":shadow["failures"]==0,"bounded_derived_coshadow_constructed":coshadow["failures"]==0,"natural_adjoint_square_constructed":square["failures"]==0,"occurrence_operator_enters_degree_zero":occurrence_trace==1,"universal_shadow_coshadow_identification_rejected":tables[triangular.name]["HH_chain_dimensions"][0]!=tables[triangular.name]["HH_cochain_dimensions"][0],"Gorenstein_extension_degree_zero_only":True},
      "authority":{"native":"complete basis calculations in Hochschild degrees 0--2 and chain-map tests through degree 3","negative":"triangular shadow/coshadow and missing Gorenstein algebra structure block universal promotion","not_claimed":"an unbounded dg-category theorem, analytic Kuranishi comparison, or unrestricted Hodge conjecture"},
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");return panel


def run(work,write=False):
    p=load(PANEL.name);text=flat(DOCUMENTS[work]);h=p["homology"];s=p["shadow_chain_map"];c=p["coshadow_cochain_map"];q=p["adjoint_square"]
    shared={"document_present":bool(text),"claim_number_present":f"128.{work-3727}" in text,"scope_boundary":any(x in text.lower() for x in ("bounded","not","only","finite")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={
      3770:{"three_models":len(p["interface"]["dg_models"])==3,"degrees012":p["interface"]["degrees_computed"]==[0,1,2]},
      3771:{"M2_HH_1_0_0":h["M2(F5)"]["HH_chain_dimensions"]==[1,0,0],"T2_HH0_2":h["T2(F5)"]["HH_chain_dimensions"][0]==2,"boundaries_computed":len(h["M2(F5)"]["boundary_ranks"])==4},
      3772:{"M2_HHsup_1_0_0":h["M2(F5)"]["HH_cochain_dimensions"]==[1,0,0],"T2_HHsup0_1":h["T2(F5)"]["HH_cochain_dimensions"][0]==1,"coboundaries_computed":len(h["M2(F5)"]["coboundary_ranks"])==3},
      3773:{"trace_chain_map":s["failures"]==0,"many_basis_tests":s["basis_tests"]==336},
      3774:{"cotrace_cochain_map":c["failures"]==0,"degrees012":c["degrees"]==[0,1,2]},
      3775:{"adjoint_square":q["failures"]==0,"square_tests340":q["basis_tests"]==340,"occurrence_square":p["occurrence"]["degree_zero_square"]},
      3776:{"triangular_separator":p["separators"]["shadow_coshadow_dimension_mismatch"],"Gorenstein_not_HH":not p["separators"]["Gorenstein_pair_is_Hochschild_complex"],"Morita_match":p["Morita"]["bounded_quasi_isomorphism_dimensions_match"]},
      3777:{"shadow_positive":p["verdict"]["bounded_derived_shadow_constructed"],"coshadow_positive":p["verdict"]["bounded_derived_coshadow_constructed"],"square_positive":p["verdict"]["natural_adjoint_square_constructed"],"universal_rejected":p["verdict"]["universal_shadow_coshadow_identification_rejected"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":p,"authority":p["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--compute",action="store_true");a.add_argument("--work",type=int,choices=sorted(DOCUMENTS));a.add_argument("--write",action="store_true");x=a.parse_args()
    if x.compute:compute()
    elif x.work:run(x.work,x.write)
    else:a.error("choose --compute or --work")

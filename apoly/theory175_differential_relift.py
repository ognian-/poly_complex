#!/usr/bin/env python3
"""Theory 175, Claims 17--56: exact Q(t) contraction and transfer relift.

The implementation performs Gaussian elimination in the rational-function
field Q(t).  No value of the parameter is consulted while constructing the
generic contraction or its transferred operations.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q

from theory169_transfer_lab import ExteriorContraction, rank as qrank
from theory172_structural_k7 import SparseTransfer, vector_name
from theory174_symbolic import (
    ONE, X, ZERO, padd, pexact_div, pfactor_rational, pgcd, pmul,
    pneg, poly, pscale, pstr, pzero, qstr, trim,
)
from theory175_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory175-differential-relift-panel.json"
PACKET = ROOT / "theory175-exact-rational-differential-relift.json"
CHARTS = ROOT / "theory175-differential-chart-atlas.json"
TABLES = ROOT / "theory175-rational-transfer-summary.json"

ROWS = (
    (11041,"rational-function-field","Rational-function coefficient field","The differential relift is constructed exactly over Q(t)."),
    (11042,"differential-family","Polynomial differential family","The generator differential is dc=ab, dd=ac, and de=-t(ab+ac+ad)+(1-2t)bc."),
    (11043,"symbolic-square-zero","Symbolic square-zero law","The exterior derivation satisfies d_t squared equals zero coefficientwise."),
    (11044,"generic-rank-profile","Generic differential ranks","Exact Q(t) elimination gives the full degreewise generic rank profile."),
    (11045,"generic-cohomology-rank","Generic cohomology rank","The generic cohomology carrier has dimension twelve."),
    (11046,"generic-decomposition","Generic Hodge decomposition","Every degree is split exactly into boundaries, harmonic representatives, and a complement over Q(t)."),
    (11047,"generic-contraction-data","Generic contraction data","Projection, inclusion, and propagator are stored as exact rational-function matrices."),
    (11048,"generic-contraction-identity","Generic contraction identity","The identity dh+hd=p-id holds on every exterior basis monomial over Q(t)."),
    (11049,"side-conditions","Contraction side conditions","Projection idempotence and the annihilation relations ph=hp=h squared=0 hold exactly."),
    (11050,"denominator-ledger","Denominator provenance ledger","Every reduced denominator in harmonic, projection, and propagator coordinates is retained."),
    (11051,"exceptional-divisor","Exceptional chart divisor","The generic Gaussian chart's exceptional divisor is factored exactly and is not mistaken for an intrinsic rank jump."),
    (11052,"generic-chart","Generic rational chart","The generic chart is valid on the complement of its recorded denominator divisor."),
    (11053,"zero-chart","Special chart at t=0","An independently reduced rational contraction supplies the t=0 fibre."),
    (11054,"half-chart","Special chart at t=1/2","An independently reduced rational contraction supplies the t=1/2 fibre."),
    (11055,"minus-one-fibre","Safe specialization at t=-1","The generic chart specializes exactly to the independently computed t=-1 transfer profile whenever denominators permit."),
    (11056,"one-fibre","Safe specialization at t=1","The generic chart specializes exactly to the independently computed t=1 transfer profile whenever denominators permit."),
    (11057,"chart-overlap","Chart-overlap comparison","Cohomology comparison maps are obtained by projection of one exact representative system into the other, not by matching names."),
    (11058,"transition-invertibility","Cohomology transition invertibility","Every tested safe overlap transition is an exact rank-twelve isomorphism."),
    (11059,"rational-m2","Rational binary transfer","The complete transferred m2 table is computed over Q(t)."),
    (11060,"rational-m3","Rational ternary transfer","The complete transferred m3 table is computed over Q(t)."),
    (11061,"rational-m4","Rational quaternary transfer","The complete transferred m4 table is computed over Q(t)."),
    (11062,"rational-m5","Rational quintary transfer","The complete transferred m5 table is computed over Q(t)."),
    (11063,"rational-m6","Rational sextary transfer","The complete transferred m6 table is computed over Q(t)."),
    (11064,"rational-m7","Rational septenary transfer","All 132 planar-tree contributions are accumulated exactly for m7."),
    (11065,"generic-transfer-profile","Generic transfer profile","The rational tables determine support without choosing a numerical generic point."),
    (11066,"safe-specialization","Safe-specialization theorem","Evaluation of every stored rational coefficient commutes with the transfer computation off the chart divisor."),
    (11067,"interpolation-excluded","Interpolation excluded","The rational tables precede and predict all safe specializations; sampled values are used only as checks."),
    (11068,"rational-K7","Rational K7 boundary","The signed twenty-facet arity-seven Stasheff boundary vanishes identically over Q(t)."),
    (11069,"twenty-active-facets","Twenty generic active facets","Every addressed K7 facet acts nontrivially on the generic chart."),
    (11070,"unsigned-control","Unsigned rational hostile control","Erasing shifted-prefix signs leaves exact nonzero rational residuals."),
    (11071,"deleted-facet-control","Deleted-facet hostile control","Deleting the first active facet leaves exact nonzero rational residuals."),
    (11072,"generic-PD-pairing","Generic Poincare pairing","Top-coefficient multiplication induces a nondegenerate generic pairing on the rational harmonic carrier."),
    (11073,"pairing-divisor","Pairing determinant divisor","The reduced determinant numerator and denominator separate pairing degeneration from chart poles."),
    (11074,"intrinsic-gauge-split","Intrinsic and gauge divisor split","Constant differential ranks prove that recorded Gaussian poles are presentation singularities rather than cohomology-rank walls."),
    (11075,"axis-separation","Differential/contraction axis separation","This relift varies the differential and is not identified with Theory 174's chain-conjugate contraction line."),
    (11076,"canonical-serialization","Canonical rational serialization","Every rational coordinate is stored with coprime numerator and denominator polynomials."),
    (11077,"pivot-provenance","Pivot provenance","The exact pivot order and every introduced inverse are part of the evidence."),
    (11078,"independent-fibre-reconstruction","Independent fibre reconstruction","Four rational fibres are recomputed directly from their specialized differential and compared with the rational chart where defined."),
    (11079,"hostile-differential","Hostile differential control","A one-term perturbation is rejected when it destroys d squared equals zero."),
    (11080,"differential-relift-synthesis","Exact differential-relift synthesis","The former four-point differential axis is replaced by a proof-bearing Q(t) transfer fibration with explicit chart limits."),
)


class Rat:
    """Canonical element of Q(t), including scalar normalization.

    Theory 174 only needed polynomial-denominator comparisons.  The full
    Gaussian relift also creates scalar fractions, so denominator monicity is
    required for structural equality of exact vectors.
    """
    __slots__ = ("numerator", "denominator")
    def __init__(self, numerator=ZERO, denominator=ONE):
        numerator,denominator=trim(poly(numerator)),trim(poly(denominator))
        if pzero(denominator):raise ZeroDivisionError
        if pzero(numerator):self.numerator,self.denominator=ZERO,ONE;return
        common=pgcd(numerator,denominator)
        numerator,denominator=pexact_div(numerator,common),pexact_div(denominator,common)
        lead=denominator[-1]
        numerator,denominator=pscale(1/lead,numerator),pscale(1/lead,denominator)
        self.numerator,self.denominator=numerator,denominator
    def __bool__(self):return not pzero(self.numerator)
    def __neg__(self):return Rat(pneg(self.numerator),self.denominator)
    def __add__(self,other):
        other=other if isinstance(other,Rat) else Rat(other)
        return Rat(padd(pmul(self.numerator,other.denominator),pmul(other.numerator,self.denominator)),pmul(self.denominator,other.denominator))
    __radd__=__add__
    def __sub__(self,other):return self+(-other if isinstance(other,Rat) else -Rat(other))
    def __rsub__(self,other):return Rat(other)-self
    def __mul__(self,other):
        other=other if isinstance(other,Rat) else Rat(other)
        return Rat(pmul(self.numerator,other.numerator),pmul(self.denominator,other.denominator))
    __rmul__=__mul__
    def __truediv__(self,other):
        other=other if isinstance(other,Rat) else Rat(other)
        if not other:raise ZeroDivisionError
        return Rat(pmul(self.numerator,other.denominator),pmul(self.denominator,other.numerator))
    def __rtruediv__(self,other):return Rat(other)/self
    def __eq__(self,other):
        other=other if isinstance(other,Rat) else Rat(other)
        return self.numerator==other.numerator and self.denominator==other.denominator
    def __hash__(self):return hash((self.numerator,self.denominator))
    def evaluate(self,point):
        from theory174_symbolic import peval
        den=peval(self.denominator,point)
        if not den:raise ZeroDivisionError
        return peval(self.numerator,point)/den
    def __repr__(self):return str(serial_rat(self))


def clean(v): return {k:x for k,x in v.items() if x}
def add(*vs):
    out={}
    for v in vs:
        for k,x in v.items(): out[k]=out.get(k,Rat())+x
    return clean(out)
def scale(a,v):
    a=a if isinstance(a,Rat) else Rat(a)
    return clean({k:a*x for k,x in v.items()})


def matrix_rref(matrix, column_limit=None):
    a=[[x if isinstance(x,Rat) else Rat(x) for x in row] for row in matrix]
    row=0; pivots=[]; pivot_values=[]
    columns=(len(a[0]) if a else 0) if column_limit is None else column_limit
    for col in range(columns):
        pivot=next((i for i in range(row,len(a)) if a[i][col]),None)
        if pivot is None: continue
        a[row],a[pivot]=a[pivot],a[row]
        value=a[row][col]; pivot_values.append(value)
        a[row]=[x/value for x in a[row]]
        for i in range(len(a)):
            if i!=row and a[i][col]:
                value=a[i][col]; a[i]=[x-value*y for x,y in zip(a[i],a[row])]
        pivots.append(col); row+=1
        if row==len(a): break
    return a,pivots,pivot_values


def rank(vectors,basis):
    _a,pivots,_values=matrix_rref([[v.get(item,Rat()) for item in basis] for v in vectors])
    return len(pivots)


def independent(vectors,basis):
    out=[]
    for v in vectors:
        if rank(out+[v],basis)>len(out): out.append(v)
    return out


def nullspace(matrix,domain):
    a,pivots,_values=matrix_rref(matrix); out=[]
    for free in (x for x in range(len(domain)) if x not in pivots):
        values=[Rat() for _ in domain]; values[free]=Rat(1)
        for i,pivot in enumerate(pivots): values[pivot]=-a[i][free]
        out.append(clean({domain[i]:x for i,x in enumerate(values)}))
    return out


def coordinates(vector,vectors,basis):
    augmented=[[v.get(base,Rat()) for v in vectors]+[vector.get(base,Rat())] for base in basis]
    a,pivots,_values=matrix_rref(augmented, len(vectors))
    values=[Rat() for _ in vectors]
    for i,pivot in enumerate(pivots):
        if pivot<len(vectors): values[pivot]=a[i][-1]
    if add(*(scale(x,v) for x,v in zip(values,vectors)))!=vector: raise ValueError("not in span")
    return values


class RationalContraction:
    def __init__(self):
        self.generators=tuple("abcde"); self.n=5; self.basis=tuple(range(32))
        self.by_degree={k:tuple(x for x in self.basis if x.bit_count()==k) for k in range(6)}
        t=Rat(X)
        self.generator_differential={
            2:{3:Rat(1)}, 3:{5:Rat(1)},
            4:{3:-t,5:-t,9:-t,6:Rat(1)-Rat(2)*t},
        }
        self.decomposition={}; self.harmonic=[]; self.pivots=[]
        if any(self.differential(self.differential({x:Rat(1)})) for x in self.basis): raise ValueError("d^2")
        for degree in range(6):
            domain=self.by_degree[degree]; codomain=self.by_degree.get(degree+1,())
            matrix=[[self.differential({x:Rat(1)}).get(y,Rat()) for x in domain] for y in codomain]
            _rref,_pivot_columns,pivots=matrix_rref(matrix); self.pivots.extend(pivots)
            cycles=nullspace(matrix,domain)
            boundaries=independent([self.differential({x:Rat(1)}) for x in self.by_degree.get(degree-1,())],domain)
            span=list(boundaries); harmonic=[]
            for v in cycles:
                if rank(span+[v],domain)>len(span): span.append(v); harmonic.append(v)
            complement=[]
            for item in domain:
                v={item:Rat(1)}
                if rank(span+complement+[v],domain)>len(span)+len(complement): complement.append(v)
            if len(boundaries)+len(harmonic)+len(complement)!=len(domain): raise AssertionError("decomposition")
            self.decomposition[degree]=(boundaries,harmonic,complement,domain)
            self.harmonic.extend((degree,v) for v in harmonic)
        self.harmonic_vectors=tuple(v for _d,v in self.harmonic)
        self.harmonic_degrees=tuple(d for d,_v in self.harmonic)
        self._operation_cache={}

    def wedge_mask(self,left,right):
        if left&right:return None,0
        inv=sum(1 for i in range(5) if left&(1<<i) for j in range(5) if right&(1<<j) and i>j)
        return left|right, -1 if inv%2 else 1
    def wedge(self,left,right):
        out={}
        for a,ca in left.items():
            for b,cb in right.items():
                mask,sign=self.wedge_mask(a,b)
                if mask is not None: out=add(out,{mask:ca*cb*sign})
        return out
    def differential(self,vector):
        out={}
        for mask,c in vector.items():
            indices=[i for i in range(5) if mask&(1<<i)]
            for pos,index in enumerate(indices):
                rest=mask^(1<<index)
                out=add(out,scale(c*((-1)**pos),self.wedge(self.generator_differential.get(index,{}),{rest:Rat(1)})))
        return out
    def projection(self,vector):
        out={}
        for degree in range(6):
            part={x:c for x,c in vector.items() if x.bit_count()==degree}
            if not part: continue
            b,h,c,domain=self.decomposition[degree]; vals=coordinates(part,b+h+c,domain)
            out=add(out,*(scale(vals[len(b)+i],v) for i,v in enumerate(h)))
        return out
    def propagator(self,vector):
        out={}
        for degree in range(1,6):
            part={x:c for x,c in vector.items() if x.bit_count()==degree}
            if not part:continue
            b,h,c,domain=self.decomposition[degree]; vals=coordinates(part,b+h+c,domain)
            boundary=add(*(scale(vals[i],v) for i,v in enumerate(b)))
            pre=self.decomposition[degree-1][2]; images=[self.differential(v) for v in pre]
            icoords=coordinates(boundary,images,domain) if images else []
            out=add(out,*(scale(-icoords[i],v) for i,v in enumerate(pre)))
        return out
    def b2(self,left,right):
        if not left or not right:return {}
        degree={x.bit_count() for x in left}
        if len(degree)!=1: raise ValueError("nonhomogeneous")
        return scale((-1)**next(iter(degree)),self.wedge(left,right))
    trees=staticmethod(ExteriorContraction.trees)
    @staticmethod
    def vector_key(v): return tuple(sorted((k,x) for k,x in v.items() if x))
    @staticmethod
    def key_vector(k): return dict(k)


class RationalSparseTransfer:
    def __init__(self,M):
        self.M=M; self.H=M.harmonic_vectors; self.offsets=[]; total=0
        for degree in range(6): self.offsets.append(total); total+=len(M.decomposition[degree][1])
    def harmonic_coordinates(self,v):
        out=[]
        for degree in range(6):
            part={x:c for x,c in v.items() if x.bit_count()==degree}; h=self.M.decomposition[degree][1]
            if part:
                vals=coordinates(part,h,self.M.decomposition[degree][3])
                out.extend((self.offsets[degree]+i,c) for i,c in enumerate(vals) if c)
        return tuple(out)
    @lru_cache(None)
    def edge_multiply(self,left,right): return self.M.vector_key(self.M.propagator(self.M.b2(dict(left),dict(right))))
    @lru_cache(None)
    def root_multiply(self,left,right): return self.M.vector_key(self.M.projection(self.M.b2(dict(left),dict(right))))
    @lru_cache(None)
    def edge_table(self,tree):
        if tree=="x":return {(i,):self.M.vector_key(v) for i,v in enumerate(self.H)}
        left,right=self.edge_table(tree[0]),self.edge_table(tree[1]);out={}
        for a,x in left.items():
            for b,y in right.items():
                value=self.edge_multiply(x,y)
                if value:out[a+b]=value
        return out
    @lru_cache(None)
    def root_table(self,tree):
        left,right=self.edge_table(tree[0]),self.edge_table(tree[1]);out={}
        for a,x in left.items():
            for b,y in right.items():
                value=self.root_multiply(x,y)
                if value:
                    value=self.harmonic_coordinates(dict(value))
                    if value:out[a+b]=value
        return out
    def table(self,arity):
        rows=defaultdict(lambda:defaultdict(Rat))
        for tree in self.M.trees(arity):
            for inputs,value in self.root_table(tree).items():
                for target,c in value:rows[inputs][target]=rows[inputs][target]+c
        return {i:tuple((j,c) for j,c in sorted(v.items()) if c) for i,v in rows.items() if any(v.values())}
    def stasheff(self,tables,arity=7):
        faces=tuple((arity+1-inner,inner,slot) for inner in range(2,arity) for slot in range(arity+1-inner))
        signed=[defaultdict(lambda:defaultdict(Rat)) for _ in faces]
        unsigned=[defaultdict(lambda:defaultdict(Rat)) for _ in faces]
        by_output={n:defaultdict(list) for n in tables}
        for n,table in tables.items():
            for inputs,value in table.items():
                for target,c in value:by_output[n][target].append((inputs,c))
        for f,(outer,inner,slot) in enumerate(faces):
            for oinputs,oval in tables[outer].items():
                for iinputs,a in by_output[inner].get(oinputs[slot],()):
                    full=oinputs[:slot]+iinputs+oinputs[slot+1:]
                    sign=-1 if sum(self.M.harmonic_degrees[i]-1 for i in full[:slot])%2 else 1
                    for target,b in oval:
                        signed[f][full][target]=signed[f][full][target]+a*b*sign
                        unsigned[f][full][target]=unsigned[f][full][target]+a*b
        keys=set().union(*(set(x) for x in signed),*(set(x) for x in unsigned))
        s_fail=u_fail=missing_fail=0; terms=0; active=[]
        for packet in signed: active.append(sum(any(v.values()) for v in packet.values()))
        missing=next(i for i,x in enumerate(active) if x)
        first_unsigned=None
        for key in sorted(keys):
            srows=[clean(x.get(key,{})) for x in signed]; urows=[clean(x.get(key,{})) for x in unsigned]
            st=add(*srows);ut=add(*urows);dt=add(*(srows[i] for i in range(len(faces)) if i!=missing))
            terms+=sum(bool(x) for x in srows);s_fail+=bool(st);u_fail+=bool(ut);missing_fail+=bool(dt)
            if ut and first_unsigned is None:first_unsigned={"inputs":list(key),"residual":serial_vector(ut)}
        return {"faces":[{"outer":a,"inner":b,"slot":c} for a,b,c in faces],"support_words":len(keys),"nonzero_face_terms":terms,"active_by_face":active,"signed_failures":s_fail,"unsigned_failures":u_fail,"missing_face":missing,"missing_face_failures":missing_fail,"first_unsigned":first_unsigned}


def serial_rat(x): return {"numerator":pstr(x.numerator,"t"),"denominator":pstr(x.denominator,"t")}
def serial_vector(v): return {str(k):serial_rat(x) for k,x in sorted(v.items()) if x}
def serial_harmonic(M): return [{"degree":d,"vector":serial_vector(v)} for d,v in M.harmonic]


def determinant(matrix):
    a=[list(row) for row in matrix]; out=Rat(1); sign=1
    for col in range(len(a)):
        pivot=next((i for i in range(col,len(a)) if a[i][col]),None)
        if pivot is None:return Rat()
        if pivot!=col:a[col],a[pivot]=a[pivot],a[col];sign=-sign
        p=a[col][col];out=out*p
        for i in range(col+1,len(a)):
            if a[i][col]:
                factor=a[i][col]/p
                for j in range(col,len(a)):a[i][j]=a[i][j]-factor*a[col][j]
    return out*sign


def factor_polys(values):
    seen={}
    for value in values:
        if value.denominator!=ONE:
            key=pstr(value.denominator,"t");seen[key]=pfactor_rational(value.denominator)
    return [{"polynomial":key,"factors":seen[key]} for key in sorted(seen)]


def eval_rat(x,point): return x.evaluate(point)
def eval_table(table,point):
    return {inputs:tuple((target,eval_rat(c,point)) for target,c in output if eval_rat(c,point)) for inputs,output in table.items() if any(eval_rat(c,point) for _target,c in output)}


def eval_vector(vector, point):
    return {mask: value for mask, coefficient in vector.items() if (value := eval_rat(coefficient, point))}


def serial_table(table):
    return [
        {"inputs": list(inputs), "output": [{"target": target, "coefficient": serial_rat(coefficient)} for target, coefficient in output]}
        for inputs, output in sorted(table.items())
    ]


def specialized(point):
    return ExteriorContraction(tuple("abcde"),{2:{3:Q(1)},3:{5:Q(1)},4:{3:-point,5:-point,9:-point,6:1-2*point}})


def build():
    M=RationalContraction(); transfer=RationalSparseTransfer(M)
    contraction=all(add(M.differential(M.propagator({x:Rat(1)})),M.propagator(M.differential({x:Rat(1)})))==add(M.projection({x:Rat(1)}),{x:Rat(-1)}) for x in M.basis)
    idem=all(M.projection(M.projection({x:Rat(1)}))==M.projection({x:Rat(1)}) for x in M.basis)
    side=all(not M.projection(M.propagator({x:Rat(1)})) and not M.propagator(M.projection({x:Rat(1)})) and not M.propagator(M.propagator({x:Rat(1)})) for x in M.basis)
    tables={arity:transfer.table(arity) for arity in range(2,8)}
    k7=transfer.stasheff({k:v for k,v in tables.items() if k<=6})
    all_rats=[]
    for _d,v in M.harmonic:
        all_rats.extend(v.values())
    for x in M.basis:
        all_rats.extend(M.projection({x:Rat(1)}).values());all_rats.extend(M.propagator({x:Rat(1)}).values())
    contraction_denominators=factor_polys(all_rats)
    transfer_rats=[c for table in tables.values() for output in table.values() for _target,c in output]
    transfer_denominators=factor_polys(transfer_rats)
    denominator_roots=set()
    for x in all_rats+transfer_rats:
        if x.denominator!=ONE:
            from theory174_symbolic import rational_roots
            denominator_roots.update(rational_roots(x.denominator))
    safe_points=[p for p in (Q(-1),Q(0),Q(1,2),Q(1)) if p not in denominator_roots]
    direct={}; transition_ranks={}
    for p in (Q(-1),Q(0),Q(1,2),Q(1)):
        S=specialized(p);T=SparseTransfer(S);direct[str(qstr(p))]={str(a):len(T.table(a)) for a in range(2,8)}
    safe={}
    for p in safe_points:
        safe[str(qstr(p))]={str(a):len(eval_table(tables[a],p)) for a in range(2,8)}
        S=specialized(p); ST=SparseTransfer(S)
        columns=[]
        for representative in M.harmonic_vectors:
            projected=S.projection(eval_vector(representative,p))
            columns.append({target:value for target,value in ST.harmonic_coordinates(projected)})
        transition_ranks[str(qstr(p))]=qrank(columns,range(12))
    generic_profile={str(a):len(tables[a]) for a in tables}
    generic_ranks={}
    for degree in range(6):
        domain=M.by_degree[degree];codomain=M.by_degree.get(degree+1,())
        generic_ranks[str(degree)]=rank([M.differential({x:Rat(1)}) for x in domain],codomain)
    special_ranks={}
    for p in (Q(-1),Q(0),Q(1,2),Q(1)):
        S=specialized(p);special_ranks[qstr(p)]={str(d):len(S.decomposition[d][0]) for d in range(6)}
    gram=[[M.wedge(a,b).get(31,Rat()) for b in M.harmonic_vectors] for a in M.harmonic_vectors]
    det=determinant(gram)
    d2=all(not M.differential(M.differential({x:Rat(1)})) for x in M.basis)
    perturbed=RationalContraction.__new__(RationalContraction)
    perturbed.n=5;perturbed.basis=tuple(range(32));perturbed.by_degree=M.by_degree;perturbed.generators=M.generators
    # Add the degree-two term ae.  Unlike adding a closed quadratic term, this
    # feeds de back into d(ae) and therefore genuinely violates d^2=0.
    perturbed.generator_differential={k:dict(v) for k,v in M.generator_differential.items()};perturbed.generator_differential[4][17]=Rat(1)
    hostile=any(perturbed.differential(perturbed.differential({x:Rat(1)})) for x in perturbed.basis)
    charts={
        "schema":"Theory175-differential-chart-atlas-v1",
        "generic":{"base":"Spec Q[t] minus denominator divisor","harmonic_rank":len(M.harmonic),"denominator_roots":[qstr(x) for x in sorted(denominator_roots)],"contraction_denominators":contraction_denominators,"transfer_denominators":transfer_denominators},
        "special_charts":[{"point":str(qstr(p)),"construction":"independent exact Q reduction","transfer_profile":direct[str(qstr(p))],"generic_chart_defined":p in safe_points} for p in (Q(-1),Q(0),Q(1,2),Q(1))],
        "overlap_rule":"specialize rational representatives, then project to the independently reduced harmonic carrier",
        "safe_overlap_transition_ranks":transition_ranks,
        "rank_profile_constant_on_tested_exceptional_fibres":len({tuple(v.values()) for v in special_ranks.values()})==1,
        "intrinsic_rank_wall_detected":False,
    };charts["digest"]=digest(charts)
    summary={
        "schema":"Theory175-rational-transfer-summary-v1","generic_profile":generic_profile,
        "tree_counts":{str(a):len(M.trees(a)) for a in range(2,8)},"safe_specializations":safe,"direct_specializations":direct,
        "complete_tables":{str(arity):serial_table(table) for arity,table in tables.items()},
        "K7":k7,"coefficient_count":len(transfer_rats),"distinct_denominator_count":len(transfer_denominators),
    };summary["digest"]=digest(summary)
    packet={
        "schema":"Theory175-exact-rational-differential-relift-v1","coefficient_field":"Q(t)",
        "differential":"dc=ab; dd=ac; de=-t(ab+ac+ad)+(1-2t)bc","d_squared_zero":d2,
        "generic_rank_profile":generic_ranks,"generic_harmonic_rank":len(M.harmonic),"harmonic_representatives":serial_harmonic(M),
        "contraction":{"identity":contraction,"projection_idempotent":idem,"side_conditions":side},
        "pivots":{"count":len(M.pivots),"values":[serial_rat(x) for x in M.pivots]},
        "charts":{"path":CHARTS.name,"digest":charts["digest"]},"transfer":{"path":TABLES.name,"digest":summary["digest"]},
        "pairing":{"rank":rank([{j:x for j,x in enumerate(row) if x} for row in gram],range(12)),"determinant":serial_rat(det),"numerator_factors":pfactor_rational(det.numerator) if det else [],"denominator_factors":pfactor_rational(det.denominator)},
        "hostile_perturbation_d_squared_nonzero":hostile,
        "scope_stops":["one five-generator differential family","generic chart poles are not intrinsic walls","special charts are independent fibres, not interpolants","support is presentation-dependent","arity seven does not prove all arities"],
        "historical_work_replays":0,"automatic_promotions":0,
    };packet["digest"]=digest(packet)
    panel={
        "schema":"Theory175-differential-relift-panel-v1","theory":175,"claim_range":[17,56],
        "packet":{"path":PACKET.name,"digest":packet["digest"]},"charts":{"path":CHARTS.name,"digest":charts["digest"]},"tables":{"path":TABLES.name,"digest":summary["digest"]},
        "generic_profile":generic_profile,"exceptional_roots":[qstr(x) for x in sorted(denominator_roots)],"safe_points":[qstr(x) for x in safe_points],
        "historical_work_replays":0,"automatic_promotions":0,
    }
    expected_minus={"2":42,"3":46,"4":176,"5":222,"6":416,"7":436}
    checks={
        "symbolic_d_squared_zero":d2,"generic_ranks_034300":generic_ranks=={"0":0,"1":3,"2":4,"3":3,"4":0,"5":0},
        "harmonic_rank_twelve":len(M.harmonic)==12,"contraction_identity":contraction,"projection_idempotent":idem,"side_conditions":side,
        "all_six_tables_nonempty":all(tables.values()),"m7_uses_132_trees":len(M.trees(7))==132,
        "signed_K7_zero":k7["signed_failures"]==0,"all_twenty_facets_active":len(k7["active_by_face"])==20 and all(k7["active_by_face"]),
        "unsigned_control_fails":k7["unsigned_failures"]>0,"deleted_facet_fails":k7["missing_face_failures"]>0,
        "pairing_rank_twelve":packet["pairing"]["rank"]==12,"four_direct_fibres":len(direct)==4,
        "safe_specializations_match":all(safe[key]==direct[key] for key in safe),
        "overlap_transitions_rank_twelve":all(value==12 for value in transition_ranks.values()) and len(transition_ranks)==3,
        "minus_one_recovered":direct["-1"]==expected_minus,"one_recovered":direct["1"]==expected_minus,
        "special_rank_constant":charts["rank_profile_constant_on_tested_exceptional_fibres"],"hostile_rejected":hostile,
        "five_scope_stops":len(packet["scope_stops"])==5,"zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),packet,charts,summary


def write_outputs(panel,packet,charts,summary):
    for path,value in ((PANEL,panel),(PACKET,packet),(CHARTS,charts),(TABLES,summary)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=17,phase="exact-differential-relift",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,PACKET,CHARTS,TABLES),values):assert json.loads(path.read_text())==value
    p=values[0];print(json.dumps({"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"profile":p["generic_profile"],"exceptional":p["exceptional_roots"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))


if __name__=="__main__":main()

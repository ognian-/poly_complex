#!/usr/bin/env python3
"""Exact exterior-CDGA contraction laboratory used by Theory 169.

Generators have cohomological degree one.  A differential is specified on
generators and extended as a derivation.  Rational row reduction constructs a
degreewise contraction and the shifted homotopy-transfer operations.
"""
from __future__ import annotations

import itertools
from fractions import Fraction as F


def add(*vectors):
    out={}
    for vector in vectors:
        for key,value in vector.items():out[key]=out.get(key,F(0))+F(value)
    return {key:value for key,value in out.items() if value}


def scale(value,vector):return {key:F(value)*entry for key,entry in vector.items() if value*entry}


def rank(vectors,basis):
    matrix=[[F(vector.get(item,0)) for item in basis] for vector in vectors];row=0
    for column in range(len(basis)):
        pivot=next((i for i in range(row,len(matrix)) if matrix[i][column]),None)
        if pivot is None:continue
        matrix[row],matrix[pivot]=matrix[pivot],matrix[row];value=matrix[row][column];matrix[row]=[x/value for x in matrix[row]]
        for i in range(len(matrix)):
            if i!=row and matrix[i][column]:
                value=matrix[i][column];matrix[i]=[x-value*y for x,y in zip(matrix[i],matrix[row])]
        row+=1
    return row


def independent(vectors,basis):
    out=[]
    for vector in vectors:
        if rank(out+[vector],basis)>len(out):out.append(vector)
    return out


def nullspace(matrix,domain):
    a=[[F(x) for x in row] for row in matrix];rows=len(a);columns=len(domain);r=0;pivots=[]
    for column in range(columns):
        pivot=next((i for i in range(r,rows) if a[i][column]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r];value=a[r][column];a[r]=[x/value for x in a[r]]
        for i in range(rows):
            if i!=r and a[i][column]:
                value=a[i][column];a[i]=[x-value*y for x,y in zip(a[i],a[r])]
        pivots.append(column);r+=1
    out=[]
    for free in (x for x in range(columns) if x not in pivots):
        values=[F(0)]*columns;values[free]=F(1)
        for i,pivot in enumerate(pivots):values[pivot]=-a[i][free]
        out.append({domain[i]:x for i,x in enumerate(values) if x})
    return out


def coordinates(vector,vectors,basis):
    a=[[F(item.get(base,0)) for item in vectors]+[F(vector.get(base,0))] for base in basis];row=0;pivots=[]
    for column in range(len(vectors)):
        pivot=next((i for i in range(row,len(a)) if a[i][column]),None)
        if pivot is None:continue
        a[row],a[pivot]=a[pivot],a[row];value=a[row][column];a[row]=[x/value for x in a[row]]
        for i in range(len(a)):
            if i!=row and a[i][column]:
                value=a[i][column];a[i]=[x-value*y for x,y in zip(a[i],a[row])]
        pivots.append(column);row+=1
    values=[F(0)]*len(vectors)
    for i,pivot in enumerate(pivots):values[pivot]=a[i][-1]
    if add(*(scale(x,v) for x,v in zip(values,vectors)))!=vector:raise ValueError("vector not in span")
    return values


class ExteriorContraction:
    def __init__(self,generators,generator_differential):
        self.generators=tuple(generators);self.n=len(generators);self.generator_differential={int(k):dict(v) for k,v in generator_differential.items()}
        self.basis=tuple(range(1<<self.n));self.by_degree={k:tuple(x for x in self.basis if x.bit_count()==k) for k in range(self.n+1)}
        if any(self.differential(self.differential({x:F(1)})) for x in self.basis):raise ValueError("d squared is nonzero")
        self.decomposition={};self.harmonic=[]
        for degree in range(self.n+1):
            domain=self.by_degree[degree];codomain=self.by_degree.get(degree+1,())
            matrix=[[self.differential({x:F(1)}).get(y,0) for x in domain] for y in codomain]
            cycles=nullspace(matrix,domain)
            boundaries=independent([self.differential({x:F(1)}) for x in self.by_degree.get(degree-1,())],domain)
            span=list(boundaries);harmonic=[]
            for vector in cycles:
                if rank(span+[vector],domain)>len(span):span.append(vector);harmonic.append(vector)
            complement=[]
            for item in domain:
                vector={item:F(1)}
                if rank(span+complement+[vector],domain)>len(span)+len(complement):complement.append(vector)
            if len(boundaries)+len(harmonic)+len(complement)!=len(domain):raise AssertionError("decomposition")
            self.decomposition[degree]=(boundaries,harmonic,complement,domain);self.harmonic.extend((degree,x) for x in harmonic)
        self.harmonic_vectors=tuple(x for _degree,x in self.harmonic)
        self.harmonic_degrees=tuple(degree for degree,_x in self.harmonic)
        self._operation_cache={}
        for item in self.basis:
            vector={item:F(1)}
            if add(self.differential(self.propagator(vector)),self.propagator(self.differential(vector)))!=add(self.projection(vector),scale(-1,vector)):
                raise AssertionError("contraction identity")

    def wedge_mask(self,left,right):
        if left&right:return None,0
        inversions=sum(1 for i in range(self.n) if left&(1<<i) for j in range(self.n) if right&(1<<j) and i>j)
        return left|right,-1 if inversions%2 else 1

    def wedge(self,left,right):
        out={}
        for a,ca in left.items():
            for b,cb in right.items():
                mask,sign=self.wedge_mask(a,b)
                if mask is not None:out=add(out,{mask:ca*cb*sign})
        return out

    def differential(self,vector):
        out={}
        for mask,coefficient in vector.items():
            indices=[i for i in range(self.n) if mask&(1<<i)]
            for position,index in enumerate(indices):
                rest=mask^(1<<index)
                out=add(out,scale(coefficient*((-1)**position),self.wedge(self.generator_differential.get(index,{}),{rest:F(1)})))
        return out

    def projection(self,vector):
        out={}
        for degree in range(self.n+1):
            part={x:c for x,c in vector.items() if x.bit_count()==degree}
            if not part:continue
            boundaries,harmonic,complement,domain=self.decomposition[degree];coefficients=coordinates(part,boundaries+harmonic+complement,domain)
            out=add(out,*(scale(coefficients[len(boundaries)+i],value) for i,value in enumerate(harmonic)))
        return out

    def propagator(self,vector):
        out={}
        for degree in range(1,self.n+1):
            part={x:c for x,c in vector.items() if x.bit_count()==degree}
            if not part:continue
            boundaries,harmonic,complement,domain=self.decomposition[degree];coefficients=coordinates(part,boundaries+harmonic+complement,domain)
            boundary_part=add(*(scale(coefficients[i],value) for i,value in enumerate(boundaries)))
            preimages=self.decomposition[degree-1][2];images=[self.differential(x) for x in preimages]
            image_coefficients=coordinates(boundary_part,images,domain) if images else []
            out=add(out,*(scale(-image_coefficients[i],value) for i,value in enumerate(preimages)))
        return out

    @staticmethod
    def trees(arity):
        if arity==1:return ("x",)
        return tuple((left,right) for split in range(1,arity) for left in ExteriorContraction.trees(split) for right in ExteriorContraction.trees(arity-split))

    def b2(self,left,right):
        if not left or not right:return {}
        degrees={mask.bit_count() for mask,value in left.items() if value}
        if len(degrees)!=1:raise ValueError("left input is not homogeneous")
        return scale((-1)**next(iter(degrees)),self.wedge(left,right))

    def transfer_tree(self,tree,inputs,root=True):
        if tree=="x":return inputs.pop(0)
        value=self.b2(self.transfer_tree(tree[0],inputs,False),self.transfer_tree(tree[1],inputs,False))
        return self.projection(value) if root else scale(-1,self.propagator(value))

    @staticmethod
    def vector_key(vector):return tuple(sorted((int(mask),F(value)) for mask,value in vector.items() if value))

    @staticmethod
    def key_vector(key):return {mask:value for mask,value in key}

    def operation(self,arity,inputs):
        key=(arity,tuple(self.vector_key(x) for x in inputs))
        if key not in self._operation_cache:
            restored=[self.key_vector(x) for x in key[1]]
            self._operation_cache[key]=add(*(self.transfer_tree(tree,list(restored)) for tree in self.trees(arity)))
        return dict(self._operation_cache[key])

    @staticmethod
    def shifted_degree(vector):
        if not vector:return None
        degrees={mask.bit_count()-1 for mask,value in vector.items() if value}
        if len(degrees)!=1:raise ValueError("input is not homogeneous")
        return next(iter(degrees))

    def insertion(self,outer,inner,slot,inputs,koszul=True):
        value=self.operation(inner,inputs[slot:slot+inner])
        sign=(-1)**sum(self.shifted_degree(x) for x in inputs[:slot]) if koszul else 1
        return scale(sign,self.operation(outer,inputs[:slot]+[value]+inputs[slot+inner:]))

    def operation_count(self,arity):
        return sum(bool(self.operation(arity,[self.harmonic_vectors[i] for i in indices])) for indices in itertools.product(range(len(self.harmonic)),repeat=arity))

    def k5_census(self,koszul=True,limit=500000):
        size=len(self.harmonic)
        if size**5>limit:return {"skipped":True,"input_words":size**5}
        faces=tuple((6-inner,inner,slot) for inner in range(2,5) for slot in range(6-inner))
        rows=terms=failures=0;witness=None
        for indices in itertools.product(range(size),repeat=5):
            inputs=[self.harmonic_vectors[i] for i in indices]
            values=[self.insertion(outer,inner,slot,inputs,koszul) for outer,inner,slot in faces]
            residual=add(*values)
            if any(values):
                rows+=1;terms+=sum(bool(x) for x in values)
                if witness is None:witness=(indices,values,residual)
            failures+=bool(residual)
        return {"skipped":False,"input_words":size**5,"nontrivial_boundaries":rows,"nonzero_face_terms":terms,"failures":failures,"witness":witness,"faces":faces}


def candidate(name,differentials):
    model=ExteriorContraction(tuple("abcde"[:max(differentials.keys(),default=2)+1]),differentials)
    return {"name":name,"model":model,"harmonic_dimension":len(model.harmonic),"m3":model.operation_count(3),"m4":model.operation_count(4),"K5":model.k5_census(True),"K5_unsigned":model.k5_census(False)}


__all__=["F","add","scale","rank","ExteriorContraction","candidate"]

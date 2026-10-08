"""Theory290 exact Griffiths--Dwork reduction on the literal split octic.

Four polynomial variables represent (x0,x1,x3,x4); the two untouched
Fermat variables retain equal exponents 1 or 5. Work over Q(T), T(T²-4)!=0.
This code executes algebraic reduction, not analytic canonical extension.
"""
from itertools import product
from functools import lru_cache
import json
from pathlib import Path

import sympy as s

T=s.Symbol('T')
X=s.symbols('x0 x1 x3 x4')
ZERO=(0,0,0,0)


def clean(p):
    return {a:s.cancel(c) for a,c in p.items() if c != 0 and s.cancel(c) != 0}


def add(p,q,scale=1):
    out=dict(p)
    for a,c in q.items(): out[a]=s.cancel(out.get(a,0)+scale*c)
    return {a:c for a,c in out.items() if c != 0}


def shifted(p,a,c=1):
    return {tuple(x+y for x,y in zip(e,a)):s.cancel(c*v) for e,v in p.items()}


def diff(p,i):
    out={}
    for a,c in p.items():
        if a[i]:
            b=list(a);b[i]-=1
            out[tuple(b)]=s.cancel(c*a[i])
    return out


def expression(p):
    return s.Add(*(c*s.prod(x**i for x,i in zip(X,a)) for a,c in p.items()))


def binary_data(offset,tau):
    def mon(i,j,c=1):
        a=[0]*4;a[offset]=i;a[offset+1]=j
        return {tuple(a):c}
    def poly(*terms):
        out={}
        for i,j,c in terms:out=add(out,mon(i,j,c))
        return out
    delta=tau*tau-4
    gu=poly((7,0,1),(3,4,tau/2))
    gv=poly((0,7,1),(4,3,tau/2))
    # Every certificate is against the ACTUAL derivatives 8*gu and 8*gv.
    rows=[
        (poly((7,0,1),(3,4,tau/2)), [mon(0,0,s.Rational(1,8)),{}]),
        (poly((4,3,1),(0,7,2/tau)), [{},mon(0,0,1/(4*tau))]),
        (mon(3,7),[mon(0,3,tau/(4*delta)),mon(3,0,-1/(2*delta))]),
        (mon(0,11),[mon(1,3,-tau*tau/(8*delta)),
                    poly((0,4,s.Rational(1,8)),(4,0,tau/(4*delta)))])]
    result=[]
    for g,cert in rows:
        gi=max(g)
        assert g[gi] == 1
        assert s.cancel(expression(g)-8*expression(cert[0])*expression(gu)
                        -8*expression(cert[1])*expression(gv)) == 0
        expanded=[{} for _ in range(4)]
        expanded[offset],expanded[offset+1]=cert
        result.append((gi,g,expanded))
    return result


GB=binary_data(0,T)+binary_data(2,-T)


def polynomial_reduce(p):
    p=clean(p);r={};q=[{} for _ in range(4)]
    while p:
        a=max(p);c=p[a]
        divisor=next((row for row in GB if all(x>=y for x,y in zip(a,row[0]))),None)
        if divisor is None:
            r[a]=c;del p[a];continue
        lead,g,cert=divisor
        quotient=tuple(x-y for x,y in zip(a,lead))
        p=add(p,shifted(g,quotient,c),-1)
        for i in range(4):q[i]=add(q[i],shifted(cert[i],quotient,c))
    return r,q


def standard_binary():
    return [(a,b) for a in range(7) for b in range(11)
            if not(a>=4 and b>=3) and not(a>=3 and b>=7)]


def basis():
    binary=standard_binary();assert len(binary)==49
    ann={tuple(n*v%8 for v in (-1,-1,2,2)) for n in range(8)}
    out=[]
    for first,second,e in product(binary,binary,(1,5)):
        a=first+second
        char=((a[2]+1)%8,(a[3]+1)%8,e+1,e+1)
        degree=sum(a)+2*e
        if char in ann and (degree+6)%8==0:
            k=(degree+6)//8
            assert 1<=k<=4
            out.append((k,e,a))
    out.sort()
    assert len(out)==24
    assert [sum(k==r for k,e,a in out) for r in (1,2,3,4)]==[0,6,12,6]
    return out


BASIS=basis()
INDEX={entry:i for i,entry in enumerate(BASIS)}


def pole_reduce(p,k,e):
    out=s.zeros(24,1)
    while p:
        r,q=polynomial_reduce(p)
        for a,c in r.items():
            out[INDEX[k,e,a]]+=c
        if not any(q): break
        assert k>=2
        p={}
        for i in range(4):p=add(p,diff(q[i],i),s.Rational(1,k-1))
        k-=1
    return out.applyfunc(s.cancel)


@lru_cache(maxsize=1)
def connection():
    H={(4,4,0,0):1,(0,0,4,4):-1}
    columns=[]
    for k,e,a in BASIS:
        columns.append(pole_reduce(shifted(H,a,-k),k+1,e))
    return s.Matrix.hstack(*columns)


def block_key(entry):
    k,e,a=entry
    # Character of globally defined x0->i*x0, x1->i*x1, and rho_q.
    return ((a[0]+1)%4,(a[1]+1)%4,(e+1)%8)


def cyclic_closure(M,entry):
    v=s.zeros(24,1);v[INDEX[entry]]=1
    block=[i for i,b in enumerate(BASIS) if block_key(b)==block_key(entry)]
    columns=[];ranks=[]
    for j in range(len(block)+1):
        columns.append(v)
        small=s.Matrix.hstack(*columns)[block,:]
        rank=small.rank();ranks.append(rank)
        if j and rank==ranks[-2]:
            independent=small[:,:rank]
            from itertools import combinations
            rows=next(rows for rows in combinations(range(len(block)),rank)
                      if independent[list(rows),:].det()!=0)
            determinant=s.factor(independent[list(rows),:].det())
            relation=independent.gauss_jordan_solve(small[:,rank])[0]
            assert (independent*relation-small[:,rank]).applyfunc(s.cancel)==s.zeros(len(block),1)
            return {'block':block,'ranks':ranks,'closure_rank':rank,
                    'generating_derivative_orders':list(range(rank)),
                    'minor_global_rows':[block[i] for i in rows],
                    'nonzero_minor':str(determinant),
                    'next_derivative_coefficients':[str(s.factor(c)) for c in relation]}
        v=(v.diff(T)+M*v).applyfunc(s.cancel)
    raise AssertionError('finite symmetry block not closed')


def independent_groebner_audit():
    """Independent SymPy normal form, plus full certificate reconstruction."""
    F=X[0]**8+X[1]**8+T*X[0]**4*X[1]**4+X[2]**8+X[3]**8-T*X[2]**4*X[3]**4
    derivatives=[s.diff(F,x) for x in X]
    gb=s.groebner(derivatives,*X,order='lex',domain=s.QQ.frac_field(T))
    assert len(gb.polys)==len(GB)
    assert all(s.cancel(a.as_expr()-expression(b[1]))==0 for a,b in zip(gb.polys,GB))
    H={(4,4,0,0):1,(0,0,4,4):-1}
    count=0
    for k,e,a in BASIS:
        p=shifted(H,a,-k);pole=k+1
        while p:
            r,q=polynomial_reduce(p)
            assert s.cancel(expression(p)-expression(r)-sum(expression(c)*d for c,d in zip(q,derivatives)))==0
            assert s.cancel(gb.reduce(expression(p))[1]-expression(r))==0
            count+=1
            if not any(q):break
            p={}
            for i in range(4):p=add(p,diff(q[i],i),s.Rational(1,pole-1))
            pole-=1
    return count


def full_logarithmic_residue(M):
    R=M.applyfunc(lambda a:s.cancel((T-2)*a).subs(T,2))
    assert all(s.denom(s.cancel(a)).subs(T,2)!=0 for a in ((T-2)*M))
    spectrum=R.eigenvals()
    diagonalizable=all(24-(R-v*s.eye(24)).rank()==m for v,m in spectrum.items())
    assert diagonalizable
    return {'point':'T=2','rank':24,'simple_pole':True,
            'residue_eigenvalue_multiplicities':{str(v):m for v,m in spectrum.items()},
            'diagonalizable_residue':True,
            'base_change_R8_residue_eigenvalue_multiplicities':{str(8*v):m for v,m in spectrum.items()},
            'canonical':False,
            'warning':'Resonant residue spectrum alone does not determine local monodromy or canonical extension.'}


def receipt():
    M=connection()
    blocks={}
    for i,b in enumerate(BASIS):blocks.setdefault(str(block_key(b)),[]).append(i)
    for i,j in product(range(24),repeat=2):
        if block_key(BASIS[i])!=block_key(BASIS[j]):assert M[i,j]==0
    plus=(2,1,(0,4,2,2));minus=(2,5,(0,0,0,0))
    result={'schema':'Theory290GaussManin-v1','automatic_promotions':0,
        'coefficient':'Q(T)','parameter_guard':'T*(T^2-4)!=0',
        'basis':[{'pole':k,'x2_x5_exponent':e,'x0_x1_x3_x4_exponents':list(a)} for k,e,a in BASIS],
        'connection_convention':'nabla_T basis_j=sum_i M[i,j] basis_i',
        'matrix':[[str(M[i,j]) for j in range(24)] for i in range(24)],
        'nonzero_entries':sum(M[i,j]!=0 for i in range(24) for j in range(24)),
        'global_symmetry_blocks':blocks,
        'plus_closure':cyclic_closure(M,plus),'minus_closure':cyclic_closure(M,minus),
        'full_logarithmic_lattice':full_logarithmic_residue(M),
        'full_canonical_extension_computed':False,
        'actual_period_kernel_identified':False,
        'scope':'exact algebraic Gauss-Manin connection; separate smooth projective residue theorem required'}
    return result


if __name__=='__main__': print(json.dumps(receipt(),indent=2,sort_keys=True))

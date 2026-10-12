"""Integral cubical AW diagonal and first symmetry homotopy on actual cells."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import json,sys
from fractions import Fraction
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
import theory348_integral as C
def clean(x):return {k:v for k,v in x.items() if v}
def add(*terms):
    out=defaultdict(int)
    for mult,d in terms:
        for k,v in d.items():out[k]+=mult*v
    return clean(out)
def degree(w):return w.count('e')
def boundary(w):
    out=defaultdict(int)
    for i,x in enumerate(w):
        if x=='e':
            s=(-1)**degree(w[:i])
            for endpoint,c in [('0',-s),('1',s)]:
                v=list(w);v[i]=endpoint;out[tuple(v)]+=c
    return clean(out)
def tensor_boundary(words):
    out=defaultdict(int)
    for j,w in enumerate(words):
        sign=(-1)**sum(degree(q) for q in words[:j])
        for v,c in boundary(w).items():out[words[:j]+(v,)+words[j+1:]]+=sign*c
    return clean(out)
def one(x,mode):
    if mode=='h':return [(('e','e'),1)] if x=='e' else []
    if x!='e':return [((x,x),1)]
    return [(('0','e'),1),(('e','1'),1)] if mode=='f' else [(('e','0'),1),(('1','e'),1)]
def tensor_maps(w,modes,sign=1):
    out=defaultdict(int)
    for terms in product(*[one(x,m) for x,m in zip(w,modes)]):
        pairs=[t[0] for t in terms];s=sign
        for _,c in terms:s*=c
        # Exchange each right component past the later left components.
        exponent=sum(int(pairs[i][1]=='e')*int(pairs[j][0]=='e') for i in range(len(w)) for j in range(i+1,len(w)))
        out[(tuple(p[0] for p in pairs),tuple(p[1] for p in pairs))]+=s*(-1)**exponent
    return clean(out)
def diagonal(w):return tensor_maps(w,['f']*len(w))
def homotopy(w):
    out={}
    for i,x in enumerate(w):
        if x=='e':out=add((1,out),(1,tensor_maps(w,['g']*i+['h']+['f']*(len(w)-i-1),(-1)**degree(w[:i]))))
    return out
def extend(d,func):return add(*[(c,func(w)) for w,c in d.items()])
def coassociate(d,side):
    out=defaultdict(int)
    for (u,v),a in d.items():
        for (s,t),b in diagonal(u if side==0 else v).items():out[(s,t,v) if side==0 else (u,s,t)]+=a*b
    return clean(out)
def main():
    words=list(product(('0','1','e'),repeat=3));label={}
    for w in words:
        axes=tuple(i for i,x in enumerate(w) if x=='e');o=tuple(int(x) if x!='e' else 0 for x in w)+(0,)
        label[w]=(len(axes),C.cell_address(o,axes))
    need_count=0
    for w in words:
        k,a=label[w]
        actual=C.boundary(k,{a:1}) if k else {}
        assert actual=={label[v][1]:c for v,c in boundary(w).items()}
        delta=diagonal(w);h=homotopy(w)
        assert extend(delta,tensor_boundary)==extend(boundary(w),diagonal)
        assert coassociate(delta,0)==coassociate(delta,1)
        swapped={(v,u):(-1)**(degree(u)*degree(v))*c for (u,v),c in delta.items()}
        rhs=add((1,extend(h,tensor_boundary)),(1,extend(boundary(w),homotopy)))
        assert add((1,swapped),(-1,delta))==rhs
        need_count+=1
    # Integral cup is not strictly graded-commutative; chain homotopy matters.
    edge=('e','0','0')
    x=lambda w:int(degree(w)==0 and w[0]=='1')
    dx=lambda w:sum(c*x(v) for v,c in boundary(w).items()) if degree(w)==1 else 0
    cup=lambda f,g,w:sum(c*f(a)*g(b) for (a,b),c in diagonal(w).items())
    assert cup(x,dx,edge)==0 and cup(dx,x,edge)==1
    # The retained interval-times-two-Cantor-components has H^0=Q^2.
    # Averaging fails multiplication already on that cohomology algebra.
    e=(Fraction(1),Fraction(0));E=lambda f:(sum(f)/2,)*2
    lhs=E(tuple(a*a for a in e));rhs=tuple(a*a for a in E(e))
    assert lhs!=rhs
    # A positive operator route remains: on the actual two-cylinder space,
    # e M_f e = M_(conditional expectation f) e. In indicator coordinates
    # e is self-adjoint for diag(p,q), not generally for counting measure.
    def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    transpose=lambda A:[list(x) for x in zip(*A)]
    jones=[]
    for p in (Fraction(1,2),Fraction(3,7)):
        q=1-p;J=[[p,q],[p,q]];G=[[p,0],[0,q]]
        assert mm(J,J)==J and mm(transpose(J),G)==mm(G,J)
        for f in [(Fraction(2),Fraction(-3)),(Fraction(0),Fraction(1))]:
            M=[[f[0],0],[0,f[1]]];value=p*f[0]+q*f[1]
            assert mm(mm(J,M),J)==[[value*x for x in row] for row in J]
        # Algebra generation: P_i e P_j has its sole entry equal to p_j;
        # these four nonzero multiples span all2x2 rational matrices.
        jones.append(dict(left_mass=str(p),right_mass=str(q),weighted_self_adjoint=True,
            conditional_expectation_compression_identity=True,generated_rational_algebra_dimension=4,
            central_index_operator_diagonal=[str(1/p),str(1/q)],scalar_index=(2 if p==q else None),
            guard='Complex finite von Neumann interpretation after scalar extension; index is a central operator for unequal masses. Matrix/Hilbert trace and original algebra state stay separate.'))
    result=dict(schema='Theory391CubicalCupHomotopy-v1',automatic_promotions=0,
        receiver='Actual addressed axes0,1,2 Work2 cube, transported from the retained three-recorder product',
        actual_signed_cells_checked=need_count,integral_chain_diagonal=True,strict_coassociativity=True,
        first_symmetry_homotopy='tau Delta - Delta = d H + H d; H(e)=e tensor e in one dimension, signed tensor telescope in dimension3',
        exact_cup_hostile=dict(edge=list(edge),x_cup_dx=0,dx_cup_x=1),
        cantor_H0_hostile=dict(receiver='Interval times two retained Cantor components',cohomology_ring='Q x Q',
            E_x_squared=list(map(str,lhs)),E_x_then_square=list(map(str,rhs)),
            conclusion='No A-infinity algebra morphism with first map equal to cylinder averaging on this receiver; such a first map must induce a multiplicative cohomology map.',
            preserved_route='Conditional expectation as a positive coarse-algebra bimodule map; no multiplicative claim.'),
        actual_two_cylinder_operator_route=jones,
        actual_cell_labels=[dict(word=list(w),cell=list(label[w])) for w in words],
        top_diagonal=[dict(left=list(a),right=list(b),coefficient=c) for (a,b),c in diagonal(('e','e','e')).items()],
        top_homotopy=[dict(left=list(a),right=list(b),coefficient=c) for (a,b),c in homotopy(('e','e','e')).items()],
        guards=['One diagonal and first symmetry homotopy do not establish a full E-infinity or Floer/categorical adapter.',
                'Connected actual cube and interval-Cantor retained-H0 receiver have different multiplicative obstructions.',
                'Shared recorder noncommutation requires its own actual common-domain packet.',
                'No original physical ODE law follows from the product chain map.'])
    Path(__file__).with_name('experiments').joinpath('cubical-cup-homotopy-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(cells=need_count,chain=True,coassociativity=True,homotopy=True,Cantor_H0_obstruction=True)))
if __name__=='__main__':main()

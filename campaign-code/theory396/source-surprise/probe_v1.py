"""Receiver-local exact probes; advisory, no atlas mutation."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
import json, sys
import sympy as s

D = Path(__file__).resolve().parent
R = D.parents[2]
sys.path.insert(0, str(R / 'apoly'))
import theory345_overlap as cells

def add(*xs):
    y = defaultdict(F)
    for x in xs:
        for i, v in x.items(): y[i] += v
    return {i: v for i, v in y.items() if v}

def scale(a,x): return {i:a*v for i,v in x.items() if a*v}

def trans(k,x,axis=0,step=1):
    y={}
    for i,v in x.items():
        o,a=cells._decode(k,i); o=list(o); o[axis]=(o[axis]+step)%3
        y[cells._address(tuple(o),a)]=v
    return y

def avg(k,x): return scale(F(1,3),add(x,trans(k,x),trans(k,x,step=2)))

def bd(k,x):
    return add(*(scale(v,cells.boundary(k,{i:1})) for i,v in x.items())) if k else {}

def wedge(k,x,a,adjoint=False):
    ys=[]
    for i,v in x.items():
        o,S=cells._decode(k,i)
        if (a in S) != adjoint: continue
        T=tuple(t for t in S if t!=a) if adjoint else tuple(sorted(S+(a,)))
        ys.append({cells._address(o,T):v*(-1)**sum(t<a for t in S)})
    return add(*ys)

def dpp_probe():
    counts=cells.CELL_COUNTS; nchecks=0
    for k,n in enumerate(counts):
        for i in range(n):
            e={i:F(1)}; p=avg(k,e)
            assert avg(k,p)==p
            if k: assert bd(k,p)==avg(k-1,bd(k,e))
            for a in range(4):
                if k<3: assert avg(k+1,wedge(k,e,a))==wedge(k,p,a)
                if k: assert avg(k-1,wedge(k,e,a,True))==wedge(k,p,a,True)
            nchecks+=1
    z=json.loads((R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_text())
    M=z['full_marked_comparison']['columns']
    fixed=[]
    for j in range(85):
        x={i:F(row[j]) for i,row in enumerate(M) if F(row[j])}
        if avg(3,x)==x: fixed.append(j)
    assert fixed==[81,82,83]
    B=s.ones(3)/3
    assert B*B==B and B.T==B
    weights=[B.extract([i],[i]).det() for i in range(3)]
    assert weights==[s.Rational(1,3)]*3
    residual=B-B[:,0]*B[0,:]/B[0,0]
    assert residual==s.zeros(3)
    # Condition the vertex0 orbit and keep the degree1 observation: the edge
    # in direction1 leaving that orbit detects the broken chain square.
    orbit={cells._address((q,0,0,0),()) for q in range(3)}
    e1={cells._address((0,0,0,0),(1,)):F(1)}
    pboundary=bd(1,avg(1,e1))
    qboundary={i:v for i,v in avg(0,bd(1,e1)).items() if i not in orbit}
    defect=add(pboundary,scale(-1,qboundary))
    assert defect=={i:F(-1,3) for i in orbit}
    # Degree-zero ordered cubical cup is literal pointwise multiplication.
    f={cells._address(o,()):F(1) for o in cells.VERTICES if o[0]==0}
    pf=avg(0,f)
    cupdef=add(avg(0,f),scale(-1,{i:v*v for i,v in pf.items()}))
    assert set(cupdef.values())=={F(2,9)} and len(cupdef)==81
    lattice=s.Matrix([[1,1,0],[1,-1,1],[1,0,-1]])
    assert abs(lattice.det())==3
    return dict(graded_counts=list(counts),graded_ranks=[n//3 for n in counts],
        all_basis_checks=nchecks,flat_boundary_prism_and_adjoint_commute=True,
        actual_literal_mark_indices_retained=fixed,actual_literal_mark_indices_lost=[j for j in range(85) if j not in fixed],
        dpp_law='One independently uniform vertex from each of27 axis0 triples; each transversal has probability3^-27; all other27-subsets have probability0.',
        conditional_law='A positive event selecting a vertex in one triple forces the other vertices in that triple out; the residual kernel vanishes on this triple and equalsP on the26 others.',
        conditioning_chain_defect={str(i):str(v) for i,v in defect.items()},
        degree_zero_cup_defect='2/9 at every vertex for f=g=1_{x0=0}',
        integral_quotient='Z^81 / (fixed_lattice + zero_sum_lattice) = (Z/3)^27; in degree k exponent=cell_count(k)/3',
        nonclaims=['P is rational, not an integral projection.','The metric is flat; the original sheared metric was not tested.','No maximal retained mark subset classification.','DPP probabilities do not certify chain compatibility.'])

def insertion_probe():
    rows=[]
    for n in range(1,7):
        # x,y,u0,...,u_(n-1); prefix equations for the weighted insertion.
        A=s.zeros(n,n+2)
        for j in range(n): A[j,0]=-3**j; A[j,j+2]=1
        v=s.Matrix([1,0]+[3**j for j in range(n)])
        assert A*v==s.zeros(n,1)
        assert len(A.nullspace())==2
        rows.append(dict(prefix=n,rank=int(A.rank()),kernel_dimension=2,retained_x_witness=list(map(int,v))))
    return dict(rows=rows,
        source='TheoremB uses E+Hom_Z(R,D^(omega)), a direct-sum-valued tail, and unweighted insertion.',
        reconstructed='OverR=Q takeE=Q²,D=Q,f(x,y)=x. In the direct-sum tail, intersection sigma^n(I)={(0,y,0)}; in product tail it is{(x,y,(x,x,...))}, so dimension rises1to2.',
        changed_completed_receiver='OverQ3 takeE=Q3² andc0(Q3). Weighted insertion sigma3(x,y,u)=(x,y,(x,3u0,3u1,...)) is split monic; its inverse-image tail is divided by3. Intersection sigma3^n(I)={(x,y,(3^j x)_j)} and retains allE.',
        failure='Replacing direct sum by product, or by a weightedc0 tail, invalidates the source implication that membership in allimages forcesf(e)=0.',
        boundary='This is an exact new model/domain counterexample, not an identification with the actualAinf tower or an obstruction to allsolid constructions.',
        next='Require an actual comparison on kernels after choosing the original localized domain; do not replace a tail-support condition by decay without retesting surviving classes.')

def af_probe():
    def unit(i,j):
        X=s.zeros(6); X[i,j]=1; return X
    labels=[0,1,1,0,2,2]
    def EA(X): return X.applyfunc(lambda x:x).multiply_elementwise(s.Matrix(6,6,lambda i,j:int(labels[i]==labels[j])))
    def ER(X):
        return s.Matrix(6,6,lambda i,j:sum(X[3*(i//3)+q,3*(j//3)+q] for q in range(3))/3 if i%3==j%3 else 0)
    cols=[]
    for i,j in product(range(6),repeat=2):
        cols.append(s.Matrix(list(EA(ER(EA(unit(i,j)))))))
    H=s.Matrix.hstack(*cols)
    ev=H.eigenvals()
    W=unit(0,3); rows=[]
    for n in range(1,7):
        W=EA(ER(EA(W)))
        assert W==unit(0,3)/3**n
        rows.append(dict(sweeps=n,coefficient=str(W[0,3]),HS_squared=str(sum(v*v for v in W))))
    return dict(receiver='Actual six-copy binary-major2x3 factor; hostile endpoint partition{0,3},{1,2},{4,5}. Actual PF state on the common initialpath multiplicity factors as rho_initial tensor normalized trace on uniformcopies.',
        alternating_expectation='H=E_endpoint E_binary E_endpoint',
        eigenvalues={str(e):int(m) for e,m in ev.items()},rows=rows,
        source_guard_failure='The source finite-memory proof uses commutingcoordinateprojections and annihilation ofzero-sum data afterone complete sweep. HereH^n(E03)=3^-n E03, neverzero atfiniten; the finite-memory step cannot transfer.',
        PF_norm='For a coefficientmatrixunit e_ab in an actualinitialPF block, ||e_ab tensorE03||²_phi=rho_initial[b,b]/6. The squarednorm after n sweeps is9^-n times this positive value; no tracial replacement ofrho_initial isneeded.',
        nonclaims=['No source mixing bound transfers to the AFtower.','This doesnot classify allcopyorders.','No originalphysicalclock or geometricrepresentation isconstructed.'])

if __name__=='__main__':
    out=dict(schema='Theory396SourceSurpriseProbes-v1',automatic_promotions=0,
        dpp=dpp_probe(),insertion=insertion_probe(),conditional_memory=af_probe())
    (D/'probes-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(dpp_retained=out['dpp']['actual_literal_mark_indices_retained'],
        basis_checks=out['dpp']['all_basis_checks'],af_eigenvalues=out['conditional_memory']['eigenvalues'],insertion_prefixes=6)))

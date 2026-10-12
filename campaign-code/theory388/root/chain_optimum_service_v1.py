"""Exact minimum-energy chain sections on a supplied finite graded contraction.

The positive quadratic projection is reconstructed from first principles,
using the constrained Schur mechanism in 2609.34751 as a source lead. This
algebra does not transport that paper's curvature/PDE theorem to chains.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import signal
import sys
from sage.all import QQ, ZZ, matrix, vector, lcm

R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory387/root'))
from metric_profile_service_v1 import array, encode, need, no_duplicates, psd_rank

def positive_affine_minimum(H,A,b):
    """Minimize z^t H z under A z=b, allowing redundant constraints."""
    need(H.is_square() and A.ncols()==H.nrows() and len(b)==A.nrows(),
         'quadratic/constraint dimensions')
    psd_rank(H,strict=True)
    independent=list(A.transpose().pivots())
    B=A.matrix_from_rows(independent)
    c=vector(QQ,[b[j] for j in independent])
    if independent:
        V=H.inverse()*B.transpose()
        schur=B*V
        psd_rank(schur,strict=True)
        multiplier=schur.inverse()*c
        z=V*multiplier
    else:
        schur=matrix(QQ,0,0);multiplier=vector(QQ,[])
        z=vector(QQ,H.nrows())
    need(A*z==b,'inconsistent affine constraints')
    need(H*z==B.transpose()*multiplier,'exact stationarity')
    N=A.right_kernel().basis_matrix().transpose()
    need(N.transpose()*H*z==0,'stationarity on the entire feasible direction space')
    return z,dict(independent_constraint_rows=independent,
        constraint_rank=len(independent),feasible_dimension=N.ncols(),
        schur=encode(schur),multiplier=list(map(str,multiplier)),
        minimum=str(z*H*z),stationarity_verified=True,
        remainder='For every Az=b, z^tHz=zstar^tHzstar+(z-zstar)^tH(z-zstar).')

def optimize(z):
    fields={'schema','degrees','small_degrees','boundary','small_boundary',
            'metric','projection','inclusion','homotopy'}
    need(type(z) is dict and set(z)==fields,'exact optimization input fields')
    need(z['schema']=='ChainSectionOptimizationInput-v1','ChainSectionOptimizationInput-v1 required')
    degrees=z['degrees'];small_degrees=z['small_degrees']
    need(type(degrees) is list and type(small_degrees) is list,'literal grading lists')
    n,m=len(degrees),len(small_degrees)
    need(1<=m<n<=64,'1<=target dimension<source dimension<=64')
    need(all(type(k) is int and 0<=k<=16 for k in degrees+small_degrees),'degrees0..16')
    D=array(z['boundary'],n,n);d=array(z['small_boundary'],m,m)
    G=array(z['metric'],n,n);p=array(z['projection'],m,n)
    i=array(z['inclusion'],n,m);h=array(z['homotopy'],n,n)
    psd_rank(G,strict=True)
    need(D*D==0 and d*d==0,'boundary square zero')
    need(all(D[a,b]==0 or degrees[a]+1==degrees[b] for a in range(n) for b in range(n)),'source boundary grading')
    need(all(d[a,b]==0 or small_degrees[a]+1==small_degrees[b] for a in range(m) for b in range(m)),'target boundary grading')
    need(all(G[a,b]==0 or degrees[a]==degrees[b] for a in range(n) for b in range(n)),'graded metric')
    need(all(p[a,b]==0 or small_degrees[a]==degrees[b] for a in range(m) for b in range(n)),'graded projection')
    need(all(i[a,b]==0 or degrees[a]==small_degrees[b] for a in range(n) for b in range(m)),'graded inclusion')
    need(all(h[a,b]==0 or degrees[a]==degrees[b]+1 for a in range(n) for b in range(n)),'graded homotopy')
    need(p*i==matrix.identity(QQ,m) and p*D==d*p and D*i==i*d,'split chain maps')
    need(D*h+h*D==matrix.identity(QQ,n)-i*p and p*h==0,'contraction and ph=0')
    Q=(p*G.inverse()*p.transpose()).inverse()
    S=G.inverse()*p.transpose()*Q
    Delta=D*S-S*d
    columns=[];kernel_degrees=[]
    for degree in sorted(set(degrees)):
        ix=[a for a in range(n) if degrees[a]==degree]
        for row in p.matrix_from_columns(ix).right_kernel().basis_matrix().rows():
            col=vector(QQ,n)
            for a,value in zip(ix,row):col[a]=value
            columns.append(col);kernel_degrees.append(degree)
    W=matrix(QQ,columns).transpose()
    need(W.ncols()==n-m and W.rank()==n-m and p*W==0,'full graded kernel basis')
    variables=[(a,j) for a,k in enumerate(kernel_degrees) for j,l in enumerate(small_degrees) if k==l]
    need(1<=len(variables)<=256,'1..256 graded correction variables')
    basis=[]
    for a,j in variables:
        E=matrix(QQ,n,m);E.set_column(j,W.column(a));basis.append(E)
    V=W.transpose()*G*W;Qi=Q.inverse()
    H=matrix(QQ,[[V[a,b]*Qi[j,l] for b,l in variables] for a,j in variables])
    A=matrix(QQ,[(D*E-E*d).list() for E in basis]).transpose()
    b=vector(QQ,(-Delta).list())
    coeff,certificate=positive_affine_minimum(H,A,b)
    T=S+sum((value*E for value,E in zip(coeff,basis)),matrix(QQ,n,m))
    need(p*T==matrix.identity(QQ,m) and D*T==T*d,'optimized chain section')
    need(S.transpose()*G*(T-S)==0,'minimum section orthogonality')
    repaired=S-h*Delta
    need(p*repaired==matrix.identity(QQ,m) and D*repaired==repaired*d,'retained repair is feasible')
    def energy(U):return (Qi*U.transpose()*G*U).trace()
    extra=T.transpose()*G*T-Q
    psd_rank(extra)
    gap=energy(repaired)-energy(T)
    need(gap==(Qi*(repaired-T).transpose()*G*(repaired-T)).trace()>=0,'repair comparison and exact quadratic gap')
    need(energy(T)==m+QQ(certificate['minimum']),'weighted Hilbert-Schmidt normalization')
    need(all(T[a,b]==0 or degrees[a]==small_degrees[b] for a in range(n) for b in range(m)),'optimized grading')
    return dict(schema='ChainSectionOptimizationResult-v1',status='checked',automatic_promotions=0,
        source_dimension=n,target_dimension=m,variables=len(variables),
        quotient_metric=encode(Q),metric_section=encode(S),metric_chain_defect=encode(Delta),
        optimal_chain_section=encode(T),optimal_section_gram=encode(T.transpose()*G*T),
        optimal_excess_gram=encode(extra),optimal_excess_rank=extra.rank(),
        retained_repair=encode(repaired),retained_repair_is_optimal=bool(repaired==T),
        optimum_energy=str(energy(T)),repair_energy=str(energy(repaired)),repair_gap=str(gap),
        integral_optimum=all(q in ZZ for q in T.list()),
        optimum_denominator=str(lcm([q.denominator() for q in T.list()])),
        input_contraction_integral=all(q in ZZ for q in D.list()+d.list()+p.list()+i.list()+h.list()),
        kernel_basis=encode(W),graded_variables=[list(v) for v in variables],
        coefficients=list(map(str,coeff)),certificate=certificate,
        objective='Tr(Q^-1 T^t G T) over all graded rational chain sections pT=I, DT=Td; same unique minimum over real sections.',
        authority='Exact rational construction with positive quadratic remainder certificate; independent mathematical admission remains separate.',
        guards=['No Loewner-minimal Gram claim.','A rational optimum need not be integral or equivariant.',
                'No geometric collapse, physical Hodge star, cycle or global native realization follows.'],
        native_composable=False)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('180second bound')))
    signal.alarm(180)
    try:
        raw=Path(args.input).read_bytes();need(len(raw)<=4_000_000,'4MB input bound')
        z=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
        result=optimize(z);result['input_sha256']=sha256(raw).hexdigest()
        print(json.dumps(result,sort_keys=True))
    except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError,TimeoutError,RecursionError) as error:
        print(json.dumps(dict(status='guard-rejected',reason=str(error),automatic_promotions=0)));raise SystemExit(2)

if __name__=='__main__':main()

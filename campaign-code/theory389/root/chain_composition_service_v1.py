"""Homogeneous-tangent correction of a supplied feasible graded chain section."""
import argparse, json, sys
from pathlib import Path
from sage.all import QQ, ZZ, matrix, vector, lcm
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory387/root'))
from metric_profile_service_v1 import array,encode,need,no_duplicates,psd_rank

def execute(z):
    fields={'schema','degrees','small_degrees','boundary','small_boundary','metric','projection','feasible_section'}
    need(type(z) is dict and set(z)==fields,'exact composition-correction fields')
    need(z['schema']=='ChainCompositionCorrectionInput-v1','ChainCompositionCorrectionInput-v1 required')
    degrees,small=z['degrees'],z['small_degrees']
    need(type(degrees) is list and type(small) is list,'literal grading lists')
    n,m=len(degrees),len(small)
    need(1<=m<=n<=64,'1<=target<=source<=64')
    need(all(type(x) is int and 0<=x<=16 for x in degrees+small),'degrees0..16')
    D=array(z['boundary'],n,n);d=array(z['small_boundary'],m,m);G=array(z['metric'],n,n)
    p=array(z['projection'],m,n);T=array(z['feasible_section'],n,m)
    psd_rank(G,strict=True)
    need(D*D==0 and d*d==0,'boundary square zero')
    need(all(D[a,b]==0 or degrees[a]+1==degrees[b] for a in range(n) for b in range(n)),'source boundary grading')
    need(all(d[a,b]==0 or small[a]+1==small[b] for a in range(m) for b in range(m)),'target boundary grading')
    need(all(G[a,b]==0 or degrees[a]==degrees[b] for a in range(n) for b in range(n)),'graded metric')
    need(all(p[a,b]==0 or small[a]==degrees[b] for a in range(m) for b in range(n)),'graded projection')
    need(all(T[a,b]==0 or degrees[a]==small[b] for a in range(n) for b in range(m)),'graded feasible section')
    need(p*T==matrix.identity(QQ,m) and p*D==d*p and D*T==T*d,'supplied section must already be feasible')
    Q=(p*G.inverse()*p.transpose()).inverse();Qi=Q.inverse()
    columns=[];kdegrees=[]
    for degree in sorted(set(degrees)):
        ix=[a for a in range(n) if degrees[a]==degree]
        for row in p.matrix_from_columns(ix).right_kernel().basis_matrix().rows():
            v=vector(QQ,n)
            for a,x in zip(ix,row):v[a]=x
            columns.append(v);kdegrees.append(degree)
    W=matrix(QQ,columns).transpose() if columns else matrix(QQ,n,0)
    need(W.ncols()==n-m and W.rank()==n-m and p*W==0,'complete graded projection kernel')
    variables=[(a,j) for a,k in enumerate(kdegrees) for j,l in enumerate(small) if k==l]
    need(len(variables)<=256,'at most256 graded correction variables')
    Es=[]
    for a,j in variables:
        E=matrix(QQ,n,m);E.set_column(j,W.column(a));Es.append(E)
    A=matrix(QQ,[(D*E-E*d).list() for E in Es]).transpose() if Es else matrix(QQ,n*m,0)
    N=A.right_kernel().basis_matrix().transpose()
    tangent=[sum((c*E for c,E in zip(col,Es)),matrix(QQ,n,m)) for col in N.columns()]
    inner=lambda U,V:(Qi*U.transpose()*G*V).trace()
    H=matrix(QQ,[[inner(U,V) for V in tangent] for U in tangent])
    b=vector(QQ,[inner(Z,T) for Z in tangent])
    if tangent:
        psd_rank(H,strict=True);c=H.inverse()*b
    else:c=vector(QQ,[])
    correction=sum((x*Z for x,Z in zip(c,tangent)),matrix(QQ,n,m));best=T-correction
    need(p*correction==0 and D*correction==correction*d,'correction in homogeneous chain tangent')
    need(all(inner(Z,best)==0 for Z in tangent),'full stationarity')
    need(p*best==matrix.identity(QQ,m) and D*best==best*d,'corrected section feasible')
    gap=inner(T,T)-inner(best,best)
    need(gap==inner(correction,correction)>=0,'exact Pythagorean gap')
    need((gap==0)==(b==0)==(correction==0),'necessary and sufficient zero-gap criterion')
    return dict(schema='ChainCompositionCorrectionResult-v1',status='checked',automatic_promotions=0,source_dimension=n,target_dimension=m,quotient_metric=encode(Q),tangent_dimension=len(tangent),kernel_basis=encode(W),graded_variables=[list(v) for v in variables],homogeneous_coordinate_basis=encode(N),tangent_gram=encode(H),tangent_pairings=list(map(str,b)),correction_coordinates=list(map(str,c)),correction=encode(correction),optimal_section=encode(best),input_energy=str(inner(T,T)),optimal_energy=str(inner(best,best)),energy_gap=str(gap),zero_gap=bool(gap==0),optimum_denominator=str(lcm([x.denominator() for x in best.list()])),input_entrywise_nonnegative=all(x>=0 for x in T.list()),output_entrywise_nonnegative=all(x>=0 for x in best.list()),native_composable=False,authority='Exact finite rational section normalization with complete homogeneous-tangent certificate.',guards=['The supplied section is already feasible; the projection subtracted is onto the homogeneous tangent.','Scalar weighted-trace optimality is not a Loewner minimum or positivity theorem.','Endpoint normalization is independent of feasible input; ordinary matrix composition of optima need not preserve optimality.','Integral, equivariant, physical, cycle and native realization obligations remain separate.'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:out=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates))
    except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(out,sort_keys=True))
    raise SystemExit(0 if out['status']=='checked' else 2)
if __name__=='__main__':main()

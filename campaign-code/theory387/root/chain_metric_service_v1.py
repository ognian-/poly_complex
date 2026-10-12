"""Exact integral unit cancellation and a separately declared quotient metric."""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import signal
from sage.all import QQ, ZZ, matrix
from metric_profile_service_v1 import need, array, psd_rank, no_duplicates, encode

def cancellation(z):
    need(type(z) is dict and set(z)=={'schema','degrees','boundary','metric','pivot_high','pivot_low'},'exact cancellation input fields')
    need(z['schema']=='IntegralUnitChainMetricInput-v1','IntegralUnitChainMetricInput-v1 required')
    degrees=z['degrees'];need(type(degrees) is list and 2<=len(degrees)<=48,'2..48 basis elements')
    need(all(type(d) is int and 0<=d<=16 for d in degrees),'literal degrees0..16')
    n=len(degrees);D=array(z['boundary'],n,n);G=array(z['metric'],n,n)
    need(all(q in ZZ for q in D.list()),'integral incidence coefficients')
    need(all(D[i,j]==0 or degrees[i]+1==degrees[j] for i in range(n) for j in range(n)),'boundary lowers degree by1')
    need(D*D==0,'boundary squared must be zero')
    need(all(G[i,j]==0 or degrees[i]==degrees[j] for i in range(n) for j in range(n)),'metric respects grading')
    psd_rank(G,strict=True)
    mu=z['pivot_high'];kappa=z['pivot_low']
    need(type(mu) is int and type(kappa) is int and 0<=mu<n and 0<=kappa<n and mu!=kappa,'distinct literal pivot indices')
    a=D[kappa,mu];need(a in [1,-1],'integral pivot must be a unit; nonunit cancellation can lose torsion')
    h=matrix(QQ,n);h[mu,kappa]=1/a
    P=matrix.identity(QQ,n)-D*h-h*D
    ix=[i for i in range(n) if i not in [mu,kappa]]
    J=matrix.identity(QQ,n).matrix_from_columns(ix)
    inc=P*J;proj=J.transpose()*P;small=proj*D*inc
    need(proj*inc==matrix.identity(QQ,n-2) and inc*proj==P,'retraction equations')
    need(D*inc==inc*small and proj*D==small*proj and small*small==0,'chain equations')
    need(matrix.identity(QQ,n)-inc*proj==D*h+h*D,'homotopy equation')
    need(all(q in ZZ for q in inc.list()+proj.list()+small.list()+h.list()),'integral homotopy')
    removed=matrix(QQ,[D.column(mu)/a,matrix.identity(QQ,n).column(mu)]).transpose()
    T=inc.augment(removed)
    need(abs(T.det())==1 and proj*removed==0,'unimodular decomposition')
    pulled=T.transpose()*G*T;A=pulled[:n-2,:n-2];C=pulled[:n-2,n-2:];V=pulled[n-2:,n-2:]
    effective=A-C*V.inverse()*C.transpose()
    need(G.det()==V.det()*effective.det(),'Schur determinant identity')
    need(effective==(proj*G.inverse()*proj.transpose()).inverse(),'quotient metric identity')
    section=G.inverse()*proj.transpose()*effective
    defect=D*section-section*small
    need(proj*section==matrix.identity(QQ,n-2) and proj*defect==0,'metric section equations')
    adj=G.inverse()*D.transpose()*G
    adj_small=effective.inverse()*small.transpose()*effective
    L=D*adj+adj*D;Ls=small*adj_small+adj_small*small
    need(n-L.rank()==n-2-Ls.rank(),'homology harmonic dimension preserved')
    return dict(schema='IntegralUnitChainMetricResult-v1',status='checked',automatic_promotions=0,
      remaining_indices=ix,degrees=[degrees[i] for i in ix],boundary=encode(small),
      integral_inclusion=encode(inc),integral_projection=encode(proj),integral_homotopy=encode(h),
      metric=encode(effective),retained_section_gram=encode(A),vertical_gram=encode(V),coupling=encode(C),
      metric_minimizing_section=encode(section),metric_section_chain_defect=encode(defect),
      metric_section_is_chain_map=bool(defect==0),
      determinant_before=str(G.det()),determinant_vertical=str(V.det()),determinant_effective=str(effective.det()),
      hodge_trace_before=str(L.trace()),hodge_trace_after=str(Ls.trace()),
      harmonic_dimension=n-L.rank(),
      authority='Exact integral chain homotopy plus rational positive quotient metric on the supplied finite graded complex.',
      receiver_boundary='Does not certify a geometric free collapse, canonical Hodge star, preserved positive spectrum, curved geometry or algebraic cycles.',
      native_composable=False)

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError('180second execution bound')))
    signal.alarm(180)
    try:
        raw=Path(args.input).read_bytes();need(len(raw)<=4_000_000,'4MB input bound')
        z=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
        result=cancellation(z);result['input_sha256']=sha256(raw).hexdigest()
        print(json.dumps(result,sort_keys=True))
    except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError,TimeoutError,RecursionError) as error:
        print(json.dumps(dict(status='guard-rejected',reason=str(error),automatic_promotions=0)));raise SystemExit(2)

if __name__=='__main__':main()

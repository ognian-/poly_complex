"""Extend the checked unit contraction by the reviewed metric/chain repair."""
from hashlib import sha256
from pathlib import Path
import argparse,json,signal
from sage.all import QQ,matrix
from chain_metric_service_v1 import cancellation
from metric_profile_service_v1 import need,no_duplicates,encode,psd_rank

def repaired_cancellation(z):
    out=cancellation(z);n=len(z['degrees']);m=n-2
    def M(rows,a,b):return matrix(QQ,a,b,[QQ(x) for row in rows for x in row])
    D=M(z['boundary'],n,n);G=M(z['metric'],n,n)
    d=M(out['boundary'],m,m);p=M(out['integral_projection'],m,n)
    i=M(out['integral_inclusion'],n,m);h=M(out['integral_homotopy'],n,n)
    S=M(out['metric_minimizing_section'],n,m);Q=M(out['metric'],m,m)
    Delta=D*S-S*d;T=S-h*Delta
    need(p*h==0 and p*Delta==0 and D*Delta+Delta*d==0,'repair side conditions')
    need(p*T==matrix.identity(QQ,m) and D*T==T*d,'corrected chain section')
    E=Delta.transpose()*h.transpose()*G*h*Delta
    need(T.transpose()*G*T-Q==E,'exact energy penalty')
    psd_rank(E)
    O=S*p;W=p.right_kernel().basis_matrix().transpose();adj=G.inverse()*D.transpose()*G
    reducing=bool(p*adj*W==0)
    need(reducing==bool(O*D==D*O)==bool(Delta==0),'reducing-subspace equivalence')
    H=h*(S-i);need(T-i==D*H+H*d,'repair homotopy to retained section')
    out.update(schema='IntegralUnitChainMetricResult-v2',metric_adjoint_preserves_eliminated_space=reducing,
        corrected_chain_section=encode(T),corrected_section_homotopy=encode(H),
        corrected_section_energy_penalty=encode(E),energy_penalty_rank=E.rank(),
        energy_penalty_trace=str(E.trace()),repair_is_integral=all(x.denominator()==1 for x in T.list()),
        repair_scope='Exact rational chain section; positivity of the penalty does not assert it minimizes energy among all chain sections.',
        native_source_port=False)
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError('180second execution bound')));signal.alarm(180)
    try:
        raw=Path(a.input).read_bytes();need(len(raw)<=4_000_000,'4MB input bound')
        z=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
        out=repaired_cancellation(z);out['input_sha256']=sha256(raw).hexdigest();print(json.dumps(out,sort_keys=True))
    except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError,TimeoutError,RecursionError) as error:
        print(json.dumps(dict(status='guard-rejected',reason=str(error),automatic_promotions=0)));raise SystemExit(2)

if __name__=='__main__':main()

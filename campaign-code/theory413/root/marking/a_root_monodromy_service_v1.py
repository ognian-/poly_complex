"""Guarded cyclic-root monodromy for the literal A-type normal form."""
from pathlib import Path
from math import gcd,comb
import argparse,json,sys
SCHEMA='Theory413ARootMonodromyRequest-v1'
RECEIVER='complex-XY-equals-z^r-minus-s^m'
def need(ok,msg):
    if not ok: raise ValueError(msg)
def unique(pairs):
    out={}
    for k,v in pairs:
        need(k not in out,'Duplicate JSON key');out[k]=v
    return out
def construct(req):
    need(type(req)is dict and set(req)=={'schema','receiver','r','winding'},'Exact request fields required')
    need(req['schema']==SCHEMA and req['receiver']==RECEIVER,'Wrong schema or receiver')
    r,m=req['r'],req['winding']
    need(type(r)is int and 2<=r<=64,'r must be a genuine integer between2and64')
    need(type(m)is int and 1<=m<=1000000,'winding must be a genuine positive integer atmost1000000')
    d=gcd(r,m);ell=r//d;n=r-1
    C=[[int(i==(j+m)%r)-int(i==(r-1+m)%r)for j in range(n)]for i in range(n)]
    G=[[-(int(i==j)+1)for j in range(n)]for i in range(n)]
    # Exact preservation in the e_j-e_(r-1) column convention.
    for i in range(n):
        for j in range(n):
            need(sum(C[k][i]*G[k][l]*C[l][j]for k in range(n)for l in range(n))==G[i][j],'Root form preservation failed')
    numerator=[0]*(r+1)
    for k in range(d+1):numerator[k*ell]=comb(d,k)*(-1)**(d-k)
    coeff=[];prev=0
    for k in range(r):
        prev=prev-numerator[k];coeff.append(prev)
    need(coeff[-1]==1 and numerator[-1]==coeff[-1],'Characteristic polynomial division failed')
    return dict(schema='Theory413ARootMonodromyResponse-v1',status='CONSTRUCTED',automatic_promotions=0,
        receiver=RECEIVER,r=r,winding=m,root_rank=n,root_basis='e_j-e_(r-1), j=0,...,r-2; column vectors',
        root_Gram=G,monodromy_matrix=C,monodromy_order=ell,invariant_rank=d-1,
        characteristic_polynomial_ascending=coeff,
        characteristic_polynomial_formula='(q^'+str(ell)+'-1)^'+str(d)+'/(q-1)',
        authority='Exact cyclic-root action on the declared complex A-type normal form; manual receiver-local review remains required.',
        native_composable=False,
        limits=['No classification of an arbitrary supplied family or automatic verification of a coordinate change.',
            'An analytic unit multiplying s^m has the same local root winding only after its nonvanishing germ is proved.',
            'No global Hodge/NS projection, marked global matrix or family cover is inferred.'])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
    try:
        raw=Path(a.input).read_bytes();need(len(raw)<=4000,'Input byte limit exceeded')
        out=construct(json.loads(raw,object_pairs_hook=unique))
    except (ValueError,TypeError,KeyError,OSError)as e:
        print(json.dumps(dict(schema='Theory413ARootMonodromyResponse-v1',status='GUARD-REJECTED',reason=str(e),automatic_promotions=0)));return 2
    print(json.dumps(out,indent=2));return 0
if __name__=='__main__':sys.exit(main())

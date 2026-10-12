"""Source 2609.16708 Schur inequality on a supplied marked metric subspace."""
import argparse
import json
import sys
from pathlib import Path
from sage.all import QQ, matrix
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory387/root'))
from metric_profile_service_v1 import array,encode,need,no_duplicates,psd_rank


def execute(z):
    need(type(z) is dict and set(z)=={'schema','metric','embedding'},'exact metric compression fields')
    need(z['schema']=='MetricCompressionDefectInput-v1','MetricCompressionDefectInput-v1 required')
    need(type(z['metric']) is list and type(z['embedding']) is list,'literal matrices')
    n=len(z['metric']);need(1<=n<=64,'dimension1..64')
    need(len(z['embedding'])==n and type(z['embedding'][0]) is list,'marked embedding rows')
    m=len(z['embedding'][0]);need(1<=m<=n,'embedding dimension')
    G=array(z['metric'],n,n);R=array(z['embedding'],n,m)
    psd_rank(G,strict=True);need(R.rank()==m,'full-rank marked embedding')
    K=R.transpose()*R;A=R.transpose()*G*R;B=R.transpose()*G.inverse()*R
    F=B-K*A.inverse()*K
    rank=psd_rank(F)
    P=R*K.inverse()*R.transpose()
    coupling=(matrix.identity(QQ,n)-P)*G*R
    need((F==0)==(coupling==0),'exact equality iff the subspace reduces G')
    need(F.rank()==coupling.rank(),'Schur defect rank equals off-block coupling rank')
    J=K.inverse()*A*K.inverse()*B
    return dict(schema='MetricCompressionDefectResult-v1',status='checked',automatic_promotions=0,
                gram=encode(K),compressed_metric=encode(A),compressed_inverse=encode(B),
                inverse_compression_defect=encode(F),defect_rank=int(F.rank()),
                off_block_coupling=encode(coupling),product=encode(J),
                product_charpoly=[str(c) for c in J.charpoly().list()],
                eigenvalues_at_least_one=True,strict_greater_than_one_not_claimed=True,
                equal_to_identity=bool(F==0),native_composable=False,
                guards=['G is a finite rational positive definite matrix.',
                        'R retains the actual marked subspace; its Gram need not be identity.',
                        'Compression of the inverse differs from inverse compression unless the subspace reduces G.',
                        'The product may be non-self-adjoint; its spectrum bound uses positive similarity.',
                        'No bound on its ordinary numerical range or infinite unbounded domain follows.'])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:r=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates))
    except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:r=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(r,sort_keys=True));raise SystemExit(0 if r['status']=='checked' else 2)

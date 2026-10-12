from pathlib import Path
import json,gzip,time
from sage.all import matrix,QQ,GF
D=Path(__file__).resolve().parent
x=json.load(gzip.open(D/'work2-segment-samples-v1.json.gz','rt'));out=[]
for p in x['points']:
 N=matrix(QQ,[a['integer_periods']for a in p['sector_metrics']]);dn=matrix(QQ,[N.row(i)-N.row(0)for i in range(1,N.nrows())]);U=matrix(QQ,[a['scaled_minimizer']for a in p['sector_metrics']]);du=matrix(QQ,[U.row(i)-U.row(0)for i in range(1,U.nrows())])
 star=dn.matrix_from_columns(list(range(81)));compact=dn.matrix_from_columns(list(range(81,85)));prime=2147483647;mod=du.change_ring(GF(prime));lower=mod.rank();pr=list(mod.transpose().pivots());pc=list(mod.matrix_from_rows(pr).pivots());minor=mod.matrix_from_rows_and_columns(pr,pc).det();assert minor!=0
 result=dict(t=p['t'],sector_count=N.nrows(),all85_period_affine_rank=dn.rank(),star81_affine_rank=star.rank(),compact4_affine_rank=compact.rank(),period_differences=[[int(v)for v in r]for r in dn],cochain_rational_rank_lower_bound=lower,cochain_rational_rank_upper_bound=du.nrows(),nonzero_modular_minor={'prime':prime,'rows':pr,'columns':pc,'determinant':int(minor),'all_denominators_invertible':True})
 print('t',p['t'],'period/star/compact',result['all85_period_affine_rank'],result['star81_affine_rank'],result['compact4_affine_rank'],'cochain mod rank',lower,flush=True)
 out.append(result);(D/'work2-phase-ranks-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory387Work2PhaseRanks-v1',points=out,automatic_promotions=0)).encode(),mtime=0))
 start=time.time();exact=du.rank();assert exact>=lower;result.update(cochain_exact_affine_rank=exact,cochain_exact_rank_seconds=time.time()-start,period_zero_inside_affine_span=exact-dn.rank())
 print('exact rational cochain rank',exact,'seconds',time.time()-start,flush=True)
 (D/'work2-phase-ranks-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory387Work2PhaseRanks-v1',points=out,automatic_promotions=0)).encode(),mtime=0))

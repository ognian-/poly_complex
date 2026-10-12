from pathlib import Path
import json,gzip,hashlib
from sage.all import matrix,vector,QQ
D=Path(__file__).resolve().parent
ns={'__file__':__file__};z=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();exec(z[:z.index('out=[]')],ns)
C,A,Ar,rows=[ns[k]for k in('C','A','Ar','rows')];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
x=json.load(gzip.open(D/'work2-segment-certificate-v1.json.gz','rt'));left=x['halves'][0];right=x['halves'][1];wall=x['wall_global_winner']
uL=vector(QQ,[QQ(a)+QQ(b)for a,b in left['winner_scaled_affine_coefficients']]);uW=vector(QQ,wall['scaled_minimizer']);jump=uW-uL;period=B*jump
harm=B.transpose()*(B*B.transpose()).solve_right(period);vertical=jump-harm
assert B*vertical==0 and harm*vertical==0 and jump*jump==harm*harm+vertical*vertical
d=matrix(QQ,[[col.get(j,0)for j in range(486)]for col in C.boundary_columns(3)]);prim=d.solve_right(vector(QQ,[v*ww for v,ww in zip(vertical,w)]));assert d*prim==vector(QQ,[v*ww for v,ww in zip(vertical,w)])
# A full-observer functional normal to the quotient distinguishes vertical retained data.
observer=vertical;assert observer*harm==0 and observer*jump==vertical*vertical and vertical*vertical>0
# Actual harmonic representative at the selected wall need not satisfy minimax constraints.
p=json.load(gzip.open(D/'work2-segment-samples-v1.json.gz','rt'))['points'][1];rhs=vector(QQ,[QQ(p['radius']['periods'][i])-wall['integer_periods'][i]for i in rows]);hwall=B.transpose()*(B*B.transpose()).solve_right(rhs);R=QQ(p['radius']['feasible_radius'])
root=Path('campaign-code/theory387/root/work2-period-quotient-v1.json.gz');rootdata=json.load(gzip.open(root,'rt'))
out=dict(schema='Theory387Work2WallRetainedObserver-v1',parent_quotient_input=dict(path=str(root),sha256=hashlib.sha256(root.read_bytes()).hexdigest(),consumed_facts={'cochain_rank':rootdata['cochain_affine_rank'],'period_rank':rootdata['period_affine_rank'],'kernel_inside_span':rootdata['period_zero_affine_span_dimension'],'full_vertical_rank':rootdata['vertical_affine_rank']}),new_wall_jump={'scaled_cochain_jump':list(map(str,jump)),'all85_period_jump':list(map(str,A*vector(QQ,[j*ww for j,ww in zip(jump,w)]))),'harmonic_part':list(map(str,harm)),'vertical_part':list(map(str,vertical)),'actual486_rational_primitive':list(map(str,prim)),'squared_norm':str(jump*jump),'quotient_squared_norm':str(harm*harm),'retained_vertical_squared_norm':str(vertical*vertical),'Pythagorean_exact':True},observer={'covector':list(map(str,observer)),'on_harmonic_part':'0','on_actual_jump':str(observer*jump),'guard':'An actual retained cochain observer detects the jump component erased by the rational period quotient; this is a vector/covector pairing, not an integral canonical selector.'},wall_harmonic_representative={'scaled_cochain':list(map(str,hwall)),'max_absolute':str(max(abs(v)for v in hwall)),'minimax_radius':str(R),'inside_minimax_box':max(abs(v)for v in hwall)<=R},automatic_promotions=0)
(D/'work2-wall-observer-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('actual wall jump period and vertical parts both retained; harmonic inside box',out['wall_harmonic_representative']['inside_minimax_box'])

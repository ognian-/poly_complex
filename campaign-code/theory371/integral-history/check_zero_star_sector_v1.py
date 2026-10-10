from pathlib import Path
import json,sys,hashlib
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C,theory349_integral as P,theory359_work2 as W
from sage.all import Matrix,QQ
stars=[W.star(v)for v in range(81)]
assert all(not C.boundary(3,c)for c in stars)
coords=[C.coordinate_inclusion(3,{I:1},C.RETAINED)for I in C.AXIS_SETS[3]]
S=Matrix(QQ,81,324,lambda i,j:stars[i].get(j,0));T=Matrix(QQ,4,324,lambda i,j:coords[i].get(j,0))
bcols=C.boundary_columns(3,C.RETAINED)
D=Matrix(QQ,324,486,lambda i,j:bcols[i].get(j,0))
assert S*D==0 and T*D==0
ks=[{C.cell_address(v,I):QQ(1)/27for v in C.VERTICES}for I in C.AXIS_SETS[3]]
K=Matrix(QQ,324,4,lambda i,j:ks[j].get(i,0));assert S*K==0 and T*K==Matrix.identity(QQ,4)
rs,rd,rp=S.rank(),D.rank(),S.stack(T).rank();assert(rs,rd,rp)==(80,240,84)
assert D.augment(K).rank()==244==324-rs
out=dict(schema='Theory371CompleteZeroStarSectorRankProof-v1',status='PASS',automatic_promotions=0,actual_native_receiver='Retained C3^324, C2^486;81 already-retained star3cycles and4 coordinate3torus cycles; no native C4 created',ranks=dict(star_rows=rs,delta2=rd,full85_periods=rp,zero_star_sector=324-rs,delta2_plus_harmonics=244),exact_matrix_products=dict(star_times_delta2_zero=True,torus_times_delta2_zero=True,star_times_harmonic_zero=True,torus_times_harmonic_identity=True),rank_argument='im(delta2)+span(k_I) has dimension244 and is contained in ker(S), which also has dimension244. Therefore every real cochain with all81star periods zero has f=sum s_Ik_I+delta2psi, with s_I the actualtorus periods. Theglobalradius theorem applies to theENTIRE zero-star sector. ExactQQ ranks equal real ranks since entries rational.',full_parent_closed=False,nonzero_star_periods='All arbitrary nonzero80independent star-phase coordinates remain outside this theorem.',retained_nearest_integer_choices='At each half-integer torus phase either neighboring integer produces an optimizer; the section is multivalued at ties.',original_remaining='Classifyall84phase sectors/mixedcones, and supply original polynomial/force/metric/higher adapters.')
(O/'complete-zero-star-sector-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',ranks=out['ranks'])))

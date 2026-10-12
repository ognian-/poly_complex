from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip,time
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory384/integral-history/work2_offdiagonal_v1.py').read_text();ns={'__file__':str(D/'x.py')};exec(s[:s.index('rows=[]')],ns)
M,C,cycles,cochain=[ns[k]for k in('M','C','cycles','cochain')]
# New triangle lies across the a=b edge of384's first triangle.
rows=[]
for a,b in[(Q(7,20),Q(2,5)),(Q(2,5),Q(9,20)),(Q(39,100),Q(41,100))]:
 r=M['exact_sector']([Q(C.evaluate(cochain(a,b),z))for z in cycles],[Q(1)]*324,True);rows.append(dict(a=str(a),b=str(b),radius=str(r['radius']),primal=M['enc'](r['primal']),dual=list(map(str,r['dual']))));assert r['radius']==(a+b)/14
 print('new triangle',a,b,r['radius'],flush=True)
w=[Q(1)+Q(i%3,4)for i in range(324)];start=time.monotonic();f=cochain(Q(69,151),Q(69,151));wall=M['solve'](f,sector_budget=10000,node_budget=1000000,weights=w,allow_ppl=True)
print('wall',wall['status'],len(wall['solved_sectors']),len(wall['cut_pruned_sectors']),time.monotonic()-start,flush=True)
minima=[s for s in wall['solved_sectors']if Q(s['radius'])==Q(8,151)]
# Every residual in each exact polytope is realized by retained arithmetic contraction.
changed=[]
for den in(5,3):
 ww=[Q(1)+Q(i%3,den)for i in range(324)];rr=M['solve'](cochain(Q(9,20),Q(9,20)),sector_budget=3000,node_budget=300000,weights=ww,allow_ppl=True);changed.append(dict(weight_denominator=den,result=rr));print('weights',den,rr['status'],rr['feasible_radius'],flush=True)
out=dict(schema='Theory385Work2-v1',adjacent_triangle=rows,wall=wall,minimizing_sectors=minima,complete_residual_fibre='For each listed minimizing n: {r in R324: C*r=p-n,-R*w<=r<=R*w}. J=integer_section(n)+delta_Z b for any integral b; h=arithmetic_contraction(f-J-r)+z with delta z=0. This is an exact H-representation of every correction, including continuous residual and gauge directions; no single vertex is identified with the fibre.',literal_metric_observer='g_w=diag(w_j^-2) on R324; E(r)=sum_j(r_j/w_j)^2. Its restriction to each displayed H-polytope is the retained object metric observer. The harmonic period observer remains p-n and separates distinct n.',metric_energies=[str(sum((Q(v)/w[int(i)])**2 for i,v in s['primal']))for s in minima],changed_weights=changed,all_original_periods=85,full_parent_closed=False,automatic_promotions=0)
(D/'work2-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))

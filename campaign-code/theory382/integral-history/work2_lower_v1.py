from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,s,cycles=(M[k]for k in('C','sections','cycles'));D=Path(__file__).resolve().parent
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])]);fa=C.add((s['boundary',0],1),(s['boundary',40],-1));fb=C.add((s['boundary',1],1),(s['boundary',41],-1));ys=[]
for name,inds,axis in [('c-star',[(0,-1)],None),('d-star',[(1,-1)],None),('pair',[(0,-1),(1,-1)],None),('c-compact',[(i,-1)for i in range(0,81,3)],(81,1)),('d-compact',[(i,1)for i in range(2,81,3)],(81,1)),('pair-compact',[(i,-1)for i in range(81)if i%9<3],(82,-1))]:
 y=[Q(0)]*85
 for i,z in inds+([]if axis is None else[axis]):y[i]=z
 z=C.add(*[(cy,q)for cy,q in zip(cycles,y)if q]);norm=sum(abs(t)for t in z.values());period=[C.evaluate(f,z)for f in(harm,fa,fb)];ys.append(dict(name=name,period_const_a_b=list(map(str,period)),l1_norm=norm,cycle=M['enc'](z),cycle_coefficients=list(map(str,y))))
assert[(x['period_const_a_b'],x['l1_norm'])for x in ys]==[(['0','-1','0'],8),(['0','0','-1'],8),(['0','-1','-1'],14),(['1/9','-1','0'],27),(['1/9','0','-1'],27),(['1/10','-1','-1'],27)]
p=json.loads(gzip.decompress((D/'work2-chambers-v1.json.gz').read_bytes()));corner=p['extra_all_sector_probes'][0];assert corner['feasible_radius']=='1/16';out=dict(schema='Theory382Work2AllIntegerLowerCertificates-v1',cycles=ys,global_negative_corner=dict(a='-1/2',b='-1/2',lower='dist(1/2,Z)/8=1/16',upper='Stored actual integral J,486primitive and324residual in chambers extra probe',radius='1/16',solver_budget_stopped=True,manual_exact_lower_plus_upper_closes_this_instance=True,naive_negative_J0_extension='1/14 is strictly too large'),automatic_promotions=0);(D/'work2-lower-v1.json').write_text(json.dumps(out,indent=2));print('six exact lower cuts and independent global corner certificate')

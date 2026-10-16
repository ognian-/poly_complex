from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,gzip,importlib.util,time,os
os.chdir(Path(__file__).resolve().parents[3])
D=Path(__file__).resolve().parent; start=time.time(); results={}
def load(p):
 p=Path(p); return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_text())
def unpack(a):return matrix(ZZ,*a['shape'],{(int(i),int(j)):ZZ(v) for i,j,v in a['entries']})
def save():
 (D/'independent-integral-output-v1.json').write_text(json.dumps(dict(schema='Theory425IndependentIntegralReconstruction-v1',results=results,seconds=time.time()-start,automatic_promotions=0),indent=2,default=str)+'\n')
# Reconstruct the actual incidence/cycle input, not the optimization algorithm.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text(); ns={'__file__':__file__}; exec(src[:src.index('def metric')],ns)
A=ns['A']; rows=list(A.T.pivots()); w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]); B=A.matrix_from_rows(rows)*diagonal_matrix(w)
a=load('campaign-code/theory425/integral-history/work2-degeneracy-v1.json'); old=load('campaign-code/theory424/integral-history/work2-next-dual-v1.json'); P=PolynomialRing(QQ,'s'); s=P.gen(); R=P(a['radius']); u=vector(P,a['scaled324']); period=vector(P,a['full85_periods']); n=vector(ZZ,a['integer_periods']); lo,hi=map(QQ,a['globally_certified_interval']); act=dict(a['active_bounds']); lm=vector(P,a['multipliers']); grad=2*u+B.T*lm
assert A*vector(P,[w[i]*u[i] for i in range(324)])==period-n
assert all((R-u[i])(x)>=0 and (R+u[i])(x)>=0 for i in range(324) for x in [lo,hi])
assert all(u[i]==sg*R and all(sg*grad[i](x)<=0 for x in [lo,hi]) for i,sg in act.items())
assert all(grad[i]==0 for i in range(324) if i not in act)
y=vector(QQ,old['new_radius_dual']); assert sum(abs((A.T*y)[i])*w[i] for i in range(324))==1
assert [w[i]*(A.T*y)[i]for i in [202,18]]==[0,-QQ(5)/49] and u[18]==-R and 202 not in act
bounds=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-bounds[i]*R)(lo),(period[i]-bounds[i]*R)(hi))),floor(max((period[i]+bounds[i]*R)(lo),(period[i]+bounds[i]*R)(hi)))+1)for i in range(85)]
sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0}; assert len(sectors)==81 and sectors=={tuple(z['integer_periods'])for z in a['all_sector_duals']}
for z in a['all_sector_duals']:
 yy=vector(QQ,z['dual']); gap=yy*(period-vector(ZZ,z['integer_periods']))-R
 assert sum(abs(v)*w[i]for i,v in enumerate(A.T*yy))<=1 and gap==P(z['gap']) and min(gap(lo),gap(hi))>=0
assert P(a['energy'])==u*u
for z in a['all80_secondary_gaps']:
 g=P(z['gap']); oldg=next(x for x in old['all80_secondary_gaps']if x['index']==z['index']); assert g==P(oldg['gap'])+P(old['energy'])-u*u
 points=[lo,hi]
 if g.degree()==2 and g[2]>0 and lo<-g[1]/(2*g[2])<hi:points.append(-g[1]/(2*g[2]))
 assert min(g(x)for x in points)==QQ(z['exact_minimum'])>0
# Changed hostile: forcing the released coordinate to its old bound contradicts the unique strict-convex minimizer inside the new chamber.
mid=(lo+hi)/2; assert u[202](mid)>-R(mid)
results['work2']={'full_equations':85,'coordinates':324,'complete_sectors':81,'strict_secondary_gaps':80,'interval':[str(lo),str(hi)],'primary_forces18':True,'released202_strict_at_midpoint':True,'authority':'independent exact certificate reconstruction; inherited competing-sector energies are pinned inputs'};save();print('work2 PASS',flush=True)
# Signed maps: exact chain identities + finite-field lower bounds force rational exactness;
# exact Smith invariants of the new d2 settle new integral H1; d3 Smith is a pinned prior/new input checked below.
a=load('campaign-code/theory425/integral-history/signed22-lower-matrices-v1.json.gz'); d1,d2=unpack(a['d1']),unpack(a['d2']); b=load('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz'); d3,d4=unpack(b['d3']),unpack(b['d4']); assert d1*d2==0 and d2*d3==0
r=[M.change_ring(GF(65521)).rank()for M in [d1,d2,d3]]; assert r==[879,1512,798] and r[0]+r[1]==d1.ncols() and r[1]+r[2]==d2.ncols()
# Rational factors and integral projector are sufficient identities, stronger than a few sample fillers.
f=load('campaign-code/theory425/integral-history/signed22-filler-factors-v1.json.gz'); BB=unpack(f['rational_image_columns']); V=unpack(f['projected_preimage_columns']); Pc=unpack(f['inherited_complement_projector']); den=ZZ(f['coordinate_inverse_denominator']); Qinv=unpack(f['coordinate_inverse_numerator'])/den; inds=f['coordinate_rows']; Q=BB.matrix_from_rows(inds)
assert Pc*Pc==Pc and d4*Pc==d4 and d4*V==BB and Qinv*Q==1
assert Pc.rank()==408 and d4.change_ring(GF(65521)).rank()==408
# ker(Pc) subset ker(d4), equal dimensions, so Pc kills the whole rational kernel.
spec=importlib.util.spec_from_file_location('localfill',Path('campaign-code/theory425/integral-history/fill_signed22_v1.py')); module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
cycle_checks=[]
for seed in [41,97]:
 x=vector(ZZ,[((seed+3)*j*j+seed*j+19)%101-50 for j in range(768)]); c=d4*x; ans=module.evaluate({'schema':'Theory425Signed22CycleRequest-v1','receiver':'original-signed22-PBW-Moore-d3-kernel','cycle':list(map(int,c))}); z=vector(ZZ,ans['filler']); assert d4*z==c and z==Pc*x; cycle_checks.append({'seed':seed,'cycle_max':int(max(map(abs,c))),'filler_max':int(max(map(abs,z)))})
for mutation in ['bool','float','wrong_receiver','noncycle']:
 request={'schema':'Theory425Signed22CycleRequest-v1','receiver':'original-signed22-PBW-Moore-d3-kernel','cycle':[0]*1206}
 if mutation=='bool':request['cycle'][0]=True
 elif mutation=='float':request['cycle'][0]=0.0
 elif mutation=='wrong_receiver':request['receiver']='new-signed22'
 else:request['cycle'][next(j for j in range(d3.ncols())if d3.column(j)!=0)]=1
 try:module.evaluate(request);raise AssertionError('accepted '+mutation)
 except ValueError:pass
results['signed22']={'independent_prime':65521,'ranks':r,'chain_squares':True,'projector_rank':408,'rational_factor_identities':True,'changed_filler_checks':cycle_checks,'hostiles':['boolean','float','wrong receiver','noncycle'],'integrality_proof':'Pc integral, kills ker_Q d4 by equal kernel dimensions; inherited H3=0 supplies integral preimage x; filler is Pc x.','smith_check':'pending'};save();print('signed factor PASS; Smith new d2/d3',flush=True)
for name,M in [('d2',d2),('d3',d3)]:
 SD=M.smith_form(transformation=False); nz=[abs(ZZ(v))for v in SD.diagonal()if v]; assert all(v==1 for v in nz); results['signed22'][name+'_smith_rank']=len(nz);save();print(name,'Smith PASS',len(nz),flush=True)
results['signed22']['smith_check']='independent exact d2 and d3 invariant factors all units';save()
# C49 arithmetic, conditioned explicitly on separately reviewed geometric producer.
p=load('campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json'); base=load('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json'); M=matrix(ZZ,p['coordinates']); J=matrix(ZZ,base['basis_intersection']); SD=M.smith_form(transformation=False); assert [abs(x)for x in SD.diagonal()if x]==[1,1,1,1,1,2]
h=sum(M.rows(),zero_vector(ZZ,98))/2;assert h in ZZ**98; pair=h*J*M.T;assert list(pair)==[3,3,3,-3,-3,-3] and (h-M[0])*J*M[3]==-1
S=M.row_module().saturation().basis_matrix(); SD=(S*J*S.T).smith_form(transformation=False); assert [abs(x)for x in SD.diagonal()if x]==[1,1]
rad=(M*J*M.T).right_kernel_matrix(); assert rad.nrows()==4 and (rad*M).rank()==4
results['c49']={'condition':'geometric identification and original 98 cup coordinates require review-root acceptance','old_index':2,'saturated_pairing_nonzero_Smith':[1,1],'half_pairings':list(pair),'primitive_pair':-1,'commutator':-2,'diagonal':1,'radical_injection_rank':4};save();print('c49 PASS',flush=True)

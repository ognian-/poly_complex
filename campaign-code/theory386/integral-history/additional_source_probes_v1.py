from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import json,runpy,hashlib
from sage.all import matrix,ZZ
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('\nws=')],ns);schedule=ns['schedule'];seen={}
for w in product((3,-1),repeat=11):
 r=schedule(w)[-1];k=(r['I'],r['O']);status=tuple(r['accepted'])
 if k in seen and seen[k][1]!=status:pair=(seen[k][0],w);break
 seen[k]=(w,status)
score=[dict(word=w,trajectory=schedule(w),continued=schedule(w+(3,-1,3,-1,-1,3,3)))for w in pair]
# Actualfiniteperfectspecialization andchangedthickness.
minor=[]
for thickness in(1,2):
 x=3**thickness;A=matrix(ZZ,[[x*x,3],[0,x**3]]);S,U,V=A.smith_form();assert U*A*V==S and abs(U.det())==abs(V.det())==1
 diag=[abs(int(v))for v in S.diagonal()];valuation=lambda a:next(k for k in range(20)if a%3**(k+1));vals=[valuation(a)for a in diag];assert sum(vals)>=5
 minor.append(dict(thickness=thickness,matrix=[list(r)for r in A.rows()],Smith=diag,valuations=vals,first_minor_valuation=min(vals),determinant_valuation=sum(vals),generic_horizontal_first_minor=0,generic_horizontal_determinant=5,full_rank=2))
A=matrix(ZZ,[[6,3],[0,9]]);S,U,V=A.smith_form();diag=[abs(int(x))for x in S.diagonal()];assert diag==[3,18];images=[]
for k in range(1,7):
 im={(3**k*a%3,3**k*b%18)for a in range(3)for b in range(18)};images.append(dict(level=k,image=sorted(im),order=len(im)))
assert all(x['order']==2 for x in images[1:])
# Freshactualcoarse-lawcollisionfrominfiniteinitializedproducer.
L=runpy.run_path(str(D/'initialized_product_law_v1.py'));Vv=L['V'];M=L['M'];collision=None
for n in range(8,25):
 law=L['execute'](dict(schema='InfiniteRecorderCylinderInput-v1',probability=[2,5],steps=n,event=[]));ss=law['terminal_cylinders']
 def nextlaw(s):
  if s['control']=='S:h':return {'S:h':'1'}
  k=s['head'];known=s['work'].get(k,s['initial'].get(k));dist=Counter()
  for a,p in[(known,Q(1))]if known is not None else[(0,Q(3,5)),(1,Q(2,5))]:
   tr=Vv['transition'](M,s['control'],[str(a),s['history'].get(k,'E'),s['marks'].get(k,0)]);dist[tr['control']]+=p
  return {k:str(v)for k,v in dist.items()}
 for i,s in enumerate(ss):
  for k,t in enumerate(ss[:i]):
   if s['control']==t['control']and nextlaw(s)!=nextlaw(t):collision=dict(time=n,first=k,second=i,first_cylinder=t,second_cylinder=s,first_next=nextlaw(t),second_next=nextlaw(s),common_coarse_control=s['control']);break
  if collision:break
 if collision:break
assert collision
out=dict(schema='Theory386AdditionalSourceProbes-v1',Thompson_old_position=score,finite_minor_specialization=dict(perfect_complex='[Z3[[xi]]^2 --[[xi^2,3],[0,xi^3]]->Z3[[xi]]^2]',support='xi=0horizontal;detxi^5;bothfractionfieldranks2',horizontal_Smith_over_Q3_xi='1,xi^5',actual_vertical_rows=minor,no_Ainf_Witt_identification=True),incoming_d2=dict(actual_filtered_complex='C1=Z2infiltration2,C0=Z2infiltration0,d=A;d0=d1zeroandd2=A',matrix=[list(r)for r in A.rows()],Smith=diag,target_cokernel='Z/3+Z/18',source_kernel=0,chain_transition='multiply3onbothdegrees',finite_images=images,derived_limit='limcoker=Z/2;lim1=0byfiniteMittagLeffler. Kernel0wouldmissactualsurviving2primarytarget.',actual_SL2_source_filtration=False),coarse_law_collision=collision,actual_ruled_chart_prior=dict(map='(u,v)->(z=u/8,w=v/(1-u)),0<u,v<1/2,inretainedtotallyrealruledchart',real_Jacobian='1/(8(1-u))',coordinate_density=4,pushforward_density='32(1-u)',declared_local_geometric_measure='Euclideanarea in(z_real,w_real)coordinates,notexistingglobalKahlermetric',geometric_area='log(2)/16',same_event='u<1/4',coordinate_probability='1/2',geometric_probability='log(4/3)/log(2)',common_law_claim=False),relative_endpoint_control=dict(interval_absolute_H0='Z',two_endpoint_relative_H1='Z',two_endpoint_relative_H0=0,application='Spacetimeprismretainsbothendpointcomponents;itsrelativefundamentalclasscannotbereportedasanabsoluteH1class.'),Conduche_guard=dict(actual_comparison='Sevenaryintegralcharacter-gradedchaincomparisonnowexists',literal_unique_lift_counter='Two distinctformal2cellswithsameboundaryhaveidenticalabelianizedchainimage;forgetfulfunctorisnotdiscreteConduchewithoutretainedcelllabels/uniquecompositionlifts.',not_promoted_to_higher_category=True),automatic_promotions=0)
(D/'additional-source-probes-v1.json').write_text(json.dumps(out,default=int,indent=2));print('sourcecontrolsnewminor,d2limit,Thompson11,actualcoarsecollisiontime',collision['time'])

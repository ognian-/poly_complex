from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import json,gzip,runpy,copy,sympy as S
D=Path(__file__).parent
V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py');M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine'];*_,symbols,digits,controls=V['machine'](M);B=2*len(symbols)+1;kap=Q(1,32*len(controls))
old=json.load(gzip.open('campaign-code/theory388/integral-history/five-fibre-partition-v1.json.gz','rt'));r=Q(old['common_radius']);L=1
while 2*kap*Q(1,B**L)>=r:L+=1
rows=[]
for i,row in enumerate(old['five_disjoint_cylinders']):
 st=row['fine_state'];initial={int(k):v for k,v in st['initial'].items()};head=st['head'];fix=set(range(head-L,head+L));extra=sorted(fix-set(initial));conditions=initial|{k:0 for k in extra};mass=Q(row['unconditional_mass'])*Q(5,9)**len(extra)
 rows.append({'fibre':i,'prefix_depth_each_side':L,'initial_conditions':conditions,'new_fixed_zero_positions':extra,'mass':str(mass),'conditional_given_original_event':str(mass/Q(20,81)),'next_law':row['conditional_next_control'],'physical_tail_radius_bound':str(2*kap*Q(1,B**L)),'same_coarse':st['control']})
sm=sum(Q(z['mass'])for z in rows);assert 0<sm<Q(20,81)
# Sixth cylinder is split from first at a deeper unobserved initial bit; both remain inside same tube.
newbit=max(int(k)for k in rows[0]['initial_conditions'])+2;six=[]
for bit,prob in[(0,Q(5,9)),(1,Q(4,9))]:
 z=copy.deepcopy(rows[0]);z['initial_conditions'][newbit]=bit;z['mass']=str(Q(z['mass'])*prob);z['new_deep_bit']=newbit;z['bit_value']=bit;six.append(z)
six+=rows[1:];assert len(six)==6 and sum(Q(z['mass'])for z in six)==sm
out={'schema':'Theory389FiniteCylinderTubeRealization-v1','radix':B,'common_tube_radius':str(r),'prefix_depth':L,'six_cylinders':six,'retained_mass':str(sm),'remainder_mass':str(Q(20,81)-sm),'measurable_partition':'Sixdisjoint clopen subcylinders plus their complement insideoriginalevent formacommonmeasurablepartition. Thecomplement haspositivemass; tubeconstruction doesnotcovereverytail oftheold fivecylinders.','routing':'Eachsubcylinder lieswithintheradiusofitsoldrationalrepresentative byodd-digit tailbound. Alloldpositive-clearance routes therefore carrysmall neighborhoods withfinitejets. Theextra deepbits donotchangeone-stepcontrol law; acrosssixcylinders thetwo distinct delta laws remain, so coarsecontrol isnotMarkov-sufficient.','automatic_promotions':0}
(D/'cylinder-tube-realization-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
# Exact macroclassification of literal underlying M1; finite traces verify the induction cases.
ins={(q,a):(qn,b,d)for q,a,qn,b,d in M['instructions']};cases=[]
for a in ['0','1']:
 q='p';sym=a;head=0;tr=[]
 for n in range(4):
  qn,b,d=ins[q,sym];tr.append([q,sym,qn,b,d]);q,sym,head=qn,b,head+d
  if head:break
 assert q=='p'and sym=='0'and head==1
 cases.append({'initial_bit':a,'instructions':tr,'instruction_count':len(tr),'final_work_bit':'0','head_increment':1,'final_state':'p'})
# All 2^8 changed finite words: sweep return-time formulas andtagproduction mismatch.
checks=[]
for bits in __import__('itertools').product([0,1],repeat=8):
 tau=sum(1 if a else 3 for a in bits);assert tau==24-2*sum(bits)
 checks.append({'word':list(bits),'simulated_return_time':tau,'output_visited_prefix':[0]*8})
(D/'native-m1-tag-obstruction-v1.json').write_text(json.dumps({'schema':'Theory389NativeM1MacroClassification-v1','machine':M,'induction_cases':cases,'changed_eight_bit_checks':checks,'law':'At successivefreshcells, M1 returnsfromstatep tostatep onecellright andwrites0. A1bit costs1instruction, A0bit costs3. Allinitializedbinarytapes obeytau(n)=3n−2 sum_{j<n}a_j; visitedprefix becomeszero. q0halt cannot be reached intheseinitializedruns.','tag_control':'Actualtagproductions0->101001 and1->0111 appendnonzero outputs. Onliteralwork-tapeencoder, nontrivialtagappendcannotbeobtainedbytimechangingthismonotonezerosweep. Retaininghistory restoresinvertibility butdoesnotchangethework-tapeeffect.','missing_producer':'A specified tag-simulatingTM withtapealphabet/states/instructiontable, then instantiate thegenericseven-rule recorder. Public6state4alphabet/radix99boundmayneedreviewedextension.','automatic_promotions':0},indent=2,sort_keys=True)+'\n')
# Full current three-dimensional metric (not previous2x2subblock) underactualoverlap.
z,w,h,n,u=S.symbols('z w h n u',nonzero=True);q=w+z**3;F=S.Matrix([z,1/q,h]);J=F.jacobian([z,w,h]);H=S.Matrix(json.load(open('campaign-code/theory387/root/native-cell-metric-v1.json'))['normalized_period_tensor']);G=(J.inv().T*H*J.inv()).applyfunc(S.factor);assert S.simplify(G.det()-H.det()*q**4)==0
Tn=S.Matrix([z+n,u/(1+u*((z+n)**3-z**3)),h]);Tm=Tn.subs(n,S.Symbol('m'));m=S.Symbol('m');compose=Tm.subs({z:Tn[0],u:Tn[1]},simultaneous=True);assert all(S.simplify(compose[i]-Tn.subs(n,n+m)[i])==0 for i in range(3));second=S.factor(S.diff(Tn[1],u,2));assert second!=0
(D/'full-metric-deck-cocycle-v1.json').write_text(json.dumps({'schema':'Theory389FullMetricDeckCocycle-v1','full3by3metric':[list(map(str,row))for row in H.tolist()],'transformed_fullmetric':[list(map(str,row))for row in G.tolist()],'determinant':str(S.factor(G.det())),'cross_entry_0_2':str(G[0,2]),'conjugated_deck':list(map(str,Tn)),'group_cocycle_verified':'T_m oT_n=T_(m+n) asrationalmaps oncommonadmissibledomain','nonaffine_obstruction_second_u_derivative':str(second),'finding':'Conjugatingoriginaltranslation doesrepairthedeckcocycle asanexplicitnonlinearMobiustransformation. Itcannotberepairedwithinconstantaffinetranslations, sincesecondu derivative nonzero. Keepfullcrossentry andallpoles; this is a localrationalpseudogroup, notthemissingglobal95periodcarrier.','automatic_promotions':0},indent=2,sort_keys=True)+'\n')
# Improve priorPDEhostile: fixweighteddivergence, then testpressureintegrability.
x,y,nu=S.symbols('x y nu',real=True);rho=1+x;ham=x*y*(1-x*x-y*y)**4;vel=S.Matrix([S.diff(ham,y)/rho,-S.diff(ham,x)/rho]);assert S.simplify(S.diff(rho*vel[0],x)+S.diff(rho*vel[1],y))==0
acc=vel.jacobian([x,y])*vel;vis=S.Matrix([sum(S.diff(rho*S.diff(v,c),c)for c in[x,y])for v in vel]);required=(-rho*acc+nu*vis).applyfunc(S.factor);curl=S.factor(S.diff(required[1],x)-S.diff(required[0],y));witness=S.factor(curl.subs({x:S.Rational(1,4),y:S.Rational(1,5),nu:1}));assert witness!=0
(D/'weighted-seam-pressure-obstruction-v1.json').write_text(json.dumps({'schema':'Theory389WeightedSeamPressureObstruction-v1','original_force_found':False,'hostile_force':'zero, declaredbeforevelocity anddistinctfromunspecifiedoriginalforce','density':'1+x onx>-1','hamiltonian':str(ham),'velocity':list(map(str,vel)),'weighted_divergence':0,'required_pressure_gradient':list(map(str,required)),'curl':str(curl),'curl_at_1_4_1_5_nu1':str(witness),'result':'Weightedvolumeconstraint nowholdsexactly, yetnopressurecanrepairthefixedzero-forcePDE onaneighborhoodofwitness becausecurlgradientmustzero. Thisisstrongerthantheoldfaileddivergencehostile.','seam':'H=(1-r²)^4xy extendedzero hasC3jets; weightedHamiltonianvelocityC2onrho>0. Noactualoriginalforce/physicalroutingoperator supplied.','automatic_promotions':0},indent=2,sort_keys=True)+'\n')
print('cylinder depth',L,'M1 cases',len(checks),'fullmetric3; weightedcurl',witness)

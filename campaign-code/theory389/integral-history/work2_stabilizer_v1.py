from pathlib import Path
from fractions import Fraction as Q
import json,gzip,sys
from sage.all import matrix,ZZ,QQ
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/larger_stabilizer_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('fixed={')],ns);f0,h,tau,rho,reflection=[ns[k]for k in('f0','h','tau','rho','reflection')];h02={C.cell_address(v,(0,2)):1 for v in C.VERTICES};assert not C.delta(2,h02)and reflection(2,h02)==C.add((h02,-1))
old=json.load(gzip.open('campaign-code/theory387/integral-history/stabilizer-transition-v1.json.gz','rt'));rows=[]
for row in old['rows']:
 js=[{int(i):Q(a)for i,a in v}for v in row['all_minimizers']];fix=[v for v in js if tau(2,v)==v and rho(2,v)==v];full=[v for v in fix if reflection(2,v)==v]
 for r in[Q(-1,100),Q(0),Q(1,100)]:
  q=Q(row['q']);f=C.add((f0,1),(h,q),(h02,r));assert not C.delta(2,f)
  assert all(max(abs(a)for a in C.add((f,1),(j,-1)).values())==Q(1,2)for j in js)
  rows.append({'q':str(q),'r':str(r),'full486_minimizers':len(js),'C3_squared_fixed':len(fix),'full_stabilizer_fixed':len(full)if r==0 else len(fix),'stabilizer':'C3²xC2'if r==0 else'C3²','axis02_original_period':str(9*r),'axis23_original_period':str(9*q),'minimizer_axis02_periods':sorted(set(int(C.evaluate(j,C.coordinate_inclusion(2,{(0,2):1})))for j in js))})
# Construct invariant integralclosedclasses withminimalperiod along eachplane.
periods=[]
for I in C.AXIS_SETS[2]:
 # coefficient1 precisely when everyuntranslatedactivecoordinate equals0; translate2,3 freely.
 z={C.cell_address(v,I):1 for v in C.VERTICES if all(v[a]==0 for a in I if a not in(2,3))};assert not C.delta(2,z)and tau(2,z)==z and rho(2,z)==z
 p=int(C.evaluate(z,C.coordinate_inclusion(2,{I:1})));assert p==3**len(set(I)&{2,3});periods.append({'axes':I,'minimal_invariant_period':p,'representative':[[i,a]for i,a in sorted(z.items())]})
out={'schema':'Theory389Full486TwoParameterStabilizer-v1','receiver':'ActualC2cochains ofthe3periodicfourtorus,486coordinates','family':'f(q,r)=f0+q*h23+r*h02, q in[49/100,51/100], r in[-1/100,1/100]','rows':rows,'whole_neighborhood_proof':'Allnonzero f0coordinates lieinorientation01. At radius1/2 every02coordinate hasunique integer0 forall|r|<=1/100. Theq23choicesare0below1/2,0or1at1/2,and1above. Closednessconstraints therefore coincideexactly withthepreviouscomplete486coordinatefibres; this is anentiretwo-parameterneighborhood, notninepointsasatheorem. Radiuslower1/2 comesfromf0halfcoordinates, andlistedfibresattainit.','stabilizer_transition':'Reflectionaxes0,1 sends h02 to−h02, so it fixesactualinput exactlyatr=0 inthisneighborhood; C3²translationspersist. Reflectionswithintegeraffinecorrection cannotactatr!=0 because2rnonintegral.','invariant_H2_period_image':periods,'image_lattice_diagonal':[r['minimal_invariant_period']for r in periods],'image_proof':'ForplaneI eachtranslatedactivecoordinate contributesanorbitofsize3 inperiodsum, hence divisibility3^|I intersection{2,3}|. Displayedclosedinvariantcochains attainthatnumber, independentlyforeachofthe6planes. ThusimageisZ⊕(3Z)^4⊕9Z, distinctfromthe225dimensionalCM11tensor denominator45.','automatic_promotions':0}
(D/'work2-full486-stabilizer-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['q'],r['r'],r['full486_minimizers'],r['full_stabilizer_fixed'])for r in rows]);print(out['image_lattice_diagonal'])

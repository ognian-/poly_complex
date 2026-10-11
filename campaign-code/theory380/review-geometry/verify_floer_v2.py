"""Independent coordinate-level and hostile checks for reviewed Floer v2."""
from fractions import Fraction as Q
import importlib.util, itertools, json, pathlib, subprocess, sys, copy
P=pathlib.Path(__file__).parent; G=P.parent/'geometry'
spec=importlib.util.spec_from_file_location('reviewed',P/'toric_response_floer_v2.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
base=json.loads((G/'floer-positive-input-v1.json').read_text())
def ser(d):return [{'exponent':str(e),'coefficient':str(v)} for e,v in sorted(d.items()) if v]
cases=[]
for n in (1,2,3):
 for central in (False,True):
  for signs in itertools.product((-1,1),repeat=2*n):
   inp=copy.deepcopy(base)
   aa=[Q(i+1) for i in range(n)]
   ll=[Q(0) if central else Q(i+1,i+3) for i in range(n)]
   inp.update(hemisphere_areas=list(map(str,aa)),levels=list(map(str,ll)),holonomies_after_first_factor_conjugation=list(signs))
   got=mod.check(inp);pot={};grad=[];hess=[];coords=[]
   # Build the ordinary product toric potential directly by its facet normals.
   for j in range(2*n):
    i=j%n;left=j<n;delta=ll[i] if left else -ll[i];h=Q(signs[j])
    d={};dd={};hh={}
    for normal in (-1,1):
     area=aa[i]+normal*delta; coefficient=h**normal
     pot[area]=pot.get(area,0)+coefficient
     dd[area]=dd.get(area,0)+normal*coefficient
     hh[area]=hh.get(area,0)+coefficient
    grad.append(ser(dd));hess.append(ser(hh));coords.append({'side':'left' if left else 'right','factor':i,'holonomy_index':j})
   assert got['coordinate_order']==coords and got['holonomies']==list(map(str,signs))
   assert got['formal_Novikov_curvature']==ser(pot)
   assert got['log_gradient']==grad and got['diagonal_log_hessian']==hess
   assert got['critical']==central
   assert got['Bott_Morse_Floer_rank_over_Complex_Novikov']==(2**(2*n) if central else 0)
   assert got['strongly_unobstructed_for_declared_brane']==(not ser(pot))
   cases.append({'n':n,'central':central,'signs':signs})
# Distinct noncentral levels and signs make every output coordinate auditable.
changed=copy.deepcopy(base)
changed.update(hemisphere_areas=['2','5'],levels=['1/3','-2/7'],holonomies_after_first_factor_conjugation=[1,-1,-1,1])
(P/'floer-coordinate-changed-input-v2.json').write_text(json.dumps(changed,indent=2)+'\n')
cp=subprocess.run([sys.executable,str(P/'toric_response_floer_v2.py'),'--input',str(P/'floer-coordinate-changed-input-v2.json')],capture_output=True,text=True)
assert cp.returncode==0 and json.loads(cp.stdout)==mod.check(changed)
(P/'floer-coordinate-changed-output-v2.json').write_text(cp.stdout)
hostiles=[]
for changes in ({'action':'diagonal-S1'},{'levels':['1']},{'brane':'unmarked'},{'holonomies_after_first_factor_conjugation':[1,2]},{'hemisphere_areas':['0']},{'levels':[True]}, {'hemisphere_areas':['1e1000000000']}, {'hemisphere_areas':[1<<513]}, {'hemisphere_areas':[str(1<<513)]}, {'hemisphere_areas':['1/'+str(1<<513)]}, {'hemisphere_areas':['1'*201]}, {'hemisphere_areas':['1/-2']}, {'hemisphere_areas':['1/0']}):
 d=copy.deepcopy(base);d.update(changes)
 try:mod.check(d)
 except ValueError as e:hostiles.append({'changed':changes,'guard_rejected':str(e)})
 else:raise AssertionError(changes)
receipt={'status':'PASS','exact_coordinate_cases':len(cases),'n_values':[1,2,3],
         'all_sign_choices_per_n':True,'central_and_distinct_noncentral_levels':True,
         'changed_cli_input':'floer-coordinate-changed-input-v2.json','changed_cli_output':'floer-coordinate-changed-output-v2.json',
         'hostiles':hostiles,'array_order':'left block then right block; explicit coordinate_order emitted',
         'authority':'independent exact symbolic check; analytical Floer import remains Cho-Oh',
         'automatic_promotions':0}
(P/'floer-service-review-v2.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))

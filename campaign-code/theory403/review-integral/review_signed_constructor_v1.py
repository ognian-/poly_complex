from pathlib import Path
from fractions import Fraction as F
import importlib.util,json,hashlib,sys
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
path=Path('campaign-code/theory403/root-cantor/signed_cycle_constructor_v1.py');spec=importlib.util.spec_from_file_location('sc403',path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
signed=json.load(open('campaign-code/theory403/integral-history/signed-fold-compact-v1.json'))['signed_octic'];marks={tuple([signed['actual_F0'],'x0','x1']):[F(1),F(0)],tuple([signed['q1'],signed['q2'],signed['Wplus']]):[F(2),F(1)],tuple([signed['q1'],signed['q2'],signed['Wminus']]):[F(2),F(-1)]}
def eval_terms(terms):
 out=[F(0),F(0)]
 for t in terms:
  v=marks[tuple(t['projective_ideal'])];c=F(t['coefficient']);assert t['component_multiplicity']==1
  out=[a+c*b for a,b in zip(out,v)]
 return out
cases=[]
for aa,bb in [('0','0'),('0','1'),('17/13','-23/19'),('-4','1'),('1/3','-1/12')]:
 q=dict(schema='Theory403SignedCycleRequest-v1',marking=m.MARK,a=aa,b=bb,output_kind='rational-cycle');out=m.execute(q);target=[F(aa)+2*F(bb),F(bb)]
 assert eval_terms(out['primary'])==eval_terms(out['alternate'])==target==list(map(F,out['target_full_sector_coordinates']))
 cases.append({'input':q,'emitted_primary_and_alternative_independently_evaluated':True,'target':list(map(str,target))})
base=dict(schema='Theory403SignedCycleRequest-v1',marking=m.MARK,a='0',b='1',output_kind='rational-cycle');rejections=[]
for field,bad in [('a',True),('b',0.25),('b','1/0'),('marking','Theory294-projected-sector'),('output_kind','perfect-object-K-class')]:
 q=base|{field:bad}
 try:m.execute(q)
 except ValueError:rejections.append(field)
 else:raise AssertionError('bad input accepted')
a=m.execute(base)['alternate'];wrong_sign=[t.copy() for t in a];wrong_sign[1]['coefficient']='1';assert eval_terms(wrong_sign)!=[F(2),F(1)];assert eval_terms(a[1:])!=[F(2),F(1)]
kpath=Path('campaign-code/theory399/geometry/k3-mukai-deformation-v1.json');k=json.loads(kpath.read_text())['Mukai_data'];assert k['old_integrated_ch4']==-3 and k['new_integrated_ch4']==0 and k['old_integrated_ch4']!=2*k['new_integrated_ch4']
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out={'schema':'Theory403IndependentSignedCycleConstructorReview-v1','automatic_promotions':0,'root_adoption_required':True,'formal_kernel_checked':False,'calibrated_constructor_grade':'PASS','wrong_K_class_hostile_grade':'PASS','overall_frozen_test79_grade':'QUALIFY','cases':cases,'guard_rejections':rejections,'emitted_wrong_sign_and_lost_ambient_rejected_by_independent_full_mark_evaluator':True,'K_class_falsifier':{'old_integrated_ch4':-3,'twice_reduced_integrated_ch4':0,'source_data_independently_read':True},'remaining':'Composition with saturation components, exceptional corrections, field descent and image multiplicities; arbitrary full Betti/class recognition. Full ch3 and zero-cycle Chow classes are not determined by the integratedch4 falsifier.','pins':[pin(path),pin('campaign-code/theory403/root-cantor/signed_cycle_probe_v1.py'),pin('campaign-code/theory403/root-cantor/signed-cycle-probe-v1.json'),pin(kpath),pin('campaign-code/theory403/integral-history/signed-fold-compact-v1.json')]}
(D/'signed-constructor-addendum-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS calibrated emitted cycle alternatives and actual K-class hostile; overall79 QUALIFY')

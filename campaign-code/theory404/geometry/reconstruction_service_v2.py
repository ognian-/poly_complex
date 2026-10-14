"""Full forty-direction signed equation output in an explicitly normalized geometric marking."""
from pathlib import Path
import json,sys,importlib.util
P=Path(__file__).resolve().parent
oldp=P.parents[1]/'theory403/geometry/reconstruction_service_v1.py'
spec=importlib.util.spec_from_file_location('t403_reconstruction',oldp);old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
SCHEMA='Theory404MarkedHodgeInput-v1';MARK='rho18-S-times-Eplus-Eomega-Ctransport-diagonal-positive-v1'
INVERSE_MARK='rho18-S-times-Eplus-Eomega-Ctransport-diagonal-inverse-v1'
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','marking','coordinates'}:raise ValueError('exact keys required')
 if d['schema']!=SCHEMA or d['marking']not in(MARK,INVERSE_MARK):raise ValueError('explicit positive or inverse diagonal convention and exact geometric marking required')
 e=dict(d);e['schema']=old.SCHEMA;e['marking']=old.MARK
 # Both conventions are retained, but the old unspecified convention is never
 # inferred. Only the sixteen anti-divisor coordinates change sign.
 if d['marking']==INVERSE_MARK:
  if not isinstance(d['coordinates'],list)or len(d['coordinates'])!=134:raise ValueError('134 exact coordinates required')
  e['coordinates']=list(d['coordinates'])
  for k in range(22,38):e['coordinates'][k]=str(-old.rat(e['coordinates'][k]))
 o=old.run(e)
 if o['status']!='checked':return o
 coeff=list(map(old.rat,o['raw_projective_cycle_coefficients']));terms=[]
 for i,c in enumerate(coeff):
  if not c:continue
  if 22<=i<38:
   k=(i-22)//2;j=(i-22)%2+1
   terms.append({'cycle_id':f'R{k}_times_F{j}','coefficient':str(c),'scheme_multiplicity':1})
   for di in (0,1):terms.append({'cycle_id':f'D{di}_times_F{j}','coefficient':str(-c),'scheme_multiplicity':1})
  else:terms.append({'cycle_id':('pointS_times_A'if i==0 else'S_times_pointA'if i==1 else'W0'if i==38 else'sigma_W0'if i==39 else f'D{(i-2)//2}_times_F{(i-2)%2+1}'),'coefficient':str(c),'scheme_multiplicity':1})
 # Aggregate identical actual cycles without losing signed class corrections.
 acc={}
 for t in terms:acc[t['cycle_id']]=acc.get(t['cycle_id'],old.Q(0))+old.Q(t['coefficient'])
 port=json.load(open(P/'equation-portfolio-v2.json'));base=port.pop('base_equation_portfolio');bp=P.parents[2]/base['path'];b=bp.read_bytes()
 import hashlib
 if len(b)!=base['bytes'] or hashlib.sha256(b).hexdigest()!=base['sha256']:raise ValueError('changed inherited equation portfolio')
 merged=json.loads(b);merged.update(port);port=merged;rows=[]
 for name,c in sorted(acc.items()):
  if not c:continue
  field=port['coefficient_field']
  if name.startswith('R'):
   rj,fj=name.split('_times_F');r=port['anti_divisors'][int(rj[1:])];eq=r['R_equations_on_S']+port['F'+fj+'_ideal'];field=r['coefficient_field']
  elif name.startswith('D'):
   dj,fj=name.split('_times_F');eq=port['invariant_divisors'][int(dj[1:])]['equations_on_S']+port['F'+fj+'_ideal']
  else:eq=port[{'pointS_times_A':'pointS_ideal','S_times_pointA':'pointA_ideal','W0':'W0_ideal','sigma_W0':'sigma_W0_ideal'}[name]]
  rows.append({'cycle_id':name,'coefficient':str(c),'coefficient_field':field,'ambient':port['ambient'],'ideal_generators':port['ambient_ideal']+eq,'dimension':2,'multiplicity':1,'saturation':'The displayed conic/product ideals are already irrelevant-saturated by the product-prime proof; graph ideals are the inherited saturated closures.'})
 basis=list(o['complete40_basis_coefficients'])
 if d['marking']==INVERSE_MARK:
  for k in range(22,38):basis[k]=str(-old.rat(basis[k]))
 return {'schema':'Theory404MarkedHodgeOutput-v1','status':'checked','marking':d['marking'],'complete40_basis_coefficients':basis,'Poincare_convention':'positive diagonal'if d['marking']==MARK else'inverse diagonal','full_marked_residual_zero':True,'projective_ideal_output_complete':True,'constructor_domain_dimension':40,'signed_ideal_cycles':rows,'pending_anti_divisor_product_indices':[],'original_Betti_input_adapter':False,'old_unspecified_Poincare_adapter':False,'integral_generation':False,'new_general_Hodge_theorem':False,'automatic_promotions':0}
def strict(text):
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d:raise ValueError('duplicate JSON key')
   d[k]=v
  return d
 return json.loads(text,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
if __name__=='__main__':
 try:
  d=strict(sys.stdin.read());o=run(d);print(json.dumps(o,sort_keys=True));sys.exit(0 if o['status']=='checked'else 2)
 except (ValueError,TypeError,ZeroDivisionError,KeyError)as e:print(json.dumps({'status':'rejected','reason':str(e),'automatic_promotions':0}));sys.exit(2)

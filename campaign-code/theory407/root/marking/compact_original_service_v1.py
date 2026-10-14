"""Full rational Hodge-to-equations on the fixed original compact134 marking.

Actual geometric operands and their independent coordinate comparisons are
required pinned inputs. This is a callable adapter, not a native atlas rule.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from math import lcm
import argparse, importlib.util, json
D=Path(__file__).resolve().parent;ROOT=D.parents[3]
SCHEMA='Theory407CompactOriginalRequest-v1'
MARK='Theory407-original20-Pham-plus-oriented-boundary2-rational-v1'
PINS_DIGEST='d0a0f3027d0a34a7cfb4fb30e75a8ba72ac0fa1cca8ccb689ea0483989d43164'
spec=importlib.util.spec_from_file_location('t407_product',D/'original_product_service_v1.py');base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
need=base.need;mm=base.mm;enc=base.encoded

def run(req):
 fields={'schema','source_marking','elliptic_marking','embedding','end_classes','divisor_tensors','transverse_tensor'}
 need(type(req)is dict and set(req)==fields,'Exact request fields required')
 need(req['schema']==SCHEMA,'Wrong schema')
 need(req['source_marking']==MARK and req['elliptic_marking']==base.ELLIPTIC,'Wrong compact or elliptic marking')
 need(req['embedding']=='explicit-complex-conic-catalog-and-positive-i-cuberoot3','Wrong declared complex embeddings')
 need(type(req['end_classes'])is list and len(req['end_classes'])==2,'Two end coefficients required')
 ends=list(map(base.rational,req['end_classes']));A=base.matrix(req['divisor_tensors'],22,2);B=base.matrix(req['transverse_tensor'],22,4)
 vals=ends+[x for row in A+B for x in row];den=lcm(*(x.denominator for x in vals))
 need(den<=10**6 and all(abs(x*den)<=10**6 for x in vals),'Common denominator and scaled numerator bounds exceeded')
 raw=(D/'compact-dependencies-v1.json').read_bytes();need(sha256(raw).hexdigest()==PINS_DIGEST,'Changed dependency manifest')
 for p in json.loads(raw)['dependencies']:
  b=(ROOT/p['path']).read_bytes();need(len(b)==p['bytes'] and sha256(b).hexdigest()==p['sha256'],'Changed compact dependency: '+p['path'])
 data=json.loads((D/'compact-original-marking-data-v1.json').read_bytes())
 AA=mm(data['original20_to_K16_D4'],A[:20]);BB=mm(data['original20_to_K16_D4'],B[:20])
 if any(x for row in BB[16:]+B[20:] for x in row):
  return dict(status='rejected',reason='Sigma-invariant or boundary divisor tensor W has no rational Hodge class on this fixed receiver.',automatic_promotions=0)
 q=dict(schema=base.SCHEMA,source_marking=base.SOURCE,elliptic_marking=base.ELLIPTIC,embedding=base.EMBEDDING,end_classes=list(map(str,ends)),divisor_tensors=enc(AA[:16]),transverse_tensor=enc(BB[:16]))
 out=base.run(q)
 if out['status']=='rejected':return dict(status='rejected',reason='Original K16 block fails exact Hodge criterion.',K16_response=out,automatic_promotions=0)
 residual=[[Q(x)for x in row]for row in out['remaining_class']['divisor_tensors']]
 cc=mm(data['tauplus_difference_coordinate_map_4_by16'],residual)
 restored=mm(list(map(list,zip(*data['tauplus_difference_original16']))),cc)
 need(restored==residual,'Tauplus residual reconstruction failed')
 six=mm(list(map(list,zip(*data['tauplus_difference_to_six_conics']))),cc)
 port=json.loads((ROOT/'campaign-code/theory403/geometry/equation-portfolio-v1.json').read_bytes());cycles=out['signed_ideal_cycles']
 def add(ident,coefficient,ideal,field,j):
  if coefficient:
   cycles.append(dict(cycle_id=ident,coefficient=str(coefficient),coefficient_field=field,ambient=port['ambient'],variables=port['variables'],ideal_generators=port['ambient_ideal']+ideal+port['F%d_ideal'%(j+1)],dimension=2,multiplicity=1,saturation='Irrelevant-saturated reduced divisor times the specified smooth elliptic factor and reduced origin.',elliptic_factor_divisor='F%d'%(j+1)))
 for n in range(6):
  fam,k=divmod(n,3);c='(-1)*zeta3^%d'%k if fam==0 else '(-cube_root_3/3)*zeta3^%d'%k
  alpha='(i/(%s))'%c if fam==0 else '(i/(3*(%s)))'%c
  ideal=['(%s)*u^2-t*z'%c,'V-(%s)*u*(t^2%s2*z^2)'%(alpha,'-'if fam==0 else '+')]
  field=dict(symbols=['i','zeta3','cube_root_3'],relations=['i^2+1','zeta3^2+zeta3+1','cube_root_3^3-3'],embedding='i=positive imaginary unit; zeta3=exp(2pi*i/3); cube_root_3=positive real cube root3')
  for j in range(2):add('tauplus-conic%d-F%d'%(n,j+1),six[n][j],ideal,field,j)
 for j in range(2):
  for n,a in enumerate([-1,0,1,2]):
   q=AA[16+n][j];field=dict(symbols=['i'],relation='i^2+1',embedding='positive imaginary unit')
   add('branch%d-F%d'%(a,j+1),q,['t-(%d)*z'%a,'V-i*u^3'],field,j)
   add('branchminus2-correction%d-F%d'%(n,j+1),-q,['t+2*z','V-i*u^3'],field,j)
  for n,sgn in enumerate(['-','+']):add('boundary%d-F%d'%(n,j+1),A[20+n][j],['z','V%si*u^3'%sgn],dict(symbols=['i'],relation='i^2+1',embedding='positive imaginary unit'),j)
 backA=mm(data['K16_D4_to_original20'],AA);backB=mm(data['K16_D4_to_original20'],BB)
 need(backA==A[:20] and backB==B[:20],'Original20 inverse coordinate check failed')
 return dict(schema='Theory407CompactOriginalResponse-v1',status='checked',automatic_promotions=0,source_marking=MARK,elliptic_marking=base.ELLIPTIC,input_coordinate_count=134,rational_hodge_domain_dimension=40,equation_domain_dimension=40,full_original134_rational_adapter=True,complete_requested_class=True,exact_constructed_class_identity=True,constructed_class=dict(end_classes=list(map(str,ends)),divisor_tensors=enc(A),transverse_tensor=enc(B)),remaining_class_zero=True,signed_ideal_cycles=cycles,coefficient_symbols_local_to_each_cycle=True,tauplus_difference_coefficients=enc(cc),branch_difference_coefficients=enc(AA[16:]),boundary_coefficients=enc(A[20:]),original22_basis_index_in_unimodular_K3=5,full_integral_gluing_matrix=False,integral_full_Hodge_generation=False,compatible_family_marking=False,old_joint_Hensel_embedding=False,native_composable=False,all_signed_coefficients_integral=all(Q(c['coefficient']).denominator==1 for c in cycles),scope='Fixed characteristic-zero a2 K3 times the pinned two elliptic curves; rational original20 Pham plus two oriented boundary classes. No general-variety, family or integral Hodge claim.',dependency_manifest_sha256=PINS_DIGEST)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  raw=Path(args.input).read_bytes();need(len(raw)<=65536,'Input byte bound exceeded')
  req=json.loads(raw,object_pairs_hook=base.pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
  out=run(req);print(json.dumps(out,sort_keys=True));raise SystemExit(0 if out['status']=='checked' else 2)
 except (ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError,RecursionError) as exc:
  print(json.dumps(dict(status='rejected',reason=str(exc),automatic_promotions=0)));raise SystemExit(2)

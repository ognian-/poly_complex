"""Strict local checked constructions; neither root admission nor native atlas mutation."""
import json,sys,re,hashlib
from pathlib import Path
from fractions import Fraction
D=Path(__file__).parent

def run(req):
 if not isinstance(req,dict):raise ValueError('object required')
 kind=req.get('kind')
 if kind=='sheetflip':
  if set(req)!={'kind','catalog_id','surface'}:raise ValueError('exact sheetflip keys required')
  if req['surface']!='V2=tz(t2-z2)(t2-4z2)-u6':raise ValueError('wrong actual surface')
  if not isinstance(req['catalog_id'],str):raise ValueError('literal catalogue identifier required')
  cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];by={r['id']:r for r in cat}
  if req['catalog_id']not in by:raise ValueError('unknown actual support')
  v=lambda r:list(map(Fraction,r['NS_coordinates']));H=[a+b for a,b in zip(v(by['branch-0-sheet1']),v(by['branch-0-sheet-1']))];r=by[req['catalog_id']];deg=1 if r['id'].startswith('branch')else 2
  w=[str(deg*a-b)for a,b in zip(H,v(r))];orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))['new_class_rows'];hits=[i for i,q in enumerate(orb)if list(map(Fraction,q['class_vector']))==list(map(Fraction,w))]
  return dict(status='PASS',actual_ideal=[s.replace('V','(-V)')for s in r['ideal_generators']],coefficient_field=r['coefficient_field'],original_NS18=w,missing132_indices=hits,multiplicity=1,construction='actual deckV→−V; classdegree*H−C',full132_complete=False)
 if kind=='octic-class':
  if set(req)!={'kind','weights64','branch_k'}:raise ValueError('exact octic keys required')
  if type(req['branch_k'])is not int or req['branch_k']not in[1,2]:raise ValueError('only exact retained branches1,2')
  w=req['weights64']
  if not isinstance(w,list)or len(w)!=64:raise ValueError('64 rational coefficients required')
  if any(not isinstance(c,str)or len(c)>200 or not re.fullmatch(r'-?\d+(?:/[1-9]\d*)?',c)for c in w):raise ValueError('bounded rational strings required')
  from sage.all import QQ,matrix,vector
  ww=vector(QQ,w);raw=json.load(open(D/'octic-higher-jets-output-v1.json'));B=matrix(QQ,raw['bivariate_kernel']);old=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'));row=next(t for t in old['tangent_checks']if t['k']==str(req['branch_k']));V=matrix(QQ,[row['v0_weights'],row['v1_weights']]);constant=ww in B.row_space();curved=ww in B.stack(V).row_space()
  return dict(status='PASS',constant_all_parameter_Hodge=constant,retained_curved_branch_Hodge=curved,class_scope='actual64presentations andtheir36rationalclassspan',algebraicity_authority='separatewrittenproof pendingrootadjudication'if curved else'not asserted',new_native_equations_generated=False,original_integral_marking_supplied=False)
 raise ValueError('unknown kind')
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one inputJSON path required')
  req=json.load(open(sys.argv[1]));out=run(req);out.update(automatic_promotions=0,atlas_mutations=0,native_composable=False,root_adjudicated=False);print(json.dumps(out,indent=2))
 except (ValueError,TypeError,KeyError,ZeroDivisionError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)

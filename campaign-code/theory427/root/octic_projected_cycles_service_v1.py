"""Explicit central-fiber cycle equations for rational projected seed combinations."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[3]
PATH='campaign-code/theory427/root/octic-projected-ideals-output-v1.json'
PIN='ec582f5c3a00d00b746e28cbaf3b11bf3ce774b72628ae0cf609a3a20bf448e6'
RECEIVER='actual-central-octic-four-projected-seed-cycles'
def need(v,s):
 if not v:raise ValueError(s)
def run(r):
 need(type(r)is dict and set(r)=={'schema','receiver','coefficients'},'Exact request fields required')
 need(r['schema']=='Theory427ProjectedOcticRequest-v1'and r['receiver']==RECEIVER,'Wrong schema or actual central receiver')
 cs=r['coefficients'];need(type(cs)is list and len(cs)==4,'Four rational seed coefficients required')
 vals=[]
 for s in cs:
  need(type(s)is str and len(s)<=40,'Canonical rational strings required');q=Q(s)
  need(str(q)==s and abs(q.numerator)<=1000000 and q.denominator<=1000000,'Bounded canonical rational required');vals.append(q)
 p=ROOT/PATH;need(sha256(p.read_bytes()).hexdigest()==PIN,'Changed equation/class dependency');d=json.loads(p.read_text())
 out=[]
 for row in d['cycle_equations']:
  a=vals['ABCD'.index(row['label'])]*Q(row['weight'])
  if a:out.append(dict(seed=row['label'],orbit=[row['l1'],row['l2']],coefficient=str(a),ideal=row['ideal'],complete_intersection_degrees=row['complete_intersection_degrees'],scheme_dimension=2,degree=16,full_primitive_polynomial=row['full_primitive_polynomial']))
 return dict(schema='Theory427ProjectedOcticResponse-v1',status='CHECKED-INSTANCE',receiver=RECEIVER,coefficient_field=d['field'],seed_coefficients=cs,cycle_equations=out,class_certificate='The sum of fundamental cycle classes is the requested rational linear combination of eA,eB,eC,eD; full primitive residue polynomials and hyperplane cancellation checked on actual ideal transforms.',curved_branch_equations=False,individual_support_reduction=False,native_composable=False,automatic_promotions=0,guards=d['guards'])
def parse(raw):
 def pairs(xs):
  d={}
  for k,v in xs:need(k not in d,'Duplicate JSON field');d[k]=v
  return d
 need(len(raw)<=4000,'Input byte cap4000')
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('Nonfinite JSON')))
if __name__=='__main__':
 try:
  p=Path(sys.argv[1]);raw=p.read_bytes();out=run(parse(raw));need(p.read_bytes()==raw,'Caller changed');print(json.dumps(out,indent=2))
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError,OSError) as e:
  print(json.dumps(dict(status='GUARDED-REFUSAL',reason=str(e),automatic_promotions=0)));sys.exit(2)

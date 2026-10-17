from pathlib import Path
import json,sys,hashlib
D=Path(__file__).resolve().parent

def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','word','homology84','claim'}or q['schema']!='Theory428AffineQ8Request-v1'or q['receiver']!='original-U-affine-Q8-full84'or q['claim']!='declared-affine-action':raise ValueError('exact receiver, schema and scoped claim')
 w,v=q['word'],q['homology84']
 if type(w)is not list or len(w)>16 or any(type(t)is not int or not 0<=t<8 for t in w)or type(v)is not list or len(v)!=84 or any(type(t)is not int or abs(t)>100 for t in v):raise ValueError('bounded word and integral84vector')
 p=D/'affine-q8-full-output-v1.json';pins=json.load(open(D/'service-pins-v1.json'));assert hashlib.sha256(p.read_bytes()).hexdigest()==pins[p.name]['sha256'],'changed receiver evidence'
 data=json.loads(p.read_bytes());g=0
 for h in w:g=data['group_multiplication'][g][h]
 F=data['rows'][g]['full84'];ans=[sum(a*b for a,b in zip(row,v))for row in F]
 return dict(status='PASS',group_element=g,homology84_image=ans,compact_to_residue_extension_retained=True,cohomology_variance='pullbackisFtranspose, notthishomologymultiplication',original_arithmetic_action_identified=False,automatic_promotions=0)
if __name__=='__main__':
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate key')
    d[k]=v
   return d
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>10000:raise ValueError('size cap')
  q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));o=execute(q)
 except(ValueError,KeyError,TypeError,OSError,AssertionError)as e:o=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(o))

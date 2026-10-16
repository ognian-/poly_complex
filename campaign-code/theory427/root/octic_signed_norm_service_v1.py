"""Integral preimages for the literal homological rank300 signed target norm."""
from hashlib import sha256
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[3]
PATH='campaign-code/theory427/root/octic-signed-norm-output-v1.json'
PIN='a8cfb95a4d2e44e4fa412031dd90379641d6e7f94b49cf14bd411c61c2d73594'
RECEIVER='actual-A7-tensor-four-minus-character-integral-target'
def need(v,s):
 if not v:raise ValueError(s)
def run(r):
 need(type(r)is dict and set(r)=={'schema','receiver','target_coefficients'},'Exact request fields required')
 need(r['schema']=='Theory427SignedNormRequest-v1'and r['receiver']==RECEIVER,'Wrong schema or homological target receiver')
 cs=r['target_coefficients'];need(type(cs)is list and len(cs)<=300,'Sparse coefficient list required');a={}
 for row in cs:
  need(type(row)is list and len(row)==2,'Index/coefficient pairs required');i,c=row
  need(type(i)is int and type(c)is int and 0<=i<300 and 0<abs(c)<=1000000 and i not in a,'Unique bounded nonzero integer entries required');a[i]=c
 need(list(a)==sorted(a),'Sorted sparse entries required')
 p=ROOT/PATH;need(sha256(p.read_bytes()).hexdigest()==PIN,'Changed literal norm/preimage data');d=json.loads(p.read_text())
 target_pin=d['target_input'];p=ROOT/target_pin['path'];need(sha256(p.read_bytes()).hexdigest()==target_pin['sha256'],'Changed integral target basis');target=json.loads(p.read_text())
 v={}
 for i,j,c in d['lifts_sparse']:
  if i in a:v[j]=v.get(j,0)+a[i]*c
 v={i:c for i,c in v.items()if c}
 norm=[0]*512;expected=[0]*512
 for i,j,c in d['norm_sparse']:
  if i in v:norm[j]+=v[i]*c
 for i,j,c in target['kernel']['basis_sparse']:
  if i in a:expected[j]+=a[i]*c
 need(norm==expected,'Exact signed norm identity failed')
 return dict(schema='Theory427SignedNormResponse-v1',status='CHECKED-INSTANCE',receiver=RECEIVER,target_coefficients=cs,target_orbit_coordinates=expected,preimage_tensor_coefficients=[[i,c]for i,c in sorted(v.items())],tensor_basis=d['tensor_basis'],norm=d['norm'],exact_identity_verified=True,coefficients_integral=True,native_composable=False,automatic_promotions=0,guards=d['guards']+['Literal homological A7 target. The cohomological dual has an abstract source-backed surjectivity proof, not this unmarked coordinate identification.'])
def parse(raw):
 def pairs(xs):
  d={}
  for k,v in xs:need(k not in d,'Duplicate JSON field');d[k]=v
  return d
 need(len(raw)<=12000,'Input byte cap12000')
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('Nonfinite JSON')))
if __name__=='__main__':
 try:
  p=Path(sys.argv[1]);raw=p.read_bytes();out=run(parse(raw));need(p.read_bytes()==raw,'Caller changed');print(json.dumps(out,indent=2))
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError,OSError) as e:
  print(json.dumps(dict(status='GUARDED-REFUSAL',reason=str(e),automatic_promotions=0)));sys.exit(2)

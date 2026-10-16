"""Source2610.02987 half-unit correction on actual signed22 cochains.
The caller supplies the lifting cocycle and coefficient primitive. No unknown
integral membership, lifting-volume optimum or geometric map is inferred.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import gzip,json,sys
ROOT=Path(__file__).resolve().parents[3]
P=ROOT/'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz'
PIN='a6d7e7a0de4e1baef4724651458225ca6a995f570c38b97bdcdf8de212193066'
def load():
 b=P.read_bytes()
 if sha256(b).hexdigest()!=PIN:raise ValueError('original differentials changed')
 d=json.loads(gzip.decompress(b));return d['d3'],d['d4']
def transpose_apply(M,x):
 if len(x)!=M['shape'][0]:raise ValueError('cochain domain')
 y=[F(0)]*M['shape'][1]
 for i,j,a in M['entries']:
  if x[i]:y[j]+=a*x[i]
 return y
def vector(xs,n):
 if type(xs)is not list or len(xs)!=n:raise ValueError('cochain dimension')
 out=[]
 for x in xs:
  if type(x)is not list or len(x)!=2 or any(type(v)is not int for v in x) or abs(x[0])>10**6 or not 1<=x[1]<=10**6:raise ValueError('bounded canonical rational')
  q=F(*x)
  if [q.numerator,q.denominator]!=x:raise ValueError('noncanonical rational')
  out.append(q)
 return out
def pack(x):return [[v.numerator,v.denominator]for v in x]
def evaluate(request):
 if type(request)is not dict or set(request)!={'schema','receiver','f','g','primitive'} or request['schema']!='Theory425IntegralCochainCorrectionRequest-v1' or request['receiver']!='original-signed22-dual-d3-d4':raise ValueError('exact signed22 dual receiver required')
 d3,d4=load();f=vector(request['f'],1206);g=vector(request['g'],1206);v=vector(request['primitive'],2310)
 if any(transpose_apply(d4,g)):raise ValueError('supplied lifting cochain is not a cocycle')
 h=[x-(x+F(1,2)).__floor__()for x in v]
 assert all(abs(x)<=F(1,2)for x in h)
 dh=transpose_apply(d3,h);corrected=[a-b+c for a,b,c in zip(f,g,dh)]
 if any(x.denominator!=1 for x in corrected):raise ValueError('primitive does not match the coefficient cocycle; integral-valued coboundary alone is insufficient')
 target=transpose_apply(d4,f)
 if transpose_apply(d4,corrected)!=target:raise ValueError('original coboundary identity failed')
 sums=[0]*d3['shape'][1]
 for i,j,a in d3['entries']:sums[j]+=abs(a)
 norm=max(sums);gnorm=max(map(abs,g));error=max(abs(a-b)for a,b in zip(corrected,f));bound=gnorm+F(norm,2)
 assert error<=bound
 return dict(schema='Theory425IntegralCochainCorrectionResponse-v1',status='checked-instance',integral_filler=[int(x)for x in corrected],coboundary=pack(target),correction_norm=pack([error])[0],certified_bound=pack([bound])[0],lifting_cocycle_norm=pack([gnorm])[0],boundary_l1_operator_norm=norm,automatic_promotions=0,native_composable=False,guards=['Exact original marked signed22 dual cochain receiver with supplied cocycle/primitive only.','Uses the actual supplied cocycle norm, not a computed optimal or global cohomological lifting volume.','No affine geometric comparison, arbitrary higher-strand filler or automatic integral membership.'])
def run_tests():
 d3,d4=load();byrow={}
 for i,j,a in d4['entries']:byrow.setdefault(i,[]).append((j,a))
 comp={}
 for i,j,a in d3['entries']:
  for k,b in byrow.get(j,[]):comp[i,k]=comp.get((i,k),0)+a*b
 assert not any(comp.values())
 cases=[]
 for idx,den in enumerate([2,3,5,7]):
  v=[F(0)]*2310;u=[F(0)]*2310
  for j in [2,11,31,157,381,1200,2309]:v[j]=F((idx+2)*(j%11+1),den)
  if idx==3:u[19]=F(3,5);u[63]=F(-2,7)
  g=transpose_apply(d3,u);fv=transpose_apply(d3,v);z=[F(0)]*1206;z[7]=idx+1;z[31]=-2*idx-1
  f=[a+b+c for a,b,c in zip(z,g,fv)]
  req=dict(schema='Theory425IntegralCochainCorrectionRequest-v1',receiver='original-signed22-dual-d3-d4',f=pack(f),g=pack(g),primitive=pack([-x for x in v]))
  out=evaluate(req);assert any(F(*x)for x in out['coboundary'])
  cases.append(dict(case=idx,denominator=den,lifting_cocycle_nonzero=bool(idx==3),nonzero_integral_coboundary=True,correction_norm=out['correction_norm'],bound=out['certified_bound'],operator_norm=out['boundary_l1_operator_norm'],output_sha256=sha256(json.dumps(out,sort_keys=True).encode()).hexdigest()))
 Path(__file__).with_name('integral-cochain-correction-request-v1.json').write_text(json.dumps(req,sort_keys=True,separators=(',',':'))+'\n')
 base=req;hostiles=[];active_primitive_row=d3['entries'][0][0];active_cocycle_row=d4['entries'][0][0]
 for label,mut in [('wrong-receiver',lambda r:r.update(receiver='arbitrary-affine-complex')),('boolean',lambda r:r['f'].__setitem__(0,[True,1])),('noncanonical',lambda r:r['f'].__setitem__(0,[2,2])),('false-primitive',lambda r:r['primitive'].__setitem__(active_primitive_row,pack([F(*r['primitive'][active_primitive_row])+F(1,13)])[0])),('noncocycle',lambda r:r['g'].__setitem__(active_cocycle_row,pack([F(*r['g'][active_cocycle_row])+1])[0]))]:
  r=json.loads(json.dumps(base));mut(r)
  try:evaluate(r)
  except ValueError as e:hostiles.append(dict(case=label,status='REJECT',reason=str(e)))
  else:raise AssertionError(label)
 # Integral-valued coboundary is weaker than integral coboundary: Z --2--> Z.
 assert 2*F(1,2)==1 and 1%2!=0
 source=ROOT.parent/'poly-assist/sources/arxiv/2610.02987/source/chainext.tex';sb=source.read_bytes()
 assert sha256(sb).hexdigest()=='19320b5a9e407e208de3645e6a211013f408842d79842106e50854df749850d4'
 out=dict(schema='Theory425SourceIntegralCochainCorrectionProbe-v1',status='PASS',source=dict(path=str(source),sha256=sha256(sb).hexdigest(),bytes=len(sb),lines=[956,1029]),source_mechanism='Proposition integral cohomological fillings: ftilde=f-g+delta htilde with half-unit coefficient representatives',original_differentials=dict(path=str(P.relative_to(ROOT)),sha256=PIN,bytes=P.stat().st_size),chain_identity_checked=True,changed_valid_cases=cases,hostiles=hostiles,torsion_control='In Z--2-->Z, delta(1/2)=1 is integral-valued but has no integral preimage by parity; no bounded enumeration is used as the proof.',native_ports=0,new_public_registry_services=0,root_adjudicated=True,automatic_promotions=0,scope='New reusable certificate-supplied cochain correction on actual marked signed22; four changed cases include a nonzero lifting cocycle and five strict refusals. This does not compute the optimal cohomological lifting volume or close the original affine comparison.',remaining='Construct supplied cocycle/primitive automatically for more original receivers, bound their lifting volumes, and supply original affine/geometric chain maps.')
 q=Path(__file__).with_name('integral-cochain-correction-output-v1.json');q.write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n');print(json.dumps({'status':'PASS','output':str(q.relative_to(ROOT)),'sha256':sha256(q.read_bytes()).hexdigest(),'positive_cases':len(cases),'hostiles':len(hostiles)}))
if __name__=='__main__':
 if len(sys.argv)==1:run_tests()
 elif len(sys.argv)==2:
  try:
   raw=Path(sys.argv[1]).read_bytes()
   if len(raw)>250000:raise ValueError('bounded request')
   def pairs(xs):
    out={}
    for k,v in xs:
     if k in out:raise ValueError('duplicate key')
     out[k]=v
    return out
   request=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
   print(json.dumps(evaluate(request),sort_keys=True,separators=(',',':')))
  except (ValueError,TypeError,KeyError) as exc:
   print(json.dumps({'status':'REJECT','reason':str(exc),'automatic_promotions':0}));sys.exit(2)
 else:raise SystemExit('Usage: integral_cochain_correction_v1.py [REQUEST.json]')

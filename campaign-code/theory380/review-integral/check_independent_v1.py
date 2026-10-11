from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
import json,gzip,sys,importlib.util,hashlib,subprocess
sys.dont_write_bytecode=True
ROOT=Path.cwd();OUT=ROOT/'campaign-code/theory380/review-integral';P=ROOT/'campaign-code/theory380/integral-history'
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
sys.path.insert(0,str(ROOT/'apoly'));import theory348_integral as C
V=list(product(range(3),repeat=4));AX={k:list(combinations(range(4),k)) for k in range(5)}
CELLS={k:list(product(V,AX[k])) for k in range(5)};IDX={k:{c:i for i,c in enumerate(cs)}for k,cs in CELLS.items()}
def d(h,k):
 r={}
 for z,(a,I) in enumerate(CELLS[k+1]):
  v=Q()
  for j,i in enumerate(I):
   J=I[:j]+I[j+1:];aa=tuple((x+(t==i))%3 for t,x in enumerate(a))
   v+=(-1)**j*(h.get(IDX[k][aa,J],0)-h.get(IDX[k][a,J],0))
  if v:r[z]=v
 return r
S=C.top_dual(79);assert all(C.decode_cell(k,i)==c for k in range(4)for i,c in enumerate(CELLS[k]))
section_rows=[sum(abs(s.get(i,0)) for s in S.values())for i in range(324)]
assert max(section_rows)==28
W=json.load(gzip.open(P/'work2-half-square-v1.json.gz','rt'))
decode=lambda p:{i:Q(q)for i,q in p}
def original(a,b):
 harm={IDX[3][v,I]:q/27 for v in V for I,q in zip(AX[3],map(Q,['1/9','-1/10','1/11','-1/12']))}
 for label,c in [(0,a),(1,b),(40,-a),(41,-b)]:
  for i,q in S['boundary',label].items():harm[i]=harm.get(i,0)+c*q
 return harm
norm=lambda r:max(map(abs,r.values()),default=Q())
def radius(a,b):
 M=max(a,b);return max(Q(1,243),M/8,min((a+b)/14,(1-M)/8))
checks=[]
for reg in W['regions']:
 js=[];hs=[];rs=[]
 for v in reg['vertices']:
  a,b=Q(v['a']),Q(v['b']);J,h,r=map(lambda k:decode(v[k]),['integral_J','primitive','residual']);f=original(a,b);dh=d(h,2)
  assert all(f.get(i,0)==J.get(i,0)+dh.get(i,0)+r.get(i,0)for i in range(324))
  assert norm(r)==Q(v['radius'])==radius(a,b)
  assert all(q.denominator==1 for q in J.values());js.append(J);hs.append(h);rs.append(r)
 assert all(J==js[0]for J in js)
 # A new interior barycenter uses asymmetric coefficients, preserving fixed J.
 w=[Q(i+1,sum(range(1,len(hs)+1)))for i in range(len(hs))]
 a=sum(wi*Q(v['a'])for wi,v in zip(w,reg['vertices']));b=sum(wi*Q(v['b'])for wi,v in zip(w,reg['vertices']))
 h={i:sum(wi*z.get(i,0)for wi,z in zip(w,hs))for i in range(486)};r={i:sum(wi*z.get(i,0)for wi,z in zip(w,rs))for i in range(324)}
 assert norm(r)<=radius(a,b)
 f=original(a,b);dh=d(h,2);assert all(f.get(i,0)==js[0].get(i,0)+dh.get(i,0)+r.get(i,0)for i in range(324))
 cent={i:q-(q+Q(1,2)).numerator//(q+Q(1,2)).denominator for i,q in h.items()};integerh={i:q-cent[i]for i,q in h.items()};di=d(integerh,2)
 assert all(q.denominator==1 for q in di.values());error={i:f.get(i,0)-js[0].get(i,0)-di.get(i,0)for i in range(324)};assert norm(error)<=radius(a,b)+3
 # Stronger top-degree coefficient-rounding control, with delta3=0.
 nearest={i:q-(q+Q(1,2)).numerator//(q+Q(1,2)).denominator for i,q in f.items()};assert norm(nearest)<=Q(1,2)
 checks.append(dict(region=reg['name'],a=str(a),b=str(b),radius=str(radius(a,b)),rounding_norm=str(norm(error)),direct_coefficient_rounding=str(norm(nearest))))
# Explicit cut norms, independently constructed as transposed coboundary.
cycles=[{i:q for i,q in enumerate([d({j:1},3).get(v,0) for j in range(324)])if q}for v in [0,1]]
assert [sum(map(abs,c.values()))for c in cycles]==[8,8]
assert sum(abs(cycles[0].get(i,0)+cycles[1].get(i,0))for i in range(324))==14
maxR=max(radius(Q(i,60),Q(j,60))for i in range(31)for j in range(31));assert maxR==Q(1,15)
# Check all sector alternatives on independent phase grid and a broad finite hostile integer set; proof is unbounded.
sector_cases=0
for a,b in product([Q(0),Q(1,243),Q(1,17),Q(7,15),Q(1,2)],repeat=2):
 for n0,n1 in product(range(-5,6),repeat=2):
  lo=max(abs(a-n0)/8,abs(b-n1)/8,abs(a+b-n0-n1)/14,Q(1,243));assert lo>=radius(a,b);sector_cases+=1
H=load('henon',P/'eml_henon_recorder_v2.py')
def pilot(state,steps,budget):return H.execute(dict(schema='EMLHenonRecorderInput-v1',state=state,coefficient=-2,steps=steps,bit_budget=budget))
bad_int=pilot([2**600,0],0,64)
try:pilot([str(2**600),0],0,64);string_rejected=False
except ValueError:string_rejected=True
assert bad_int['status']=='checked' and string_rejected
metrics=[]
for steps in range(1,8):
 r=pilot(['2/3','-5/7'],steps,512)
 bit=lambda x:abs(Q(x).numerator).bit_length()+Q(x).denominator.bit_length()
 metrics.append(dict(steps=steps,status=r['status'],state_bits=max(map(bit,r['final_state'])),metric_bits=max(bit(q)for row in r['full_pullback_metric']for q in row)))
# New CLI hostile demonstrates integer input bypass; stores actual output.
payload=dict(schema='EMLHenonRecorderInput-v1',state=[2**600,0],coefficient=1,steps=0,bit_budget=64)
(OUT/'henon-oversize-integer-input-v1.json').write_text(json.dumps(payload)+'\n')
proc=subprocess.run(['python3',str(P/'eml_henon_recorder_v2.py'),'--input',str(OUT/'henon-oversize-integer-input-v1.json')],capture_output=True,text=True);(OUT/'henon-oversize-integer-output-v1.json').write_text(proc.stdout)
# Independent contact differential and group-law calculation includes det negative/nonunimodular.
def group(x,y):return(x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1])
def lift(M,z,al,be):
 A,B,C,D=M;a,b,c=z;return(A*a+B*b,C*a+D*b,(A*D-B*C)*c+A*C*a*(a-1)//2+B*D*b*(b-1)//2+B*C*a*b+al*a+be*b)
contact=[]
for M in [(1,-3,2,1),(2,4,-3,1),(-1,0,0,2),(0,1,3,2)]:
 A,B,C,D=M;det=A*D-B*C
 for z,w in product([(-3,2,4),(1,-2,-5),(0,3,1)],repeat=2):assert lift(M,group(z,w),-2,3)==group(lift(M,z,-2,3),lift(M,w,-2,3))
 # At arbitrary a,b, exact coefficient cancellation in pullback theta.
 for a,b in product(range(-3,4),repeat=2):
  da=A*C*(Q(a)-Q(1,2))+B*C*b-2-(A*a+B*b)*C
  db=B*D*(Q(b)-Q(1,2))+B*C*a+3-(A*a+B*b)*D
  assert da==Q(-2)-Q(A*C,2) and db==-det*a+3-Q(B*D,2)
 contact.append(dict(matrix=M,determinant=det,parity=[A*C%2,B*D%2]))
# Seals and source pins checked, without rewriting prior artifacts.
seals=[]
for path in [P/'final-seal-v1.json',ROOT/'campaign-code/theory380/root/retained-lift/primary-seal-v1.json']:
 doc=json.loads(path.read_text());rows=doc.get('files',doc.get('artifacts',[]));bad=[]
 for row in rows:
  if not isinstance(row,dict) or 'path'not in row or 'sha256'not in row:continue
  raw=Path(row['path']).read_bytes()
  if hashlib.sha256(raw).hexdigest()!=row['sha256']:bad.append(row['path'])
 seals.append(dict(path=str(path.relative_to(ROOT)),count=len(rows),mismatches=bad))
receipt=dict(schema='Theory380IndependentIntegralChecks-v1',status='PASS-with-findings',work2=dict(original_vertex_count=sum(len(r['vertices'])for r in W['regions']),new_interior_points=checks,sector_cases=sector_cases,cut_norms=[8,8,14],maximum_radius='1/15'),source19=dict(section_row_sum=28,claimed_bounds_valid=True,stronger_top_degree_bound='1/2',reason='All top cochains are cocycles; coefficientwise centered representatives lift every class and direct rounding is integral.'),henon=dict(integer_601_bit_input_accepted=bad_int['status'],equivalent_string_rejected=string_rejected,metric_budget_examples=metrics,cli_exit=proc.returncode),contact=contact,seals=seals,automatic_promotions=0)
(OUT/'independent-checks-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))

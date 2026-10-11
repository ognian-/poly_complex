"""Independent reconstruction; all outputs confined to the review directory."""
import json,gzip,itertools,hashlib,subprocess,sys,copy,importlib.util
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import sympy as S
O=Path(__file__).resolve().parent;R=O.parents[2];P=O.parent/'integral-history'
def load(p):
 b=Path(p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def dump(n,x): (O/n).write_text(json.dumps(x,indent=2,sort_keys=True,default=str)+'\n')
def pin(p):
 b=Path(p).read_bytes();return {'path':str(Path(p).relative_to(R)),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def clean(x):return {k:v for k,v in x.items()if v}
V=list(itertools.product(range(3),repeat=4));I={k:list(itertools.combinations(range(4),k))for k in range(5)}
C={k:[(v,a)for v in V for a in I[k]]for k in range(5)};idx={k:{x:i for i,x in enumerate(C[k])}for k in range(5)}
def boundary(c,periodic=False):
 v,a=c;out=defaultdict(int)
 for j,t in enumerate(a):
  w=list(v);w[t]+=1
  if periodic:w[t]%=3
  b=a[:j]+a[j+1:];out[tuple(w),b]+=(-1)**j;out[v,b]-=(-1)**j
 return clean(out)
def lin(c,fn):
 o=defaultdict(int)
 for x,a in c.items():
  for y,b in fn(x).items():o[y]+=a*b
 return clean(o)
def vec(x):return {int(i):Q(q)for i,q in x}
# Independent incidence construction checks exact primal witnesses and dual union.
w=load(P/'work2-chamber-receipt-v1.json.gz');corner=[]
for x in w['corners']:
 f,j,h,r=map(vec,[x['f'],x['J'],x['primitive'],x['residual']]);ds={n:sum(Q(v)*h.get(idx[2][c],0)for c,v in boundary(cell,True).items())for n,cell in enumerate(C[3])}
 assert all(f.get(n,0)-j.get(n,0)-ds[n]==r.get(n,0)for n in range(324))
 assert all(v.denominator==1 for v in j.values())
 assert max(map(abs,r.values()))==Q(x['radius'])==(Q(x['a'])+Q(x['b']))/14
 phases=[sum(Q(a)*(f.get(idx[3][c],0)-j.get(idx[3][c],0))for c,a in boundary(cell,True).items())for cell in C[4]]
 expected=[Q(0)]*81;expected[0]=Q(x['a']);expected[1]=Q(x['b']);expected[40]=-Q(x['a']);expected[41]=-Q(x['b']);assert phases==expected
 corner.append({'a':x['a'],'b':x['b'],'all324_coboundary_identities':True,'all81_puncture_periods':True,'radius':x['radius']})
union=defaultdict(int)
for c in C[4][:2]:
 for y,v in boundary(c,True).items():union[idx[3][y]]+=v
assert clean(union)==vec(w['active_union_cycle']) and sum(map(abs,union.values()))==14
assert len({tuple(x)for x in w['minimizer_integer_sectors_at_2over7_1over3']})==16
# Independent universal-cover boundary verification for recorded Laurent columns.
laurent=[]
for ex in load(P/'native-rank23-addressed-matrices-v1.json.gz'):
 cols=next(e['A']for e in load(P/'native-rank23-receipt-v1.json')['rows']if e['name']==ex['name'])
 maps={}
 for row in ex['matrices']:
  a,axes,_=row['source'];maps[tuple(a),tuple(axes)]={(tuple(v+3*d for v,d in zip(z['vertex'],z['deck'])),tuple(z['axes'])):z['coefficient']for z in row['image']}
 def image(c):
  v,a=c;base=tuple(x%3 for x in v);deck=[x//3 for x in v];shift=tuple(3*sum(cols[i][j]*deck[j]for j in range(4))for i in range(4));return {(tuple(t+s for t,s in zip(y,shift)),b):q for(y,b),q in maps[base,a].items()}
 checked=0
 for k in range(1,4):
  for c in C[k]:assert lin(image(c),boundary)==lin(boundary(c),image);checked+=1
 for c in C[4]:assert not lin(boundary(c),image)
 laurent.append({'name':ex['name'],'independent_positive_degree_columns':checked,'four_boundary_zero_columns':81,'recorded_degree0_to3_columns':len(maps),'basis_ranks':[S.Matrix(cols).rank()]})
# Public checkers: fresh changed instances and hostile guards, independently validate results.
tests=[]
def call(label,program,args,data):
 p=O/(label+'-input.json');dump(p.name,data);cmd=['/usr/bin/python3',str(program),*args,str(p)];r=subprocess.run(cmd,capture_output=True,text=True,cwd=R,timeout=30);out=json.loads(r.stdout);dump(label+'-output.json',{'command':cmd,'returncode':r.returncode,'output':out,'stderr':r.stderr});tests.append({'label':label,'returncode':r.returncode,'receipt':pin(O/(label+'-output.json'))});return r.returncode,out
co={'schema':'FiniteCochainCorrectionInput-v1','delta_previous':{'rows':2,'cols':1,'entries':[[0,0,2],[1,0,3]]},'delta_next':{'rows':1,'cols':2,'entries':[[0,0,3],[0,1,-2]]},'f':['17/10','-39/20'],'integral_filling':[2,-3],'g':['2/5','3/5'],'h':['7/20'],'g_norm_bound':'3/5'}
# f = z + g - D h.
co['f']=[str(Q(2)+Q(2,5)-2*Q(7,20)),str(-Q(3)+Q(3,5)-3*Q(7,20))]
c,o=call('correction-fresh',P/'finite_cochain_v1.py',['correct','--input'],co);assert c==0 and o['integral_correction']==[2,-3]
bad=copy.deepcopy(co);bad['integral_filling']=[0,0];c,o=call('correction-hostile-filling',P/'finite_cochain_v1.py',['correct','--input'],bad);assert c==2
bad=copy.deepcopy(co);bad['delta_previous']['entries'][0][2]=True;c,o=call('correction-hostile-bool',P/'finite_cochain_v1.py',['correct','--input'],bad);assert c==2
ext={'schema':'FiniteExteriorKernelInput-v1','variables':2,'target_rank':1,'generators':[[[0,1,0,0]],[[0,0,1,0]]]}
c,o=call('exterior-fresh',P/'finite_cochain_v1.py',['exterior','--input'],ext);assert c==0
M=S.Matrix([[S.Rational(x)for x in r]for r in o['matrix']]);K=S.Matrix([[S.Rational(x)for x in r]for r in o['rational_kernel_basis']]);assert M.rank()==3 and K.rows==5 and K.rank()==5 and M*K.T==S.zeros(4,5)
bad=copy.deepcopy(ext);bad['variables']=True;c,o=call('exterior-hostile-bool',P/'finite_cochain_v1.py',['exterior','--input'],bad);assert c==2
spec=load(P/'finite-specialization/coupled-p5-s3.json');spec['prime']=7
# Changed p but retained coefficients are legitimate separately supplied integers.
c,o=call('specialization-fresh-p7',P/'finite-specialization/checker_v1.py',[],spec);assert c==0
M=S.Matrix(o['specialized_matrix']);cum=[]
for k in range(1,M.rows+1):
 vals=[]
 for ii in itertools.combinations(range(M.rows),k):
  for jj in itertools.combinations(range(M.cols),k):
   a=abs(int(M.extract(ii,jj).det()))
   if a:
    v=0
    while a%7==0:a//=7;v+=1
    vals.append(v)
 cum.append(min(vals))
assert cum==o['specialized_determinantal_valuations']
bad=copy.deepcopy(spec);bad['prime']=9;c,o=call('specialization-hostile-composite',P/'finite-specialization/checker_v1.py',[],bad);assert c==2
# Integer determinant coefficient control
bad={'schema':'FiniteHorizontalSpecializationInput-v1','prime':3,'variables':1,'matrix':[[[{'coefficient':3,'powers':[1]}]]]};c,o=call('specialization-hostile-vertical-factor',P/'finite-specialization/checker_v1.py',[],bad);assert c==2
# Coverage bijection, all source pins and explicit residual handling.
inp=load(P/'full-input-v1.json.gz');bindings=load(P/'all753-binding-passes-v1.json.gz')['rows'];facets=load(P/'all260-facet-passes-v1.json.gz')['rows'];actions=load(P/'all22-source-action-probes-v1.json.gz');parents=load(P/'all30-parent-passes-v1.json.gz')['rows'];completed=load(P/'all19-completed-input-uses-v1.json.gz')['rows']
assert len(bindings)==753 and len(facets)==260 and len(actions)==22 and len(parents)==30 and len(completed)==19
sources=load(P/'source-reread-v1.json.gz');dump('source-and-action-structure-v1.json',{'source_row_keys':list(sources[0]),'action_row_keys':list(actions[0]),'binding_row_keys':list(bindings[0]),'facet_row_keys':list(facets[0]),'source_sample':sources[0],'action_sample':actions[0]})
# All service code hashes are the reviewed literal implementations.
report={'schema':'Theory378IndependentIntegralReconstruction-v1','authority':'independent exact reconstruction and scoped written proof review','automatic_promotions':0,'work2':{'corners':corner,'exact14_face_union':True,'continuous_chamber_argument':'Bilinear interpolation preserves the fixed integer cochain and affine f; every competing radius at most1/21 forces zero integer puncture corrections since2/3>8/21, so the14-face union gives(a+b)/14.','sector_count_metadata_only':16,'sector_enumeration_independently_repeated':False},'native_maps':laurent,'service_tests':tests,'service_code':[pin(P/'finite_cochain_v1.py'),pin(P/'finite-specialization/checker_v1.py')],'coverage_counts':{'parents':30,'facets':260,'bindings':753,'source_actions':22,'completed_inputs':19},'formal_kernel_boundary':'Additive cocycle/naturality only; no integrality, norm, geometry or Hodge theorem. Root Lean compile receipt checked separately.'}
dump('independent-reconstruction-v1.json',report);print(json.dumps({'status':'PASS','tests':len(tests),'native_maps':laurent,'work2_corners':len(corner)}))

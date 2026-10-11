from pathlib import Path
from fractions import Fraction as Q
import sys,json,subprocess,hashlib,copy,time
O=Path(__file__).resolve().parent;R=O.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C,theory349_integral as P
sys.path.insert(0,str(O));import finite_cochain_v1 as K

def mat(k):
 n=C.CELL_COUNTS[k];m=C.CELL_COUNTS[k+1];entries=[]
 for i in range(m):
  for j,v in C.boundary(k+1,{i:1}).items():entries.append([i,j,v])
 return dict(rows=m,cols=n,entries=entries)
a=mat(1);b=mat(2)
h=[Q((17*i+5)%29-14,31)for i in range(324)]
g=[Q((1,-2,3,1,0,-1)[i%6],9)for i in range(486)]
assert not any(K.mul(K.matrix(b),g))
z=[(11*i+2)%17-8 for i in range(486)]
dh=K.mul(K.matrix(a),h);f=[x+y-t for x,y,t in zip(z,g,dh)]
d=dict(schema='FiniteCochainCorrectionInput-v1',delta_previous=a,delta_next=b,f=list(map(str,f)),integral_filling=z,g=list(map(str,g)),h=list(map(str,h)),g_norm_bound='1/3')
(O/'native-correction-input-v1.json').write_text(json.dumps(d,sort_keys=True)+'\n')
changed=copy.deepcopy(d);changed['g_norm_bound']='2/3';changed['g']=[str(2*x)for x in g];changed['h']=[str(x+Q(7,3))for x in h];ddh=K.mul(K.matrix(a),list(map(Q,changed['h'])));changed['f']=[str(x+2*y-t)for x,y,t in zip(z,g,ddh)];(O/'native-correction-changed-input-v1.json').write_text(json.dumps(changed,sort_keys=True)+'\n')
# Hostile integral-valued coboundary without integral filling: 5*f=1 but5*z!=1.
host=dict(schema='FiniteCochainCorrectionInput-v1',delta_previous=dict(rows=1,cols=0,entries=[]),delta_next=dict(rows=1,cols=1,entries=[[0,0,5]]),f=['1/5'],integral_filling=[0],g=[0],h=[],g_norm_bound=0)
(O/'integral-valued-hostile-input-v1.json').write_text(json.dumps(host)+'\n')
# Source sign-preserving finite presentation: three generators x,y,z inLambda_Q(x,y,z).
e=dict(schema='FiniteExteriorKernelInput-v1',variables=3,target_rank=1,generators=[[[int(k==1<<j)for k in range(8)]]for j in range(3)])
(O/'exterior-input-v1.json').write_text(json.dumps(e)+'\n')
ee=copy.deepcopy(e);ee['generators'][2][0][3]=2
(O/'exterior-changed-input-v1.json').write_text(json.dumps(ee)+'\n')
wrong=copy.deepcopy(e);wrong['variables']=True
(O/'exterior-hostile-input-v1.json').write_text(json.dumps(wrong)+'\n')
rows=[]
for cmd,name,expect in [('correct','native-correction',0),('correct','native-correction-changed',0),('correct','integral-valued-hostile',2),('exterior','exterior',0),('exterior','exterior-changed',0),('exterior','exterior-hostile',2)]:
 st=time.monotonic();r=subprocess.run([sys.executable,str(O/'finite_cochain_v1.py'),cmd,'--input',str(O/(name+'-input-v1.json'))],capture_output=True,text=True);assert r.returncode==expect,(name,r.stdout,r.stderr);out=json.loads(r.stdout);(O/(name+'-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n');rows.append(dict(command=cmd,input=name+'-input-v1.json',output=name+'-output-v1.json',exit_code=r.returncode,elapsed_seconds=time.monotonic()-st))
# Sign hostile: z*x + x*z vanishes; z*x - x*z = -2xz does not.
assert K.wedge(4,1)==(5,-1)and K.wedge(1,4)==(5,1)
wrong_sign=-1-1;assert wrong_sign==-2
out=dict(schema='Theory378FiniteCochainTests-v1',rows=rows,native_cells=[81,324,486,324],native_correction_degree=2,wrong_mixed_sign_image={'xz':wrong_sign},correct_mixed_sign_image=0,square_relations=[K.wedge(1<<i,1<<i)[1]for i in range(3)],source_field='Q',integral_saturation_claimed=False,automatic_promotions=0)
(O/'finite-cochain-tests-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))

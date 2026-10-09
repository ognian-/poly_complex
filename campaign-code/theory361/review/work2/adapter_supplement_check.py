"""Changed supplied operands and malformed controls for the separately frozen adapters."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
from collections import defaultdict
from copy import deepcopy
import hashlib,json
import theory361_group_higher as native
R=Path(__file__).resolve().parents[4];O=Path(__file__).resolve().parent
freeze=json.loads((O/'adapter-supplement-freeze.json').read_text())
for p in freeze['draft_pins']+freeze['runtime_pins']:
 b=(R/p['path']).read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p['path']
AA={d:list(combinations(range(4),d)) for d in range(5)}
def decode(x):return {a:F(v) for a,v in x}
def encode(x):return [[a,str(v)] for a,v in sorted(x.items()) if v]
def address(v,aa):return sum(v[i]*3**(3-i) for i in range(4))*len(AA[len(aa)])+AA[len(aa)].index(tuple(aa))
def column(d,address0):
 root,slot=divmod(address0,len(AA[d]));v=[root//q%3 for q in [27,9,3,1]];aa=AA[d][slot];out=defaultdict(int)
 for j,k in enumerate(aa):
  pos=v.copy();pos[k]=(pos[k]+1)%3;sub=aa[:j]+aa[j+1:];out[address(pos,sub)]+=(-1)**j;out[address(v,sub)]-=(-1)**j
 return {a:c for a,c in out.items() if c}
def add(*terms):
 out=defaultdict(F)
 for v,t in terms:
  for a,c in v.items():out[a]+=c*t
 return {a:c for a,c in out.items() if c}
def delta(h):return {a:c for a in range(324) if (c:=sum((h.get(k,0)*v for k,v in column(3,a).items()),F(0)))}
b0,b1=column(4,0),column(4,1);L=sorted(set(b0)-{4});T=sorted(set(b1)-{4})
h0={i:F((17*i)%41-20,101) for i in range(486) if (17*i)%41!=20};J0={i:(23*i)%29-14 for i in range(324) if (23*i)%29!=14}
def supplied(packet,base):
 packet=deepcopy(packet);packet['f']=encode(add((base,1),(delta(h0),1),(J0,1)));packet['h0']=encode(h0);packet['J0']=encode(J0);return packet
success=[];outputs=[]
for A,B in [(F(3,13),F(1,17)),(F(1,9),F(-3,17))]:
 p=native.work2_fixture();p['A']=str(A);p['B']=str(B);base=add(({a:b0[a]*A/7 for a in L},1),({a:b1[a]*B/7 for a in T},1));p=supplied(p,base);out=native.changed_work2(p)
 g,h,J=map(lambda k:decode(out[k]),['g','h','J']);assert g==add((decode(p['f']),1),(delta(h),1),(J,1));expected=max(A/8,B/8,(A+B)/14) if B>0 else max(A,-B)/8;assert F(out['exact_global_modular_optimum'])==expected
 success.append({'family':'uniform','A':str(A),'B':str(B),'norm':str(expected),'changed_literal_operands':True});outputs.append((p,out))
left={a:F(i+2,137) for i,a in enumerate(L)};right={a:F(8-i,137) for i,a in enumerate(T)};right[8]=left[0];right[115]+=F(3,137)
p=native.work2_fixture(5);p['left']=encode(left);p['right']=encode(right);base=add(({a:b0[a]*v for a,v in left.items()},1),({a:-b1[a]*v for a,v in right.items()},1));p=supplied(p,base);out=native.changed_work2(p);g,h,J=map(lambda k:decode(out[k]),['g','h','J']);assert g==add((decode(p['f']),1),(delta(h),1),(J,1)) and F(out['exact_global_modular_optimum'])==F(35,1096)
success.append({'family':'mixed','total':'35/137','norm':'35/1096','changed_literal_operands':True});outputs.append((p,out))
for label,(p,out) in zip(['uniform-positive','uniform-opposite','mixed'],outputs):
 (O/('adapter-'+label+'-input.json')).write_text(json.dumps(p,indent=2)+'\n');(O/('adapter-'+label+'-output.json')).write_text(json.dumps(out,indent=2)+'\n')
negative=[]
def reject(label,p,fn):
 try:fn(p)
 except (ValueError,TypeError,ZeroDivisionError,ArithmeticError) as e:negative.append({'label':label,'exception':type(e).__name__,'message':str(e)});return
 raise AssertionError('hostile accepted: '+label)
def changed(key,value):
 p=deepcopy(outputs[0][0]);p[key]=value;return p
reject('authority-bool',changed('automatic_promotions',False),native.changed_work2)
reject('source-cast',changed('source_card_cast',True),native.changed_work2)
reject('float-amplitude',changed('A',0.125),native.changed_work2)
reject('noncanonical-amplitude',changed('A','2/4'),native.changed_work2)
reject('positive-wrap',changed('A','1/2'),native.changed_work2)
reject('unknown-family',changed('family','all-phases'),native.changed_work2)
p=deepcopy(outputs[0][0]);p.pop('h0');reject('missing-h0',p,native.changed_work2)
p=deepcopy(outputs[0][0]);p['f'][0][1]=str(F(p['f'][0][1])+1);reject('f-identity-tamper',p,native.changed_work2)
p=deepcopy(outputs[0][0]);p['f'].append(deepcopy(p['f'][0]));reject('duplicate-address',p,native.changed_work2)
p=deepcopy(outputs[0][0]);p['f'][0][0]=True;reject('bool-address',p,native.changed_work2)
p=deepcopy(outputs[0][0]);p['J0'][0][1]='1/2';reject('fractional-J0',p,native.changed_work2)
p=deepcopy(outputs[0][0]);p['f'][0][0]=324;reject('address-overflow',p,native.changed_work2)
p=deepcopy(outputs[2][0]);p['right'][3][1]=str(F(p['right'][3][1])+F(1,137));p['right'][-1][1]=str(F(p['right'][-1][1])-F(1,137));reject('mixed-balanced-sink-mismatch',p,native.changed_work2)
def mul(g,h):a,b,c=g;d,e,f=h;return [a+d,b+e,c+f+a*e]
def inv(g):a,b,c=g;return [-a,-b,a*b-c]
heischecks=[]
for g,h,w,weight,precision in [([3,-2,7],[-5,4,-11],[3,-1,2,1,-2,-3],2,5),([-7,8,-3],[2,-9,13],[1,2,-1,-2,3,-3],4,13)]:
 p=native.heis_fixture();p.update(g=g,h=h,word=w,truncation_weight=weight,padic_precision=precision);out=native.heisenberg(p);gh=mul(g,h);assert out['actual_product']==gh and out['actual_inverse_g']==inv(g)
 endpoint=[0,0,0]
 for l in w:
  v={1:[1,0,0],2:[0,1,0],3:[0,0,1]}[abs(l)];endpoint=mul(endpoint,v if l>0 else inv(v))
 assert out['actual_word_endpoint']==endpoint and out['completed_bar_Stokes_defect']==-3*g[0]*h[1]-h[0]*g[1]
 # Independent binomial expansion of the resulting group element, with negative indices.
 def choose(a,n):
  q=1
  for j in range(n):q=q*(a-j)//(j+1)
  return q
 expected=[]
 for i,j,k in product(range(weight+1),repeat=3):
  c=choose(gh[0],i)*choose(gh[1],j)*choose(gh[2],k)
  if i+j+2*k<=weight and c:expected.append([[i,j,k],c])
 assert sorted(out['exact_product_truncated_PBW'])==sorted(expected)
 heischecks.append({'g':g,'h':h,'word':w,'endpoint':endpoint,'product':gh,'weight':weight,'precision':precision,'delta_q':out['completed_bar_Stokes_defect']})
 (O/f'adapter-heis-{weight}-input.json').write_text(json.dumps(p,indent=2)+'\n');(O/f'adapter-heis-{weight}-output.json').write_text(json.dumps(out,indent=2)+'\n')
for label,key,value in [('coordinate-bool','g',[True,0,0]),('coordinate-budget','h',[1000001,0,0]),('word-bool','word',[True]),('word-unknown','word',[4]),('weight-bool','truncation_weight',True),('weight-high','truncation_weight',5),('precision-zero','padic_precision',0),('rational-coefficients','coefficients','Q'),('wrong-series','source_series','central-weight-one'),('prism-cast','prism_map_claim',True),('source-cast-heis','source_card_cast',True)]:
 p=native.heis_fixture();p[key]=value;reject(label,p,native.heisenberg)
result={'schema':'Theory361AdapterSupplementChecks-v1','automatic_promotions':0,'all_separate_freeze_pins_verified':True,'work2_changed_full_supplied_inputs':success,'heis_changed_supplied_inputs':heischecks,'hostile_rejections':negative,'hostile_count':len(negative),'dynamic_dependency_pins':'adapter-supplement-freeze.json','writes_to_sealed_packet':False,'native_authority':'exact finite arithmetic and input guards; all-degree and actual geometry reviewed separately','formal_verification':False}
(O/'adapter-supplement-checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'work2_cases':len(success),'heis_cases':len(heischecks),'hostiles':len(negative)}))

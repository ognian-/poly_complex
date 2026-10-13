"""Third multiplicativity coherence on the actual complete-state macro paths."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,hashlib,gzip
D=Path(__file__).parent;R=D.parents[2]
def sign(k):return -1 if k%2 else 1
def run(path):
 n=len(path)-1;w=[Q(j+1,(n+1)*(n+2)//2)for j in range(n+1)]
 def zero(k):return k,[Q(0)]*(n+1 if k==0 else n if k==1 else 0)
 def diff(a):
  k,v=a
  return (1,[v[j+1]-v[j]for j in range(n)])if k==0 else zero(k+1)
 def cup(a,b):
  k,x=a;l,y=b
  if k<0 or l<0:return zero(k+l)
  if k==l==0:return 0,[u*v for u,v in zip(x,y)]
  if k==0 and l==1:return 1,[x[j]*y[j]for j in range(n)]
  if k==1 and l==0:return 1,[x[j]*y[j+1]for j in range(n)]
  return zero(k+l)
 def E(a):return sum(x*y for x,y in zip(w,a[1]))if a[0]==0 else Q(0)
 def P(a):return (0,[E(a)]*(n+1))if a[0]==0 else zero(a[0])
 def h(a):
  if a[0]!=1:return zero(a[0]-1)
  v=[Q(0)];s=Q(0)
  for x in a[1]:s+=x;v.append(s)
  m=E((0,v));return 0,[x-m for x in v]
 def F2(a,b):return E(cup(h(a),b))+sign(a[0])*E(cup(P(a),h(b)))
 def obs(a,b,c):return F2(cup(a,b),c)-F2(a,cup(b,c))+F2(a,b)*E(c)-sign(a[0])*E(a)*F2(b,c)
 def F3(a,b,c):return -obs(h(a),b,c)-sign(a[0])*obs(P(a),h(b),c)-sign(a[0]+b[0])*obs(P(a),P(b),h(c))
 fs=[(0,[Q(int(j>n//2))for j in range(n+1)]),(0,[Q(j,n)for j in range(n+1)]),(0,[Q(int(j>n//3))for j in range(n+1)])]
 tests=fs+[diff(f)for f in fs];f2checks=0;f3checks=0;closedchecks=0;values=[]
 for a,b in product(tests,repeat=2):
  if a[0]+b[0]==0:
   assert F2(diff(a),b)+F2(a,diff(b))==E(cup(a,b))-E(a)*E(b);f2checks+=1
 for ia,ib,ic in product(range(6),repeat=3):
  a,b,c=[tests[i]for i in [ia,ib,ic]];degree=a[0]+b[0]+c[0]
  if degree==1:
   lhs=-(F3(diff(a),b,c)+sign(a[0])*F3(a,diff(b),c)+sign(a[0]+b[0])*F3(a,b,diff(c)))
   rhs=obs(a,b,c);assert lhs==rhs,(ia,ib,ic,lhs,rhs);f3checks+=1
  if degree==0:
   assert obs(diff(a),b,c)+obs(a,diff(b),c)+obs(a,b,diff(c))==0;closedchecks+=1
  if degree==2:
   v=F3(a,b,c)
   if v:values.append(dict(input_indices=[ia,ib,ic],value=str(v)))
 assert values
 states=[json.dumps(x,sort_keys=True,separators=(',',':'))for x in path]
 return dict(edges=n,vertices=n+1,actual_full_state_sha256=hashlib.sha256('\n'.join(states).encode()).hexdigest(),F2_checks=f2checks,R3_closed_checks=closedchecks,F3_coherence_checks=f3checks,nonzero_F3_values=values,weights='(j+1)/sum_(j=0)^n(j+1)',sample_zero_forms=['step at n/2','j/n','step at n/3'],sample_one_forms='actual coboundaries of the three supplied zero-forms')
def main():
 src=R/'campaign-code/theory392/integral-history/native-three-connector-v1.json.gz';z=json.loads(gzip.decompress(src.read_bytes()));rows=[run(p)for p in z['full_first_macro_paths']]
 out=dict(schema='Theory394RecorderThirdCoherence-v1',automatic_promotions=0,rows=rows,source_path=str(src.relative_to(R)),source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),general_formula='delta F2=E m-m(E tensor E). R3=F2(m tensor1)-F2(1 tensor m)+m(F2 tensor E)-m(E tensor F2), with Koszul tensor signs. K3=h tensor1 tensor1+P tensor h tensor1+P tensor P tensor h. F3=-R3 K3.',general_proof='Associativity and delta F2 give delta R3=0. Side conditions hi=0 imply R3 P^tensor3=0. The tensor contraction has delta K3=1-P^tensor3. Since R3 has degree-1, delta(-R3 K3)=R3. This works on the actual path-product DGA using h_X tensor1 and B=1 tensorA(Y), not just on the scalar fixtures.',guards=['The explicit third coherence is supplied; no all-orders A-infinity or Floer structure follows automatically.','The finite exact samples instantiate the general derivation, not an exhaustive basis check on the394000-square product.','The chosen faithful triangular state is not the physical itinerary or PF law.','No primitive original single-recorder2cell, native categorical adapter or original differential-equation map is supplied.'])
 (D/'experiments/recorder-third-coherence-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['edges'],r['F3_coherence_checks'],len(r['nonzero_F3_values']),r['nonzero_F3_values'][0])for r in rows],flush=True)
if __name__=='__main__':main()

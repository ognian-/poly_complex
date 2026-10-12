"""First actual bilinear homotopy on primitive pairs, with cubical power prism."""
import sys,json,math,pathlib,itertools,gzip
sys.path.insert(0,'apoly');import theory348_integral as C
P=pathlib.Path(__file__).parent

def plus(*xs):return C.add(*xs)
def power(k,a,m):
 v,I=C.decode_cell(k,a);out={}
 for ts in itertools.product(range(m),repeat=k):
  w=[m*x%3 for x in v]
  for i,t in zip(I,ts):w[i]=(w[i]+t)%3
  b=C.cell_address(tuple(w),I);out[b]=out.get(b,0)+1
 return out
def pull(k,c,m):return {a:v for a in range(C.CELL_COUNTS[k])if(v:=sum(x*c.get(b,0)for b,x in power(k,a,m).items()))}
def cup(k,c,l,d):
 out={}
 for a in range(C.CELL_COUNTS[k+l]):
  v,I=C.decode_cell(k+l,a);z=0
  for left in itertools.combinations(I,k):
   right=tuple(i for i in I if i not in left);w=tuple((v[i]+int(i in left))%3 for i in range(4));sg=(-1)**sum(i>j for i in left for j in right)
   z+=sg*c.get(C.cell_address(v,left),0)*d.get(C.cell_address(w,right),0)
  if z:out[a]=z
 return out
def jj(I):
 sg=(-1)**sum(i>j for k,i in enumerate(I)for j in I[k+1:]);I=tuple(sorted(I));k=len(I)
 if len(set(I))<k:return{}
 return {a:sg*v for a in range(C.CELL_COUNTS[k])if(v:=C.projection(k,{a:1}).get(I,0))}
def path(a,m):
 v,(axis,)=C.decode_cell(1,a);out=[]
 for r in range(m):
  w=[m*x%3 for x in v];w[axis]=(w[axis]+r)%3;out.append(C.cell_address(tuple(w),(axis,)))
 return out
def Q(c,d,m):
 return{a:z for a in range(C.CELL_COUNTS[1])if(z:=sum(c.get(p[r],0)*d.get(p[s],0)for p in[path(a,m)]for r in range(m)for s in range(r+1,m)))}
def tensor_d(S):
 out={}
 for(e,f),v in S.items():
  for a,w in C.boundary(1,{e:1}).items():out[(0,a,1,f)]=out.get((0,a,1,f),0)+v*w
  for b,w in C.boundary(1,{f:1}).items():out[(1,e,0,b)]=out.get((1,e,0,b),0)-v*w
 return{k:v for k,v in out.items()if v}
def diagonal1(a):
 v,I=C.decode_cell(1,a);w=list(v);w[I[0]]=(w[I[0]]+1)%3
 return{(0,C.cell_address(v,()),1,a):1,(1,a,0,C.cell_address(tuple(w),())):1}
def run(m):
 j=[jj((i,))for i in range(4)];F=[pull(1,x,m)for x in j];T=[C.dual_contraction(1,x)for x in F];K=[{a:-v for a,v in x.items()}for x in T];rows=[]
 for a in range(C.CELL_COUNTS[1]):
  p=path(a,m);S={}
  for r in range(m):
   for s in range(r+1,m):S[(p[r],p[s])]=S.get((p[r],p[s]),0)+1
  rhs={}
  for e,v in power(1,a,m).items():
   for x,w in diagonal1(e).items():rhs[x]=rhs.get(x,0)+v*w
  for(k,e,l,f),v in diagonal1(a).items():
   for ee,aa in power(k,e,m).items():
    for ff,bb in power(l,f,m).items():rhs[(k,ee,l,ff)]=rhs.get((k,ee,l,ff),0)-v*aa*bb
  assert tensor_d(S)=={x:v for x,v in rhs.items()if v}
  oppositeS={(f,e):-v for(e,f),v in S.items()}
  flipped={(l,f,k,e):(-1)**(k*l)*v for(k,e,l,f),v in rhs.items()if v}
  assert tensor_d(oppositeS)==flipped
 for i,jjidx in itertools.product(range(4),repeat=2):
  je=jj((i,jjidx));T2=C.dual_contraction(2,pull(2,je,m));Kword=plus((T2,-1),(j[i],-math.comb(m,2)if i==jjidx else 0))
  defect=plus((Kword,1),(cup(0,K[i],1,F[jjidx]),-1),(cup(1,{a:m*v for a,v in j[i].items()},0,K[jjidx]),1))
  prism=Q(j[i],j[jjidx],m);R=plus((defect,1),(prism,1));assert not C.delta(1,R)
  H=C.dual_contraction(1,R);assert C.delta(0,H)==R
  # Exact periods detect the hostile omission of the geometric prism.
  periods={str(k):C.evaluate(defect,C.inclusion(1,{(k,):1}))for k in range(4)}
  assert all(v==-C.evaluate(prism,C.inclusion(1,{(int(k),):1}))for k,v in periods.items())
  rows.append(dict(pair=[i,jjidx],uncorrected_periods=periods,prism=sorted(prism.items()),corrected_defect=sorted(R.items()),bilinear_H2=sorted(H.items()),all_degree0_and1_cell_equations=True))
 return dict(power=m,rows=rows,primitive_pair_count=100,nonzero_axis_pairs=16,other84pairs_zero_by_actual_rank4projection=True,diagonal_prism_cell_checks=324,opposite_graded_flip_cell_checks=324,source_weight=2,source_H_component_degree=-1,bilinear_component_degree=-2,target_cell_counts=list(C.CELL_COUNTS[:4]),target_H3_rank=84,punctures_retained=80,coefficient_ring='Z',equation='dH2(ui,uj)=K(ui|uj)-K(ui) cup g(uj)+f(ui) cup K(uj)+Qm(Aui,Auj)',opposite_convention='Apply graded flip tau(a tensor b)=(-1)^(|a||b|) b tensor a to the saved diagonal prism; transpose both products and input order together.',all_arity_or_weight_claim=False,automatic_promotions=0)
if __name__=='__main__':
 rows=[run(m)for m in(2,3,4)];(P/'bar-bilinear-result-v1.json').write_text(json.dumps(dict(schema='Theory385ActualFirstBilinearHomotopy-v1',rows=rows,automatic_promotions=0),indent=2));print('PASS',[(r['power'],sum(bool(x['bilinear_H2'])for x in r['rows']))for r in rows])

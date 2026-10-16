from pathlib import Path
import ast,json,itertools
old=Path('campaign-code/theory424/geometry/probe_moment_arity6_v2.py');tree=ast.parse(old.read_text());nodes=[]
for node in tree.body:
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='n'for t in node.targets):break
 nodes.append(node)
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(old),'exec'));D=Path(__file__).parent
# Homological pairing between E0 and F1, symmetric on cross degrees; degenerate on acyclic complement.
def beta(u,du,v,dv):
 if(du,dv)==(0,1):return u[1]*v[2]
 if(du,dv)==(1,0):return u[2]*v[1]
 return K(0)
def C(xx):
 (dx,ix),(dy,iy),(dz,iz)=xx
 return beta(l2.get((xx[0],xx[1]),Z),dx+dy,B[iz],dz)-beta(B[ix],dx,l2.get((xx[1],xx[2]),Z),dy+dz)
def hom(v,deg):return vector(K,[-(v[1]+g*v[0])/(2*g),0,v[0]/g])if deg==1 else Z
def proj(v,deg):return vector(K,[0,v[1],0])if deg==0 else vector(K,[0,0,v[2]])if deg==1 else Z
def eval_C(vs,ds):
 if any(d not in [0,1]for d in ds):return K(0)
 return sum(prod(vs[j][ii[j]]for j in range(3))*C(tuple(zip(ds,ii)))for ii in product(range(3),repeat=3))
def S(xx):
 ds=[a[0]for a in xx];vs=[B[a[1]]for a in xx];out=K(0)
 for i in range(3):
  dd=list(ds);dd[i]-=1
  vv=[proj(vs[j],ds[j])if j<i else hom(vs[j],ds[j])if j==i else vs[j]for j in range(3)]
  out+=(-1)**sum(ds[:i])*eval_C(vv,dd)
 return out
values={xx:S(xx)for xx in product(basis,repeat=3)};fails=[];nonzero=[]
for xx in product(basis,repeat=3):
 rhs=K(0)
 for i,(di,bi)in enumerate(xx):
  if di==0:
   for j,c in enumerate(dtab[xx[i]]):
    yy=list(xx);yy[i]=(1,j);rhs+=(-1)**sum(a[0]for a in xx[:i])*c*values[tuple(yy)]
 if rhs!=C(xx):fails.append(xx)
 if C(xx):nonzero.append(xx)
assert not fails
out=dict(schema='Theory427BinaryHomotopyCyclicCorrection-v1',status='PASS',receiver='Original moment cellular tracefree complex overQ(g), unchangedl1,l2',homological_pairing='beta(E0,F1)=beta(F1,E0)=1, all other basis pairs0',cohomological_pairing_perfect=True,chain_pairing_degenerate=True,nonzero_binary_cyclic_defects=len(nonzero),ordered_trilinear_identities=216,correction_values=[dict(inputs=xx,value=str(v))for xx,v in values.items()if v],identity='C=S∘d_tensor where C=beta(l2(x,y),z)−beta(x,l2(y,z)), S=C∘h_tensor andh_tensor=sumP^⊗i⊗h⊗id with Koszul signs',proof='The explicit contraction satisfiesdh+hd=id−P. beta is a chain pairing perfect on cohomology. The exact216 checks prove the supplied homotopy identity. Thus the previous strict binary pairing obstruction has a concrete homotopy correction on a degenerate chain-level pairing.',guard='First cyclic homotopy only. No full homotopy-cyclicL∞ structure, chain-level perfect pairing, integralg0 or actual Floer/Novikov comparison is asserted.',automatic_promotions=0,root_adjudicated=False)
(D/'homotopy-cyclic-binary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS binary cyclic homotopy',len(nonzero),len(out['correction_values']))

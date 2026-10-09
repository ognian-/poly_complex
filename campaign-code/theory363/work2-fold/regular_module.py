"""Fresh regular integral PBW modules, actual Fox maps and coefficient hostiles."""
import sys,json
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import heisenberg_probe as H
from sage.all import matrix,ZZ
OUT=Path(__file__).resolve().parent

def weight(m):i,j,k=m;return i+j+2*k
def enc(d):return H.enc(d)
def mat(r,N,right=False):
 bs=H.basis(N);ix={m:i for i,m in enumerate(bs)};M=matrix(ZZ,len(bs),len(bs),0)
 for col,m in enumerate(bs):
  v=H.pprod({m:1},r,N) if right else H.pprod(r,{m:1},N)
  for t,c in v.items():M[ix[t],col]=c
 return M

def raises(M,bs,a):return all(M[i,j]==0 for i,u in enumerate(bs) for j,v in enumerate(bs) if weight(u)<weight(v)+a)
def fox(word,N,images):
 prefix=H.E;chain=[{} for _ in images]
 for v in word:
  idx=abs(v)-1;g=images[idx]
  if v>0:chain[idx]=H.add((chain[idx],1),(H.trunc_group({prefix:1},N),1));prefix=H.mul(prefix,g)
  else:
   prefix=H.mul(prefix,H.inv(g));chain[idx]=H.add((chain[idx],1),(H.trunc_group({prefix:1},N),-1))
 return chain,prefix

def boundary(chain,N,images):
 return H.add(*[(H.pprod(c,H.trunc_group({g:1,H.E:-1},N) if g!=H.E else {},N),1) for c,g in zip(chain,images)])
def module(N):
 bs=H.basis(N);Mx=mat(H.trunc_group({H.X:1},N),N);My=mat(H.trunc_group({H.Y:1},N),N);Mz=mat(H.trunc_group({H.Z:1},N),N);Id=matrix.identity(ZZ,len(bs))
 assert Mx*My==My*Mx*Mz and Mz*Mx==Mx*Mz and Mz*My==My*Mz
 tests=[]
 # New regular operators: everybasis symbol detects its exact depth viaunit.
 for m in bs:
  if m==(0,0,0):continue
  op=mat({m:1},N);depth=weight(m)
  assert raises(op,bs,depth) and not raises(op,bs,depth+1)
  tests.append(dict(monomial=list(m),depth=depth,unit_column=enc({m:1}),next_depth_rejected=True))
 images=[H.X,H.Y]+[H.E]*12
 words=[[1,2,-1,-2],[1,1,2,-1,-2,-1,2,1,-2,-1],[1,1,-2,-1,2,-1,1,-2,1,2,-1,-1]]
 chains=[]
 for word in words:
  c,g=fox(word,N,images);bound=boundary(c,N,images);target=H.trunc_group({g:1,H.E:-1},N) if g!=H.E else {}
  assert bound==target
  chains.append(dict(word=word,actual_endpoint=list(g),fox14=[enc(r) for r in c],boundary=enc(bound),endpoint_minus_identity=enc(target),degree1_native_graph_map=True,endpoint_obstruction_absent=g==H.E))
 c=chains[0];assert c['boundary']==enc({(0,0,1):1})
 # Actual 3-generator Heis presentation relations and degree2 chainidentity.
 gens=[H.X,H.Y,H.Z];relators=[[1,2,-1,-2,-3],[1,3,-1,-3],[2,3,-2,-3]];relcols=[]
 for word in relators:
  coeff,g=fox(word,N,gens);assert g==H.E and boundary(coeff,N,gens)=={};relcols.append(coeff)
 D1=matrix(ZZ,len(bs),3*len(bs),0);D2=matrix(ZZ,3*len(bs),3*len(bs),0)
 for j,g in enumerate(gens):D1.set_block(0,j*len(bs),mat(H.trunc_group({g:1,H.E:-1},N),N,right=True))
 for j,col in enumerate(relcols):
  for i,c in enumerate(col):D2.set_block(i*len(bs),j*len(bs),mat(c,N,right=True))
 assert D1*D2==0
 # Original exterior coefficient segment tensored with actualB_N, retains torsion.
 E=json.load(open('campaign-code/theory361/work2-frontier/nonkoszul-integral-exterior.json'))
 A=matrix(ZZ,E['matrix']);tensor=A.tensor_product(Id);diag=tensor.smith_form()[0];snf=[int(diag[i,i]) for i in range(min(diag.nrows(),diag.ncols())) if diag[i,i]]
 assert snf.count(2)==len(bs) and snf.count(1)==2*len(bs)
 return dict(schema='Theory363IntegralRegularPBWFoxModule-v1',automatic_promotions=0,N=N,rank=len(bs),basis=[list(m) for m in bs],operator_convention='leftregular for filtration; Fox boundaries rightmultiplication on leftcoefficient module',matrix_x=[list(r) for r in Mx],matrix_y=[list(r) for r in My],matrix_z=[list(r) for r in Mz],exact_group_relation=True,regular_symbol_depth_checks=tests,group_faithful=N>=2,group_ring_kernel='Delta^(N+1)',raising_pullback_formula='I_a=Delta^min(a,N+1), a>=1; written allN proof',X_squared_retained=enc(H.pprod({(1,0,0):1},{(1,0,0):1},N)),central_Z_primitive=True,actual_basedF14=dict(source='campaign-code/theory358/root/work2-poly-group-comparison.json',generator_images=['x','y']+['1']*12,chains=chains),actual_Heis_presentation_Fox2=[dict(word=w,coefficients=[enc(c) for c in col]) for w,col in zip(relators,relcols)],D1=[list(r) for r in D1],D2=[list(r) for r in D2],D1D2_exact_zero=True,new_nilmanifold_higher_native_attachment=False,integral_exterior_tensor=dict(source='admitted coefficient2 degree2 segment E⊕E→E',tensor_ring='B_N⊗exterior_Z(e0,e1,e2)',rank_8B=8*len(bs),kernel_rank=13*len(bs),cokernel_free_rank=5*len(bs),cokernel_Z2_factors=len(bs),smith_one_count=snf.count(1),smith_two_count=snf.count(2),augmentation_chain_map='B_N→Z constant coefficient; preserves literal exterior differential and primitive coefficient2 syzygy',nonprimitive_contraction_not_inverted=True),nonclaims=['full group-ring faithful at fixedN','native Work2 degree3/all-degree polynomial extension','nilmanifold3cell supplied by Fox2 alone','fieldbased torsion deletion'])
if __name__=='__main__':
 rows=[]
 for N in [2,3,4]:
  r=module(N);rows.append(r);print('N',N,'rank',r['rank'],'X2',r['X_squared_retained'],'Fox2exact',r['D1D2_exact_zero'],'torsion',r['integral_exterior_tensor']['cokernel_Z2_factors'],flush=True)
 (OUT/'regular-PBW-Fox-modules-v1.json').write_text(json.dumps(rows,indent=2,default=int)+'\n')

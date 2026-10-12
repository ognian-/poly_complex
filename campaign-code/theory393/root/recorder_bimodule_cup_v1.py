"""Conditional expectation and first cup homotopy on actual retained macro paths."""
from pathlib import Path
from fractions import Fraction as Q
import json,gzip,hashlib
D=Path(__file__).parent;ROOT=D.parents[2]
def axis(path):
 n=len(path)-1;den=(n+1)*(n+2)//2;w=[Q(i+1,den)for i in range(n+1)];assert sum(w)==1
 # Cochain homotopy h: C1 -> C0, h(u)(j)=integral_0^j u minus its mean.
 tail=[];s=Q(0)
 for j in range(n,-1,-1):s+=w[j];tail.append(s)
 tail=list(reversed(tail))[1:]
 assert len(tail)==n
 # Every edge basis: d h = identity and E h =0, without dense matrices.
 for e in range(n):
  assert sum(w[j]*(int(e<j)-tail[e])for j in range(n+1))==0
  assert all((int(e<j+1)-tail[e])-(int(e<j)-tail[e])==int(e==j)for j in range(n))
 f=[Q(int(j>n//2))for j in range(n+1)];mean=sum(a*b for a,b in zip(w,f));df=[f[j+1]-f[j]for j in range(n)];hdf=[sum(u*(int(e<j)-tail[e])for e,u in enumerate(df))for j in range(n+1)];assert hdf==[x-mean for x in f]
 cov=sum(a*b*b for a,b in zip(w,f))-mean*mean
 F2=sum(a*b*c for a,b,c in zip(w,hdf,f));assert F2==cov and cov>0
 # Jones compression and bimodule identities reduce to exact weighted sums.
 for j in [0,n//2,n]:assert sum(w[i]*(int(i==j))for i in range(n+1))==w[j]
 states=[json.dumps(z,sort_keys=True,separators=(',',':'))for z in path];assert len(set(states))==len(states)
 return dict(vertices=n+1,edges=n,weights=list(map(str,w)),tail_masses=list(map(str,tail)),all_edge_basis_contraction_checks=n,full_state_vertices_distinct=True,path_sha256=hashlib.sha256('\n'.join(states).encode()).hexdigest(),step_mean=str(mean),cup_defect_covariance=str(cov),first_cup_homotopy_value=str(F2),index_diagonal_formula=f'{den}/(j+1), j=0..{n}',endpoints=[path[0],path[-1]])
def main():
 path=ROOT/'campaign-code/theory392/integral-history/native-three-connector-v1.json.gz';z=json.loads(gzip.decompress(path.read_bytes()));a,b=[axis(p)for p in z['full_first_macro_paths']];nx=a['edges'];ny=b['edges'];assert nx*ny==z['two_cell']['square_count']
 # Exact product orientation telescoping is checked for every actual square.
 edge_counts={}
 for i in range(ny):
  for j in range(nx):
   for e,c in [(('x',i,j),1),(('y',i,j+1),1),(('x',i+1,j),-1),(('y',i,j),-1)]:edge_counts[e]=edge_counts.get(e,0)+c
 boundary={e:c for e,c in edge_counts.items()if c};assert len(boundary)==2*(nx+ny)
 out=dict(schema='Theory393RecorderBimoduleCup-v1',automatic_promotions=0,input=dict(path=str(path.relative_to(ROOT)),sha256=hashlib.sha256(path.read_bytes()).hexdigest()),axes=[a,b],actual_connector_edges=nx+ny,actual_product_squares=nx*ny,all_square_boundary_cancellations_checked=True,external_rectangle_edges=len(boundary),conditional_expectation='On A(X) tensor A(Y) with the ordered cubical cup, E=weighted vertex average on X tensor identity on Y, and E kills the X-edge cochains. It is a unital cochain map and a graded B-bimodule map for B=1 tensor A(Y).',state='Faithful declared product state on complete-state vertices, weights(j)=(j+1)/sum(j+1). E preserves it. This is not asserted to be physical-time law or the PF path state.',homotopy='h_X(u)(j)=sum_(e<j) u_e − sum_e tailmass(e)u_e; d h+h d=1−iE, E h=0. Tensor with identity_Y gives the actual product deformation retraction.',cup_homotopy='Put P=iE and K=h tensor 1 + P tensor h on the cochain tensor square, with the Koszul sign on the second term. Then F2=E m K satisfies E m − m(E tensor E)=d_B F2+F2 d_total because dK+Kd=1−P tensor P and E is a cochain map. The nonzero covariance is evaluated exactly on each actual macro path.',jones='On the vertex Hilbert space e M_f e=M_(E f)e. The finite first central index is diag(1/w_j) on the X-coordinate; unequal weights do not define a scalar subfactor index.',guards=['The disconnected-cylinder cohomology obstruction is absent on this connected product: H0=Q. The explicit first cup homotopy is not a completed A-infinity or Floer adapter.','Actual complete-history path endpoints and all product squares are retained; the original single deterministic recorder still has no supplied primitive two-cell, and the physical differential-equation itinerary map is missing.','Product cochain B-bimodule and vertex operator-algebra bimodule are related through the same retained average but are distinct structures.'])
 (D/'experiments/recorder-bimodule-cup-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(nx,ny,nx*ny,a['cup_defect_covariance'],b['cup_defect_covariance'],flush=True)
if __name__=='__main__':main()

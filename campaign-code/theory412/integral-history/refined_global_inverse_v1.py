from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
D=Path(__file__).parent
# Relative cellular complex W4 / W3: coordinate vertices outside old grid are only3/8;
# variable edges indexed0..3 have endpoints0,3/8,1,2,3. Relative d=[1,-1,0,0].
bases=[]
for k in range(5):bases.append([tuple(a if i in I else -1 for i,a in enumerate(vals))for I in combinations(range(4),k)for vals0 in product(range(4),repeat=k)for vals in [dict(zip(I,vals0))]for a in []])
# Explicit form avoids mixing tuple/dict iteration.
bases=[[tuple(v[axes.index(i)]if i in axes else -1 for i in range(4))for axes in combinations(range(4),k)for v in product(range(4),repeat=k)]for k in range(5)]
ix=[{a:i for i,a in enumerate(b)}for b in bases];ds={}
for k in range(1,5):
 d=matrix(ZZ,len(bases[k-1]),len(bases[k]))
 for j,a in enumerate(bases[k]):
  for pos,i in enumerate(i for i,x in enumerate(a)if x>=0):
   if a[i] in [0,1]:b=list(a);b[i]=-1;d[ix[k-1][tuple(b)],j]=(-1)**pos*(1 if a[i]==0 else -1)
 ds[k]=d
for k in range(1,4):assert ds[k]*ds[k+1]==0
# The tensor contraction h_i applies h(0cell)=edge0 after projections on preceding factors.
def hom(a):
 out={}
 for i in range(4):
  if a[i]!=-1:continue
  terms={():1}
  for j in range(i):
   if a[j]==-1:terms={};break
   factors={a[j]:1}
   if a[j] in [0,1]:factors[0]=factors.get(0,0)-(1 if a[j]==0 else -1)
   terms={w+(v,):c*z for w,c in terms.items()for v,z in factors.items()if z}
  for w,c in terms.items():b=w+(0,)+a[i+1:];out[b]=out.get(b,0)+(-1)**i*c
 return out
hs={}
for k in range(4):
 h=matrix(ZZ,len(bases[k+1]),len(bases[k]))
 for j,a in enumerate(bases[k]):
  for b,c in hom(a).items():h[ix[k+1][b],j]+=c
 hs[k]=h
for k in range(4):assert ds[k+1]*hs[k]+(hs[k-1]*ds[k]if k else 0)==1
# Cells with any coordinate0 contain one of the175 new points. Others contain original81.
new=[i for i,a in enumerate(bases[4])if 0 in a];old=[i for i,a in enumerate(bases[4])if 0 not in a]
B=ds[4].matrix_from_columns(new);assert B.ncols()==175 and B.rank()==175
P=matrix(ZZ,B.solve_right(ds[4]*hs[3]));assert P*B==1 and B*P+hs[2]*ds[3]==1
# Unlike the old address inventory this constructs all175 inverse cellular coordinate functionals.
addresses=json.load(open('campaign-code/theory403/root-cantor/actual175-v-addresses-v1.json'))['addresses'];coord={QQ(1)/4:0,QQ(1)/2:1,QQ(3)/2:2,QQ(5)/2:3};address_to_new=[]
for a in addresses:
 cell=tuple(coord[QQ(x)]for x in a['puncture']);j=new.index(ix[4][cell]);assert P*B.column(j)==identity_matrix(ZZ,175).column(j)
 # Every supplied local simplex stays strictly inside its literal refined4cell.
 bounds=[QQ(0),QQ(3)/8,QQ(1),QQ(2),QQ(3)]
 assert all(bounds[cell[i]]<QQ(v[i])<bounds[cell[i]+1]for v in a['vertices']for i in range(4));address_to_new.append(j)
assert sorted(address_to_new)==list(range(175))
def sparse(A):return {'shape':list(A.dimensions()),'entries':[[i,j,int(A[i,j])]for i,j in A.nonzero_positions()]}
out={'schema':'Theory412ActualRefinedRelativeGlobalInverse-v1','status':'PASS','automatic_promotions':0,'grid':['0','3/8','1','2','3'],'relative_cell_basis_by_degree':bases[:4],'relative_boundary':{str(k):sparse(ds[k])for k in range(1,4)},'link_inclusion_B':sparse(B),'global_inverse_projection_P':sparse(P),'lower_chain_homotopy':{str(k):sparse(hs[k])for k in range(3)},'old175_address_to_new_cell_column':address_to_new,'checks':['PB=I175','BP+h2d3=I256','d(k+1)h(k)+h(k-1)d(k)=I in degrees0,1,2','all175 saved affine linking simplices lie in corresponding distinct refined4cells'],'geometric_realization':'Radially retract each literal punctured refined4box from its unique removed point to its boundary; this is an explicit deformation retraction V→W4. W3 is the old integer cubical3skeleton with induced subdivision. The tensor contraction contracts W4/W3 to its175 integral degree3 generators and supplies chosen inverse cochain coordinates. Each saved sphere has degree+1 in its own box and0 in all others.','orientation':'Outward boundary orientation in coordinate order0,1,2,3, matching positive saved affine determinants. Tethers lie in the nonwrapping fundamental box; their differences are nullhomotopic in a4ball minus finitepoints, so all16 sign systems retain trivial relative path multipliers.','hostile':'Using P itself on the original Heisenberg cells is ill-typed: P has256 refined relative3cells and needs the actual characteristic-map chain comparison. Naively identify old81 cells as new gives a nontrivial relation and failsPB.','remaining':'A point-set inverse wedge map or geometric cell-collapse realization of this relative chain contraction, comparison of original168disk/166sphere characteristic maps, original prescribed Heisenberg diagonal and transported higher homotopies. The relative chain inverse does not itself assert that missing diagram.'}
(D/'refined-global-inverse-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual175 global relative chaininverse, ranks',[len(b)for b in bases],flush=True)

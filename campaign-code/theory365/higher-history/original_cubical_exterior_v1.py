"""Actual Heis -> original cubical map and coefficient-safe exterior cup port.

The input is the genuine shear mapping torus, not the changed41/54 graph.
The original retained cube receiver still has no four-cells.
"""
import sys,json
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from sage.all import ZZ,matrix
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import theory348_integral as N,theory359_work2 as W
import heisenberg_probe as H

def add(*terms):
 d=defaultdict(int)
 for a,c in terms:
  for w,v in a.items():d[w]+=c*v
 return {w:v for w,v in d.items()if v}
def lprod(a,b):
 d=defaultdict(int)
 for u,c in a.items():
  for v,e in b.items():d[tuple(x+y for x,y in zip(u,v))]+=c*e
 return {w:v for w,v in d.items()if v}
def mm(A,B,prod=lprod):
 return [[add(*[(prod(A[i][k],B[k][j]),1)for k in range(len(B))])for j in range(len(B[0]))]for i in range(len(A))]
def qring(a):
 return add(*[({(-g[0],g[1]):v},1)for g,v in a.items()])
def encmat(A):return [[[[list(k),v]for k,v in sorted(a.items())]for a in row]for row in A]

def source_complex():
 one={H.E:1};t={H.inv(H.X):1};y={H.Y:1};z={H.Z:1};zero={}
 sub=lambda a,b:add((a,1),(b,-1));prod=H.grprod
 D1=[[sub(y,one)],[sub(z,one)],[sub(t,one)]]
 D2=[[sub(one,z),sub(y,one),zero],[sub(prod(t,z),one),t,sub(one,y)],[zero,sub(t,one),sub(one,z)]]
 D3=[[sub(prod(t,z),one),sub(z,one),sub(one,y)]]
 return [D1,D2,D3]

def cubical_delta(degree,c):
 return {a:v for a in range(N.CELL_COUNTS[degree+1])if(v:=N.evaluate(c,N.boundary(degree+1,{a:1})))}
def xi(I):
 d=len(I)
 return {a:1 for a in range(N.CELL_COUNTS[d])if (lambda v,J:J==I and all(v[i]==2 for i in I))(*N.decode_cell(d,a))}
def inversion_sign(A,B):return (-1)**sum(a>b for a in A for b in B)
def cup(degA,A,degB,B):
 """Literal cubical Serre diagonal: A uses front I-face, B uses back J-face."""
 d=degA+degB
 if d>3:return {}
 out={}
 for address in range(N.CELL_COUNTS[d]):
  vertex,axes=N.decode_cell(d,address);v=0
  for I in combinations(axes,degA):
   J=tuple(i for i in axes if i not in I)
   back=tuple((x+int(k in I))%3 for k,x in enumerate(vertex))
   left=N.cell_address(vertex,I);right=N.cell_address(back,J)
   v+=inversion_sign(I,J)*A.get(left,0)*B.get(right,0)
  if v:out[address]=v
 return out

def exterior_product(a,b):
 out=defaultdict(int)
 for I,c in a.items():
  for J,e in b.items():
   if not set(I)&set(J):out[tuple(sorted(I+J))]+=inversion_sign(I,J)*c*e
 return {I:c for I,c in out.items()if c}
def native_exterior(a):
 return {d:N.add(*[(xi(I),c)for I,c in a.items()if len(I)==d])for d in range(4)}

def main():
 source=source_complex();qd=[[[qring(a)for a in row]for row in D]for D in source]
 one={(0,0):1};zero={};T={(1,0):1};Y={(0,1):1}
 target=[[[add((T,1),(one,-1))],[add((Y,1),(one,-1))]],[[add((one,1),(Y,-1)),add((T,1),(one,-1))]]]
 F1=[[zero,one],[zero,zero],[one,zero]]
 F2=[[zero],[one],[zero]];F3=[[zero]]
 assert qd[0]==mm(F1,target[0])
 assert mm(qd[1],F1)==mm(F2,target[1])
 assert not any(a for row in mm(qd[2],F2)for a in row)
 # Independently expected actual native source images, in the original marked
 #0,1 coordinate subtorus; fundamental edge loops have3 literal native edges.
 images={0:[{0:1}],1:[N.coordinate_inclusion(1,{(1,):1}),{},N.coordinate_inclusion(1,{(0,):1})],2:[{},N.coordinate_inclusion(2,{(0,1):1}),{}],3:[{}]}
 augmented=[[[sum(a.values())for a in row]for row in D]for D in source]
 checks=[]
 for degree in range(1,4):
  for k,image in enumerate(images[degree]):
   expected=N.add(*[(images[degree-1][j],c)for j,c in enumerate(augmented[degree-1][k])if c])
   assert N.boundary(degree,image)==expected
   checks.append(dict(degree=degree,source_cell=k,target_image=N.encode(image),native_boundary=N.encode(expected)))
 # Source augmentation has only boundary middle2cell -> z. Thus both degree2
 #cycles and the degree3 fundamental class map0; H1 y,t remain independent.
 assert augmented==[[[0],[0],[0]],[[0,0,0],[0,1,0],[0,0,0]],[[0,0,0]]]
 # A duplicate genuine third-cell + fourth-cell is a geometric elementary
 #expansion: upper/lower hemispheres of its S3 map to new/old3cells, their
 #equator uses the same literal mapping-torus attaching map.
 D3=source[2]
 D3expanded=D3+D3
 D4=[[{H.E:-1},{H.E:1}]]
 assert not any(a for row in mm(D4,D3expanded,H.grprod)for a in row)
 # r(new)=old, h3(new)=fourthcell, with d4=new-old. Check full contraction.
 i3=matrix(ZZ,[[1,0]]);r3=matrix(ZZ,[[1],[1]]);h3=matrix(ZZ,[[0],[1]])
 d4=matrix(ZZ,[[-1,1]])
 assert h3*d4==matrix.identity(ZZ,2)-r3*i3
 assert d4*h3==matrix.identity(ZZ,1)
 # The primitive coordinate cup subalgebra E_Z(e0,e1,e2) has zero differential.
 basis=[I for d in range(4)for I in combinations(range(3),d)]
 productchecks=0;duals=[]
 for I in basis:
  c=xi(I)
  if len(I)<3:assert not cubical_delta(len(I),c)
  if len(I)==3:
   assert all(N.evaluate(c,W.star(v))==0 for v in range(81))
  cycle=N.coordinate_inclusion(len(I),{I:1},N.RETAINED)
  assert N.evaluate(c,cycle)==1
  duals.append(dict(axes=list(I),native_cochain=N.encode(c),primitive_pairing=1,native_cycle=N.encode(cycle)))
  for J in basis:
   expected={}if set(I)&set(J)else {a:inversion_sign(I,J)*v for a,v in xi(tuple(sorted(I+J))).items()}
   assert cup(len(I),xi(I),len(J),xi(J))==expected
   productchecks+=1
 # Compare the actual coefficient2 quadratic segment overZ to the original
 #native cup differential, including each complete integral kernel column.
 source1={(0,1):2};source2={(1,2):1}
 cols=[exterior_product(source1,{I:1})for I in basis]+[exterior_product(source2,{I:1})for I in basis]
 M=matrix(ZZ,[[c.get(I,0)for c in cols]for I in basis])
 K=M.right_kernel().basis_matrix()
 assert K.nrows()==13
 nativecols=[native_exterior(c)for c in cols]
 for row in K:
  for d in range(4):assert not N.add(*[(c[d],int(v))for c,v in zip(nativecols,row)if v])
 S=M.smith_form()[0];snf=[abs(int(S[i,i]))for i in range(min(S.nrows(),S.ncols()))if S[i,i]]
 assert snf==[1,1,2]
 good=exterior_product(source1,{(2,):1});other=exterior_product(source2,{(0,):-2});assert add((good,1),(other,1))=={}
 wrong=add((good,1),(exterior_product(source2,{(0,):-1}),1));assert wrong=={(0,1,2):1}
 assert native_exterior(wrong)[3]==xi((0,1,2))
 # Sign reversal is a real change in the signed coefficient2 column.
 assert exterior_product({(0,1):-2},{(2,):1})=={(0,1,2):-2}
 out=dict(schema='Theory365OriginalCubicalHeisExteriorComparison-v1',automatic_promotions=0,
  genuine_geometric_map='On the smooth shear mapping torus:p(b,c,s)=(s mod1,b mod1). On the actual cellular model Fcell(b,c)=(g(b),c+h(b)):p_cell(b,c,s)=(s mod1,((1-s)b+s*g(b))mod1); its top matches p_cell(Fcell(b,c),0). Include marked axes0,1 of original3-skeleton.',
  coefficient_map='q(t)=T0,q(y)=T1,q(z)=1, fromZ[Heis]toZ[T0±,T1±]',
  source_D=[encmat(D)for D in qd],target_D=[encmat(D)for D in target],F1=encmat(F1),F2=encmat(F2),F3=encmat(F3),all_equivariant_chain_squares=True,
  original_native_images=checks,source_homology_ranks=[1,2,2,1],induced_H1='primitive inclusion on axes0,1',induced_H2='zero',induced_H3='zero',
  central_group_class_killed=True,faithful_noncommuting_cast=False,original_native_C4_added=0,
  genuine_elementary_expansion=dict(new3cell='same literal attaching map as existing3cell',new4cell='S3 twohemispheres mapping new3cell and reversed old3cell with identicalequator',D4='new-old',retraction='new->old,fourthcell->0',chain_homotopy='h3(new)=fourthcell;allotherbasis->0',ring='Z[Heis]',monic=True,actual_native_comparison='compose retract with p; both3cells/fourthcell map0',source_globular_Jn_adapter=False),
  cubical_cup_convention='Serre diagonal, front I and J-face at upperI vertex; sign inversions(I,J)',
  coordinate_algebra_basis=duals,strict_cup_product_checks=productchecks,actual_quadratic_segment='E_Z(e0,e1,e2)^2 ->E_Z(e0,e1,e2), (u,v)->(2e01)u+(e12)v',
  source_matrix=[list(map(int,r))for r in M],integral_kernel=[list(map(int,r))for r in K],integral_kernel_rank=13,
  source_smith=snf,coordinate_subalgebra_cokernel='Z^5+Z/2',native_cohomology_quotient='H0:Z;H1:Z^4;H2:Z^4+Z/2;H3:Z^83',
  coefficient1_hostile_native_residual=N.encode(xi((0,1,2))),
  polynomial_scalar_extension='For every finite polynomial in any finite number of central variables, apply the same maps coefficientwise overZ;freeZ-module flatness preserves the exact kernel andZ/2cokernel. No arbitraryexteriorresolution or fullall-degree nativefiller claim.',
  source_Schreyer_integral_theorem_imported=False,group_ring_quotient_flat=False)
 (OUT/'original-cubical-exterior-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('actual Heis->originalcube all7cells; native E3 strictcup64; integral kernel13 Smith',snf,'monic3/4 expansion PASS',flush=True)

if __name__=='__main__':main()

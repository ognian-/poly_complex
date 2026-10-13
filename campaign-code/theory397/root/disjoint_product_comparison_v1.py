"""Variance-correct cup-image comparison, with explicit odd-prime coefficients."""
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json
from sage.all import QQ,GF,matrix
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def exterior(A,k):
 rows=list(combinations(range(A.nrows()),k));cols=list(combinations(range(A.ncols()),k))
 return matrix(QQ,len(rows),len(cols),lambda i,j:A.matrix_from_rows_and_columns(rows[i],cols[j]).det())
def enc(A):return [[str(x) for x in row] for row in A.rows()]
def main():
 I=matrix.identity(QQ,10);d=I.augment(I);g=d.transpose()/2;assert d*g==I
 rows=[]
 for k in [0,1,2]:
  f0=exterior(d,k);g0=exterior(g,k);F=f0.stack(f0);G=g0.augment(matrix(QQ,g0.nrows(),g0.ncols()))
  Pd=F*G;Pe=G*F
  assert Pd*Pd==Pd and Pe*Pe==Pe and F*Pe==F and G*Pd==G
  assert F.rank()==G.rank()==len(list(combinations(range(10),k)))
  assert G.denominator()==2**k
  assert F.change_ring(GF(5))*G.change_ring(GF(5))==Pd.change_ring(GF(5))
  rows.append(dict(degree=k,disjoint_dimension=F.nrows(),product_dimension=F.ncols(),image_rank=int(F.rank()),
   F=enc(F),G=enc(G),G_denominator=int(G.denominator()),FG_disjoint_projector=enc(Pd),GF_product_projector=enc(Pe),mod5_identities=True))
 srcs=['campaign-code/theory396/root/odd-correspondence-interfaces-v1.json','campaign-code/theory396/geometry/cup-and-cube-v1.json','campaign-code/theory397/geometry/actual-hodge-hom-v1.json','campaign-code/theory397/geometry/changed-j5-donor-v1.json']
 pins=[]
 for p in srcs:
  b=(R/p).read_bytes();pins.append(dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest()))
 out=dict(schema='Theory397DisjointProductCupImageComparison-v1',automatic_promotions=0,inputs=pins,exact_degrees=rows,
  actual_maps='F:eachdisjointcomponent pullsbackalongdiagonalJ→J×J. G:selectthefirstdisjointcomponent,thenapply([2]^*)^-1andadditionpullback. Oncohomology G isdefinedoverZ[1/2],inparticularZ5;mapsandisogenyareoverF3,NSmarkingmayuseF243.',
  all_degree_proof='The diagonal andadditionpullbacks aregradedringmaps. [2]^*actsas2^konHk(J) andhasinverseoverZ[1/2]. ThereforeF,Gareunitalringmaps,FG=originaldisjointdiagonalcupretractandGF=symmetricproductcupretract inall degrees. Restrictingtoimagesgivesmutuallyinversegradedrings.',
  NS='BothimageNSranksare25 underinheritedfullmarkings, nottheold14;ambientdisjointNS50andproductNS100are different.',
  retained_choice='Gselectsfirstcomponent. SelectingsecondchangesitskernelonfullH*(J disjoint J) althoughtherestrictedimageisunchanged;thechoiceisretained.',
  torsion='Mod5cohomidentitiesholdwith2invertible;the5-primarycoefficientcomparisonstillrequiresitsactualoriginalchain/stateadapter. Inverting2killsneworder2Chowclasses;nointegraltorsioncompatibilityisclaimedfromthesecohomologicalmatrices.',
  Chow_guard='The displayedfiniteisogenygraphcorrespondence exists, butintegralChowcompositionrequiresreviewofsum-of-2torsiontranslations. Thisreceiptassertsthecohomologicalringcomparisononly,notanunprovedZ5Chowinverse.',
  CM15='ThecurrentoriginalGaussianHodgeHomvanishingandchangedJ5primitivefactorobstructionareseparatechar0facts. Thischar3J11comparisondoesnotproduceCM15maps.',
  native_composition=False,whole_parent_closed=False)
 (D/'disjoint-product-comparison-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS cupimagesF/Gdegrees0,1,2 andmod5;writtenallgradedringproof')
if __name__=='__main__':main()

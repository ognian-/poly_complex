from pathlib import Path
from fractions import Fraction as Q
import json
D=Path(__file__).parent
def mul(g,h):a,b,c=g;x,y,z=h;return(a+x,b+y,c+z+a*y)
def inv(g):a,b,c=g;return(-a,-b,-c+a*b)
images=[(1,0,0),(0,0,1),(0,1,0),(0,0,1)]
def word(w):
 g=(0,0,0)
 for a in w:g=mul(g,images[abs(a)-1]if a>0 else inv(images[-a-1]))
 return g
edges=[(0,1),(1,2),(2,3)];rels=[[i+1,j+1,-i-1,-j-1]for i,j in edges];assert all(word(r)==(0,0,0)for r in rels)
new=[[4,-2],[1,3,-1,-3,-2]];assert all(word(r)==(0,0,0)for r in new);assert word([1,3,-1,-3])==(0,0,1)
out=dict(schema='Theory397ActualPathRAAGNilmanifoldAttachment-v1',tests=[37,38,39,53],actual_source='Salvetti ofpath0-1-3-4, verticesindexed[0,1,3,4]',actual_target='IntegralHeisenbergnilmanifoldN with X,Y,Zand[X,Y]=Z',generator_images=images,source_edge_relators=rels,added_two_cell_words=new,H1_pushforward=[[1,0,0,0],[0,0,1,0]],H2_pushforward=[[1,0,0],[0,-1,1]],H3_source_rank=0,H3_target_rank=1,cup_check='TargetH1classesx,yhaveexactcupxy=dz andpullbacktotheRAAGnonadjacentvertices0,3, whosecupisliterallyzero. TargetH2classesxz,yzpullbackwithdisplayededgecoefficients, preservingorientation.',actual_cell_extension='Attachr1=v4v1^-1 andr2=[v0,v3]v1^-1. Eliminatev4bytheunitTietzepair; thetwoedgecommutators[Z,Y]and[Y,Z]becomeinverse duplicate2cells. Attachone3cellalongtheduplicaterelatorsphereandcancelit. TheremainingpresentationhasthreegeneratorsX,Y,ZandthreeHeisenbergrelators. Addtheactualmappingtorusfundamental3cell fromtheunipotentT2monodromy(y,z)->(y,z+y); this isN.',relative_chain_counts='Beforeunitcancellations theextensionadds2two-cellsand2three-cells. Thefirst3cellkillsoneoldH2kernel; thesecondretainsH3=Z. Thetwoadded2boundarieskillthe2-dimensionalH1kernel.',guard='Thetwoaddedrelationsareexplicitnewattachments, notTietzetransformsoftheunchangedRAAG. Without[X,Y]Z^-1, themissingcommutatorhascentralcharge1. Theaugmentationsectionremainsnonequivariantfortheinfinitegroup.',next='Compose thisactualnilmanifoldcellattachmentwiththeconnectedoriginal84-cyclecorrespondence androotnonproductbarservice; anoriginalrecorderG4/G5identificationneedsitsownliteralattachingwords.',automatic_promotions=0)
(D/'raag-nilmanifold-attachment-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('actualRAAGnilmap;2newrelations,2relative3cells')

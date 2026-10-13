from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).parent
# Standard Einstein solvableextension oftheactualunitHeisenbergbracket.
b={}
def put(i,j,k,v):b[i,j,k]=Q(v);b[j,i,k]=-Q(v)
put(1,2,3,1);put(0,1,1,Q(1,2));put(0,2,2,Q(1,2));put(0,3,3,1)
B=lambda i,j,k:b.get((i,j,k),Q(0));g={(i,j,k):(B(i,j,k)-B(j,k,i)+B(k,i,j))/2 for i,j,k in product(range(4),repeat=3)}
R={}
for i,j,k,l in product(range(4),repeat=4):R[i,j,k,l]=sum(g[j,k,a]*g[i,a,l]-g[i,k,a]*g[j,a,l]-B(i,j,a)*g[a,k,l]for a in range(4))
ric=[[sum(R[k,i,j,k]for k in range(4))for j in range(4)]for i in range(4)];assert ric==[[Q(-3,2)*int(i==j)for j in range(4)]for i in range(4)]
planes={(i,j):R[i,j,j,i]for i in range(4)for j in range(i+1,4)};assert all(v<0 for v in planes.values())
# F2[t]/t4: multiplication by t andt³ composezero, kernels equalalternatingimages.
m1=[[int(i==j+1)for j in range(4)]for i in range(4)];m3=[[int(i==j+3)for j in range(4)]for i in range(4)];assert all(sum(m1[i][k]*m3[k][j]for k in range(4))%2==0 for i in range(4)for j in range(4))
out=dict(schema='Theory397SourceSupplementActualAdapters-v1',nilmanifold=dict(actual_brackets=[[i,j,k,str(v)]for(i,j,k),v in b.items()if i<j],Ricci=[[str(x)for x in r]for r in ric],coordinate_sectional_curvatures={str(k):str(v)for k,v in planes.items()},actual_geometry='Simplyconnectedsolvableextension oftheactualorthonormalHeisenbergframe withad_H=(1/2,1/2,1). KoszulcurvaturecalculationgivesEinsteinRic=-3/2g; thisisthespecifiedchanged4-dimensionalnoncompactreceiver.',unimodularity='tr(ad_H)=2, so thegroupisnonunimodularandhasnouniformlattice. Theoriginalcompact3nilmanifoldanditsnormalizedHaarstatecannotbeidentifiedwiththisEinsteinextension.',guard='Coordinateplane negativityischecked; arbitrarysectionalcurvaturebounds or identificationwithcomplexhyperbolicspace require their ownproof andarenotclaimedhere.'),resolution=dict(actual_ring='F2[C4]=F2[t]/t4, t=g-1',odd_boundary=m1,even_boundary=m3,exactness='ker(t)=span(t³)=im(t³); ker(t³)=span(t,t²,t³)=im(t)',Ext_dimensions='ApplyingHom(-,F2)killsbothboundaries, soExt^n=F2 foralln>=0',cup_guard='ForC4 thedegreeoneclassliftstoaZ/4character, so itsBocksteinanditsmod2squarearezero. ForC2 thedegreeoneclassdoesnotliftanditssquareisnonzero. Thus identicalExtdimensioncounts donotdeterminecupstructure.',comparison='Thefiniteintegralsignedsyzygycontractiondoesnotrealizeacompletemodularresolution; sourcefinitegroupandchar-divides-order guardsaretestedonactualC4withadifferentcupstructure.'),automatic_promotions=0)
(D/'supplement-adapters-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('EinsteinextensionRic-3/2;actualC4periodicmodularresolution')

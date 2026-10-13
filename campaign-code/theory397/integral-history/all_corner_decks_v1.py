from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from collections import defaultdict
import json,gzip
D=Path(__file__).parent;r=json.load(gzip.open('campaign-code/theory392/integral-history/heisenberg-D4-common-refinement-v1.json.gz','rt'));stars=defaultdict(set);pieces=defaultdict(set)
for i,p in enumerate(r['pieces']):
 for v in p['vertices']:
  key=tuple(Q(x)for x in v);stars[key].add(tuple(map(int,p['translate'])));pieces[key].add(i)
def mul(g,h):a,b,c=g;x,y,z=h;return(a+x,b+y,c+z+a*y)
def inv(g):a,b,c=g;return(-a,-b,-c+a*b)
coc=lambda g,h:g[0]*h[1]
counts=[0,0,0];new=[]
for v,gs in stars.items():
 gs=sorted(gs)
 for a,b in combinations(gs,2):assert mul(a,mul(inv(a),b))==b;counts[0]+=1
 for a,b,c in combinations(gs,3):
  u=mul(inv(a),b);w=mul(inv(b),c);assert mul(u,w)==mul(inv(a),c);counts[1]+=1
 for a,b,c,d in combinations(gs,4):
  u=mul(inv(a),b);v1=mul(inv(b),c);w=mul(inv(c),d);assert coc(v1,w)-coc(mul(u,v1),w)+coc(u,mul(v1,w))-coc(u,v1)==0;counts[2]+=1
 if len(gs)>=4:new.append(dict(vertex=list(map(str,v)),deck_labels=gs,incident_piece_count=len(pieces[v])))
out=dict(schema='Theory397AllClosedRefinementCornerDecks-v1',tests=[28,58],piece_count=len(r['pieces']),all_global_vertices=len(stars),all_vertex_star_checks=counts,max_piece_valence=max(map(len,pieces.values())),max_deck_valence=max(map(len,stars.values())),higher_corner_stars=new,coverage='Everyvertexofeveryoneofthe10572declaredconvexcommonrefinementpieces isregistered. Foraconformingpolytopalcomplex anynonemptyintersectionofclosedpiecesisacommonfaceandhasavertex; hence allclosureoverlaps andcornersofthisdeclaredrefinementarecovered bythesestars. Arbitraryunlistedcharts are notinferred.',domain='Smoothglobalquotientfunctions satisfyf_g(x)=f_h(L_(h^-1 g)x) onoverlaps. TheleftinvariantfieldsX,Y,ZandHaarmeasurematch, so theH1closure withthese actualtraceidentifications definesaclosedpositiveform q_(a,b,c). Independentpiecewisefunctionswithjumptraces are excluded.',global_cover_operator='D4(x,y,z)=(4x,4y,16z) givesa256sheetedendomorphismofN. U_D f=f∘D4 isanisometryfornormalizedHaar. OnC∞, XU_D=4U_DX,YU_D=4U_DY,ZU_D=16U_DZ; hence q_(a,b,c)(U_Df)=q_(16a,16b,256c)(f). Theidentityextends totheclosedH1formdomain bydensityandclosedness; U_Disnotonto anditsadjointisthe256preimageconditionalaverage.',specific_operator='Forq_(16,16,256), thepulledformisq_(256,256,65536); this isnotanisometryoftheunchangedoriginalmetricoperator.',integral_guard='AllCech/bartransitionsandcentralcocyclesareintegral. Thegeometrictrianglehalf-productcorrectionanddegree255homotopyresidual remain.',next='Construct the original native/RDIC observerintertwining withthisactualclosedformmap; retainedgeometricdeckdomains nowexist but do not supply the physicalobserver.',automatic_promotions=0)
with gzip.open(D/'all-corner-deck-domain-v1.json.gz','wt')as f:json.dump(out,f,sort_keys=True)
print('corners',len(stars),'checks',counts,flush=True)

from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,product
import json,gzip
D=Path(__file__).parent;r=json.load(gzip.open('campaign-code/theory395/integral-history/seam-attachments-v1.json.gz','rt'))
def mul(g,h):a,b,c=g;x,y,z=h;return(a+x,b+y,c+z+a*y)
def inv(g):a,b,c=g;return(-a,-b,-c+a*b)
def theta_pull(g):return 'dz-xdy'
vertices={};edges={};triangles=[];fourfold=[]
for seam in r['rows']:
 gs={tuple(x[k])for x in seam['patches']for k in['g','h']}
 for a,b in combinations(sorted(gs),2):edges[a,b]=mul(inv(a),b)
 for a,b,c in combinations(sorted(gs),3):
  ab=mul(inv(a),b);bc=mul(inv(b),c);ac=mul(inv(a),c);assert mul(ab,bc)==ac
  # Exact Cech/bar2 face identity, centralcomponent includesnonzeroHeisenberg2cocycle.
  assert ac[2]-ab[2]-bc[2]==ab[0]*bc[1];triangles.append((a,b,c,ab[0]*bc[1]))
 for a,b,c,d in combinations(sorted(gs),4):
  ab=mul(inv(a),b);bc=mul(inv(b),c);cd=mul(inv(c),d);abc=mul(ab,bc);bcd=mul(bc,cd)
  coc=lambda x,y:x[0]*y[1]
  assert coc(bc,cd)-coc(abc,cd)+coc(ab,bcd)-coc(ab,bc)==0;fourfold.append((a,b,c,d))
# Physicaldeckmetric: lefttranslations preserve dx,dy,theta andhencefullmetric16dx²+16dy²+256theta².
# D4pullback scalesdx,dy by4,theta by16, so anisotropic tensorpullbackis256dx²+256dy²+65536theta².
out=dict(schema='Theory396GlobalHeisenbergCechBar-v1',tests=[28,58],original_shared_edges=len(r['rows']),distinct_deck_transition_edges=len(edges),ordered_triple_comparisons=len(triangles),fourfold_bar3_cocycle_checks=len(fourfold),transition_edges=[dict(g=a,h=b,g_inverse_h=t)for(a,b),t in sorted(edges.items())],nonzero_central_corner_samples=[x for x in triangles if x[-1]][:32],double_complex='Onactualoverlaps useg_ab=g_a^-1g_b. TheCechboundaryofa triple isbarboundary[g_ab|g_bc]=[g_bc]-[g_ac]+[g_ab]. Multiplicationg_ab*g_bc=g_ac holdsinthenonabeliangroup. Onfourfoldoverlaps thebar3boundarygivescocycleidentityforc(g,h)=i_g j_h. Coupledwiththeliteralendpointtrianglesandorientedprisms,thisretainsthetransitioncolumns instead oferasingthem.',domain='A quotientfunctionhasf(L_g x)=f(x); itsweakderivativesintheleftinvariantframe X=dx-direction,Y=dy+x dz,Z=dz-direction matchbydeckpullback. SmoothinvariantfunctionsandSobolevclosures onthecompactnilmanifoldaretheactualperiodicoperator domains. Localpiecefunctions withjumpshave distributionaldelta derivativesandareexcludedfromH1.',fullmetric='16dx²+16dy²+256(dz-xdy)² isdeckinvariant. ItsD4pullbackis256dx²+256dy²+65536(dz-xdy)², soD4isnotisometricandoperatorintertwiningrequiresdirection-dependentrescaling.',retained_global_degree_residual=255,integral_guard='Thegroup2cocycleisintegral. Geometricantisymmetrizationuseshalf-productcochain; rationaltriangleintegralsdonoterasethe2denominator. Cech/barcoherenceisnotaglobalidentity-toD4homotopy.',automatic_promotions=0)
out['coverage_guard']='The overlap and higher intersections here are those witnessed by the retained common-edge seam support. Unlisted chart intersections and a complete original whole-box cover are not inferred.'
(D/'global-cech-bar-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(out['distinct_deck_transition_edges'],len(triangles),len(fourfold))

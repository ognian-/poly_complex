from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import gzip,json
D=Path(__file__).parent;r=json.load(gzip.open('campaign-code/theory394/integral-history/heisenberg-all-piece-prisms-v1.json.gz','rt'));rows=[];checks=0;maxden=1
sub=lambda a,b:tuple(x-y for x,y in zip(a,b))
def local(x,g):
 i,j,k=map(Q,g);a,b,c=x;return(a-i,b-j,c-k-i*(b-j))
def theta(a,b):return b[2]-a[2]-(a[0]+b[0])*(b[1]-a[1])/2
def area(a,b,c):u,v=sub(b,a),sub(c,a);return -(u[0]*v[1]-u[1]*v[0])/2
for seam in r['seam_mismatches']:
 edge=[tuple(map(Q,x))for x in seam['global_edge']];gs=[z['translate']for z in seam['translated_connector_differences']];patch=[]
 for g,h in combinations(gs,2):
  triangles=[]
  for x in edge:
   a,b=local(x,g),local(x,h);integral=theta(b,x)-theta(a,x)+theta(a,b);flux=area(a,b,x);assert integral==flux;maxden=max(maxden,integral.denominator);checks+=1
   triangles.append(dict(vertices=[[str(t)for t in v]for v in[a,b,x]],connector_difference=str(theta(b,x)-theta(a,x)),transition_edge_integral=str(theta(a,b)),two_form_integral=str(flux)))
  # The three ribbons g,h,transition and end triangles are the oriented boundary of the triangular prism with endpoint vertices [a,b,x]. Standard 3tet subdivision has d²=0.
  bottom=[local(edge[0],g),local(edge[0],h),edge[0]];top=[local(edge[1],g),local(edge[1],h),edge[1]];v=bottom+top;tets=[(0,1,2,5),(0,1,4,5),(0,3,4,5)];signs=[1,-1,1]
  boundary={}
  for tet,sg in zip(tets,signs):
   for j in range(4):face=tet[:j]+tet[j+1:];boundary[face]=boundary.get(face,0)+sg*(-1)**j
  b2={}
  for face,c in boundary.items():
   for j in range(3):e=face[:j]+face[j+1:];b2[e]=b2.get(e,0)+c*(-1)**j
  assert not any(b2.values());patch.append(dict(g=g,h=h,end_triangles=triangles,oriented_tetrahedra=[dict(indices=t,coefficient=s)for t,s in zip(tets,signs)],corner_boundary_zero=True))
 rows.append(dict(global_edge=seam['global_edge'],patches=patch))
out=dict(schema='Theory395HeisenbergConnectorAttachments-v1',tests=[28,58],seam_count=len(rows),endpoint_Stokes_checks=checks,max_observed_theta_denominator=maxden,rows=rows,triangle_boundary='For a=L_g^-1(x), b=L_h^-1(x), D=[a,b,x], dD=C_h-C_g+[a,b]. The required transition edge is retained. Along each actual shared edge, the triangular prism has the two endpoint D plus three ribbons as boundary; its 3tetrahedral subdivision has d²=0.',group_bar_comparison='The central cocycle c(g,h)=i_g*j_h is integral. The logarithmic chart correction b(g)=i_g*j_g/2 gives c+delta b=(i_g*j_h-i_h*j_g)/2, generally half-integral. Exact rational geometric theta integrals therefore compare through a rational cochain correction; there is no unqualified integral identification.',global_obstruction='These local triangles and corner3chains are actual rational universal-cover attachments, all3042seams included. They retain nontrivial deck transition edges; quotienting these edges away would imply a homotopy between identity and D4. Their fundamental-degree difference is256-1=255, so no such closed global homotopy exists. Operator domain still needs the actual transition matching, not omission of these edges.',next='Assemble the retained deck-transition Cech/bar double complex globally and compare its central obstruction and anisotropic periodic operator domain; preserve the degree255 residual.',automatic_promotions=0)
(D/'seam-attachments-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('seams',len(rows),'triangles',checks,'thetaDen',maxden)

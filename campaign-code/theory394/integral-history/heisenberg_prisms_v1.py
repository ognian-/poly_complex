from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict,Counter
import gzip,json
D=Path(__file__).parent;r=json.load(gzip.open('campaign-code/theory392/integral-history/heisenberg-D4-common-refinement-v1.json.gz','rt'));rows=[];edges=0;seams=defaultdict(set);stokes=[]
for number,p in enumerate(r['pieces']):
 i,j,k=map(Q,p['translate']);vs=[tuple(Q(x)for x in v)for v in p['vertices']];local=[(x-i,y-j,z-k-i*(y-j))for x,y,z in vs];connect=[k+i*Y-j*X-i*j/2 for X,Y,Z in local]
 for a,b in p['edges']:
  X,Y,Z=local[a];XX,YY,ZZ=local[b];x,y,z=vs[a];xx,yy,zz=vs[b];top=zz-z-(x+xx)*(yy-y)/2;bottom=ZZ-Z-(X+XX)*(YY-Y)/2;surface=-i*(YY-Y)+j*(XX-X)
  assert top-bottom-connect[b]+connect[a]==surface;edges+=1
  seams[tuple(sorted([vs[a],vs[b]]))].add((tuple(map(int,p['translate'])),str(connect[b]-connect[a])))
  if len(stokes)<12 and surface:stokes.append(dict(piece=number,edge=[a,b],top=str(top),bottom=str(bottom),connector_difference=str(connect[b]-connect[a]),surface_dtheta=str(surface)))
 # Everypolygonfacet hasitsliteralorientededgecycle; productprismboundary dP+Pd=top-bottom is universalwiththesesameaddresses.
 for face in p['facets']:
  es=[(a,b)for a,b in p['edges']if a in face and b in face];adj={a:[]for a in face}
  for a,b in es:adj[a].append(b);adj[b].append(a)
  assert all(len(v)==2 for v in adj.values());start=min(face);cycle=[start];last=None;cur=start
  while True:
   nxt=next(a for a in adj[cur]if a!=last and (a!=start or len(cycle)==len(face))) if len(cycle)<len(face)else start
   if nxt==start:break
   cycle.append(nxt);last,cur=cur,nxt
  assert len(cycle)==len(face)
  assert sum(connect[cycle[(a+1)%len(cycle)]]-connect[v]for a,v in enumerate(cycle))==0
 rows.append(dict(piece=number,source=p['source'],target=p['target'],translate=p['translate'],connector_theta_integrals=list(map(str,connect)),edge_prisms=len(p['edges']),facet_prisms=len(p['facets']),prism_top_bottom='literalglobalvs andleftreducedlocalvs',volume=p['volume']))
mismatch=[dict(global_edge=[[str(x)for x in v]for v in edge],translated_connector_differences=[dict(translate=list(g),difference=v)for g,v in sorted(vals)])for edge,vals in seams.items()if len({v for g,v in vals})>1]
out=dict(schema='Theory394AllPieceHeisenbergPrisms-v1',tests=[28,58],pieces=rows,all_piece_count=len(rows),edge_Stokes_checks=edges,nonzero_Stokes_examples=stokes,local_prism='For g=(i,j,k),H_g(s;X,Y,Z)=(X+si,Y+sj,Z+s(k+iY)),0<=s<=1. This isactualaffineendpointisotopyforeachgivenrationalpiece. Itsproductcellchain hasdP+Pd=L_g-id usingliteralorderedfacetincidences.',full_theta_pullback='H_g*theta=dZ-XdY+(k+iY-jX-sij)ds. Connectorintegral=k+iY-jX-ij/2; droppingconnectorbreaksStokeswhen i*dY-j*dX is nonzero.',seam_mismatch_count=len(mismatch),seam_mismatches=mismatch,global_guard='Theseactualchartprismsretainallendpointconnectors;they donotglue toanidentity-toD4homotopyonN. Sharedglobaledgescanhavedifferentchartconnectorintegrals; exactmismatchesaresavedratherthancanceledbyidentification. Degree256stillpreventsclosedglobalidentityhomotopy.',operator_domain='D4retainsanisotropic16X²+16Y²+256Z². H_g(s) uses intermediatefractionallatticeparameters anddoesnotgive aperiodicdomainmapunlessitsseamsaregluedwiththedeclaredconnectors. No originalRDIC/state/nativeforcecast.',remaining='Explicitglobalrelativeconnectorattachment andoriginalwholeoperatorstatecomparison; localproductprismsnowexistwithall10572pieceaddresses.',automatic_promotions=0)
(D/'heisenberg-all-piece-prisms-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('actualprisms',len(rows),'edges',edges,'seamjumps',len(mismatch))

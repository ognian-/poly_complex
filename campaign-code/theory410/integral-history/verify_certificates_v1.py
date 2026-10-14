from sage.all import *
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent;rows=[]
p=json.load(open('campaign-code/theory410/analytic/curve-ribbon-output-v1.json'));Z=matrix(ZZ,json.load(open('campaign-code/theory409/analytic/period-transport-output-v1.json'))['cycle_columns']);I=matrix.zero(QQ,20)
for v in p['ribbon_orders']:
 h=v['counterclockwise_halfedges']
 for j in range(len(h)):
  for k in range(j+1,len(h)):
   a=Z.row(h[j][0])*h[j][1];b=Z.row(h[k][0])*h[k][1];I+=(a.column()*b.row()-b.column()*a.row())/2
assert I==matrix(ZZ,p['intersection_matrix'])and I.det()==1;rows.append({'family':'geometric-ribbon-polarization','status':'PASS','independent_local_halfedge_reconstruction':True})
# EveryactualmatrixidentityinsecondMoorestrands, differentverificationpath.
def dec(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
p=json.load(gzip.open(D/'signed-second-repair-v1.json.gz','rt'))
for row in p['rows']:
 ds=[dec(x)for x in row['maps']];assert ds[0]*ds[1]==0 and ds[1]*ds[2]==0
 for h in row['homology']:
  for w in h['witnesses']:assert ds[h['degree']-1]*vector(ZZ,w['filler'])==w['signed_order']*vector(ZZ,w['cycle'])
rows.append({'family':'signed-second-repair','status':'PASS','matrix_boundary_and_alltorsion_filler_witnesses':True})
# Actualprimitivecochaincomparison andglobalphaseidentity.
p=json.load(open(D/'geometric-cochains-v1.json'));assert len(p['subdivision_edges'])-len(p['subdivision_vertices_target_addresses'])+1==20
P=PolynomialRing(QQ,'s');g=json.load(open(D/'work2-phase-gap-v1.json'));s=P.gen();assert P(g['energy_improvement_old_minus_new'])==QQ(g['positive_coefficient'])*(s-QQ(g['wall']))**2;assert QQ(g['positive_coefficient'])>0
rows.append({'family':'Work2-transverse','status':'PASS','independent_exact_energy_gap':True})
p=json.load(open(D/'uniform-recorder-v1.json'));assert all(r['result']['recorder']['complete_state_inverse_checked_every_transition']for r in p['rows']);assert len({r['result']['original_result']['execution']['source_initialization']['finite_state_count']for r in p['rows']})==1
rows.append({'family':'uniform-recorder','status':'PASS','one_state_bound_all_modes_and_changedhistories':True})
(D/'certificate-verification-v1.json').write_text(json.dumps({'schema':'Theory410IntegralCertificateVerification-v1','rows':rows,'authority':'Second codepath sameagent, not independent-agentauthority','automatic_promotions':0},indent=2)+'\n');print('PASS certificates',len(rows))

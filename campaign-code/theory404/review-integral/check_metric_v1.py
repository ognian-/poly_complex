import os
os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import *
from pathlib import Path
import json,gzip
D=Path('campaign-code/theory404/review-integral');P=D.parent/'integral-history';r=json.load(open(P/'building-metric-v1.json'));bs=[matrix(QQ,v)for v in r['new_chamber_lattices']];h=matrix(QQ,r['actual_stabilizer']);acts=[matrix(QQ,v)for v in r['actual_coefficient_actions']]
for i in range(3):assert bs[i]*acts[i]==h*bs[i] and acts[i] in MatrixSpace(ZZ,3)
for a,b in [(bs[0],bs[1]),(bs[1],bs[2]),(bs[2],2*bs[0])]:
 inc=a.inverse()*b;assert inc in MatrixSpace(ZZ,3) and abs(inc.det())==2
old=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));prior=[matrix(ZZ,v).column_module()for v in old['full_lattice_vertices']];outside=[matrix(ZZ,b).column_module()not in prior for b in bs];assert outside==r['vertices_not_in_old_carrier'] and sum(outside)==2
G,Gp=[matrix(QQ,r[k])for k in['original84_quotient_energy_Gram','changed84_overlattice_Gram']];M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);N=M[:,:80].augment(M[:,81:]);w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)]);W=diagonal_matrix([x*x for x in w]);assert G*(N.T*W*N)==identity_matrix(QQ,84)
T=matrix(QQ,json.load(open('campaign-code/theory403/integral-history/residue-minimal-enlargement-v1.json'))['exact_basis']);Z=block_diagonal_matrix(T,identity_matrix(QQ,4));assert Gp==Z.T*G*Z and Z.det()**2==QQ(1)/81 and Gp[0,0]==QQ(r['first_changed_residue_energy']) and Gp[0,0]>0
c=json.load(open(P/'cable-resolvent-v1.json'));x=vector(QQ,c['full324_current']);mark=vector(QQ,c['all84_marks']);assert N.T*x==mark;coarse=W*N*G*mark;detail=x-coarse;H=W.inverse();assert N.T*detail==0 and coarse*H*detail==0 and detail*H*detail==QQ(c['actual_same_metric_hidden_energy']);assert QQ(2)**2/9*H[17,17]/2==QQ(c['extra_energy_exact'])==QQ(50)/441
out={'schema':'Theory404IntegralIndependentMetricChecks-v1','status':'PASS','new_chamber_indices':[2,2,2],'outside_previous_carrier':outside,'integral_coefficient_naturality':'from same ambient h; all matrices reconstructed','quotient_Gram_inverse_identity':True,'overlattice_congruence':True,'Gram_determinant_ratio':'1/81','cable_full324_marks84_projection_orthogonal':True,'cable_mode_energy':'50/441','cable_numerics':'producer numerical vertex solve read-only; no independent numerical or interval authority','automatic_promotions':0};(D/'metric-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS chamber, quotient metric and exact cable marks/energy')

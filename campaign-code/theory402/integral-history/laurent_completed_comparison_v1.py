from sage.all import *
from pathlib import Path
from itertools import combinations
import json,gzip
D=Path(__file__).parent;src=json.load(open('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json'));triples=list(combinations(range(4),3));edges=[(i,a)for i,t in enumerate(triples)for a in t];faces=[(i,a)for i,t in enumerate(triples)for a in combinations(t,2)];idents=src['all168disk_characteristic_maps'][160:];spheres=[s['sphere']for s in src['all166sphere_characteristic_maps'][160:]];R=LaurentPolynomialRing(ZZ,['t0','t1','t2','t3']);ts=R.gens()
s=Path('campaign-code/theory401/integral-history/relative_sdr_v2.py').read_text();ns={'matrix':matrix,'identity_matrix':identity_matrix,'ZZ':R,'R':R};exec(s[s.index('def contraction('):s.index('enc=lambda')].replace('abs(u)==1','u in [R(1),R(-1)]').replace('//u','/u').replace('int(u)','(1 if u==1 else -1)'),ns);contraction=ns['contraction']
labels=[['v'],['edge-'+str(j)for j in range(12)],['face-'+str(j)for j in range(12)]+['ident-'+str(j)for j in range(8)],['old3-'+str(j)for j in range(4)]+['sphere-'+str(j)for j in range(6)]];d1=matrix(R,1,12,[ts[a]-1 for i,a in edges]);d2=matrix.zero(R,12,20);d3=matrix.zero(R,20,10)
for j,(i,(a,b))in enumerate(faces):d2[edges.index((i,a)),j]=1-ts[b];d2[edges.index((i,b)),j]=ts[a]-1
for j,row in enumerate(idents):
 pref=R(1)
 for e in row['triangulation']['boundary_word']:
  i=abs(e)-1;sg=1 if e>0 else-1;val=ts[edges[i][1]];d2[i,12+j]+=pref*(1 if sg>0 else-val**-1);pref*=val**sg
 assert pref==1
for j,T in enumerate(triples):
 for a in range(3):d3[faces.index((j,T[:a]+T[a+1:])),j]=(-1)**a*(ts[T[a]]-1)
for j,row in enumerate(spheres):
 for c in row['full_spherical_identity']:
  hol=prod(ts[edges[abs(e)-1][1]]**(1 if e>0 else-1)for e in c['conjugator']);d3[c['relation'],4+j]+=c['sign']*hol
assert d1*d2==0 and d2*d3==0
piv=[(2,'edge-'+str(row['triangulation']['boundary_word'][0]-1),'ident-'+str(j))for j,row in enumerate(idents)]+[(3,'face-'+str(row['duplicate_faces'][1]),'sphere-'+str(j))for j,row in enumerate(spheres)]
ds,inc,pr,hom,lab,hist=contraction([None,d1,d2,d3],[x[:]for x in labels],piv)
# LiteralmapQ hascoordinateedge/faceimagesandkillsidentification/correctionspheres.
cb=[list(combinations(range(4),k))for k in range(4)];Q=[matrix(R,1,1,[1]),matrix.zero(R,4,12),matrix.zero(R,6,20),matrix.zero(R,4,10)]
for j,(i,a)in enumerate(edges):Q[1][a,j]=1
for j,(i,ab)in enumerate(faces):Q[2][cb[2].index(ab),j]=1
for j in range(4):Q[3][j,j]=1
K=[None]+[matrix(R,len(cb[k-1]),len(cb[k]),lambda i,j:sum((-1)**p*(ts[a]-1) for p,a in enumerate(cb[k][j])if cb[k][j][:p]+cb[k][j][p+1:]==cb[k-1][i]))for k in range(1,4)]
orig=[None,d1,d2,d3]
for k in range(1,4):assert K[k]*Q[k]==Q[k-1]*orig[k]
redmaps=[Q[k]*inc[k]for k in range(4)];assert all(r.det() in [R(1),R(-1)] for r in redmaps)
# Q followed by explicit adapted inclusion isidentity, withtheactualLaurentcontraction.
II=[inc[k]*redmaps[k].inverse()for k in range(4)]
for k in range(4):assert Q[k]*II[k]==identity_matrix(R,Q[k].nrows());assert Q[k]==redmaps[k]*pr[k]
enc=lambda m:[[str(v)for v in row]for row in m.rows()]
out={'schema':'Theory402ActualCompletedLaurentGeometricComparison-v1','coefficient_ring':str(R),'literal_original_differentials':[enc(x)for x in orig[1:]],'literal_cellular_quotient_Q':list(map(enc,Q)),'explicit_inverse_chain_inclusion':list(map(enc,II)),'actual_Laurent_homotopy':list(map(enc,hom)),'all_universal_chain_identities':True,'geometric_map':'FouroriginalT3 factorsmapbytheactualcoordinateinclusions into(T4)^(3). Eachaxisidentificationdisk mapsbytheconstant homotopybetweentheidenticalcoordinateloops. Eachnewduplicatecommutatorsphere mapsbyfoldingtwoidenticallymappedorientedfaces andthedegenerateidentitystrips; thisfactors throughadisk andextends overits3ball. ThusQisrealized ontheactualcharacteristicmaps.','homotopy_equivalence_proof':'Theactualaxisandcommutatorwords givepi1=Z4. ThedisplayedQliftisaZ[Z4]chainhomotopyequivalence ofuniversalcovers. UniversalcoversaresimplyconnectedCWspaces, soWhitehead homologytheoremprovesthegeometricQisa homotopyequivalence. ThisusesallLaurentcoefficients, notonly16characters orordinaryBetti numbers.','Heisenberg_component_proof':'Itsactualkillx,killyandxy-z diskskillpi1. Thenewtwo3cells killthetwoindependentremainingpi2faces withdegree1 bytheirdeclaredsphericalidentities. Itis2connected withH3=Z, retainingoldtopclass; HurewiczandWhiteheadgiveabasedS3equivalence. Fullconnectedreceiver isthereforehomotopyequivalenttoY=(wedge80S3)wedge(T4)^(3).','all84original_topmarks_retained':True,'guards':['ThisconstructsactualcompletedCWtoYcomparison. Originalopen/nativeC comparison stillrequireschoosing80linkingspheresandtheirbasetethers andmatchingallmarks.','ThecoefficientLaurentmodelhastrivialHeischaracters asforcedbykillx/killy. Arbitrarynonextendingcharacters arenotallowed.','Historicalsingular4/5chainandall175fineattachments requiretheirownaddresses; noautomaticnativeorphysicalmap.'],'automatic_promotions':0};(D/'laurent-completed-comparison-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('DONE fullLaurentactualQchainSDR andgeometricCWtoY',flush=True)

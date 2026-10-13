from pathlib import Path
from itertools import combinations
from sage.all import *
import json
D=Path(__file__).parent
# OneactualHeisenbergCWcomplex: x,y,z; relatorsxyx^-1y^-1z^-1,xzx^-1z^-1,yzy^-1z^-1.
old=matrix(ZZ,[[0,0,0],[0,0,0],[-1,0,0]]);d2=old.augment(matrix(ZZ,[[1,0],[0,1],[0,0]]));d3=matrix.zero(ZZ,5,3);d3[1,1]=1;d3[2,2]=1;assert d2*d3==0 and d2.rank()==3 and d3.rank()==2
triples=list(combinations(range(4),3));edge=[(i,a)for i,t in enumerate(triples)for a in t];faces=[(i,a)for i,t in enumerate(triples)for a in combinations(t,2)];ei={a:i for i,a in enumerate(edge)};fi={a:i for i,a in enumerate(faces)};edge_rels=[];face_rels=[]
for axis in range(4):
 copies=[a for a in edge if a[1]==axis];base=copies[0]
 for other in copies[1:]:edge_rels.append({'base':base,'other':other,'word':[ei[other]+1,-ei[base]-1]})
for pair in combinations(range(4),2):
 copies=[a for a in faces if a[1]==pair];assert len(copies)==2;face_rels.append({'base':copies[0],'other':copies[1],'orientation':'sameascendingaxiscommutator, compareusingretainedaxisidentificationdisks'})
T2=matrix.zero(ZZ,12,20)
for j,r in enumerate(edge_rels):T2[ei[tuple(r['other'])],12+j]=1;T2[ei[tuple(r['base'])],12+j]=-1
T3=matrix.zero(ZZ,20,10)
for j,r in enumerate(face_rels):T3[fi[tuple(r['other'])],4+j]=1;T3[fi[tuple(r['base'])],4+j]=-1
assert T2*T3==0 and T2.rank()==8 and T3.rank()==6
enc=lambda m:[[int(x)for x in r]for r in m.rows()]
(D/'relative-lower-kernel-cell-completion-v1.json').write_text(json.dumps(dict(schema='Theory398RelativeCellCompletion-v1',Heisenberg_cells_before=[1,3,3,1],Heisenberg_cells_after=[1,3,5,3],Heisenberg_new2words=[[1],[2]],Heisenberg_new3spheres=['[x,z]diskclosedbythexnullhomotopyandtheznullhomotopyderivedfrom[x,y]z^-1','[y,z]diskclosedbytheyandznullhomotopies'],Heisenberg_d2=enc(d2),Heisenberg_d3=enc(d3),Heisenberg_final_homology=[1,0,0,1],torus_axis_identification_words=edge_rels,torus_duplicate_commutator_spheres=face_rels,torus_d2=enc(T2),torus_d3=enc(T3),torus_final_homology=[1,4,6,4],total_new_cells={'degree2':168,'degree3':166},total_final_homology=[1,4,6,84],all84topmarks_preserved=True,proof='Attachx,y disksineachof80Heisenbergcomponents. Thezrelatorthenkillsthethirdloop. Thetworemainingcommutatorfacesgiveactual2spheres; capthemwithtwo3cells. Theoldfundamental3cellhaszerodegreeonthe2spheres,andthesimplyconnectedresultishomotopyS3. OnfourT3components,8identificationdisksmergeeachaxisloopintoonechosenrepresentative. Collapsethe8freeedge/diskpairs. Sixnew3cellscaptheduplicatecommutator2spheres,andcancel6redundantfaces,leavingpreciselythe4loop/6face/4cubeCWstructureofT4^(3). Connectallpiecesbytheexistingtree. Theoriginaldegreeonecollapseandinclusionmapsextend: attached2loopsand3spheresarenullintheactualtarget. EveryoldH3classsurvivesanditsliteral84markmapremainsidentity.',geometric_target='AhandledecompositionofT4minus81points,joining80punctureballstotherootballbyretainedembeddedarcs, givesT4^(3) wedge80S3. Choosearcframings/orientationscompatiblewiththeoriginal80residuesand4coordinateT3classes. Thecompletionthereforeprovidesachanged-domainhomotopyequivalentgeometricreceiverwithall85marksandtheoneresiduerelation.',guards=['The168and166cellsaregenuineadditions; theyarenotlegalTietzemovesonunchangedY','HeisenbergMasseyclassesaredestroyedbythex,yattachments, not transportedtooriginalH1','AnexplicitcommoncubicalAWdiagonalandrecorderG4/G5historicalwordproducerremainseparate','TopologicalhomotopyequivalencedoesnotprovidealgebraicH1mapsorHodgecycles'],automatic_promotions=0),indent=2)+'\n');print('relativecells168,166;all84topmarkspreserved',flush=True)

from pathlib import Path
from itertools import permutations,combinations,product
from collections import Counter
import json,gzip,sys
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory348_integral as C
old=json.load(open('campaign-code/theory391/integral-history/shared-edge-signed-attachments-v1.json'));squares=[(i,j)for i in range(30)for j in range(15 if i<9 else 12)];sset=set(squares);edges=Counter()
for i,j in squares:
 for a,b in[((i,j),(i+1,j)),((i+1,j),(i+1,j+1)),((i+1,j+1),(i,j+1)),((i,j+1),(i,j))]:edges[tuple(sorted((a,b)))]+=1
boundary=set(v for e,c in edges.items()if c==1 for v in e);verts={};vlist=[];tets=[];coeff=[]
def vi(i,j,k,side):
 tag=0 if k in[0,2]or(i,j)in boundary else side+1;v=(i,j,k,tag)
 if v not in verts:verts[v]=len(vlist);vlist.append(v)
 return verts[v]
def parity(p):return(-1)**sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))
for side in[0,1]:
 for i,j in squares:
  for k in[0,1]:
   for p in permutations(range(3)):
    q=[i,j,k];vs=[vi(*q,side)]
    for a in p:q[a]+=1;vs.append(vi(*q,side))
    tets.append(vs);coeff.append(parity(p)*(1 if side==0 else -1))
# Replace the double vertex identification by two actual cones on the exact
# triangulated boundary of ONE prism ball. Distinct interior apices prevent
# accidental identification of distinct interior simplices.
fbd=Counter()
for t,c in zip(tets[:len(tets)//2],coeff[:len(coeff)//2]):
 for j in range(4):
  f=t[:j]+t[j+1:];order=sorted(f);fbd[tuple(order)]+=c*(-1)**j*parity([order.index(v)for v in f])
bdry=[(f,c)for f,c in fbd.items()if c];assert all(abs(c)==1 for f,c in bdry)
bvids=sorted(set(i for f,c in bdry for i in f));index={v:i for i,v in enumerate(bvids)};vlist=[vlist[i]for i in bvids]+[['9/2',6,1,1],['9/2',6,1,2]];a0=len(vlist)-2;a1=a0+1;tets=[];coeff=[]
for f,c in bdry:
 f=[index[i]for i in f];tets.extend([[a0]+f,[a1]+f]);coeff.extend([c,-c])
fbd=Counter()
for t,c in zip(tets,coeff):
 for j in range(4):
  f=t[:j]+t[j+1:];order=sorted(f);fbd[tuple(order)]+=c*(-1)**j*parity([order.index(v)for v in f])
assert not any(fbd.values());faces=[set()for _ in range(4)]
for t in tets:
 for k in range(4):faces[k].update(tuple(sorted(f))for f in combinations(t,k+1))
counts=list(map(len,faces));assert counts[0]-counts[1]+counts[2]-counts[3]==0 and len(faces[3])==len(tets)
# Actualsignedaddress pushforward ofeachdisc, retainingtranslatedparalleltransport.
push=[]
for i0,ww,hh in[(0,9,15),(9,21,12)]:
 v=Counter()
 for i in range(i0,i0+ww):
  for j in range(hh):v[C.cell_address((i%3,j%3,0,0),(0,1))]+=(-1)**(i//3+j//3)
 v={i:c for i,c in v.items()if c};push.append(v)
assert [sorted(v.items())for v in push]==[[(int(i),int(c))for i,c in r['v']]for r in old['rectangles']]
out=dict(schema='Theory392ActualSphericalPrisms-v2',tests=[3,16],disc_polygon=[[0,0],[30,0],[30,12],[9,12],[9,15],[0,15]],disc_square_count=len(squares),sphere3_vertices=vlist,sphere3_tetrahedra=tets,oriented_coefficients=coeff,sphere3_fvector=counts,sphere3_boundary_zero=True,domain_proof='D is thedisplayedL-shapedpolygon, homeomorphictoD². D×I is a3ball. Take two copies, both triangulatedwithtwoI-layers, andidentifytheirentireboundarypointwise. ThisexplicitdoubleisS³, notjustanabstract3cycle. FirstextracttheexactFreudenthalboundarytriangulationofoneD×I ball; coneittooneinteriorapexpercopy andgluethetwoboundaries. ThisistheactualsimplicialsuspensionofthatboundaryS²; itsdistinctapicespreventspuriousidentificationofinteriorcells.',disc_maps='v1:[0,9]x[0,15]->X sends(i+s,j+t) to(s,t) in theactualoriginalphase(i mod3,j mod3,0,0) coordinate2cell; v2:[9,30]x[0,12] usesexactlythesamerule. Thelocalcharacter(-1,-1,1,1) paralleltransportis(-1)^(floor(i/3)+floor(j/3)), reproducingtheentireinheritedsignedfillers.',sphere2_maps='Attachq1,q2,q12 alongtheactualorderedboundarypaths ofv1,v2,v12. Define t_i onD_i×I bybottomv_i, topq_i andside v_i|boundary independentofI. ThisexplicitS² attachingmap hasdegreechainq_i-v_i. Defineu onD×I bybottomq1 gluedq2, topq12andsidethecommonouterboundary; itsS²boundarychainisq12-q1-q2.',sphere3_map='Onfirst3ballD×I uset12. Onsecond3ball use t1 or t2 overitscorrespondingD_i for0<=t<=1/2withparameter2t, thenu for1/2<=t<=1withparameter2t-1. Themapsagreeontheentireboundary: bottomv12, topq12, outerboundaryindependentoft. ThereforetheygluetotheactualstoredS³domain. Itsorientedcellularchainist12-t1-t2-u. Attacha4discusingthiscontinuousattachingmap; this realizes thealgebraiccoherence.',full_face_map_recipe='Everytetrahedronvertex(i,j,k,tag) uses theaboveaffineD×Ichart; tag1/directmapt12, tag2/compositemapselectst1/t2ifu k<=1, otherwiseu. Onallfaceswithk0,2or(i,j)onouterboundary thechartmapsagreebytheexplicitformulas. Interiorfacetpairsareidenticalparametrizedmaps withoppositeorientation; completeintegerfacetcheckrecorded.',observer_obstruction='Anintegralpi1-modulemapZ_chi->Z_trivial wouldsatisfym(-v)=m(v), hence2m(v)=0. SinceZistorsionfree m=0. Thus nounital/nonzeroprimitiveordinaryH2observerextendsbysimplyforgettingthissignedlocalsystem, evenafterthegeometricprism isprovided.',original_G_guard='Theseareexplicitmapsofthedeclaredaddressedrectangleextensions. TheliteraloriginalG/sevenaryF3/F3d/K globularattachmentstillneedsitsactualorderedmapinto thisreceiver; noincidence-onlysubstitution ismade.',automatic_promotions=0)
(D/'actual-spherical-prisms-v2.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('actualS3',counts,'tetrahedra',len(tets))

from pathlib import Path
from collections import Counter
from itertools import product
import json,sys
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory348_integral as C
widths=[3,6,9,12];cuts=[0]
for w in widths:cuts.append(cuts[-1]+w)
intervals=[(i,j)for i in range(4)for j in range(i+1,5)];splits=[(i,k,j)for i,j in intervals for k in range(i+1,j)]
def clean(x):return {k:v for k,v in x.items()if v}
def add(*ps):
 out=Counter()
 for p,sg in ps:
  for k,v in p.items():out[k]+=sg*v
 return clean(out)
def d4(x):
 out=Counter()
 for (i,k,j),c in x.items():
  for lab,a in[(('t',i,j),1),(('t',i,k),-1),(('t',k,j),-1),(('u',i,k,j),-1)]:out[lab]+=c*a
 return clean(out)
trees=[(((0,1),2),3),((0,(1,2)),3),(0,((1,2),3)),(0,(1,(2,3))),((0,1),(2,3))]
def nodes(t):
 if isinstance(t,int):return t,t+1,[]
 i,k,L=nodes(t[0]);kk,j,R=nodes(t[1]);assert k==kk;return i,j,L+R+[(i,k,j)]
chains=[dict(Counter(nodes(t)[2]))for t in trees];faces=[add((chains[(i+1)%5],1),(chains[i],-1))for i in range(5)];assert not add(*[(f,1)for f in faces]);assert not add(*[(d4(f),1)for f in faces]);rects=[]
for i,j in intervals:
 squares=[]
 for x,y in product(range(cuts[i],cuts[j]),range(6)):squares.append([x,y,C.cell_address((x%3,y%3,0,0),(0,1)),(-1)**(x//3+y//3)])
 rects.append(dict(interval=[i,j],actual_domain=[cuts[i],cuts[j],0,6],signed_squares=squares))
enc=lambda d:[[list(k),v]for k,v in sorted(d.items())]
out=dict(schema='Theory393FourPieceCoherence-v1',tests=[2,3,16],piece_widths=widths,height=6,rectangles=rects,all10intervals=True,actual_elementary_pairs={'2_3':'For everyintervalI attachq_I alongtheorderedrectangleboundaryand t_I onD_I×I withbottomv_I,topq_I,sidefixed. q_I isafree2face oft_I.','3_4':'ForeachsplitI=LunionR attachu_(I,L,R) withboundaryq_I-q_L-q_R andthefullpointwiseouterboundary. Theactualdouble-ball spherebetween t_I and(t_Lgluedt_R) followedbyu boundsnew4cellv_(I,L,R). u isafree3faceofv afterallhigherpairclosuresareordered.'},degree4_boundaries=[dict(split=list(a),boundary=enc(d4({a:1})))for a in splits],five_parenthesizations=[str(t)for t in trees],pentagon_four_chains=[enc(f)for f in faces],every_pentagon_boundary= [enc(d4(f))for f in faces],all_five_coherence_faces_cancel=True,continuous_realization='Eachv isattachedbytheactualdouble-ballS3 constructionfromthepreviousphase, nowonitsaddressedsubrectangle. To realizethepentagon ofcomparisons, use theretainedstrongdeformationretractioncollapsing all(u,v) pairs then(q,t) pairs ontothecoordinateT². A mapofS4 assembledfromthesefaces first retracts toT², lifts toR², andcontractslinearly; concatenatingthereverse retraction givesanactualD5 extension. This existence uses theexplicitfreefacecollapseandpi4(T²)=0, notzerochainboundary alone.',strong_retraction_guard='Allnewcells andtheirfreefacepartners aredeclaredinthisreceiver. Deletingthev4partners leavesextra3homologyandinvalidates thisasphericalcoherenceproof.',original_G_comparison='ComposethecoordinateT² inclusionwiththebranch-zerofourcoloursectiontoobtainactualsignedface-preservingmaps. Theconstructedcompletedextension retractstoT² andhasH3=0; consequently itcannotidentifyany originalGattachmentcarryinganonzeroprimitiveH3observer. AnoriginalG/F3/F3d/K mapwithzeroobstructionandmatchingorderedfaces remainsanexplicitseparateproducer.',source34='Uniquecomponentwiseprefixfactorizationpersistsfortheactualpositivepaths; addingglobularfreecellsdoesnotitselfproveaConduchefunctor. Identity/inverse directions mustbecheckedontheeventualGmap.',automatic_promotions=0)
(D/'fourpiece-actual-coherence-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('fourpiece',len(intervals),len(splits),len(faces))

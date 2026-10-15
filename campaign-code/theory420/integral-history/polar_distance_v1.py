from sage.all import *
from pathlib import Path
import json,hashlib,datetime
D=Path(__file__).parent;p=Path('../poly-assist/sources/arxiv/2609.21620v1/source/lidskii-generalization-ELA.tex');b=p.read_bytes();(D/'polar-source-addendum-v1.json').write_text(json.dumps(dict(frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),read_window=[70,170],mechanism='Williamson positive symplectic spectrum, newexactCayleyMengercomparisonnotidentification',automatic_promotions=0),indent=2)+'\n')
G=matrix(QQ,json.load(open('campaign-code/theory417/integral/work2-nonuniform-metric-v1.json'))['dual_seam_metric']);J=block_diagonal_matrix([matrix(QQ,[[0,1],[-1,0]])]*2)
def polar(G):
 A=G.inverse()*J;B=-A*A;s=B.trace()/2;p=A.det();S=(B.change_ring(AA)+AA(p).sqrt())/(AA(s)+2*AA(p).sqrt()).sqrt();return G.change_ring(AA)*S
H=polar(G);assert H.det()==1
points=[vector(AA,4)]+list(identity_matrix(AA,4).rows())
def cm(M):
 dist=matrix(AA,5,5,lambda i,j:(points[i]-points[j])*M*(points[i]-points[j]));C=block_matrix([[matrix(AA,1,1,[0]),matrix(AA,1,5,[1]*5)],[matrix(AA,5,1,[1]*5),dist]]);assert C.det()==-16*M.det();return dist,C.det()
det,Hcm=cm(H);old,oldcm=cm(G);F=G.change_ring(AA)/AA(G.det()).nth_root(4);_,Fcm=cm(F);A=F.inverse()*J;B=-A*A;assert Fcm==-16 and B!=identity_matrix(AA,4)
out=dict(schema='Theory420ActualPolarCayleyMenger-v1',status='PASS-EXACT-ALGEBRAIC',automatic_promotions=0,receiver='RetainedWork2seamZ4,declaredprincipalJ,actual419polarH andoriginalG.',new_polar_determinant='1',new_four_simplex_CM='-16',original_Gram_determinant=str(G.det()),original_CM=str(oldcm),distances_minpolys=[[str(x.minpoly())for x in row]for row in det],changed_volume_normalized_metric_same_CM=True,changed_volume_normalized_metric_not_Jcompatible=True,proof='For5markedpoints0,e1,...,e4,CM=-16det(metric). RiemannH=JI hasdet1, sothemarkedpolar metricliesonfixedvolumeEuclideandistancevariety. OriginalGnormalizedbydetG^1/4 alsohasCM=-16 butretainsunequalsymplecticeigenvalues, soCMconditiondoesnotimplycomplex/polarizationcompatibility. Actualanisotropy remainsessential.',remaining='Normalizedperiods/algebraicequationsandoriginalWork2cochain/cupmarking; genericdistancevarietyorvolumealonecannotidentifyoriginalE²/134/367orNSfactor.')
(D/'polar-distance-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualpolarCM=-16; sameCMhostileisnotJcompatible')

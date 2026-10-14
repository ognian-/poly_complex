from sage.all import ZZ,QQ,matrix
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
o=json.loads((ROOT/'campaign-code/theory409/analytic/period-transport-output-v1.json').read_text());C=matrix(QQ,o['cycle_columns']);deck=matrix(ZZ,o['deck_matrix']);I=matrix(QQ,20);ribbons=[]
for vertex in range(5):
 order=[]
 for k in range(6):
  if vertex<4:order.append((6*vertex+k,1,'right',k))
  if vertex>0:order.append((6*(vertex-1)+k,-1,'left',k))
 A=matrix(QQ,[sign*C[e]for e,sign,side,k in order]);J=matrix(QQ,len(order),lambda a,b:QQ(1)/2 if a<b else(-QQ(1)/2 if a>b else 0));I+=A.transpose()*J*A
 ribbons.append({'vertex':vertex,'counterclockwise_halfedges':[[e,sign,side,k]for e,sign,side,k in order]})
assert all(x in ZZ for x in I.list());I=I.change_ring(ZZ);assert I.det()==1 and I.transpose()==-I and deck.transpose()*I*deck==I
out={'schema':'Theory410ActualCurveRibbonIntersection-v1','automatic_promotions':0,'ribbon_orders':ribbons,'intersection_matrix':[list(map(int,r))for r in I.rows()],'determinant':int(I.det()),'deck_preserves_intersection':True,'local_derivation':'Nearrootj, v6=Pprime(rj)(t-rj)+higher, argPprime=(4-j)pi. Theupperbank edgee_(j,k) ontheright hasarg v=(4-j)pi/6+2pik/6, andedgee_(j-1,k) ontheleft hasarg v=(5-j)pi/6+2pik/6. Thuscounterclockwise cyclicorder isright0,left0,right1,left1,...,withmissingends omitted. Thesearetheactual409upperbank sheetlabels, nota freePhamidentification.','intersection_recipe':'For zero-sum outgoingcycleflows a,b at eachvertex, localorientedintersection is(1/2)sum_(h<k)(a_h b_k-a_k b_h). Sum oververtices cancels sharededgehalfcontributions and gives integralintersection of small transversepush-offs. Positiveorientation iscomplexv-plane.','guards':['Actualadjacent-sheet cyclesdelta_i,k=e_i,k-e_i,k+1 andcounterclockwisecomplexorientation only.','A simultaneous orientation reversal negatestheform; other namedhistoricalPhammarkings stillrequiretheirchangeofbasis.','Pushedquotientpolarization mustuseproper homology/cohomologyvariance, notplainEuclidean transpose.']}
(D/'curve-ribbon-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualribbon20intersection determinant1 anddeckinvariance')

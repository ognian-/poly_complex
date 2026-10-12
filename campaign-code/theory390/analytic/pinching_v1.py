"""Same-reference faithful noncommuting target with optimized population fiber and ancilla2."""
import json
from sage.all import QQ,RealIntervalField,RealBallField
R=RealIntervalField(192);B=RealBallField(192)
def enc(x):return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
x=json.load(open('campaign-code/theory390/analytic/quartic-output-v1.json'));D=R(*map(QQ,x['actual_finite_D']));J=R(*map(QQ,x['actual_finite_reverse_D']));lam=R(B.euler_constant())+R(QQ(45)/4).log()/2+R(0,QQ(4)/45);pi=QQ(2)/5;rows=[]
for j in range(10,91):
 p=QQ(j)/100
 db=R(p)*(R(p)/R(pi)).log()+R(1-p)*(R(1-p)/R(1-pi)).log();jb=R(pi)*(R(pi)/R(p)).log()+R(1-pi)*(R(1-pi)/R(1-p)).log();dd=D+db;ip=lam*(D+J)+db+jb;rr=ip/dd;rows.append((rr.upper(),p,rr,dd,ip))
best=min(rows,key=lambda x:x[0]);assert best[2].lower()>1 and best[2].upper()<QQ(21)/10
print(json.dumps({'status':'checked-faithful-noncommuting-amplification2-fiber-search','q':'5','rate':1,'target_state':'actualpositivequarticboundarytriangle onindices0,4,8 plus unchangedremaining6diagonalentries','ancilla':'diag(1/3,2/3) inM2; tensorstateisfaithful andtargetdoesnotcommute withitsconditionalreference','source':'M9 tensor classicalC2 tensorM2','classical_reference':['2/5','3/5'],'finite_search':'populationp=j/100,j10..90, same noncommutingtarget; 81 dependent candidates, onemathematicalfamily','selected_p':str(best[1]),'entropy':enc(best[3]),'production':enc(best[4]),'ratio':enc(best[2]),'Psi15_bracket':enc(lam),'complete_lower_bound':1,'sharpness':'Witness upperdoesnotreachlower1; optimality remainsopen. It improvesinherited3.845sourcewitness onchangedq5 andpopulationinput.','fixed_algebra_dimension_before_ancilla':27,'fixed_algebra_dimension_with_M2':108,'complete_source_maps':'E1pinching tensorIdfiber tensorIdancilla, E2resetfiber tensorId; unchangedjointconditionalexpectation','original_joint_Psi_intertwiner':False,'automatic_promotions':0},indent=2))

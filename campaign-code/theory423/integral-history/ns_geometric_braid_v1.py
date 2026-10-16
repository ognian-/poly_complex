"""Construct an actualcommuting two-strand braid square fromC49 geometricloops."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory423/root/ns-closed-lift-output-v1.json');z=json.loads(p.read_text());assert z['status']=='PASS';loop=next(a for a in z['loops']if a['radius']=='2');assert loop['least_closing_turns']==6 and loop['one_turn_deck']=={'h_mod2':1,'p_mod3':0,'s_mod3':1}
G=list(product(range(2),range(3),range(3)));a=(1,1,0)
def add(x,y):return((x[0]+y[0])%2,(x[1]+y[1])%3,(x[2]+y[2])%3)
H=[(0,0,0)]
for j in range(1,6):H.append(add(H[-1],a))
assert len(set(H))==6 and add(H[-1],a)==H[0]
cosets=[[add(h,(0,0,j))for h in H]for j in range(3)];assert len(set(sum(cosets,[])))==18
# A wrongsecondcomponent differingonlybys liesinthefirstcomponent: collisionmustberejected.
assert (0,1,0)in H and (0,0,1)not in H
for u in cosets[0]:
 for v in cosets[1]:assert u!=v
period=z['periods'][-1]['imaginary_period_interval'];assert Fraction(period[0])>0
out={'schema':'Theory423ActualC49GeometricBraidSquare-v1','status':'PASS-GEOMETRIC-DISJOINT-LOOPS-AND-RELATION-CELL','automatic_promotions':0,'root_adjudicated':False,'root_input':{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},'source':'2401.04477v3 §1 configuration-space definition and sourcebasepoint/loopvariance; actualsquare constructed locally.','surface':'ActualC49 minus a smallcloseddisc chosen disjoint fromthethreecompactliftedcircles; genus49withoneboundary, notanassumedhomeomorphismtooldmarkedmodel.','cover_monodromy_subgroup':H,'three_disjoint_lift_components':cosets,'loops':{'gamma0':'Sixturnrootlift overv=2exp(iθ), startingoriginalrootP','gamma1':'deckptranslateγ0, p→ζ3p; basepointP1=deckp(P)','A':'u↦(gamma0(u),P1)','B':'v↦(P,gamma1(v))'},'geometric_relation_cell':'F:[0,1]²→F2(C49), F(u,v)=(gamma0(u),gamma1(v)). Oppositeedges matchbecauseeachloopcloses. Boundary isAB A^-1B^-1 understandardleft-to-rightpathtraversal; reversethewordforBlanchetright-to-leftconvention. ForgetorderinggivesactualB2relation.','collision_free_proof':'Equalpoints requireequalE0basepoint; then thetwo sheets differbypdeckclass1mod3. Allsixturnmonodromytranslations havepclass0, soimagescannotmeet. ThusF isdefinedonentiresquare, notonlysampledparameters.','tethers':'Baseconfiguration is(P,deckp(P)); eachloopbasedthere hasconstanttether. A geometricpathfromthisbaseconfigurationtotheold98markedone remainsunsupplied.','periods':{'form':'pullbackdv/w','gamma0':period,'gamma1':period,'both_nonzero':True,'reason':'pdeckfixesv,w soitsperiodisidentical; nonzero periodimpliesnonzeroH1class.'},'intersection_zero':'Thetwoactualembeddedliftcomponentsaredisjoint, henceorientedintersection0. Theirhomologyindependenceisnotinferredfromequalnonzeroperiods.','hostiles':{'two_or_three_turns':'Notclosed byrootmonodromy','s_deck_translate':'Samecomponent, sofullsquarecanhitdiagonal; reject','identify_standard_alpha':'Noold98symplecticmarkingtethermatrix; reject'},'remaining':'Actualtether/homeomorphismtoinherited98markedpresentation, fullintegralsymplecticbasis/cupsandoriginalV/K/L/16sign/84/175maps; higherBMchainsandwholebraidresolution. ThisactualcommutatorsquaredoesnotidentifyanyparticularCR3wordwithoutthatcomparison.'}
(D/'ns-geometric-braid-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact18sheets3components, actualcommutatorsquare, nonzeroequalperiods')

"""Exact mixed Whitehead bracket transport on actual original U/X deck spheres."""
from pathlib import Path
import json,itertools
D=Path(__file__).resolve().parent;p=json.load(open(D/'affine-q8-full-output-v1.json'));rows=p['rows'];table=p['group_multiplication'];Z=(0,0,0,0)
def act(g,x):
 a,e=x;Q=rows[g]['linear'];return rows[g]['puncture_permutation'][a],tuple(sum(Q[i][j]*e[j]for j in range(4))+rows[g]['deck_seams'][a][i]for i in range(4))
def bracket(a,b):
 if a==b:return None,0
 return ((a,b),1)if a<b else((b,a),-1)
def move(g,b):
 (a,c),sg=b;bb,s=bracket(act(g,a),act(g,c));return bb,sg*s
checks=[]
for a,b in [(0,1),(0,80),(3,22),(17,61)]:
 for e in [Z,(1,0,-1,2),(-2,1,0,0)]:
  br=bracket((a,Z),(b,e));assert br[1]
  for g in range(8):
   for h in range(8):assert move(g,move(h,br))==move(table[g][h],br)
  checks.append(dict(first=[a,list(Z)],second=[b,list(e)],infinite_order_mixed_class=True,all64_action_squares=True,images=[move(g,br)for g in range(8)]))
out=dict(schema='Theory428OriginalMixedWhiteheadTransport-v1',status='PASS',receiver='SameactualU retractedonto native3skeleton X; sphere labels81cubetypes timesZ4decktranslates',proof='For distinct named3sphere generators a,b, include their wedgein theuniversalcover and retractallother3sphere summands. The pair(S3xS3,S3veeS3)is5connectedwithrelativeH6=Z. RelativeHurewicz identifiespi6pair=Z. The map pi6(product)→pi6(pair)iszero becauseeachfactorpi6class lifts throughwedge. Thus boundaryinjectsZ into pi5(wedge), generatedbythe6cell attachingmap[a,b]. The mixedbrackets fordistinct pairs areindependent bypairretractions. Exchangeof3cellfactors reversesproductorientation, so[b,a]=-[a,b]. No classificationofremainingpi5summands isneeded.',new_exact_action='AffineQ8 permutesactualpuncture/deck3spheregenerators withpositivelocalorientation, so naturalityg*[a,b]=[g*a,g*b]. Orderingthepairretainsanactualminus sign even thoughpi4coefficientswereF2.',checks=checks,checks_count=12*64,global_next_k='Stillmissing: a normalizedcochainrepresentative inH5(P3X;M/2) anditscompatibility withtheexistingtwistedk4. This infiniteordermixedpi5constructiondoesnotcompute thatglobalclass.',guard='Writtenrelativehomotopyproof plusboundedexactmoduleaction, notLean. Noinferenceofallpi5, originalarithmetic4cells, Vsingulartethers orC49comparison.',source='Hatcher AlgebraicTopology Example4.52 andrelativeHurewicz adaptedtoactual3spheres (primaryPDFpp380-381); relativeproofgivenhere ratherthan importingawholeHiltonclassification.',automatic_promotions=0)
(D/'whitehead-pair-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS768mixedbracketactions')

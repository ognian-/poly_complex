from pathlib import Path
from itertools import product
from hashlib import sha256
from fractions import Fraction
import runpy,json
D=Path(__file__).parent;S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');TABLE,EMPTY=S['TABLE'],S['EMPTY'];txt=Path('campaign-code/theory390/integral-history/verify_native_inverse_v1.py').read_text();ns={'TABLE':TABLE,'EMPTY':EMPTY};exec(txt[txt.index('def invert('):txt.index('canon=lambda')],ns);inv=ns['invert'];canon=lambda t:{i:s for i,s in t.items()if s!=EMPTY};digest=lambda t,h,c:sha256(json.dumps([sorted(canon(t).items()),h,c]).encode()).hexdigest()
def execute(word,m=1,tail=None):
 t={i:(a,'E',0)for i,a in enumerate(word)};t[len(word)+2]=('_','P',0);t.update(tail or{});h=0;c='S:read';hashes=[];cuts=[];init=(canon(t),h,c)
 try:
  while len(cuts)<m:
   hashes.append(digest(t,h,c));rule,nc,w,d=S['transition'](c,t.get(h,EMPTY));t[h]=w;h+=d;c=nc
   if rule==7 and c=='S:read':cuts.append(len(hashes))
   if len(hashes)>100000:raise ValueError('stagebudget100000')
 except ValueError as e:return dict(status='guard-rejected',steps=len(hashes)-1,control=c,head=h,symbol=t.get(h,EMPTY),reason=str(e))
 final=digest(t,h,c);output=''.join(t.get(h+j,EMPTY)[0]for j in range(len(word)-2*m+6*m))
 for hh in reversed(hashes):t,h,c=inv(t,h,c);assert digest(t,h,c)==hh
 assert(canon(t),h,c)==init
 return dict(status='accepted',steps=len(hashes),cuts=cuts,final_hash=final,output=output,full_inverse=True)
rows=[]
for c,h,m in product(['_','0','1'],['E','P','read|0'],[0,1]):
 z=execute('0011',1,{7:(c,h,m)});rows.append(dict(tail_at_crossed_address7=[c,h,m],result=z))
assert sum(r['result']['status']=='accepted'for r in rows)==3
old=json.load(open('campaign-code/theory393/integral-history/six-vertex-conditional-native-law-v1.json'));pairs=[]
for i,x in enumerate(old['rows']):
 for j,y in enumerate(old['rows']):
  word=x['word']+y['word'];out=execute(word,2);assert out['status']=='accepted';pairs.append(dict(first_mask=x['mask'],second_mask=y['mask'],input_word=word,joint_probability='1/36',first_fine_profile=x['next_profile'],second_fine_profile=y['next_profile'],native=out))
o=dict(schema='Theory394CrossedGuardAndTwoDrawHistory-v1',tests=[40,44],source_actions=[16,17,27,33,44],tail_family=rows,admissible_exact='Atcrossedaddress7,thefirstF:delete0phase requires historyE andmarker0; all3worklettersareadmittedandothersrejectbeforefirstreturn. Admittedworklettergetsrecordedandoverwrittenduringmacro; inverse recoverstheoriginaltail, so untouchedtailassumptionisnotused.',two_draw_pairs=pairs,conditional_law='The36 suppliedorderedgraphpairs carryindependentuniformprobability1/36. Encodeboth17bitgraphs inoneactual34bitnativewordandexecute2macros. Fullinverseobservesbothsourceprofiles; jointdistributionisproductofretainedfineprofilelaws. Thisisanactualsuppliedancillalawdiagram; machinealonegeneratesnorandomness.',analytic_primitive_exclusion='Declarepositive rational reciprocal with canonicalworkcode1^p 0 1^q 0, p,q>=1, output1^q 0 1^p 0. Everycurrenttagmacrodeletes2 andappends6or4, so worklength increasesby4or2. Reciprocalpreservescode length. Forp!=q,zero macrosgivethewrongwordandanypositivefinite macrocount haswronglength. Thereforethissamefixedinstructionlanguage cannotimplementthatcanonicalreciprocalmacro atitsreturncuts. Examplep2q1:11010mustmapto10110,bothlength5; everypositive macroreturnhaslength>=7.',guard='Thiscanonicalencodinglengthobstructiondoesnotproveincomputabilityofreciprocalwithanotherencoding, outputobserverornewinstructionlanguage. Strongeranalyticprimitivesremaindeclaredproducerobligations.',automatic_promotions=0)
(D/'crossed-tail-two-draw-v1.json').write_text(json.dumps(o,indent=2,sort_keys=True)+'\n');print('crossedtails',len(rows),'two-stepnativepairs',len(pairs))

from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import json,runpy
D=Path(__file__).parent;S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');TABLE,EMPTY=S['TABLE'],S['EMPTY'];ss=Path('campaign-code/theory390/integral-history/verify_native_inverse_v1.py').read_text();ns={'TABLE':TABLE,'EMPTY':EMPTY};exec(ss[ss.index('def invert('):ss.index('canon=lambda')],ns);invert=ns['invert'];canon=lambda t:{i:s for i,s in t.items()if s!=EMPTY}
def digest(t,h,c):return sha256(json.dumps([sorted(canon(t).items()),h,c],separators=(',',':')).encode()).hexdigest()
def run(word,macros,tail):
 tape={i:(a,'E',0)for i,a in enumerate(word)};tape[len(word)+2]=('_','P',0);tape.update(tail);h=0;c='S:read';initial=(canon(tape),h,c);hs=[];cuts=[];expected=word
 for n in range(macros):
  start=len(hs);pre=digest(tape,h,c)
  while True:
   hs.append(digest(tape,h,c));rule,nc,w,d=S['transition'](c,tape.get(h,EMPTY));tape[h]=w;h+=d;c=nc
   if rule==7 and c=='S:read':break
   assert len(hs)<400000
  expected=expected[2:]+S['PROD'][expected[0]];assert ''.join(tape.get(h+i,EMPTY)[0]for i in range(len(expected)))==expected;assert all(tape[i]==v for i,v in tail.items());cuts.append(dict(index=n+1,pre_state_hash=pre,post_state_hash=digest(tape,h,c),native_start=start,native_end=len(hs),word=expected,head=h,control=c))
 for hh in reversed(hs):tape,h,c=invert(tape,h,c);assert digest(tape,h,c)==hh
 assert (canon(tape),h,c)==initial
 return dict(word=word,macro_count=macros,tail=sorted(tail.items()),cuts=cuts,native_steps=len(hs),full_state_inverse=True)
rows=[run('0011',5,{-50:('1','E',0),-49:('0','E',0)}),run('1010',4,{-71:('0','E',0),-70:('1','E',0)})];print('native macro steps',[r['native_steps']for r in rows],flush=True)
seams=[]
for code in[7,8,15,16]:
 n=code.bit_length()-1;word=''.join(str((code>>i)&1)for i in range(n));z=S['execute']({'schema':'Theory390TagRecorderInput-v1','word':word});s=S['encoded'](word);assert s==code;Q0=s//4;r=s%4;assert 4*Q0+r==s;seams.append(dict(code=code,word=word,output=z['source44_codes']['output'],native_steps=z['native_steps'],trace_sha256=z['native_trace_sha256'],floor_log2=n,floor_quarter=Q0,remainder=r,all_stack_branches=z['all_exact_stack_branches_checked'],minimum_log_argument=s,base=S['B'],input_domain='integer word code>=4; adjacent integer bit-length seams7/8 and15/16'))
(D/'arbitrary-macro-tail-inverse-v1.json').write_text(json.dumps(dict(schema='Theory393MacroTail-v1',tests=[40,44,53],rows=rows,seams=seams,theorem='For every finite m and every complete state x in D_m={x:T^j(x) has a finite first return for0<=j<m}, retain cuts n0=0<n1<...<nm. The primitive inverse recovers all states backwards; first-return minimality makes each inverse cut the nearest earlier S:read. Induction on m proves T^{-m}T^m x=x. An arbitrary tail is admissible exactly when it leaves every crossed primitive guard and each finite first-return condition valid; untouched tail examples are checked here.',two_cell_obstruction='At a product rectangle corner there are two distinct forward edges, advancing X or Y with the other complete state fixed. A state-injective directed native graph map cannot send both to a one-successor native instruction vertex. Therefore the supplied product square has no primitive directed single-machine realization preserving both full-state factors. A concurrent two-tape instruction system with an interchange rule is a different eligible receiver, not an existing primitive cell.',physical_event_guard='No prescribed-force itinerary or fresh random draw follows from deterministic inversion.',automatic_promotions=0),indent=2,sort_keys=True)+'\n')

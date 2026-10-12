"""Independent inverse uses only the complete post-state, never trace old symbols."""
from pathlib import Path
import json,gzip,runpy,hashlib
D=Path(__file__).parent;S=runpy.run_path(str(D/'native_tag_service_v1.py'));TABLE=S['TABLE'];EMPTY=S['EMPTY']
def invert(tape,pos,control):
 stage,q=control.split(':',1)
 if stage=='A':
  old,a=q.split('|');qn,b,d=TABLE[old,a];p=pos-d;c,h,m=tape.get(p,EMPTY);assert c==b and m==0 and h!='P';sym=(a,h,0);ctrl='S:'+old
 elif stage=='R':
  p=pos-1;c,h,m=tape.get(p,EMPTY);assert h!='P'
  if m==1:sym=(c,h,0);ctrl='A:'+q
  else:assert m==0;sym=(c,h,0);ctrl=control
 elif stage=='F':
  p=pos-1;c,h,m=tape.get(p,EMPTY);assert m==0 and '|'in h;old,a=h.split('|');assert TABLE[old,a][0]==q;sym=(c,'P',0);ctrl='R:'+h
 elif stage=='L':
  p=pos+1;c,h,m=tape.get(p,EMPTY);assert m==0
  if h=='P':sym=(c,'E',0);ctrl='F:'+q
  else:sym=(c,h,0);ctrl=control
 elif stage=='S':
  p=pos;c,h,m=tape.get(p,EMPTY);assert h!='P'and m==0;sym=(c,h,1);ctrl='L:'+q
 else:raise AssertionError('No admitted inverse stage')
 tape=dict(tape);tape[p]=sym;return tape,p,ctrl
canon=lambda t:{i:s for i,s in t.items()if s!=EMPTY};rows=[]
for name in['positive','changed','short','ones']:
 r=json.load(gzip.open(D/f'tag-{name}-output-v1.json.gz','rt'));w=r['input_word'];initial={i:(a,'E',0)for i,a in enumerate(w)};initial[len(w)+2]=('_','P',0);tape=dict(initial);pos=0;control='S:read';states=[]
 for e in r['native_trace']:
  states.append((canon(tape),pos,control));assert tuple(e['old_symbol'])==tape.get(pos,EMPTY);tape[pos]=tuple(e['written']);pos=e['position'];control=e['control']
 for prior in reversed(states):
  tape,pos,control=invert(tape,pos,control);assert(canon(tape),pos,control)==prior
 assert canon(tape)==initial and pos==0 and control=='S:read';rows.append(dict(case=name,full_config_inverse_steps=len(states),uses_trace_old_symbols_as_inverse_input=False))
controls=['S:'+q for q in S['STATES']]+['F:'+q for q in S['STATES']]+['L:'+q for q in S['STATES']]+['A:'+r for r in S['RECORDS']]+['R:'+r for r in S['RECORDS']]
local=0;destinations=set()
for ctrl in controls:
 for sym in S['SYMBOLS']:
  try:rule,nc,written,d=S['transition'](ctrl,sym)
  except ValueError:continue
  recovered=invert({0:written},d,nc);assert recovered==({0:sym},0,ctrl);key=(nc,written,d);assert key not in destinations;destinations.add(key);local+=1
out=dict(schema='Theory390FullNativeInverseAudit-v1',complete_local_domain_transitions_checked=local,all_allowed_tails_one_step_injectivity='The inverse uses only destinationcontrol and the written symbol at its fixed incoming displacement. Exhausting every finite control/complete-symbol pair therefore proves the local inverse for arbitrary surrounding tails on the entire allowed partial domain.',rows=rows,proof='Each inverse branch is selected from the postcontrol stage and retained post-tape marker/history. A→S decodes oldq,read symbol fromAcontrol; R distinguishes its marked predecessor; F decodes the deposited instruction record; L distinguishes newfrontierP from an ordinaryscan; S restores the unique markedhead. Every full tape/history/control/head state is recovered at each step. No old_symbol trace field enters the inverse function.',service_sha256=hashlib.sha256((D/'native_tag_service_v1.py').read_bytes()).hexdigest(),remaining='Every allowed localtransition has an inverse on its image, for arbitrary surrounding tails. This does not make the partial transition total, ensure arbitrary tails are initialized, or supply physical/fullhigher-chain realizations.',automatic_promotions=0)
(D/'full-native-inverse-audit-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(sum(r['full_config_inverse_steps']for r in rows),'fullstates inversechecked')

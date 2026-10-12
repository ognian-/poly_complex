from pathlib import Path
import json,gzip,runpy,hashlib
D=Path(__file__).parent;S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');TABLE,EMPTY=S['TABLE'],S['EMPTY']
s=Path('campaign-code/theory390/integral-history/verify_native_inverse_v1.py').read_text();ns={'TABLE':TABLE,'EMPTY':EMPTY};exec(s[s.index('def invert('):s.index('canon=lambda')],ns);invert=ns['invert'];canon=lambda t:{i:s for i,s in t.items()if s!=EMPTY}
def two(word):
 tape={i:(a,'E',0)for i,a in enumerate(word)};tape[len(word)+2]=('_','P',0);pos=0;ctrl='S:read';initial=(canon(tape),pos,ctrl);states=[];macro=[];expected=word
 for k in range(2):
  start=len(states)
  while True:
   prev=(canon(tape),pos,ctrl);rule,nc,w,d=S['transition'](ctrl,tape.get(pos,EMPTY));states.append(prev);tape[pos]=w;pos+=d;ctrl=nc
   if rule==7 and ctrl=='S:read':break
   assert len(states)<20000
  expected=expected[2:]+S['PROD'][expected[0]];actual=''.join(tape.get(pos+i,EMPTY)[0]for i in range(len(expected)));assert actual==expected
  macro.append(dict(index=k,word=actual,complete_head=pos,native_steps=len(states)-start,complete_tape=[[i,list(v)]for i,v in sorted(canon(tape).items())]))
 final=(canon(tape),pos,ctrl)
 for prior in reversed(states):
  tape,pos,ctrl=invert(tape,pos,ctrl);assert(canon(tape),pos,ctrl)==prior
 assert(canon(tape),pos,ctrl)==initial
 return dict(input_word=word,macros=macro,native_steps=len(states),inverse_uses_only_poststate=True,final_state=final)
rows=[two('0101101'),two('110010')]
out=dict(schema='Theory391TwoNativeTagMacros-v1',tests=[40,53,44],rows=rows,domain='The exact complete-state domain is D2={x inD_return : T(x) inD_return}, whereD_return requires each source376 partial native transition until the next S:read and no earlier halt. For initialized finitebinary words here, length>=2 and productionslength>=4 guarantee both tagmacrosteps; every intermediatecomplete-state guard is checked. The inverse is T^-1 followedbyT^-1 onT²(D2), using the retained history and unique stopping cut after each macro. Forgetting the cut/range guard makes arbitrary inverseiterationambiguous.',shared_recorder=dict(maps='A(X,Y)=(T X,Y); S(X,Y)=(Y,X), with S swapping complete tapes,heads,controls and histories.',common_domain='D_return timesD_return',SA='(Y,T X)',AS='(T Y,X)',witness_words=['0101101','110010'],SA_word_pair=['110010',rows[0]['macros'][0]['word']],AS_word_pair=[rows[1]['macros'][0]['word'],'0101101'],boundary='The two composable paths have different endpoints; their difference has boundary delta_(Y,TX)-delta_(TY,X), which is nonzero in the free0chains. A2cell cannot fill this without a new connecting1chain and its retained geometric realization. This is a genuine sharedcomponent noncommutation on a changed two-recorderreceiver, not two instructions within one deterministic run.'),branch_cut=dict(formula='J(u)=floor(Reu) on principal Arg(-pi,pi]. Let u=4+epsilon and compose J(u), J(J(u)/2).',left=['3','1'],at=['4','2'],right=['4','2'],retained_inverse='The tuple(k,r=u-k) retains the original complexu exactly. The second macro retains quotientq=floor(k/2) and remainderk-2q, so inverse reconstructs k=2q+remainder and u=k+r. A pair of floorvalues alone has infinitely many preimages.',hostile='Changing Arg to[-pi,pi) sends exactinteger4 to3 and corrupts the storedmarker; no continuity or numericalstability claim.'),physical_itinerary='No actual originalforce itinerary accessmap is supplied by complete symbolic inversion.',automatic_promotions=0)
assert out['shared_recorder']['SA_word_pair']!=out['shared_recorder']['AS_word_pair'];(D/'two-native-macros-and-shared-recorder-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('two-macro fullstate steps',[r['native_steps']for r in rows],'shared endpoints',out['shared_recorder']['SA_word_pair'],out['shared_recorder']['AS_word_pair'])

from pathlib import Path
import json,gzip,runpy,hashlib
D=Path(__file__).parent;S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');TABLE,EMPTY=S['TABLE'],S['EMPTY']
s=Path('campaign-code/theory390/integral-history/verify_native_inverse_v1.py').read_text();ns={'TABLE':TABLE,'EMPTY':EMPTY};exec(s[s.index('def invert('):s.index('canon=lambda')],ns);invert=ns['invert'];canon=lambda t:{i:s for i,s in t.items()if s!=EMPTY}
enc=lambda state:dict(tape=[[i,list(v)]for i,v in sorted(state[0].items())],head=state[1],control=state[2])
def run(word):
 tape={i:(a,'E',0)for i,a in enumerate(word)};tape[len(word)+2]=('_','P',0);pos=0;ctrl='S:read';initial=(canon(tape),pos,ctrl);states=[];macro=[];expected=word
 for k in range(3):
  start=len(states)
  while True:
   prev=(canon(tape),pos,ctrl);rule,nc,w,d=S['transition'](ctrl,tape.get(pos,EMPTY));states.append(prev);tape[pos]=w;pos+=d;ctrl=nc
   if rule==7 and ctrl=='S:read':break
   assert len(states)<30000
  expected=expected[2:]+S['PROD'][expected[0]];actual=''.join(tape.get(pos+i,EMPTY)[0]for i in range(len(expected)));assert actual==expected
  macro.append(dict(index=k,word=actual,native_steps=len(states)-start,complete_state=enc((canon(tape),pos,ctrl))))
 final=(canon(tape),pos,ctrl)
 for prior in reversed(states):
  tape,pos,ctrl=invert(tape,pos,ctrl);assert(canon(tape),pos,ctrl)==prior
 assert(canon(tape),pos,ctrl)==initial
 return dict(input_word=word,initial=enc(initial),macros=macro,native_steps=len(states),inverse_uses_only_poststate=True),states
rows_paths=[run(w)for w in['0101101','110010']];rows=[r for r,p in rows_paths];X,Y=[r['initial']for r in rows];TX,TY=[r['macros'][0]['complete_state']for r in rows];sa=[Y,TX];as_=[TY,X];mid=[TY,TX]
# Every connector edge is an actual native edge or its verified inverse. Compress
# via complete component paths, not by losing history/head/control coordinates.
px=rows_paths[0][1][:rows[0]['macros'][0]['native_steps']]+[None]
px[-1]=None
paths=[]
for (r,p) in rows_paths:
 n=r['macros'][0]['native_steps'];paths.append([enc(s)for s in p[:n]]+[r['macros'][0]['complete_state']])
assert paths[0][0]==X and paths[0][-1]==TX and paths[1][0]==Y and paths[1][-1]==TY
out=dict(schema='Theory392NativeThreeConnector-v1',tests=[40,44,53],rows=rows,full_first_macro_paths=paths,connector=dict(start=sa,middle=mid,end=as_,first_leg='Hold TX fixed; run full path Y -> TY in first component.',second_leg='Hold TY fixed; reverse full verified path X -> TX in second component.',edge_count=len(paths[0])+len(paths[1])-2,boundary='delta_(TY,X)-delta_(Y,TX)',all_native_inverse_domains_checked=True),two_cell=dict(receiver='Explicit product CW realization of the two macro paths, with S the complete component-swapping cellular isomorphism and its mapping cylinder.',vertices='(pathY[i],pathX[j])',squares='For each i<NY,j<NX the literal square [i,i+1]x[j,j+1] has four complete-state endpoint pairs; attaching maps are the four affine edge inclusions with signs +,+,-,-.',square_count=(len(paths[0])-1)*(len(paths[1])-1),boundary_cancellation='Internal edges cancel exactly by opposite product orientations; the retained whole rectangle supplies the four external macro paths. The mapping cylinder of swap supplies its naturality strips. These are actual topological cells of this declared receiver, not primitive instructions inside a single deterministic run.',original_native_2cell_supplied=False),inverse_return_theorem='Let D be the set of complete S:read states with a finite first positive return under the exact instruction table. The verified elementary inverse uniquely reconstructs each step on its image. If a finite forward path has no interior S:read state, its inverse has no interior S:read state. Therefore stop at the first prior S:read; this is the unique prior return cut. On D3={x:T x,T² x in D}, three inverses recover x from T³x. Arbitrary admissible retained tails are allowed if each forward return is finite; initialized tapes are checked examples, not the definition of D3.',hostiles=['Inverse invoked outside the exact instruction-image guard is rejected.','Dropping head/history/control can identify different vertices and invalidate connector boundaries.','A finite first-return condition cannot be replaced by arbitrary inverse iteration.'],physical_itinerary='The actual physical force/geometry itinerary map remains absent; symbolic finite returns do not construct it.',automatic_promotions=0)
(D/'native-three-connector-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('steps',[r['native_steps']for r in rows],'connector',out['connector']['edge_count'],'squares',out['two_cell']['square_count'])

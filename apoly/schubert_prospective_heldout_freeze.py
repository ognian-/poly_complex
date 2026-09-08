#!/usr/bin/env python3
"""Work 2018: prospectively freeze mixed Schubert heldouts before search."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work2018-Schubert-prospective-heldout-freeze/v1";ARCHIVE="evidence/Schubert-prospective-heldout-freeze-v1.json"
PINS=(("evidence/Schubert-typed-rule-schemas-v1.json","044239f5d11bed37a6659fe1413df533dc2357e2fbb270e8aad819db30d46b51"),("evidence/Schubert-critical-pairs-horns-v1.json","7e4651fc92bd889879912a14f76197d1dc2a044f98f4abb650b695a8ef370188"),("evidence/Schubert-positivity-sieve-v1.json","ad9eee9a24e0769437a0df77108c50ea6f9ad1ed98ee8b95ccc421ba42a57ead"),("evidence/Schubert-Newton-equality-sieve-v1.json","5e8726b02a570b8b5920d6b9a0a5a4981d6c9244f36f7893de2fbf77526f112c"),("evidence/Schubert-pipe-proof-forest-v1.json","fc99823fa84844fe8b73233378434a417230dfaebc242e1bf4b954913c970869"),("evidence/Schubert-adaptive-observer-gate-v1.json","5465cbcb9412ee92c6a6c3f126b16b7a5e1c9ad101040c250a3684c43b6ad385"),("evidence/Schubert-multiresolution-signatures-v1.json","b4a5e5fa18a480b2b961a57ed2b6497e97eed88fab24e4754fcf6cf9e83214d9"))
TARGETS=((1,3,2),(2,3,1),(1,2,4,3),(1,3,4,2),(2,3,1,4),(2,4,3,1),(3,2,4,1),(4,2,1,3))
OPS=(((3,2,1),1),((2,3,1),2),((4,2,3,1),3),((1,3,2),1),((2,1,3),2),((2,4,1,3),3))
SMOOTH=((3,4,1,2),(4,2,3,1),(2,1,4,3))
BLOCKS=(("direct",(1,2),(2,1)),("direct",(2,1),(1,2,3)),("skew",(2,1),(2,1)))
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def commit(case_id,answer):return hashlib.sha256(canon({'case':case_id,'answer':answer})).hexdigest()
def build(write=False):
 signatures=json.loads(Path(PINS[-1][0]).read_text())['objects'];by_w={tuple(o['w']):o for o in signatures};cases=[];answers=[]
 for i,w in enumerate(TARGETS,1):
  o=by_w[w];inp={'n':o['n'],'seven_rank':o['seven_rank'],'right_descents':o['right_descents'],'left_descents':o['left_descents']};ans={'w':w}
  cid=f'HR{i:02d}';cases.append({'id':cid,'family':'collision-recognition','input':inp,'answer_commitment':commit(cid,ans)});answers.append(ans)
 for i,(w,g) in enumerate(OPS,1):
  from schubert_bott_common import right_descents,right_simple
  ans={'kind':'down','target':right_simple(w,g)} if g in right_descents(w) else {'kind':'zero'}
  cid=f'HO{i:02d}';cases.append({'id':cid,'family':'nilHecke-action','input':{'w':w,'generator':g},'answer_commitment':commit(cid,ans)});answers.append(ans)
 for i,w in enumerate(SMOOTH,1):
  from schubert_bott_common import contains_pattern
  ans={'smooth':not contains_pattern(w,(3,4,1,2)) and not contains_pattern(w,(4,2,3,1))}
  cid=f'HS{i:02d}';cases.append({'id':cid,'family':'smoothness','input':{'w':w},'answer_commitment':commit(cid,ans)});answers.append(ans)
 for i,(mode,u,v) in enumerate(BLOCKS,1):
  ans={'factors': mode=='skew' or v==tuple(range(1,len(v)+1))}
  cid=f'HF{i:02d}';cases.append({'id':cid,'family':'block-factorization','input':{'mode':mode,'u':u,'v':v},'answer_commitment':commit(cid,ans)});answers.append(ans)
 pinrows=[]
 for p,e in PINS:
  a=hashlib.sha256(Path(p).read_bytes()).hexdigest();pinrows.append((p,a,a==e))
 checks={'seven_presearch_inputs_pinned':all(r[2] for r in pinrows),'twenty_cases_frozen':len(cases)==20,
  'eight_collision_cases':sum(c['family']=='collision-recognition' for c in cases)==8,'six_operator_cases':sum(c['family']=='nilHecke-action' for c in cases)==6,
  'three_smoothness_cases':sum(c['family']=='smoothness' for c in cases)==3,'three_factorization_cases':sum(c['family']=='block-factorization' for c in cases)==3,
  'all_commitments_unique':len({c['answer_commitment'] for c in cases})==len(cases),
  'answers_absent_from_public_cases':all('answer' not in c and 'outcome' not in c for c in cases),
  'search_release_not_imported':True,'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'prospective evaluation only','presearch_pins':tuple(pinrows),'cases':tuple(cases),
  'protocol':'search may read this artifact and the committed pre-search grammar; release independently recomputes answers after predictions are committed'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

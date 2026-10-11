import json,gzip,hashlib,itertools
from pathlib import Path
from fractions import Fraction as Q
O=Path(__file__).resolve().parent;P=O.parent/'integral-history';R=O.parents[2]
def load(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def dump(n,x):(O/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return [a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h]
def decode(A):
 # Independent elementary L/R peeling, then parse blocks.
 letters=[];a,b,c,d=A
 while [a,b,c,d]!=[1,0,0,1]:
  if a>=b and c>=d: a,c=a-b,c-d;letters.append('R')
  elif b>=a and d>=c:b,d=b-a,d-c;letters.append('L')
  else:raise ValueError('not a nonnegative determinant-one word')
 letters.reverse();word=[];k=0
 for x in letters:
  if x=='L':k+=1
  else:
   assert k>0;word.append([(k-1)//2,1 if k%2 else -1]);k=0
 assert k==0
 return word
h=load(P/'history-matrix-receipt-v1.json');checks=[]
for row in h['paths']:
 M=[1,0,0,1]
 for a,s in row['word']:
  k=2*a+(s==-1)+1;M=mul(M,[k+1,k,1,1])
 assert M==row['matrix'] and decode(M)==row['word'];checks.append(row['length'])
assert h['torus_square']['matrix']==[-107,5832,-2,109]
# Direct general EML algebra is recorded in review prose. Test affine global
# bijections of both orientations, not the author's nonlinear symbolic reducer.
ems=[]
for a,b in [(Q(3,2),Q(-7,3)),(Q(-5,7),Q(2,9))]:
 f=lambda x:a*x+b;fi=lambda x:(x-b)/a;S=lambda x,y:f(x)-fi(y);c=b
 F=lambda x:S(x,c);z=S(c,F(F(c)));N=lambda x:S(z,F(x));G=lambda x:N(S(z,x))
 for x,y in itertools.product([Q(-3),Q(0),Q(2,5)],repeat=2):assert F(x)==f(x)and z==0 and G(x)==fi(x)and S(G(x),F(y))==x-y
 ems.append({'a':str(a),'b':str(b),'nine_pairs':True})
# Verify all binding pointers resolve to the same facet and preserve original questions.
b=load(P/'all753-binding-passes-v1.json.gz')['rows'];f=load(P/'all260-facet-passes-v1.json.gz')['rows'];s=load(P/'all22-source-action-probes-v1.json.gz');r=load(P/'source-reread-v1.json.gz');c=load(P/'all19-completed-input-uses-v1.json.gz')['rows'];inp=load(P/'full-input-v1.json.gz')
assert len({(x['commitment_id'],x['facet_id'])for x in b})==753
for x in b:
 i=int(x['changed_receiver_pass_ref']['json_pointer'].split('/')[-1]);assert f[i]['facet_id']==x['facet_id'];assert not x['parent_closed'];assert x['parent_question_and_all_contexts_retained'];assert x['full_inherited_binding'] in inp['incidences']
assert {(x['commitment_id'],x['ordinal'])for x in s}=={(x['commitment_id'],x['ordinal'])for x in r}
assert all(not x['full_parent_closed'] and x['actual_changed_test'] and x['remaining_operand'] and x['source_passages'] for x in s)
assert all(not x['completed_local_status_changed'] and not x['replay_performed'] for x in c)
# Actual source bytes used by three services are independently pinned.
sp=[]
for paper,file,a,z in [('2610.02987','chainext.tex',956,1029),('2609.37610','main.tex',449,491),('2610.05892','generic_hodge_special_hodge_witt_1_.tex',346,373)]:
 p=R.parent/'poly-assist/sources/arxiv'/paper/'source'/file;raw=p.read_bytes();sp.append({'path':str(p),'sha256':hashlib.sha256(raw).hexdigest(),'read_lines':[a,z]})
dump('secondary-review-v1.json',{'status':'PASS-WITH-SCOPE-QUALIFICATIONS','automatic_promotions':0,'raw_history_lengths_independently_decoded':checks,'EML_changed_affine_controls':ems,'bindings':{'all753_preserved_literal_input':True,'all260_references_resolve':True,'all22_actions_link_exact_source_passage_sets':True,'all19_completed_local_inputs_preserved_without_replay':True},'source_pins':sp,'scope_qualification':'All260 family assignments inspected for changed-producer relevance; not260 independent mathematical derivations. Heisenberg degree012 and complete character DGCA need the separately frozen literal probes and remain pending. No broad parent is closed.','small_code_hygiene':'Sparse correction matrix accepts repeated zero entries before a nonzero entry because zero coordinates are not inserted in duplicate tracking. This does not change the mathematical matrix, but canonical duplicate rejection is weaker than its message suggests; no unsound certificate observed.'})
print('PASS secondary review')

"""Current candidates and explicit completed-operand replacement; no admission."""
from pathlib import Path
import json,hashlib,copy
D=Path(__file__).parent
R=next(p for p in D.resolve().parents if(p/'AGENTS.md').exists())
def pin(s):
 p=Path(s);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
d=json.loads((D/'proposed-records-v1.json').read_text());d['previous_candidate_packet']=pin(D/'proposed-records-v1.json')
d['authority']='Current candidates with v2 equation recipe and completed degree96 field probe; fresh independent mathematical review and root admission still required.'
canonical='openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026'
octic='For the original smooth Fermat octic V1 plane, the exact native-surface intersection calculation determines the ordered cycle matrix on each retained branch. At a_native^2=omega,d^2=1+i, M=8[[-1,-1],[1,-1]], v0=(-C0-C1)/16 and v1=(C0-C1)/16. All four branches are explicitly checked. The standalone v2 recipe sends rational (r,s) to a finite signed combination of saturated polynomial-ideal specifications, including the full isogeny translation r_isogeny=(32/3)(1-omega), with support degree896 and generic proper push multiplicity1. Compact-boundary and character-projector proofs are explicit candidates pending fresh review; cohomological equality is the stated target.'
octicdebt='After independent review, register the exact guarded recipe. Extend the marked inverse along the actual smooth family, preserving branches, and construct the original24 integral/Pham comparison, denominator saturation, bad-fiber and total/strict-transform Chow corrections. Uniform degree/precision bounds and a general Hodge inverse remain separate.'
field='The actual retained root1 now lies in an explicit rank-six polynomial quotient over the degree16 root0 field, hence degree96 using the previously proved irreducible factor. Exact products and quotient identities hold and every competing factor is excluded at the retained embedding. The other sextic is -target(i*T), but retained root2 is excluded from every i^k times root1; its matching root remains a separate obligation. No new I2 fiber is asserted.'
fielddebt='Adjoin the marked principal cube roots and the required cyclotomic constants, select the separate retained root2, then compute the original conic subresultants and verify embeddings before any new intersection or fiber claim.'
for r in d['records']:
 n=r['ordinal'];r['schema']='Theory421RootScopedCandidate-v2'
 if n in [77,79]:
  r['statement']=r['construction']=octic;r['remaining_operand']=r['next_exact_test']=octicdebt
  r['actual_receiver']=r['actual_receiver'].replace('Exact ordered2x2 and original24 integral marking remain absent.','The branch-sensitive ordered rational2x2 comparison is now computed; original24 integral marking remains absent.').replace('original ordered marking still require proof','original24 integral marking still require proof')
  r['evidence'] += [pin(D/'octic_marked_recipe_v2.py'),pin(D/'octic-marked-recipe-tests-v2.json'),pin(D/'octic-marked-recipe-positive-v2.json')]
  r['callable_services']=[dict(entrypoint='campaign-code/theory421/root/octic_marked_recipe_v2.py:construct',status='candidate-only; exact separate registry admission required',native_composable=False)]
 if n==88:
  r['statement']=r['construction']=r['statement'].split('Exact original native-surface restriction')[0]+octic+' '+field
  r['remaining_operand']=r['next_exact_test']=r['remaining_operand'].split('Independently review')[0]+octicdebt+' '+fielddebt
  r['evidence'] +=[pin(D/'pencil_relative_extension_v3.py'),pin(D/'pencil-relative-extension-output-v3.json'),pin(D/'pencil-extension-execution-qualification-v2.json')]
 if n in[83,88,89]:
  r['source_ids']=[canonical if s=='openai-Gale-faithful-cyclic-character-rank'else s for s in r['source_ids']]
  r['evidence'] += [pin(D/'consumer-mechanism-comparisons-v2.json'),pin('campaign-code/theory421/integral-history/proposed-records-v2.json'),pin('campaign-code/theory421/geometry/proposed-records-v1.json'),pin('campaign-code/theory421/analytic/proposed-records-v1.json')]
  r['guards']+=['The A5 crystalline square root is sqrt(-2), not sqrt(2); this is a separately marked nonpolarized donor. Geometry sealed IDs still say t420 and require an explicit current421 identity overlay before publication.']
p=D/'proposed-records-v2.json';assert not p.exists();p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')

"""Add the explicitly adjudicated geometric-domain connection without rewriting v1."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory396/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();t=R/p
 if t.exists():assert t.read_bytes()==b
 else:t.write_bytes(b)
proof=pin(D+'continuity-review/weighted-translation-domain-proof-v1.md')
probe=pin(D+'continuity-review/weighted-translation-probe-v1.json')
authority=pin(H+'translation-domain-adjudication-v1.md')
extra=' On this actual U, a chosen translation-invariant metric and positive invariant weight make the rational translation projectors reduce both the minimal and maximal closed de Rham Hodge forms and their heat semigroups. The signed four-axis projector has graded Betti image ranks1,4,6,12; a positive one-axis average has H3 image rank30. These reductions do not give harmonic representatives of every Betti class, preserve all85 marks, or identify the original physical/Work2 metric.'
guard='Both metric and weight must be invariant. Signed P_axes fails positivity and multiplication; the single-axis conditional expectation is a distinct operator. Domain reduction does not identify different closed extensions or repair quotient cup descent.'
remaining=' Compare the actual original Work2/physical metric and state to the invariant U model; construct a cup-coherent comparison or conditional chain correction while retaining exact85-mark loss and mixed weights.'
sel=read(H+'selected-records-input-v1.json');old=copy.deepcopy(sel['records']);dec=read(H+'selected-clause-decisions-v1.json')
for r in sel['records']:
 if r['ordinal']in [52,72]:
  r['statement']+=extra;r['guards'].append(guard);r['remaining_operand']+=remaining;r['next_exact_test']+=remaining
  r['evidence'] += [proof,probe,authority]
  r['independent_review_depth']+=' Root independently reconstructs the graph-closure/adjoint/form argument in translation-domain-adjudication-v1; no numerical or formal proof of the analytic claim is inferred.'
for r in dec['rows']:
 if r['ordinal']in [52,72]:
  current=sel['records'][r['ordinal']-1]
  for k in ['statement','guards','remaining_operand','next_exact_test']:r[k]=current[k]
  r['cross_line_adjudication']=authority
assert all(a==b for a,b in zip(old,sel['records'])if a['ordinal']not in [52,72])
dec.update(schema='Theory396RootClauseDecisions-v2',previous_revision=pin(H+'selected-clause-decisions-v1.json'),cross_line_adjudication=authority)
freeze(H+'selected-clause-decisions-v2.json',dec)
sel.update(schema='Theory396RootSelectedRecords-v2',previous_revision=pin(H+'selected-records-input-v1.json'),cross_line_adjudication=authority,root_decisions=pin(H+'selected-clause-decisions-v2.json'))
freeze(H+'selected-records-input-v2.json',sel)
print('74 records preserved; records52/72 gain one reviewed invariant-domain family.')

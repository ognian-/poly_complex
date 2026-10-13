"""Expose all three root-adopted surprise findings in the current searchable records."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory396/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();t=R/p
 if t.exists():assert t.read_bytes()==b
 else:t.write_bytes(b)
authority=pin(H+'source-surprise-adjudication-v1.md')
evidence=[authority,pin(D+'source-surprise/advisory-packet-v1.json'),pin(D+'source-surprise/derivations-v1.md'),pin(D+'source-surprise/probes-v1.json'),pin(D+'review-integral-root/source-input-review-v1.json')]
add={
26:(' In a separately declared insertion tower, finite-support tails give exactly ker(f), while product tails and weighted3-adic c0 tails retain the extra x parameter. Thus completion changes the actual inverse limit; the original localized Ainf receiver is not identified with this toy.', ' Apply the insertion comparison to the actual localized source domain and track retained kernel classes before any solid-limit claim.', 'insertion-tower-2609.36089v1'),
72:(' The positive single-axis average has DPP transversal weight3^-27. Conditioning on vertex0 and retaining the old degree-one projection gives boundary defect minus(e0+e27+e54)/3. Its cup defect is2/9 and the fixed-plus-kernel integral quotient is (Z/3)^27.', ' Construct a coherent conditional update in every degree and compare its lattice, chosen literal marks and cup correction; the failed prescribed update does not exclude all updates.', 'conditional-dpp-2609.20556'),
74:(' For the hostile endpoint partition{03,12,45}, H=E_endpoint E_binary E_endpoint has spectrum1^2,(1/3)^2,0^32 and H^n(E03)=3^-n E03. Its retained PF squared norm is rho[b,b]/(6*9^n), giving decay without exact finite-time erasure.', ' Compare the retained AF memory mode with an actual original geometric or recorder domain; the source noise independence and conditional-centering hypotheses require separate producers.', 'oai-conditional-coordinate-memory-2026-09-26')}
sel=read(H+'selected-records-input-v2.json');dec=read(H+'selected-clause-decisions-v2.json')
for r in sel['records']:
 if r['ordinal']in add:
  statement,debt,sid=add[r['ordinal']];r['statement']+=statement;r['remaining_operand']+=debt;r['next_exact_test']+=debt;r['evidence']+=evidence;r['guards'].append(debt);r['source_surprise_ids']=[sid]
for r in dec['rows']:
 if r['ordinal']in add:
  current=sel['records'][r['ordinal']-1]
  for k in ['statement','remaining_operand','next_exact_test','guards']:r[k]=current[k]
  r['source_surprise_adjudication']=authority
dec.update(schema='Theory396RootClauseDecisions-v3',previous_revision=pin(H+'selected-clause-decisions-v2.json'),source_surprise_adjudication=authority)
freeze(H+'selected-clause-decisions-v3.json',dec)
sel.update(schema='Theory396RootSelectedRecords-v3',previous_revision=pin(H+'selected-records-input-v2.json'),source_surprise_adjudication=authority,root_decisions=pin(H+'selected-clause-decisions-v3.json'))
freeze(H+'selected-records-input-v3.json',sel)
print('74 scoped records; all three surprise findings exposed explicitly in current records26/72/74.')

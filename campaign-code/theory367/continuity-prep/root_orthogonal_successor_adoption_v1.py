"""Adopt two inspected orthogonal proposals as pending questions, not theorems."""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,read,pin,canonical

P='campaign-code/theory367/continuity-prep/dlog-orthogonal-v1/'
old=read('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v2.json')
packet=read(P+'advisory-packet-v1.json');exact=read(P+'exact-receipt-v1.json')
assert packet['Source_initialized']is False and packet['current_authoritative_or_native_science_added']is False
for f in packet['advisory_facets']:
    assert f['status']=='pending'and f['automatic_promotions']==0 and f['semantic_executable']is False
    f['evidence']=packet['evidence']+[pin(P+'advisory-packet-v1.json'),pin(P+'freeze-manifest-v1.json')]
    f['root_adoption']='Accepted as a mandatory pending successor question with its full advisory evidence. The current32 scientific admissions and four executable finite interfaces are unchanged.'
    f['current_authoritative_math_promotion']=False
    f['root_review']='Root read the complete elementary derivation, all coefficient/rank/residue/Frobenius guards and the uncomputed baseline-table obligation; computational receipts are retained as proposal evidence.'
    old['facets'].append(f)
old.update(append_only_predecessor=pin('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v2.json'),
    new_orthogonal_advisory=pin(P+'advisory-packet-v1.json'),new_orthogonal_theorem_promotions=0,
    scope='All63 original parents/full inherited facets and all40 new pending successor facets remain mandatory; six historical search actions are additionally attached verbatim to their original parents.')
assert len(old['facets'])==40
with (ROOT/'campaign-code/theory367/continuity-prep/root-selected-successor-facets-v3.json').open('xb')as f:f.write(canonical(old)+b'\n')
print({'pending_successor_facets':len(old['facets']),'attachments':sum(len(f['parents'])for f in old['facets']),'new_theorem_promotions':0})

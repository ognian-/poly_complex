"""Fresh independent refinement checks and genus2 degree consequence review."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'campaign-code/theory366/review/publication'
checks = []

def read(p):
    return json.loads((ROOT / p).read_text())

def pin(p):
    b = (ROOT / p).read_bytes()
    return {'path': p, 'sha256': hashlib.sha256(b).hexdigest(), 'bytes': len(b)}

def check(label, test, details=None):
    checks.append({'check': label, 'passed': bool(test), 'details': details})

inputs = ['theory366-source-context-manifest-v2.json', 'theory366-publication-v2.json',
          'atlas-deltas/theory366/atlas/manifest-v2.json', 'theory366-current-metadata-qualification-v1.json',
          'campaign-code/theory366/geometry/genus2-universal-monodromy-proof-v2.md',
          'campaign-code/theory366/geometry/source-selection-genus2-feedback-v1.json',
          'campaign-code/theory366/geometry/sources/jacobian-PT-degree-359-410.tex']
s = read(inputs[0]); pub = read(inputs[1]); a = read(inputs[2])
old = read('atlas-deltas/theory366/atlas/manifest.json')
check('Atlas qualification preserves all serialized mathematical deltas and collection counts', a['deltas'] == old['deltas'] and a['collections'] == old['collections'])
expected = {
 'current_original_question_context': 'theory366-question-context-v1.json',
 'current_root_adjudication': 'theory366-commitment-adjudication-v1.json',
 'current_source_context': 'theory366-source-context-manifest-v2.json',
 'current_portable_contracts': 'theory366-mechanism-contracts-v1.json',
}
check('Actual atlas current context/source/adjudication/contract addresses are366', all(a['top_level_overlay'].get(k) == v for k,v in expected.items()))
check('Qualified publication selects qualified atlas with original grammar/coordinates', pub['current']['atlas'] == inputs[2] and pub['current']['grammar'] == 'atlas-deltas/theory366/grammar-manifest.json' and pub['current']['coordinates'] == 'theory366-coordinate-delta.json')
bad = []
for i,x in enumerate(s['new_sources']):
    p = x.get('primary')
    if isinstance(p,dict) and 'path' in p:
        check('Source entry' + str(i) + ': exact primary hash', pin(p['path'])['sha256'] == p['sha256'])
    if 'excerpt' in x:
        lines = (ROOT / p['path']).read_bytes().splitlines(keepends=True)
        lo, hi = x['start_line'], x['end_line']
        if not (1 <= lo <= hi <= len(lines)) or b''.join(lines[lo-1:hi]) != (ROOT / x['excerpt']['path']).read_bytes():
            bad.append(i)
check('All47 qualified source primary ranges are literal and exact', len(s['new_sources']) == 47 and not bad, bad)
feedback = read('campaign-code/theory366/geometry/source-selection-genus2-feedback-v1.json')
primary = feedback['original_literal_path']; inputs.append(primary)
raw = (ROOT / primary).read_bytes().splitlines(keepends=True)
span = feedback['span']
check('Fresh genus2 v2 feedback primary/excerpt hash and inclusive lines match', pin(primary)['sha256'] == feedback['sha256'] and pin(span['path'])['sha256'] == span['sha256'] and b''.join(raw[span['start_line']-1:span['end_line']]) == (ROOT / span['path']).read_bytes())

memo = '''# Independent Theory366 publication qualification and genus2 v2 review

This is an advisory independent read. Root alone decides mathematical admission.
The earlier mathematics review pins the genus2 v1 proof; it does not itself
establish that its reader saw the v2 addition. This receipt separately records
reading the complete v2 proof and its new exact primary lines359–410.

The additional argument is valid under the declared general PT/V-stability
foundation. The separating dual graph has two genus-one vertices and one edge,
hence is a tree. The primary source assigns one stable multidegree to a spanning
tree and specifies total degree chi+g−1. Here chi=−1 and g=2, so that degree is0.
The universal assignment is preserved by the component-swap automorphism.
Since its permitted tuple is unique, swapping fixes that tuple. Thus d1=d2 and
d1+d2=0 imply d1=d2=0 over the integers. This is a direct consequence of the
stated imported general-assignment foundation, not an independent proof of
PT/V-stability classification or a claim for arbitrary nongeneral stability.

The existing sheaf-kernel gluing keeps that degree and rigidification. The
ordered local-system calculation has two invariant coordinate divisors; taking
the swap invariants leaves their one-dimensional sum. It does not promote six
fixed-fibre classes into six global universal-stack cycles. The source-scoped
six/fifteen universal target and the independence of the two supplied closure
cycle candidates remain open. No new native or formal authority follows.

The current atlas-v2 qualification corrects stale361 current-address metadata
without changing any mathematical collection delta. All47 selected source
entries now have exact physical hashes and inclusive excerpt ranges. The
guarded-history EOF range is637–660; the v1 declared637–670 evidence remains
preserved as an explicitly corrected historical address, with unchanged bytes.

The accepted general5 seam-correction question and its full source/native guards
must be kept as an additional full operative variant under all four parents,
including openai312-elementary-expansion. That check is separate from the local
264-face/144-target-map negative calculation. The complete successor is audited
after it is written and after the actual current Source is closed.
'''
(OUT / 'genus2-and-current-refinement-review-v2.md').write_text(memo)
inputs.append('campaign-code/theory366/review/publication/genus2-and-current-refinement-review-v2.md')
receipt = {
 'schema': 'Theory366IndependentPublicationRefinementAudit-v2',
 'advisory_only': True, 'automatic_promotions': 0, 'new_Source_instances': 0,
 'global_mutations': 0, 'mirror_mutations': 0,
 'checks': checks, 'passed': all(c['passed'] for c in checks),
 'input_pins': [pin(p) for p in inputs],
 'genus2_v2_verdict': 'ACCEPTED_SOURCE_GUARDED_INTEGER_SWAP_CONSEQUENCE; universal independence remains candidate',
 'old_v1_review_read_v2_inferred': False,
 'complete_general5_registration': 'Require explicit full variant under all four inherited parents; v2 addendum pending at this receipt',
 'final_successor_coverage': 'PENDING root scope and actual current Source closure',
}
(OUT / 'refinement-audit-receipt-v2.json').write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps({'checks': len(checks), 'passed': receipt['passed'], 'receipt': str(OUT / 'refinement-audit-receipt-v2.json')}))

"""Explicit root update for exact CM11 discharge and canonical new-source ID."""
import json,argparse
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory397/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
ap=argparse.ArgumentParser();ap.add_argument('--continuity',required=True);args=ap.parse_args()
a=read(H+'publication-decisions-v1.json')
sel=read(H+'selected-records-input-v2.json')
cont=read(args.continuity)
assert cont['root_selected']==pin(H+'selected-records-input-v2.json')
assert cont['status']=='PASS-ADVISORY'
a['previous_uninstalled_decisions']=pin(H+'publication-decisions-v1.json')
a['mathematical_adjudication']=pin(H+'mathematical-adjudication-v2.md')
a['continuity_authority']=pin(H+'continuity-authority-v2.md')
a['binding_completion_admission']=pin(H+'exact-binding-completion-admission-v1.json')
a['new_whole_binding_closures']=a['new_exact_local_discharges']=2
a['local_binding_completion_reason']='Exactly bindings195/1209 satisfy every original CM11 good-prime/saturated-stabilizer clause at actual p23/67, with zero even relation kernel, principal theta and faithful common realization prime3. Preserve old94 completed inputs verbatim and append the two independently reviewed exact rows. All other2288 opening bindings and all63 broader parents remain pending; the characteristic3 crystalline candidate and original CM15/KS producers remain distinct.'
a['source_growth_records']={'kerz-saito-2015-finitefield-chow-modulus':50,'gardella-tracial-amenability-2024':74}
a['coordinates']=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],dict(current_scoped_statement=r['statement'],actual_receiver=r['actual_receiver'],guards=r['guards'],remaining_operand=r['remaining_operand'])]for r in sel['records']]
a['reviews'].append(pin(D+'literal-discharge-review/advisory-v2.json'))
for e in a['effort_rows']:
 if e['lane']=='continuity and new modular quotient':
  e['evidence']=pin(args.continuity);e['total']=36
  e['estimate']='Prior24 continuity/current-receiver comparison units and4 new modular quotient units, plus8 exact completion/continuity implementation units. Zero duplicate protected credit.'
 if e['lane']=='root mathematical integration':e['evidence']=pin(H+'mathematical-adjudication-v2.md')
a['effort_rows'] += [
 dict(lane='historical CM11 source-interface reconstruction',total=6,protected=0,evidence=pin(D+'public-review/cm11-literal-discharge-proof-v1.md'),estimate='Fresh explicit even-lattice, theta-stabilizer and complementary-pairing proof; conservative zero protected credit for reused Frobenius mathematics.'),
 dict(lane='independent exact literal completion review',total=8,protected=0,evidence=pin(D+'literal-discharge-review/advisory-v2.json'),estimate='Independent integer/Fraction Frobenius reconstruction and original full-predicate review, including current selected-record guards.'),
 dict(lane='root exact completion adjudication',total=4,protected=0,evidence=pin(H+'cm11-literal-adjudication-v1.md'),estimate='Root source-interface and literal-predicate review; serialization changes excluded.')]
a['halo']['client_receipts']['classical-hodge'] += ' Historical reopening additionally completes the exact CM11 ordinary good-prime/saturated-stabilizer facet at p23/67 with faithful ell3 and actual theta; no original broad hard gate closes.'
a['halo']['conditioned'].append(pin(D+'literal-discharge-review/advisory-v2.json'))
a['source_context']['historical_reopening']=dict(adjudication=pin(H+'cm11-literal-adjudication-v1.md'),completed_bindings=2,broader_parents_closed=0,protected_credit=0)
a['successor_test_count']=len(read(cont['successor_test_portfolio']['path'])['tests'])
assert sum(e['total']for e in a['effort_rows'])==412
assert sum(e['protected']for e in a['effort_rows'])==118
out=H+'publication-decisions-v2.json';b=(json.dumps(a,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/out
if f.exists():assert f.read_bytes()==b
else:f.write_bytes(b)
print(json.dumps(pin(out)))

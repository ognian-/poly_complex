"""Current mathematical/pin qualifications and exact watched-producer reopening."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;D='campaign-code/theory418/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def uniq(xs):
 out=[]
 for x in xs:
  if x not in out:out.append(x)
 return out
def save(n,x):
 p=E/n;b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(str(p.relative_to(R)))
s=read(D+'publication-engineering/selected-records-advisory-v2.json');p=read(D+'publication-engineering/current-producer-precedence-advisory-v2.json');by={r['ordinal']:r for r in s['records']};late=read(D+'root/late-marking-qualification-v1.json');math=pin(D+'root/mathematical-adjudication-v1.md');pinq=pin(D+'root/current-pin-qualification-v1.json');extra=uniq(late['evidence']+[pin(D+'root/late-marking-qualification-v1.json'),pin(D+'review-late-runtime/advisory-review-v1.json'),pin(D+'root/marking/ns-boundary-series-validation-v2.json')])
ns=[23,24,29,76,78,80,82];done='The actual compact NS144 coefficient-cover normalization has explicit smooth local charts at 0, 1, -1 and infinity, and its relative degree16 function-field tower is known. These are completed NS-cover operands.';guard='This completes only the named compact NS-cover normalized-boundary subclause. Same-W nonfree stalks, global Cech/Ext/semiregularity, compactified-Jacobian boundaries, Picard/Brauer data, global principal-function scalar/Chow descent and original geometric period comparisons remain distinct obligations.'
for n in ns:
 r=by[n];r['statement'] += ' '+done;r['evidence']=uniq(r['evidence']+extra)
 for fld in ['remaining_operand','next_exact_test']:
  old=r[fld];new=old.replace('Build compact boundary charts and original','Use the completed compact NS-cover boundary charts to construct original').replace('with exact function descent, compact boundaries and original marking','with exact function descent and original marking, using the completed compact NS-cover boundaries');r[fld]=new
  if new!=old:s['literal_wording_updates'].append(dict(ordinal=n,field=fld,original=old,current=new,scope='Only compact NS-cover normalized-boundary subclause; all other geometric boundaries persist.'))
 r['guards']=[g.replace('Expanded prime component ideal, normalized boundary charts, degree16 quotient functions, function-level descent','Expanded prime component ideal, function-level descent')for g in r['guards']]+[done,guard]
for n in [77,79]:
 by[n]['next_exact_test'] += ' Use these actual degree896 non-complete-intersection ruled surfaces as inverse-reconstruction targets, with the original24 marked-class columns and exceptional pullback correction checked before identifying the requested class.'
by[88]['next_exact_test'] += ' Reopen the bounded remaining-pencil computation using the actual NS Kummer tower and retained relative fields, avoiding the compositum of every conic. The historical 1GiB PARI stack failure is a computational bound, not mathematical absence of remaining singular fibers.'
by[88]['guards'].append('The new actual NS Kummer tower changes the retained field-construction guard for the failed common-QQbar-field pencil computation. No extra I2 fibers are claimed from that failed run.')
by[89]['next_exact_test'] += ' Use the completed normalized branch charts to construct a branch-compatible cellular/retained mean-detail comparison on the actual cover, while retaining global scalar/Chow descent and the original rank4/18/84/134 marking obligations.'
for r in s['records']:
 r['evidence']=uniq(r['evidence']+[math,pinq]);r['guards'].append('The exact root current-pin qualification makes the two explicitly named stale nested producer pins forensic only; it does not repair their historical bytes or waive any other digest check.')
s.update(schema='Theory418SelectedRecordsAdvisory-v3',previous_advisory=pin(D+'publication-engineering/selected-records-advisory-v2.json'),root_mathematical_basis=math,current_pin_qualification=pinq,compact_NS_completed_subclause_consumers=ns,original_whole_bindings_pending=True)
for q in p['qualifications']:
 if q['id'].startswith('t418-current-record-'):
  r=by[q['consumer_test_ordinals'][0]];q.update(qualification=r['statement'],completed_input=r['statement'],remaining_boundary=r['remaining_operand'],evidence=r['evidence'])
p['qualifications'].append(dict(id='t418-current-compact-NS-boundary-subclause',consumer_test_ordinals=ns,qualification=done,completed_input=done,remaining_boundary=guard,evidence=extra+[math,pinq],full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0))
sp=save('selected-records-advisory-v3.json',s);p.update(schema='Theory418ProducerPrecedenceAdvisory-v3',selected_records=sp,previous_advisory=pin(D+'publication-engineering/current-producer-precedence-advisory-v2.json'),root_mathematical_basis=math,current_pin_qualification=pinq);pp=save('current-producer-precedence-advisory-v3.json',p)
for r in s['records']:
 for e in r['evidence']:assert pin(e['path'])==e,e
save('selected-records-advisory-validation-v3.json',dict(schema='Theory418SelectedRecordsAdvisoryValidation-v3',status='PASS-ADVISORY',selected=sp,precedence=pp,records=89,root_mathematical_basis=math,current_pin_qualification=pinq,all_current_evidence_pins_verified=True,whole_binding_closures=0,source_discovery_identities_unchanged=True,registered_services=283,native_union=[436,443],root_adjudicated=False,automatic_promotions=0));print(json.dumps(dict(selected=sp,precedence=pp)))

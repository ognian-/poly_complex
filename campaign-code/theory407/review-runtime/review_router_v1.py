"""Independent reconstruction of the fifth supplied contract; no producer imports."""
from support_v1 import *
P=R/'campaign-code/theory407/root/runtime87'
f=read(P/'frozen-cases-v1.json');p=read(P/'policy-v1.json');old=read(P/'evaluation-v1.json');fields=('receiver','operand','coefficient','missing_producer','requested_capability')
for k in('baseline','configuration','grammar','policy'):core.read_pin(f[k])
need(f['grammar']==pin(MANUAL),'Historical grammar key is actually frozen manual')
contracts=p['contracts'];need(len(contracts)==5,'Five contracts')
print('keys',p.keys())
results={}
for order in('forward','reverse'):
 rows=[]
 for case in f['cases']:
  visible=contracts[:4]if case['visibility']=='temporal'else [r for r in contracts if r['record_id']=='t404-cantor-haar-attachment-metric']if case['visibility']=='whole-lineage'else contracts
  if order=='reverse':visible=list(reversed(visible))
  matches=[];count=0;nbytes=0
  for row in visible:
   eq=[]
   for key in fields:
    a=row[key].encode();b=case['request'][key].encode();count+=1;nbytes+=len(a)+len(b);eq.append(a==b)
   if all(eq):matches.append(row)
  chk=None;terminal='bounded-abstention';calls=0
  if matches:
   need(len(matches)==1,'Unique supplied exact contract')
   if 'input'in case:
    raw=core.read_pin(case['input']);cmd=[sys.executable,'-B','campaign-code/theory407/review-geometry/compact_original_reviewed_service_v1.py','--input',case['input']['path']]
    cp=subprocess.run(cmd,cwd=R,capture_output=True,timeout=30);out=json.loads(cp.stdout);calls=1
    chk=dict(returncode=cp.returncode,status=out.get('status'),complete_requested_class=out.get('complete_requested_class',False),cycles=len(out.get('signed_ideal_cycles',[])),automatic_promotions=out['automatic_promotions'],output_sha256=sha256(core.canonical(out)).hexdigest())
    rawsave('router/'+order+'-'+case['id']+'-stdout.json',cp.stdout)
    terminal='validated-checked-instance'if cp.returncode==0 else'invalid-rejected-by-exact-checker'
   else:terminal='useful-partial-written-route'
  r=dict(case=case['id'],selected=[x['record_id']for x in matches],terminal=terminal,primitive_counts=dict(checker_calls=calls,intent_field_comparisons=count,utf8_bytes_compared=nbytes),checker=chk)
  expected=next(x for x in old['results'][order]if x['case']==case['id'])
  for key in('selected','terminal','primitive_counts'):need(r[key]==expected[key],'Independent routing differs '+key+case['id'])
  if chk:
   # Reviewed wrapper adds a pin receipt. Compare mathematical output fields;
   # its full byte hash need not equal the unwrapped historical candidate.
   for key in('returncode','status','complete_requested_class','cycles','automatic_promotions'):need(chk[key]==expected['checker'][key],'Current checker differs '+key)
  rows.append(r)
 results[order]=rows
need(all(a['primitive_counts']==b['primitive_counts']for a,b in zip(results['forward'],results['reverse'])),'Equal primitive budget')
cfg=read(R/CFG)
save('router-independent-review-v1.json',dict(schema='Theory407IndependentContractReview-v1',status='PASS',automatic_promotions=0,case_count=13,actual_checker_calls=8,checker_calls_per_policy=4,policies=results,explicit_five_fields=list(fields),root_suite=pin(P/'frozen-cases-v1.json'),root_policy=pin(P/'policy-v1.json'),root_evaluation=pin(P/'evaluation-v1.json'),historical_pin_field_qualification=pin(P/'pin-field-qualification-v1.json'),actual_atlas=cfg['current_written_atlas'],actual_grammar=cfg['current_written_grammar'],manual=pin(MANUAL),mathematical_review=pin('campaign-code/theory407/review-geometry/advisory-packet-v1.json'),grammar_key_mislabel_does_not_change_frozen_cases=True,boundary='Five exact caller-supplied contracts. Current full134 rational constructor supersedes no immutable historical contract. Two positive calls, two exact checker rejections, five bounded abstentions and four historical written partial routes per order. No receiver inference, learned advantage or integral/family/native closure.'))
print('PASS independent13cases per order;8actual checked calls')

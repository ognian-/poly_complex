"""Serialize the root's separately read mathematical decisions; no automatic admission."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory383/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def verify(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=pin(x['path']);assert q['bytes']==x['bytes'] and q['sha256']==x['sha256'],x['path']
  else:
   for v in x.values():verify(v)
 elif isinstance(x,list):
  for v in x:verify(v)
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
seals=[D+'review-'+k+('/review-seal-v1.json' if k=='integral' else '/seal-v1.json') for k in ['geometry','integral','analytic','prismatic']]
for p in seals:verify(read(p))
records=read(O+'selected-records-draft-v1.json')['records']
reviews={k:{q.get('id',q.get('record_id')):q for q in read(D+'review-'+k+'/review-v1.json')['records']} for k in ['geometry','integral','analytic','prismatic']}
service_map={1:['t383-bar3'],2:['t383-k3-product'],4:['t383-supported-rees'],10:['t383-fiveary'],14:['t383-exterior-second'],16:['t383-eml-projective','t383-source376-branch'],17:['t383-building-chains'],19:['t383-erlang'],20:['t383-angular'],22:['t383-higher'],24:['t383-thorin'],25:['t383-independent'],26:['CM-Nygaard-inverse-Frobenius-divisors']}
decisions={}
for i,r in enumerate(records):
 lane={'integral-history':'integral','root':'prismatic'}.get(r['integration_lane'],r['integration_lane']);q=reviews[lane][r['id']]
 quals=[q.get('qualification',q.get('mandatory_qualification',q.get('required_qualification')))]
 assert quals[0]
 guards=q.get('guards',[]);quals+=([guards] if isinstance(guards,str) else guards)
 authority=q.get('authority',q.get('source_authority'))
 if isinstance(authority,dict):authority='Independently reconstructed source-dependent geometric and algebraic written proof, separately qualified finite exact computation; not formally verified or native-composable.'
 a=dict(decision='admit-scoped-with-guards',authority=authority,qualifications=quals,callable_services=service_map.get(i,[]),automatic_promotions=0,supplemental_evidence=[])
 if 'reviewed_statement'in q:a['statement']=q['reviewed_statement']
 if 'retained_residual'in q:a['remaining_operand']=q['retained_residual']
 if i==0:a['supplemental_evidence']=[pin(D+'review-geometry/'+p) for p in ['independent-cm11-v1.json','certificate-replay-v1.json']]
 if i==16:
  a['statement']=r['statement']+' The numeric branch service assumes membership in the seven-rule instruction table; three actual decoded instances are separate evidence. The Lean kernel verifies only the projective algebraic semantics.'
  a['remaining_operand']=q['retained_residual']+' Construct and validate the complete seven-rule instruction/control-state table on actual admitted source376 inputs.'
  a['supplemental_evidence']=[pin(O+'lean/receipt-v1.json'),pin('env-lean/EnvLean/Theory383ProjectiveEML.lean')]
 if i>=26:
  a['remaining_operand']=r['remaining_operand']
  a['supplemental_evidence']=[pin(D+'review-prismatic/review.md'),pin(O+'prismatic/complete-seal-v1.json')]
 decisions[r['id']]=a
assert len(decisions)==28 and all(d['authority'] for d in decisions.values())
hp=D+'review-integral/later-history-analytic-recheck-v1.json';h=read(hp)
pq='Root accepts the independent finite geometric Nygaard adapter in review-prismatic/review.md: finite perfection, filtered-map crystalline base change and local perfect-complex Nakayama replace the insufficient primary completeness sentence. Ordinary source limit is A^2 with noncommuting Witt specialization. This supplies no infinite derived/solid comparison or original-poly/CM11/analytic adapter.'
pp=[pin(D+'review-prismatic/review-v1.json'),pin(D+'review-prismatic/review.md')]
overrides=[dict(lanes=['analytic'],binding_pairs=[[q['commitment_id'],q['facet_id']] for q in h['affected_bindings']],
 qualifications=[h['new_constructed_local_operand'],'The explicit r=2^n branch has determinant1/2; wprime=2w compensates it. This is a changed receiver, not a stationary law or CP/forcing square.'],
 evidence=[pin(hp),pin(O+'lean/receipt-v1.json')],reviewed_receiver_application=h['new_constructed_local_operand'],remaining_operand=h['refined_remaining_operand'],next_action=h['refined_remaining_operand']),
 dict(lanes=['analytic'],family_ids=['t383-analytic-receiver-group-10'],qualifications=['Root has now admitted14 independently reviewed new finite checker contracts. Public activation still requires fresh runtime validation; native original-law/geometry composition is absent.'],evidence=[pin(O+'service-review-decision-v1.json')] if (R/O/'service-review-decision-v1.json').exists() else [],remaining_operand='Fresh public runtime activation of admitted finite checkers; original native law, geometry and full producer/observer composition remain separate required operands.'),
 dict(lanes=['analytic'],family_ids=['t383-analytic-receiver-group-34','t383-analytic-receiver-group-36'],qualifications=[pq],evidence=pp),
 dict(lanes=['integral-history'],family_ids=['new-unspecialized-CM-source-limit-guard'],qualifications=[pq],evidence=pp),
 dict(lanes=['geometry'],family_ids=['CM11-full-Frobenius-and-rational-fatness','full-derived-and-coefficient-map','native-fullrank-history-phase-and-retained-map'],qualifications=[pq],evidence=pp),
 dict(facet_ids=['t369-nonsplit-finite-filtered-minor-specialization','t371-finite-DVR-to-actual-prismatic-tower'],qualifications=[pq],evidence=pp,next_action='Compute R1lim and the actual derived/solid specialization and topology; construct explicit descent and original-poly/CM11 comparisons. Ordinary source vanishing is excluded; retain the original literal completion tests.')]
service_decision=freeze(O+'service-review-decision-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,service_ids=[s for ss in service_map.values() for s in ss],independent_reviews=[pin(p) for p in seals],authority='Finite checked instances only; written geometric, law-provenance and native-composition premises remain separate.',activation_requires_fresh_runtime=True))
overrides[1]['evidence']=[service_decision]
freeze(O+'scoped-math-admission-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,record_decisions=decisions,independent_seals=[pin(p) for p in seals],integral_coverage_review=pin(D+'review-integral/coverage-family-qualifications-v1.json.gz'),coverage_overrides=overrides,source_action_reviews=[pin(D+p) for p in ['review-geometry/source-review-v1.json','review-analytic/source-action-review-v1.json','review-integral/source-action-review-v1.json','review-prismatic/review-v1.json','continuity-integration/source-action-coverage-draft-v1.json']],new_whole_binding_closures=0,full_parent_closed=False))
text=(R/O/'mathematical-adjudication-draft-v1.md').read_text()
start=text.index('The primary geometry packet')
text='# Theory383 root mathematical adjudication\n\nRoot admits28 receiver-local clauses with the mandatory qualifications from four independent reviews. The14 finite checker contracts require separate public runtime validation before activation. All63 broader parents,557 facets and2298 operative bindings retain their exact completion tests. Written proofs, checked instances and the selective Lean kernel have distinct authority; automatic_promotions=0 and native_ports=0.\n\n'+text[start:]
text=text.replace('The proof of the actual CM\nidentification and geometric higher-Nygaard adapter requires independent\nreview.','The independent review reconstructs the actual integral CM identification\nand supplies the finite higher-Nygaard adapter by finite perfection, filtered-map\ncrystalline base change and local perfect-complex Nakayama. Root accepts this\nsource-dependent written argument, replacing the primary informal completeness\nstep; the finite service alone does not establish it.')
text=text[:text.index('Fresh review must qualify')]+'''All application families and46 literal source actions received independent review. Their2298 binding applications are applications of25 conservative mathematical families, not independent experiments. The source376 numeric checker assumes allowed instruction-table membership; the complete seven-rule control validator remains an explicit successor test. The later integral reconstruction supplies a real length-register transition and inverse, and root revisits70 affected analytic bindings: those inputs are now completed, while full source initialization, transcript/stationary law, common-event disintegration and original CP/state/core/metric/forcing maps remain missing.

The independently replayable CM11 sparse unit/Bezout algorithm gives60 pivots via10051 unimodular operations in16.84 seconds on the completed block. This is a new algorithmic input for both separately stalled larger blocks, not their answer. The old stopped computations remain evidence with exact bounds.

For the prismatic source root explicitly rejects the primary informal Nygaard-completeness shortcut. The accepted independent proof uses the actual finite filtered stages and divided maps, finite perfect base change to the crystal, the inherited actual odd Raynaud comparison, and Nakayama on the perfect cone. No interchange of an infinite inverse limit and tensor is used. The nonzero ordinary source limit and vanishing specialized inverse limit are accepted; R1lim, completed derived/solid tensor, topology, descent and original carrier maps remain pending.

All new completed clauses enter the successor as inputs. No broad parent, new whole binding or standing native gate is closed. Public checker activation and the proposal-only trajectory lane are separately reviewed and cannot promote a written result automatically.
'''
freeze(O+'mathematical-adjudication-v1.md',text)
print(json.dumps(dict(status='ROOT-DECISIONS-FROZEN',records=28,services=14,review_seals=4)))

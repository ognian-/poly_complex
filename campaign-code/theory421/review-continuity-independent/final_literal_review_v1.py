"""Pin an independent literal closure decision to final root-selected records."""
from audit_inherited_joins_v3 import ROOT,D,BASE,read,pin,resolve,pair
import argparse,json
ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);a=ap.parse_args()
sel=read(a.selected);records=sel['records'];assert len(records)==89 and [r['ordinal']for r in records]==list(range(1,90))
assert sel['root_adjudicated'] and sel['automatic_promotions']==0
for r in records:
 assert r['root_adjudicated'] and r['automatic_promotions']==0 and not r['full_parent_closed']
 assert r['id'].startswith('t421-')
 assert isinstance(r['remaining_operand'],str) and r['remaining_operand'].strip()
 assert isinstance(r['next_exact_test'],str) and r['next_exact_test'].strip()
I=read(BASE+'root/opening/inventory-v1.json');inp=I['complete_inputs'];old=read(inp['complete_binding_handoff'])['rows'];routing=read(inp['complete_receiver_routing'])['rows']
assert len(old)==len(routing)==2272
groups={}
for b,t in zip(old,routing):
 assert pair(b)==pair(t) and not b['facet_closed']
 ns=t['current_changed_producer_test_ordinals'];assert ns and all(1<=n<=89 for n in ns)
 assert all(records[n-1]['remaining_operand'] for n in ns)
 k=b['commitment_id'];g=groups.setdefault(k,dict(commitment_id=k,bindings=0,tests=set(),facets=set()))
 g['bindings']+=1;g['tests'].update(ns);g['facets'].add(b['facet_id'])
for g in groups.values():g['tests']=sorted(g['tests']);g['facets']=sorted(g['facets'])
assert len(groups)==63
life=read(BASE+'review-continuity/discovery-operand-lifecycle-v1.json')['rows'][0]
assert life['id']=='t420-root-octic-four-phase-inverse' and not life['whole_binding_closed']
q=read(BASE+'root/blind-lead-routing-v1.json');assert q['consumer_test_ordinals']==[4,16,73,83]
review=dict(schema='Theory421IndependentLiteralClosureReview-v1',status='PASS-ADVISORY',selected_records=pin(a.selected),independent_of_primary=True,root_adjudicated=False,automatic_promotions=0,accepted_bindings=[],literal_decision_pending=False,final_review=True,opening_bindings=2272,all_contexts=5353,active_contexts=5067,completed_inputs_retained=158,parent_count=63,literal_closure_decision='No new whole literal binding is admitted from this packet. The current scoped results supply operands but do not supply all clauses of their registered source/target, integral, geometric, analytic, state or higher-coherence comparisons. This is not an impossibility theorem or a permanent no-path result.',independent_join_audit=pin(str((D/'inherited-join-audit-v3.json').relative_to(ROOT))),reviewed_parent_coverage=list(groups.values()),scope_adjudications=[
 dict(family='octic',completed='All four branch-sensitive rational V1 comparison matrices and guarded equation recipes.',remaining='Original24 integral/Pham comparison, saturation, family transport, bad fibers and Chow identities. The ten watched compound comparisons remain pending.'),
 dict(family='NS / Work2 / object',completed='Actual holomorphic representatives and current separately qualified geometric automorphisms/quotients.',remaining='Actual marked98-cycle period/cochain maps, odd C49 data where not explicitly supplied, original Work2/K3/18/84/134 transports and integral gluing.'),
 dict(family='Q8 / integral',completed='Oriented geometric S3-to-bar period target and finite signed Bezout contraction.',remaining='Original arithmetic higher attaching comparison, rank8 marking and broader symbolic strand constructor. C4 restrictions do not choose the order8 orientation.'),
 dict(family='analytic / RDIC / Gamma',completed='Particular positive-time entropy regularization and separately guarded selected fractional intervals and unconditional tail certificates.',remaining='General normal-state operators, original selected-to-unselected observer map, bounded-error finite-prefix implementation and physical iid/clock. Operational quadrature refusal is retained.'),
 dict(family='crystalline / condensed',completed='Original A5 integral cyclotomic crystal action and qualified residue-extension factor criteria; ordinary de Rham calculations.',remaining='Algebraic polarized/filtered source-target morphisms, full Witt/F,V,R,d, PD/Nygaard/solid comparisons and original markings.'),
 dict(family='categorical / compiler',completed='Arity-three cellular homotopy, partial same-object local geometry and conductor family.',remaining='Higher coherence, integral refinement, actual ambient Floer adapter, full global Ext/semiregularity gluing and all original deformation directions.'),
 dict(family='discrete-Lie / original dynamics',completed='Original receiver-specific invariant-state and coefficient-map obstructions.',remaining='Nonlocal/nonlinear or changed-state source actions, original ordered building/graph maps and physical-state/clock comparisons.'),
 dict(family='runtime / discovery',completed='Five current separately callable candidate contracts and typed finite baseline trajectories.',remaining='Original mathematical maps, atomic/package snapshots and genuine learned generalization. Public admission is separately recorded and is not inferred from runtime wrappers; completed admission is not reasserted as missing.')],narrow_completed_discovery=pin(BASE+'review-continuity/discovery-operand-lifecycle-v1.json'),blind_Q8_persistence=pin(BASE+'root/blind-lead-routing-v1.json'),authority='Independent receiver-boundary review supported by fresh primary mathematics and current exact joins. No independent experiment per literal binding and no automatic promotion.')
(D/'local-binding-review-v1.json').write_text(json.dumps(review,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=review['status'],selected_records=review['selected_records'],accepted_bindings=[])))

"""Prepare advisory root mathematics and literal continuity; no atlas mutation."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):(D/name).write_text(json.dumps(x,indent=2)+'\n')
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
V=json.loads((D.parent/'opening/root-view-v1.json').read_text())
F={
'prym-periods':([89,83,88],'Actual C49 saturated six-loop lattice, actual two named holomorphic forms',
'Two certified nonzero Prym-character periods separate all four radical directions. Together with exact E0 pushforward they inject the real six-span. A strict separately callable rational-interval observer and conditional inverse reject unsupported original marking/existence claims.',
'Full49x98 period matrix, actual original18/84/134 and Work2/deRham marking, algebraic Prym identification and caller-bound existence remain.',
['prym-period-A2-output-v4.json','prym-period-B54-output-v4.json','period-coordinate-cli-checks-v1.json'],['prym_period_probe_v1.py','c49_period_coordinates_v1.py']),
'octic-full-tangent':([79,88],'Original294 four full unprojected primitive surface classes on the actual curved octic branch',
'For every nonzero rational k, the full unprojected tangent on these four classes has complex rank3 and irrational kernel (1,1-sqrt2,k(2-sqrt2),-k sqrt2). It has no nonzero rational kernel. The exact nonzero minor proves the uniform assertion. Selected projected classes and296 relative existence remain.',
'Use the larger signed diagonal orbit or actual projected correspondences to reconstruct equations and full marked transport; full Chow and original24/Pham comparisons remain.',
['octic-full-tangent-output-v1.json','octic-rational-tangent-output-v1.json'],['octic_full_tangent_v1.py','octic_rational_tangent_v1.py']),
'phi-span':([83,89,88],'Actual order4 C49 field symmetry applied to retained integral cycles Bj',
'Each actual phi(Bj) lies outside the rational old-six span: the new injective period observer would force coefficients2/3-delta_ij, contradicting its half-integral saturation. Any one image enlarges rank to at least7.',
'Compute literal phi(Bj) coordinates in integral98, full phi action and remaining144 symmetries, all49 periods and original in-house markings; no independence of all three images is supplied.',
['phi-old-span-obstruction-output-v1.json'],['phi_span_obstruction_v1.py']),
'octic-target-bockstein':([77],'Actual integral minus-character target constraint lattice inside A7 tensor fourth power',
'The one extra mod2 kernel direction has an explicit nonzero Bockstein: Cw/2 pairs nontrivially with a mod2 left-null vector. It cannot lift even modulo4. The integral kernel reduces with codimension1; the cokernel has precisely one Z/2 torsion factor.',
'Construct the full integral fourfold transfer/invariant lattice and original24/Pham maps before deriving two-primary monodromy Smith factors; graph Smith2,2,8 is not that answer.',
['octic-target-bockstein-output-v1.json'],['octic_target_bockstein_v1.py']),
'receiver-projection':([87],'Versioned qualified reviewed frontier with independently admitted actual/original receiver fields',
'A new versioned frontend applies explicit current_actual_receiver and separately current_original_receiver fields, retains historical values, and strictly rejects empty/malformed projections. Missing fields preserve history without inferred identity. Fourteen fixture checks pass; current publication invocation and independent review remain.',
'Actual current configuration and lifecycle review must precede activation. Generic source AST and original-map constructors remain absent; this adapter only exposes admitted metadata.',
['receiver-projection-checks-v1.json'],[])}
records=[]
for key,(ords,recv,stmt,res,ev,code)in F.items():
 records.append(dict(id='t426-root-'+key,mathematical_family=key,consumed_test_ordinals=ords,actual_receiver=recv,statement=stmt,construction=stmt,record_kind='scoped-result',evidence=[pin(D/n)for n in ev],code=[pin(D/n)for n in code],proof=pin(D/'geometric-derivations-v1.md')if key!='receiver-projection'else pin(ROOT/'apoly/reviewed_frontier_qualified_426.py'),source_use=pin(D/'source-use-v1.json'),authority_class='candidate-receiver-local-proof-and-exact-or-certified-computation',guards=[res,'Root admission and independent review required; no automatic mathematical promotion.'],remaining_operand=res,next_exact_test=res,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,semantic_executable=False,native_ports=0,native_composable=False,automatic_promotions=0,root_adjudicated=False))
save('proposed-records-v1.json',dict(schema='Theory426RootDistinctMathematicalRecords-v1',records=records,automatic_promotions=0))
rs=D/'proposed-records-v1.json';tests=[]
for t in V['tests']:
 matched=[(i,r)for i,r in enumerate(records)if t['ordinal']in r['consumed_test_ordinals']]
 tests.append(dict(t,substantive_current_pass=[ref(rs,'/records/'+str(i))for i,r in matched],changed_result=' '.join(r['statement']for i,r in matched),remaining_operand=' '.join(r['remaining_operand']for i,r in matched),next_exact_test=' '.join(r['next_exact_test']for i,r in matched),original_question_completion_retained=True,full_parent_closed=False,original_compound_predicate_executed=False,automatic_promotions=0))
save('per-test-results-v1.json',dict(schema='Theory426RootSixTestHandoff-v1',tests=tests,automatic_promotions=0,peer_geometry_test88_required=True))
families={
'Fermat-SNC-compact-integral-marking':'The actual C49 period observer separates four classes missed by the Gram pairing and phi(Bj) provably leaves their rational six-span. The literal octic target Bockstein exhibits one nonliftable mod2 direction. Neither supplies an original compactification push-pull map, the full fourfold integral invariant lattice, or original24/Pham and18/84/134 markings; the exact original mapping obligations stay pending.',
'inverse-equations-and-compatible-Hodge-transport':'The full unprojected four-cycle span is uniformly excluded on every nonzero rational curved branch, including the old compatible selected combination. Relative296 projected existence remains. Larger diagonal orbits/projected correspondences are required. C49 conditional inverse assumes genuine geometric period enclosures in the saturated six-span and proves uniqueness only; no arbitrary target algebraicity or original period operator is inferred.',
'source46-exact-hypothesis-scope':'Actual source continuation and period-annihilator mechanisms now execute on literal C49/octic receivers with branch/normalization guards. The new target mod2 obstruction shows a nonunit invariant step cannot be imported from an away-from2 comparison. No source theorem is upgraded solely from adjacency; original46 exact hypotheses and missing original producers remain required and receive the combined lane comparison.',
'typed-search-actions-and-verification-lifecycle':'A versioned explicit receiver projection fixes the old ignored current_actual_receiver field while retaining historical metadata and independent original_receiver admission. Typed period observation is callable with16actual controls; inverse returns conditional uniqueness and no existence. Native Source ports, generic source AST, and missing original marking constructors are not inferred. Actual current config plus equal-budget trajectory review are separate remaining campaign checks.'}
old=json.loads((ROOT/'campaign-code/theory425/review-continuity-semantic/all2272-literal-applicability-overlay-v3.json').read_text())['rows'];bm={r['historical_binding_index']:r for r in old}
fr=[dict(id=k,changed_producer_comparison=v,registered_missing_producer='Exact original facet and completion in each binding',original_full_predicate_executed=False,automatic_promotions=0)for k,v in families.items()];save('interface-family-probes-v1.json',dict(schema='Theory426RootInterfaceInvestigations-v1',families=fr,automatic_promotions=0))
rows=[]
for r in V['literal_obligations']:
 f=bm[r['binding_index']]['interface_family'];rows.append(dict(**r,changed_producer_applicability=ref(D/'interface-family-probes-v1.json','/families/'+str(list(families).index(f))),registered_missing_producer_obligation=r['facet_id'],all_original_questions_and_completions_retained=True,original_full_predicate_executed=False,full_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('literal-results-v1.json',dict(schema='Theory426RootLiteralApplicability-v1',rows=rows,automatic_promotions=0))
for kind,field,container,idkey in [('discovery','new_discovery_handoff','questions','id'),('source','source_consumer_probes','rows','source_id')]:
 p=V['current_complete_inputs'][field]['path'];doc=json.loads((ROOT/p).read_text());rows=[]
 for i,r in enumerate(doc[container]):
  ords=r['tests']if kind=='discovery'else[r['consumer_test_ordinal']]
  for o in ords:
   if o in V['ordinals']:
    rows.append(dict(identity=r[idkey],consumer_test_ordinal=o,exact_inherited_consumer=ref(p,'/'+container+'/'+str(i)),actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(V['ordinals'].index(o))),question_closed=False,original_source_action_executed=False,independent_execution_credit=0,automatic_promotions=0))
 save(kind+'-consumer-results-v1.json',dict(schema='Theory426RootConsumerPass-v1',rows=rows,automatic_promotions=0))
rows=[dict(**r,actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(V['ordinals'].index(r['consumer_test_ordinal']))),original_question_closed=False,automatic_promotions=0)for r in V['current_discussion_consumers']]
save('discussion-consumer-results-v1.json',dict(schema='Theory426RootDiscussionConsumers-v1',rows=rows,automatic_promotions=0))
save('new-discovery-questions-v1.json',dict(schema='Theory426RootNewQuestions-v1',questions=[dict(id=r['id']+'-remaining-interface',question=r['next_exact_test'],tests=r['consumed_test_ordinals'],producer=ref(rs,'/records/'+str(i)),question_closed=False,automatic_promotions=0)for i,r in enumerate(records)],automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory426RootCoverage-v1',ordinals=V['ordinals'],tests=6,literal_bindings=len(V['literal_obligations']),families=len(families),distinct_records=len(records),automatic_promotions=0))
print('Prepared five distinct records and six test handoffs; no root admission or original parent closure.')

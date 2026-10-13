"""Bounded independent publication, literal-route and optional-helper audit."""
from support_core_v1 import *
import importlib.util,runpy
S='campaign-code/theory401/root/selected-records-input-v3.json'
def module(path,name):
 sp=importlib.util.spec_from_file_location(name,R/path);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def main():
 rows=json.loads((R/S).read_bytes())['records'];group=read('proposed-grouping-v1.json');need(group['selected']==pin(S),'Coordinate selection differs')
 fields=['actual_receiver','statement','guards','remaining_operand','next_exact_test']
 for r in rows:
  need(all(r[f]for f in fields),'Missing current field')
  need(type(r['native_ports'])is int and r['native_ports']==0 and r['native_composable']is False and r['semantic_executable']is False and r['full_parent_closed']is False,'Authority')
  need(r['automatic_promotions']==0 and r['root_adjudicated']is True,'Root selection authority')
  need('K3-to-elliptic maps'not in ' '.join(str(r[f])for f in fields),'False K3 map retained')
  need('Historical ordinal or parent association does not itself show applicability'in r['continuity_association_boundary'],'Literal association guard missing')
  need(r['evidence']and r['current_receiver_ref']and r['full_original_record_refs'],'Receiver/provenance refs absent')
 for (_,carrier,value),r in zip(group['coordinates'],rows):
  need(carrier==r['id']and value=={f:r[f]for f in fields[:-1]},'Coordinate current-field mismatch')
 audit=dict(schema='Theory401CompleteCurrentFieldsAudit-v1',status='PASS-ADVISORY',selected=pin(S),mathematical_adjudication=pin('campaign-code/theory401/root/mathematical-adjudication-v2.md'),record_count=75,all_five_current_fields_read=True,all75_coordinate_fields_exact=True,automatic_promotions=0,root_adoption_required=True,
  independent_review_scope='Read current statements/receivers/residuals/next tests for all75 and inspected material guards against sealed reviews; this is not75 new independent mathematical reconstructions.',
  discovered_and_fixed=[dict(ordinal=52,fields=['statement','actual_receiver'],original_error='K3-to-elliptic maps',correct_receiver='Degree-six donor-curve C→E maps in the K3 product-curve construction',resolution='Root additive selectionv3; original evidence and v1/v2 preserved.')],
  material_guard_findings=[
   'Work2 interval certificate is primary; secondary optimizer proved only at2800, tie-wall/branch remain.',
   'K3 rational E8 pairing does not imply ordered section basis, integral division6 or primitive2/3 gluing; Ext excludes the declared simple fixed-leading-class family only.',
   'AS degree27/polarization and connected length27 kernel are distinct from reverse-norm cotangent rank1; no characteristic-zero Hodge comparison.',
   'Cech all-precision geometry is distinct from finite residue checks, chosen diagonal gauge and physical/derived comparison; complex and3-adic hypergeometric branches stay separate.',
   'Signed Picard inverse-pullback has kernel±I; changed M6 conjugation is not the mod5 coefficient or81 state map.',
   'Full jet uses covariant jerk and local inverse domains; singular prism fails unchanged periodic H1 seam, so no global domain/clock cast.',
   'RN compact obstruction is on the actual representation/Hilbert trace; changed carrier or normalized algebra trace remains eligible.',
   'Original law is infinite with fractional moments; integer tapes and finite tail checker are not native samplers.',
   'All-prime integral LEFT saturation, actual arithmetic asphericity, completed SDR and synthetic Hom defects have distinct receivers and grade/variance guards.',
   'Conductor law is projective norm-open; affine chart is not closed under all valid products.'],
  changed_clauses_reviewed=[7,31,36,42,52,66,71,74],whole_original_closures=0,new_native_rules=0,new_native_interfaces=0)
 save('all-current-fields-audit-v1.json',audit)
 inv=json.loads((R/'campaign-code/theory401/continuity-review/literal-facet-inventory-v1.json').read_bytes());m=runpy.run_path(str(R/'campaign-code/theory401/continuity-review/manual_receiver_families_v1.py'))
 need(set(x for ns in m['FAMILIES'].values()for x in ns)==set(range(555)),'Literal facet structural coverage')
 samples={3:['full-jet-density-connection-and-object'],7:['fermat-integral-SNC-target'],9:['normal-CP-state-and-core'],25:['normal-CP-state-and-core'],47:['moment-brane-and-Floer','full-jet-density-connection-and-object','geometric-metric-and-closed-domain'],69:['prescribed-force-and-whole-box','geometric-metric-and-closed-domain'],143:['initialized-recorder-and-retained-history','prescribed-force-and-whole-box'],150:['initialized-recorder-and-retained-history','prescribed-force-and-whole-box'],175:['original-Thorin-law-and-Stein'],246:['native-cellular-higher-and-coefficient-variance','building-group-and-arithmetic-action'],326:['original-entropy-and-support'],420:['fermat-integral-SNC-target'],440:['native-cellular-higher-and-coefficient-variance'],549:['initialized-recorder-and-retained-history','native-cellular-higher-and-coefficient-variance','building-group-and-arithmetic-action'],550:['native-cellular-higher-and-coefficient-variance','prescribed-force-and-whole-box'],551:['integral-syzygies-and-higher-relations','native-cellular-higher-and-coefficient-variance'],553:['prescribed-force-and-whole-box'],554:['full-jet-density-connection-and-object']}
 sample_rows=[]
 for n,expected in samples.items():
  actual=[name for name,ns in m['FAMILIES'].items()if n in ns];need(set(expected)<=set(actual),'Literal question misrouted')
  sample_rows.append(dict(facet=inv[n]['facet'],literal_questions=inv[n]['questions'],routes=actual,independent_question_review='Relevant guard family; original named receiver and broader question remain pending. Association is not a supplied map or completion.'))
 need(42 not in m['TESTS']['normal-CP-state-and-core']and 42 not in m['TESTS']['prescribed-force-and-whole-box'],'AS routed as state/force solution')
 save('literal-routing-review-v1.json',dict(schema='Theory401BoundedLiteralRoutingReview-v1',status='PASS-ADVISORY',automatic_promotions=0,inventory=pin('campaign-code/theory401/continuity-review/literal-facet-inventory-v1.json'),route_source=pin('campaign-code/theory401/continuity-review/manual_receiver_families_v1.py'),guard_arguments=pin('campaign-code/theory401/continuity-review/receiver_guard_arguments_v1.py'),applicability_reconstruction=pin(D/'independent-applicability-review-v1.json'),structural_facets=555,independently_read_literal_samples=18,samples=sample_rows,full555_independent_mathematical_review_claimed=False,per_binding_experiment_claimed=False,scope='Four mathematical guard arguments independently reconstructed and18 explicit literal facets checked against actual question text. Structural555 coverage does not assert555 proofs. The root and continuity reader retain complete literal routing responsibility.',root_adoption_required=True))
 helper='campaign-code/theory401/search-relevance/current_field_ranker_v1.py';h=module(helper,'t401_optional_helper_review');data=json.loads(gzip.decompress((R/'campaign-code/theory401/search-relevance/qualified-rows-v1.json.gz').read_bytes()));qs=data['records'];lookup={r['id']:r for r in qs};commands=[]
 for mode in ('full-overlap','current-weighted','bm25'):
  exact=qs[-1]['id'];out=h.ranking(qs,exact,mode,4);need(out['matches'][0]['id']==exact,'Exact-address precedence')
  for row in out['matches']:need(row['record']==lookup[row['id']],'Guard/current row mutation')
  commands.append(dict(mode=mode,query=exact,exact_first=True,returned_complete_rows_unchanged=True))
 hostile=[]
 for label,question,limit in [('blank',' ',4),('length','x'*4097,4),('bool-limit','Frobenius',True),('zero-limit','Frobenius',0),('too-large-limit','Frobenius',17)]:
  try:h.ranking(qs,question,'bm25',limit)
  except ValueError as e:hostile.append(dict(case=label,rejected=str(e)))
  else:raise ValueError('Helper hostile accepted')
 for field,value in [('guards',[]),('native_ports',1),('semantic_executable',True),('full_parent_closed',True),('automatic_promotions',True)]:
  r=copy.deepcopy(qs[0]);r[field]=value
  try:h.ranking([r],'Frobenius','bm25',1)
  except ValueError as e:hostile.append(dict(case=field,rejected=str(e)))
  else:raise ValueError('Helper authority hostile accepted')
 save('optional-retrieval-independent-review-v1.json',dict(schema='Theory401OptionalRetrievalIndependentReview-v1',status='PASS-WITH-METADATA-QUALIFICATION',automatic_promotions=0,root_adoption_required=True,implementation=pin(helper),upstream_evaluation=pin('campaign-code/theory401/search-relevance/evaluation-v1.json'),configuration_fragment=pin('campaign-code/theory401/search-relevance/configuration-fragment-proposal-v1.json'),code_review='Reads QualifiedReviewedFrontier.current_view rows; verifies owner after ranking; returns canonical full records and guards; exact record/parent addresses precede score; no constructor, checker, atlas write or authority promotion.',actual_independent_controls=commands,hostiles=hostile,metadata_qualification='ranking_fields dictionary weights apply only to current-weighted. BM25 concatenates those field names without field weights, then uses ordinary document BM25. No score, query split, tuning or returned record is changed by this clarification.',recommendation='Admit only as an optional read-only retrieval view; preserve current backend default and mixed-result qualification. Root must execute the documented command against the actual401 config after publication.',published401_routing_tested=False,trained_ranker=False,default_replacement_recommended=False))
 print('PASS75 current fields/75 coordinates;555structural+18literal;optional helper13controls')
if __name__=='__main__':main()

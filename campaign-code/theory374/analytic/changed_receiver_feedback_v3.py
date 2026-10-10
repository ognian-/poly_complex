"""Append literal qualifications after root review and actual integral producers."""
from pathlib import Path
import json,gzip,hashlib,sqlite3,sys,time
R=Path.cwd();O=R/'campaign-code/theory374/analytic';sys.path.insert(0,str(R/'apoly'))
import september_intake as intake
from reviewed_frontier_search import ReviewedFrontier
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):(O/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
plans=json.load(open(O/'facet-source-role-plans-v1.json'))['plans']
rows=[
 (59,'F','The literal named pinned EML normalization DAG is retained as an input; no new node count is verified or claimed. Test its actual typed operations, equality and full normalizer separately from the positive512 law.','Actual executable native DAG and whole normalization certificate remain pending; the facet name is not a verified node-count computation.'),
 (179,'A,B','The primitive Laurent Ext4 class obstructs a pi1-identity map from the UNPUNCTURED T4 to X3. The actual punctured U radial retract and supplied C5 carrier remain accepted373 inputs; state EJ=id alone cannot certify their topology.','Twisted Postnikov descent and original affine Fermat/source/native operation comparisons remain pending; the existing U retract is not missing.'),
 (180,'A','Retain the accepted actual punctured U-to-X3 radial retract and explicit marked C5 carrier as inputs. The new normal fullB state maps enrich that actual measure receiver; they do not create a map from unpunctured T4 or identify the original affine Fermat object.','Original affine Fermat/source, mixed-Hodge/operation and original81 state/core comparisons remain pending; do not reclassify the actual U retract as unconstructed.'),
 (182,'A,B','The integral lane now supplies the actual faithful orbit-to-face-to-ambient normal state lift: normalization108, epsilon1/4, lower bound3/4, trace1, exact fullB reference and27-choice G81 orbit. Its ambient scalar states fail H1 and even H^(1/2), yet the exact48-plane translation bound gives every finite logarithmic Gamma L2power.','Original81 sheet, Fermat prior, prescribed forcing and complete initialized history remain pending. For sigma tensor rho the L2-power conclusion requires sigma in L2(B); a generic positive period-preserving cochain functor remains unconstructed.'),
 (6,'A,B,D','The actual finite orbit supplies a normal faithful radial state in every finite logarithmic Gamma L2power despite geometric H1 failure. This provides a concrete scalar L2 Gamma form-domain input; it supplies neither original81 nor convergence of endpoint entropy and integrated jump energy through the original approximants.','Actual E81 regular-jump state/core map and both independent nonlocal entropy-energy convergence arguments remain pending.'),
 (115,'A,B,C','The exact fullB radial pair now transports the faithful27-choice integral orbit. A finite48-plane partition gives fractional H^s for all0<s<1/2 and every finite logGamma power, while actual jump27 excludes H^(1/2)/H1. Ambient heat/Gamma still do not preserve all ranJ.','Original81, Fermat, full initialized state and ambient/radial clock maps remain pending; no generic cochain-to-state or entropy-energy identity follows.'),
 (203,'B,F','The actual finite orbit further separates regularity domains: all finite logGamma powers coexist with a jump27 and failureH^(1/2). This does not repair the principal LambertW argument field or create a composition-closed analytic-germ congruence.','Actual LambertW argument charts, denominators and full operation-compatible native DAG kernel remain pending.'),
 (204,'B,C','Actual27-choice radial step states give a new non-H1 example in every finite Psi(A)^m domain. The exact fractional threshold is s<1/2 and the endpoint fails. L2 domain membership does not imply a bounded weakstar sector, native analytic vector or ambient semigroup lumpability.','Original native Banach norms/core and uniform complex-sector constants remain pending; arbitrary normal B-density requires its own L2/domain guard.'),
]
qualified=[]
for index,sections,probe,residual in rows:
 qualified.append(dict(facet_index=index,facet_id=plans[index]['facet_id'],proof_sections=sections,superseded_preseal_test=plans[index]['NEW_mathematical_probe'],NEW_source_premise=probe,NEW_receiver_local_probe=probe,exact_remaining_original_producer=residual,original_guards=plans[index]['literal_guards'],original_remaining_operand=plans[index]['literal_remaining_operand'],source_actions=plans[index]['source_action_roles'],broader_parent_closed=False,automatic_promotions=0))
obj=dict(schema='Theory374AnalyticLiteralFacetQualification-v3',base_205_plans=pin(O/'facet-source-role-plans-v1.json'),base_645_receivers=pin(O/'receiver-passes-v1.json.gz'),base_afterfeedback_678=pin(O/'afterfeedback-search-v1.json.gz'),qualifications=qualified,count=8,controlling_rule='Apply these explicit changed-input qualifications after the byte-frozen205 v2 tests; preserve earlier table and query evidence.',changed_inputs=[pin(R/'campaign-code/theory374/integral-history/state-bridge-proof-v1.md'),pin(R/'campaign-code/theory374/integral-history/finite-orbit-normal-face-state-receipt-v1.json'),pin(O/'orbit-step-logdomain-proof-v1.md'),pin(O/'orbit-step-partition-exact-v1.json')],root_feedback='Root read all205 v2 rows and corrected59/179/180/182 before advisory seal; root identified actual punctured retract and changed orbit state inputs.',automatic_promotions=0)
write('literal-facet-qualifications-v3.json',obj)
conns=[];issued={};backend=[]
for name in ['september-2026','october-2026-high-value']:
 p=R/'literature'/name;co=sqlite3.connect((p/'search.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True);_,ass=intake.load_assignments(p);conns.append((name,co,ass));issued[name]={}
owner=ReviewedFrontier(json.load(open(R/'search-current.json')));queries=[]
try:
 for row in qualified:
  q=row['facet_id'].replace('-',' ')+' '+row['NEW_receiver_local_probe']+' '+row['exact_remaining_original_producer'];rec=dict(facet_index=row['facet_index'],facet_id=row['facet_id'],query=q,actual_mathematical_feedback=row['NEW_receiver_local_probe'],source_libraries=[])
  for name,co,ass in conns:
   hits=[]
   for payload,score in co.execute('SELECT c.payload,bm25(cards_fts) FROM cards_fts JOIN cards c ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? ORDER BY bm25(cards_fts),c.mechanism_id LIMIT 2',(intake._fts_expression(q),)):
    c=json.loads(payload);issued[name][c['mechanism_id']]=c;hits.append(dict(card=c,score=score,source_theorem_imported=False))
   rec['source_libraries'].append(dict(library=name,matches=hits))
  rec['reviewed_atlas']=owner.query(q,limit=1);rec['automatic_promotions']=0;queries.append(rec)
 owner.verify()
finally:owner.close()
for name,co,ass in conns:
 backend.append(dict(library=name,issued_distinct_cards=len(issued[name]),source_file_pins_verified=intake.verify_issued_source_pins(list(issued[name].values()),ass),read_only=True));co.close()
write('changed-receiver-afterfeedback-v3.json',dict(schema='Theory374AnalyticChangedLiteralReceiverSourceFeedback-v3',qualifications=pin(O/'literal-facet-qualifications-v3.json'),queries=queries,counts=dict(changed_facet_queries=8,actual_source_libraries=2,actual_written_atlas_queries=8),backend=backend,automatic_promotions=0,native_ports=0))
print(json.dumps(dict(status='qualified-changed-receiver-feedback-PASS',facets=8)))

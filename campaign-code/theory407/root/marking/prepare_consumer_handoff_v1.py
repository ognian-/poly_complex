#!/usr/bin/env python3
"""Root's explicit marking consumer dispositions; no propagation credit."""
import gzip,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[4];D='campaign-code/theory407/root/marking/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,d):
 p=R/D/n;b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
def ref(p,i):return dict(manifest=pin(p),json_pointer=i,full_record_preserved=True)
p=read('campaign-code/theory407/opening-inventory/root-marking-portfolio-v1.json');ci=p['complete_inputs']
rp=D+'proposed-records-v1.json';records={r['ordinal']:r for r in read(rp)['records']}
ev=[pin(D+'derivations-v1.md'),pin(D+'compact-original-marking-data-v1.json')]
scope='Actual fixed original134 rational marking: original20 Pham plus oriented boundary2, ellipticW4 unchanged. Both distinct rank4 geometric comparisons and Hodge40 equation construction are completed candidates; integral compact gluing, families and historical joint embeddings remain.'
source_notes={
 'MS1908.03221v2':'The fixed full134 reconstruction now uses independently existing integral cycles and certified separating periods, so it does not interpret arbitrary period-kernel relations as equations. The exact success domain is Hodge40 on the declared fixed rational marking; no general inverse-period criterion follows.',
 'pham-explicit-cycles-2609.27301':'The original Pham marking now receives exact integral columns for both missing rank4 sectors. Resonantb2 uses root-variation endpoint polynomials; b0 conics use existing certified transport. Integral compact gluing and family marking remain.',
 'schuett-shioda-2010-elliptic-surfaces':'The actual tau quotient has an isotrivial elliptic equation; two section triples lift to six tauplus conics and generate primitiveK4 integrally. These conics meet the separate genus-one pencil evenly, so they do not supply an odd section or prove torsor index1.',
 'pichon-pharabod-2401.05131v2':'Actual integral existence plus certified period separation identifies all four new conic difference columns with index1. Exact fixed degree equations and bounded rational input succeed; arbitrary-variety degree/precision bounds remain.',
 'huybrechts-k3-nef-pencil-proposition3.10':'New K4 divisors have intersection4 with the actual pencil. They enrich NS but give no odd multisection or section; the completed pencil and Jacobian remain inputs.',
 'vertical-line-bundle-sign-2609.38442v1':'Conic sheet signs, positivei branch lines and two oriented boundary components are explicit in full134 class reconstruction. A historical common4177/complex embedding is still unproved; the common-field probe reachesdegree64 before a bounded timeout.',
 'dlmf-23.6-elliptic-periods-1.2.8':'The completed exact ellipticW4 basis and corrected period normalization are consumed unchanged by the full rational product constructor. They supply no new equality or isogeny between the distinct elliptic factors.',
 'villaflor-loyola-1812.03964v5-conic-periods':'Fresh exact source-to-execution applies Theorem1.2 on the ordinary sextic cover to six new conics and five branch lines. Explicit Jacobian/Hessian reduction,625 factor anddegree3 trace identify both original rank4 sectors; no weighted theorem is assumed.'}
sp=ci['complete_source_consumer_probes']['path'];sr=read(sp)['rows'];srows=[]
for i in p['source_consumer_row_indices']:
 s=sr[i];n=s['consumer_test_ordinal'];srows.append(dict(inherited_row_index=i,source_kind=s['source_kind'],source_id=s['source_id'],consumer_test_ordinal=n,full_inherited_source_consumer=ref(sp,f'/rows/{i}'),current_candidate=ref(rp,f'/records/{[83,88,89].index(n)}'),receiver_local_statement=source_notes[s['source_id']],remaining_marked_source_receiver_input=records[n]['remaining_operand'],next_receiver_probe=records[n]['next_exact_test'],evidence=ev,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('source-consumer-probes-v1.json',dict(schema='Theory407RootMarkingSourceConsumerPasses-v1',rows=srows,scope=scope,automatic_promotions=0))
dp=ci['complete_discovery_handoff']['path'];dq=read(dp)['questions'];drows=[]
for i,n in p['discovery_question_index_and_consumer_ordinal']:
 key=dq[i]['id']
 if 'joint' in key or 'Hensel' in key or 'orientation' in key:
  answer='The new full134 constructor declares every sheet and complex field. A bounded common-field attempt reachesdegree64 but not the common old4177 embedding; this exact historical comparison remains pending.'
 elif 'resonant' in key or 'branch-line' in key:
  answer='An exact alpha0 root-variation formula and ordinary-sextic CI residues identify four branch differences integrally, determinant1 in affine sigma-fixed4. Two oriented boundary classes extend the rational marking; index5 compact gluing remains.'
 elif 'tauplus' in key or 'sigma-noninvariant' in key:
  answer='Six actual tauplus/gminus conics give four integral difference columns, determinant1 in primitiveK4, certified with b0 periods. This producer is now consumed by full134 Hodge40 equations; family and integral splitting remain.'
 elif any(w in key for w in ['signed','Fold','retained']):
  answer='Full original134 inputs now reconstruct as signed actual products with conic, branch and hyperplane corrections. Exact multiplicities and fields are retained; general Fold/cochain compatibility and family descent remain separate.'
 elif any(w in key for w in ['pencil','nef']):
  answer='The new primitiveK4 conics have actual original coordinates and intersection4 with the existing pencil. They alone cannot supply an odd multisection; the torsor section/index problem remains.'
 elif any(w in key for w in ['period','Fisher','primitive','polarized','cup']):
  answer='Actual residues plus certified b0 transport and exact resonantb2 give both missing geometric marking blocks. The exact full40 cup matrix is indefinite; a positive Work2/Fisher metric needs a polarization/Hodge-star comparison, not an unqualified isometry.'
 elif 'refined' in key or 'faithfulness' in key:
  answer='Both compact boundary classes are explicitly retained in the full rational marking, with index5 integral defect. This repairs fixed-product rational class reconstruction, while open forgetting and octic/specialized excess data remain distinct.'
 elif 'smith' in key or 'gluing' in key:
  answer='New conic differences and branch differences each have index1 in their primitive rank4 sector; K16 plus invariant4 has index81 in affine20 and affine20 plus boundary2 has index5 in compactK3. The actual integral overlattice columns remain pending.'
 else:
  answer='Both formerly missing rank4 sectors now have actual original integral generators. Full original134 rational input admits exact Hodge40-to-equations construction on the fixed product. This supplies the watched producer while retaining receiver-specific cochain, family, integral, specialization and historical-embedding obligations.'

 drows.append(dict(question_index=i,question_id=key,consumer_test_ordinal=n,full_inherited_question=ref(dp,f'/questions/{i}'),current_candidate=ref(rp,f'/records/{[83,88,89].index(n)}'),receiver_local_statement=answer,remaining_operand=records[n]['remaining_operand'],next_exact_test=records[n]['next_exact_test'],evidence=ev,whole_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discovery-consumer-probes-v1.json',dict(schema='Theory407RootMarkingDiscoveryConsumerPasses-v1',rows=drows,scope=scope,automatic_promotions=0))
bp=ci['complete_literal_routing']['path'];br=read(bp)['rows'];brows=[]
for i in p['watched_producer_literal_binding_row_indices']:
 b=br[i];brows.append(dict(current_array_index=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],inherited_routing=ref(bp,f'/rows/{i}'),execution_owner=b['execution_owner'],watched_producer_only=True,current_result='Full original134 rational Hodge40 constructor and both actual rank4 markings are available with declared branches, multiplicities and inherited precision qualifications.',full_original_scope=scope,remaining_operand='The original owner must consume the actual constructor in its marked receiver; this watched edge supplies neither its compact comparison nor a compound parent closure.',evidence=ev,whole_binding_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('watched-binding-handoff-v1.json',dict(schema='Theory407RootMarkingWatchedProducerHandoff-v1',rows=brows,automatic_promotions=0))
put('consumer-handoff-v1.json',dict(schema='Theory407RootMarkingConsumerHandoff-v1',source_consumers=pin(D+'source-consumer-probes-v1.json'),discovery_consumers=pin(D+'discovery-consumer-probes-v1.json'),watched_bindings=pin(D+'watched-binding-handoff-v1.json'),new_sources=pin(D+'new-source-followups-v1.json'),counts=dict(source_consumers=len(srows),discovery_consumers=len(drows),watched_bindings=len(brows)),automatic_promotions=0))
print('Root marking handoff',len(srows),len(drows),len(brows))

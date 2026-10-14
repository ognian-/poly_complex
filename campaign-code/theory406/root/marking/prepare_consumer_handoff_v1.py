#!/usr/bin/env python3
"""Root's explicit marking consumer dispositions; no propagation credit."""
import gzip,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[4];D='campaign-code/theory406/root/marking/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,d):
 p=R/D/n;b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
def ref(p,i):return dict(manifest=pin(p),json_pointer=i,full_record_preserved=True)
p=read('campaign-code/theory406/continuity-prep/root-marking-portfolio-v1.json');ci=p['complete_inputs']
rp=D+'proposed-records-v1.json';records={r['ordinal']:r for r in read(rp)['records']}
ev=[pin(D+'derivations-v1.md'),pin('campaign-code/theory406/review-marking/advisory-packet-v1.json')]
scope='Actual original K16 on the fixed a=2 K3, completed C4x16 and the new explicit complex conic catalog. Anti8 is now constructible; the tau-plus sigma-noninvariant algebraic4 inside K16 and sigma-invariant compact NS comparison outside K16 are different pending tasks.'
source_notes={
 'MS1908.03221v2':'The period-kernel ambiguity is overcome here only because the conics exist independently, have known integral primitive classes, and a certified invertible period comparison isolates their coordinates. No arbitrary annihilator is interpreted as equations.',
 'pham-explicit-cycles-2609.27301':'The actual root-path Pham endpoint phases and b=1,3 connections were reconstructed; their periods identify all96 conic classes in the original anti8 basis. The resonant b=2 compact comparison is a separate missing producer.',
 'schuett-shioda-2010-elliptic-surfaces':'Actual section equations yield conics and hence signed original anti8 divisors. Genus-one Jacobian nonisotriviality is supplied by the geometry lane; neither a section of that torsor nor exact index follows from these conics.',
 'pichon-pharabod-2401.05131v2':'Finite integral class recognition now succeeds for an independently existing conic using its norm and certified period map. This supplies no unrestricted class-to-variety existence theorem or unbounded precision guarantee.',
 'huybrechts-k3-nef-pencil-proposition3.10':'The genus-one pencil remains a geometry input. Its conic components now have actual original anti coordinates; nefness and pencil existence do not identify the historical joint eight-conic embedding or provide a section.',
 'vertical-line-bundle-sign-2609.38442v1':'R-h and its sheet conjugate have opposite original periods; wrong residue/cover factors fail exact norm and coordinate controls. This fixes the declared new complex catalog, while an unspecified old joint Hensel/complex marking cannot be assigned retrospectively.',
 'dlmf-23.6-elliptic-periods-1.2.8':'Exact determinant-one elliptic basis changes compose with C. The old Eomega float-coerced enclosure is disqualified by an explicit erratum; corrected exact-coefficient 768-bit enclosures are the comparison input.'}
sp=ci['complete_source_consumer_probes']['path'];sr=read(sp)['rows'];srows=[]
for i in p['source_consumer_row_indices']:
 s=sr[i];n=s['consumer_test_ordinal'];srows.append(dict(inherited_row_index=i,source_kind=s['source_kind'],source_id=s['source_id'],consumer_test_ordinal=n,full_inherited_source_consumer=ref(sp,f'/rows/{i}'),current_candidate=ref(rp,f'/records/{[83,88,89].index(n)}'),receiver_local_statement=source_notes[s['source_id']],remaining_marked_source_receiver_input=records[n]['remaining_operand'],next_receiver_probe=records[n]['next_exact_test'],evidence=ev,original_source_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('source-consumer-probes-v1.json',dict(schema='Theory406RootMarkingSourceConsumerPasses-v1',rows=srows,scope=scope,automatic_promotions=0))
dp=ci['complete_discovery_handoff']['path'];dq=read(dp)['questions'];drows=[]
for i,n in p['discovery_question_index_and_consumer_ordinal']:
 key=dq[i]['id']
 if any(w in key for w in ['signed','Fold','retained']):
  answer='The exact integer right inverse now writes any anti8 class as signed conics minus its hyperplane correction; changing signs, sheet or multiplicity changes the checked class. Ambient Fold/de Rham and product compatibility remain separate.'
 elif any(w in key for w in ['pencil','conics','nef']):
  answer='The new96 conic catalog spans the entire original anti8 lattice, and the geometry lane supplies the actual determinant-quartic Jacobian. The old eight joint embeddings, torsor section/index and specialization still require their own comparisons.'
 elif any(w in key for w in ['sign','orientation','ruling']):
  answer='Certified nonzero conic period functionals distinguish the two signs in the declared original marking. This is an actual divisor comparison, but it does not specify an undocumented historical simultaneous embedding or ruling convention.'
 elif any(w in key for w in ['period','Fisher','primitive','polarized']):
  answer='The actual b=1,3 original Gauss-Manin transport plus exact residue functional isolates integral conic coordinates. First768-bit transport failed determinant separation; the recorded1024-bit refinement succeeded. Analytic intervalwise period quadrature remains a different receiver until its branch comparison is supplied.'
 elif 'refined' in key or 'faithfulness' in key:
  answer='The anti8 construction supplies genuine closed divisor classes and explicit hyperplane correction. Open forgetting still cannot reconstruct omitted compact boundary or fourfold excess data; those consumers retain their literal guards.'
 elif 'smith' in key:
  answer='Completed C-image Smith factors remain inputs. Independently, the96 actual conic vectors have Smith all1 in anti8, with an explicit integer right inverse; this does not determine full compact integral gluing.'
 else:
  answer='An actual named conic has original16 coordinates (0,0,0,0,-1,0,0,-1,-1,0,0,-1,0,0,0,0); its expanded96-member catalog integrally generates anti8. This advances the named-divisor comparison while leaving the two distinct rank4/compact tasks and full134 product comparison explicit.'
 drows.append(dict(question_index=i,question_id=key,consumer_test_ordinal=n,full_inherited_question=ref(dp,f'/questions/{i}'),current_candidate=ref(rp,f'/records/{[83,88,89].index(n)}'),receiver_local_statement=answer,remaining_operand=records[n]['remaining_operand'],next_exact_test=records[n]['next_exact_test'],evidence=ev,whole_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discovery-consumer-probes-v1.json',dict(schema='Theory406RootMarkingDiscoveryConsumerPasses-v1',rows=drows,scope=scope,automatic_promotions=0))
bp=ci['complete_literal_routing']['path'];br=read(bp)['rows'];brows=[]
for i in p['watched_producer_literal_binding_row_indices']:
 b=br[i];brows.append(dict(current_array_index=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],inherited_routing=ref(bp,f'/rows/{i}'),execution_owner=b['execution_owner'],watched_producer_only=True,current_result='Original anti8 divisor constructor and exact elliptic basis comparison are now available with the declared branch, multiplicity and erratum guards.',full_original_scope=scope,remaining_operand='The original owner must consume the actual constructor in its marked receiver; this watched edge supplies neither its compact comparison nor a compound parent closure.',evidence=ev,whole_binding_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('watched-binding-handoff-v1.json',dict(schema='Theory406RootMarkingWatchedProducerHandoff-v1',rows=brows,automatic_promotions=0))
source=read(D+'actual-conic-residue-v1.json')['source'];consumers=[23,29,76,78,83,88,89]
put('new-source-followups-v1.json',dict(schema='Theory406RootMarkingNewSources-v1',additional_source_followups=[dict(id='villaflor-loyola-1812.03964v5-conic-periods',mechanism='Complete-intersection residue functional, Theorem1.2, on the smooth ordinary sextic cover; explicit degree3 trace to the weighted K3.',candidate_successor_test_ordinals=consumers,consumer_test_ordinals=consumers,source_pins=[source],primary_source_action=pin(D+'actual-conic-residue-v1.json'),source_read_scope='Pinned read-only mirrored intro.tex Theorem1.2; root derivation checks smoothness, degrees, Hessian constant, cover trace and all8 class functionals.',next_source_application={str(n):'Consume the now constructed original anti8 divisors in the actual product/compact receiver; prove all remaining cup, trace, branch and multiplicity comparisons before extending the marked equation constructor.' for n in consumers},cheapest_falsifier='Wrong625 residue normalization, degree3 trace, branch, orientation or unknown integral existence invalidates coordinate recognition.',source_action_closed=False,native_ports=0,automatic_promotions=0)],automatic_promotions=0))
put('consumer-handoff-v1.json',dict(schema='Theory406RootMarkingConsumerHandoff-v1',source_consumers=pin(D+'source-consumer-probes-v1.json'),discovery_consumers=pin(D+'discovery-consumer-probes-v1.json'),watched_bindings=pin(D+'watched-binding-handoff-v1.json'),new_sources=pin(D+'new-source-followups-v1.json'),counts=dict(source_consumers=len(srows),discovery_consumers=len(drows),watched_bindings=len(brows)),automatic_promotions=0))
print('Root marking handoff',len(srows),len(drows),len(brows))

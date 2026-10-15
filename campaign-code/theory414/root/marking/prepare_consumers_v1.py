"""Current mathematical group passes; repeated consumer links earn no credit."""
from pathlib import Path
import ast,json,gzip,hashlib
D=Path(__file__).parent
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def put(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
rolepath='campaign-code/theory414/root/opening/root-marking-portfolio-v1.json';role=read(rolepath)
records={r['ordinal']:r for r in read(D/'proposed-records-v1.json')['records']}
def route(n):return ref(D/'proposed-records-v1.json',f'/records/{[83,88,89].index(n)}')
# Reuse only the old identity grouping, not its conclusions or missing-input text.
tree=ast.parse(Path('campaign-code/theory413/root/marking/prepare_consumers_v1.py').read_text())
groups=[ast.literal_eval(node.value.args[0]) for node in tree.body if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='group']
passes=[
 (83,'The actual nine-point subgroup now has an explicit degree9 quotient, and the residual graphK2 is reduced to a threefold. New genus3 divisors carry literal degree2 elliptic maps. The integral lane now gives the actual324edge-to-puncturedE² map and exact ΩT compact periods; the quotient alone still does not supply the prescribed higher Work2 diagram.', 'Original geometric higher cochain/cup/deRham comparison, polarized integral map and full marking.'),
 (88,'All48-divisor relations now have actual homogeneous rational-function recipes, including the two formerly absent directions. Exact supports and multiplicities and absolute smoothness of twelve genus3 graph divisors remove the old rank28 and quartic-splitting blockers on these specific receivers.', 'Full192-curve functions, original312 products, composition witnesses and family descent; retained signed alternatives remain explicit.'),
 (83,'The new genus3 elliptic maps are actual compact-curve maps. Separately, the original324edge compact-current map and six literal torus caps now do lie in the punctured receiver; the remaining160 caps and prescribed diagonal are still distinct. The order9 quotient also leaves the two-primary graph and original higher topology. The known forgetting kernel and nonzero graph cup obstruction are unchanged by these new compact maps.', 'Remaining160 characteristic caps, prescribed Heisenberg/F3 diagonal and full higher geometric comparison; consume the completed324edge map and six torus caps.'),
 (83,'The new elliptic quotient equations give exact potential period receivers, while the rank10 Fermat parameter cover gives actual monodromy data. Neither defines the proposed K3 Fisher metric nor analytic-error conversion. The root48 function constructor now has an exact certified success domain independent of approximate period fitting.', 'Certified geometric period operator, branch-normalized deRham pullback, inverse precision bounds and equal-cost continuation policy.'),
 (88,'The catalog now includes twelve explicit genus3 curves and the48-function lattice is complete. The new quotient to an elliptic curve is a map from a genus3 curve, whereas a genus-one pencil requires a square-zero class and a morphism from S; these cannot be interchanged.', 'Apply actual NS linear conditions to the retained pencil and compute basepoints, index and a genuine section.'),
 (89,'The rank10 branch/tau family is explicitly marked over the degree9 Fermat cover, retaining both sheet equations and their cyclic deck permutations. The degree5 section identities and new graph divisors preserve signs. This supplies a concrete base for chart descent, not all line-bundle transition cocycles.', 'Relative sign-normalized transition functions and fullNS gluing on a sufficient cover.'),
 (89,'Exact Kummer valuations show two independent cubic markings, not a single cyclic cubic extension. Their transported rank10 integral actions and infinity product constrain any proposed coefficient embedding or finite-place transport.', 'Compatible ordered eight-label complex/finite-field map and fullNS coefficient cover; preserve original embeddings.'),
 (89,records[89]['statement'],records[89]['remaining_operand']),
 (88,'The complete48-function construction and the smooth genus3 graph ideals provide a larger explicit inverse-output domain. They do not prove an arbitrary period annihilator is geometric or supply a degree/precision bound outside the retained exact domain.', 'Proved broader inverse reconstruction criterion and bounds, preserving the known nongeometric annihilator controls.'),
 (83,'The explicit order9 quotient has a transported polarization, which is not automatically the product one. The genus3 degree2 maps give a fresh geometric comparison candidate. The current exact compact-current map proves its positive harmonic metric has unequal within-pair ratios, excluding the same-E Hermitian product in the retained marking. Alternating cup remains distinct.', 'Construct the actual marked pullback and normalized positive metric, respecting raw cell weights versus minimized energy and exact boundary domain.'),
 (83,'The integral triangular coordinate matrix has determinant1 and the two actual degree3 maps realize its kernel quotient. This replaces an abstract Smith description by actual maps for this specific nine-point subgroup; the residual two-primary quotient remains.', 'Compare the original integral transfer and polarization before using these maps for the stronger receiver.'),
 (89,'FixedHodge40 and integralNS18 generation remain completed. New integral10x10 matrices, family equations and minimal degree9 marking cover are actual transport on the branch/tau sublattice. The other eight directions and integral gluing are still absent from that representation.', 'FullNS18 marked transport and the external relative18/special84/original134 comparison.'),
 (83,records[83]['statement'],'Residual threefold graph-K2 quotient, compatible polarization/Cartier-dual identification and global family descent; the degree9 quotient is now constructed.'),
 (83,'The new quotient eliminates the existing two generators of the isotropic three-primary subgroup and tracks the coprime two-primary graph. It supplies no divisor outside that isotropic subgroup and therefore cannot complete a symplectic genus2 level3 basis.', 'Actual additional genus2 torsion divisors with nonzero Weil pairing and compatible complex-place labels.')]
assert len(groups)==len(passes)
responses={}
for ids,response in zip(groups,passes):
 for sid in ids:assert sid not in responses;responses[sid]=response
responses.update({
 't413-mixed-full36-kernel-quotient-equations':passes[12],
 't413-tau48-two-missing-principal-directions':passes[1],
 't413-original-a-local-inertia-to-global-marking':passes[7],
 't413-original-a0-infinity-simple-elliptic-monodromy':(89,'Actual transported tau/branch equations give identity at0 and inverse-product order3 at infinity on the rank10 lattice, consistent with the degree9 cover. The calculation never applies the A5 normal form to the (2,3,6) singularity.', 'Actual remaining eight-direction NS and rank4 transcendental local models at0/infinity, and full integral gluing.'),
 't413-tau-residual-quartic-geometric-support':(88,'The six residual quartics are now proved absolutely smooth by derivative elimination, hence geometrically irreducible. Their two graph sheets give twelve distinct genus3 divisors with exact class3h-C and multiplicity1. Their splitting is no longer an open question for this receiver.', 'Integrate their exact equations and period/polarization maps into broader relations and composition. The original broader catalog/product obligation remains.')})
expected={q['discovery_id']for q in role['complete_current_discovery_consumers']}
assert set(responses)==expected,(expected-set(responses),set(responses)-expected)
rows=[]
for q in role['complete_current_discovery_consumers']:
 sid=q['discovery_id'];n=q['consumer_test_ordinal'];producer,probe,debt=responses[sid]
 rows.append(dict(discovery_id=sid,consumer_test_ordinal=n,exact_original_consumer=q['complete_current_question'],current_actual_receiver_pass=route(n),changed_producer=route(producer),new_receiver_local_probe=probe,remaining_original_receiver_input=debt,full_original_discovery_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discovery-consumer-probes-v1.json',dict(schema='Theory414MarkingDiscoveryConsumers-v1',rows=rows,automatic_promotions=0))
source_routes=next(ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name)and t.id=='source_routes'for t in node.targets))
source_routes.update({'chen-lee-2609.37268v1-A-root-monodromy':'t413-original-a-local-inertia-to-global-marking','maxim-vanishing-2020-Thom-Sebastiani':'t413-original-a0-infinity-simple-elliptic-monodromy'})
sp=role['complete_inputs']['source_consumer_probes']['path'];sources=[]
for i,s in enumerate(read(sp)['rows']):
 n=s['consumer_test_ordinal']
 if n not in records:continue
 producer,probe,debt=responses[source_routes[s['source_id']]]
 sources.append(dict(predecessor_source_consumer_row_index=i,consumer_test_ordinal=n,source_id=s['source_id'],exact_original_source_consumer=ref(sp,f'/rows/{i}'),current_actual_receiver_pass=route(n),changed_producer=route(producer),new_receiver_local_probe=probe,remaining_marked_source_receiver_input=debt,original_source_predicate_closed=False,fresh_source_reading=False,independent_execution_credit=0,automatic_promotions=0))
put('source-consumer-probes-v1.json',dict(schema='Theory414MarkingSourceConsumers-v1',rows=sources,automatic_promotions=0))
bp=role['literal_binding_obligations']['exact_binding_manifest']['path'];bindings=read(bp)['rows'];watch=[]
facet={'t403-discussion-geometric-cochain-comparison':83,'t404-discussion-k3-eight-section-conic-realization':88,'t404-discussion-k3-original-marking-finite-matrix':89}
for index in role['literal_binding_obligations']['mandatory_literal_binding_indices']:
 b=bindings[index];n=facet[b['facet_id']]
 watch.append(dict(**{k:b[k]for k in ['commitment_id','facet_id','binding_index','current_array_index','all_context_indices']},exact_literal_binding=ref(bp,f'/rows/{index}'),consumer_test_ordinal=n,current_producer_records=[route(n)],new_receiver_local_probe=records[n]['statement'],remaining_original_receiver_input=records[n]['remaining_operand'],full_original_binding_closed=False,automatic_promotions=0,independent_execution_credit=0))
put('consumer-handoff-v1.json',dict(schema='Theory414MarkingConsumerHandoff-v1',owned_literal_bindings=[],watched_producer_passes=watch,counts=dict(tests=3,source_consumers=len(sources),discovery_consumers=len(rows),discovery_groups=len(expected),watched_producer_bindings=len(watch)),opening_role=pin(rolepath),automatic_promotions=0,original_questions_preserved=True))
print('PASS complete current root consumer passes',len(rows),len(sources),len(watch))

from common_v1 import *
scope=read('campaign-code/theory391/execution-scope-v1.json');pp=scope['complete_inputs']['portfolio'];P=read(pp);tests={t['ordinal']:t for t in P['tests']}
# Freshly reviewed exact boundaries of the integral/history changed receivers.
GAPS={
1:'The fixed released-220 sector is certified to its next bound163. Global primary-sector optimality across that interval and the full85/95 geometric attachment are separate missing inputs.',
2:'All positive two-colour path factorizations are repaired by actual subdivision. Third/fourth colours and the original G attaching boundary are absent; reducible diagonal phase components violate the literal global Farsi irreducibility premise.',
3:'Two adjacent signed rectangles have an explicit lower correction and degree4 elementary coherence. The full original sevenary higher generators and three-rectangle associator have not been realized.',
4:'The independent normalized-fillings bracket has an exact integral cycle/filler. Two genuinely different higher fillings and their normalized degree4 difference are not yet compared.',
5:'Degree6 saturated kernel generation is exact for the specified skew-square algebra; the higher-cell comparison at exterior degree6 is zero. No all-degree resolution or nonzero marked higher-cell realization follows.',
6:'Two exact -12 child cylinders lie in retained tubes. Their original geometric physical preimages and law, and a route for every remaining initialized event, have not been supplied.',
7:'Three actual local charts preserve the full local metric and the displayed three marked columns with intermediate pole exclusions. Global95-column gluing and all retained strata remain missing.',
16:'The changed signed two-rectangle coherence is explicit, but a coefficient-correct primitive H2 observer and its original character-change map remain absent.',
25:'The three-star lattice-intersection receiver is actual; reverse gallery transport divides2 integrally. A nontrivial arithmetic action and original global boundary map are not supplied.',
28:'The26-tetrahedron fundamental domain has exact face bijections and metric gluing. The geometric D4 swept-cover prism with every common face and integral cochain correction remains to be built.',
36:'The exact six-dimensional quadratic Hamiltonian correction family is excluded for the fixed-force linearized boundary problem. Higher-degree or analytic corrections are not excluded.',
37:'The primitive nilmanifold3cycle survives on the changed nonabelian receiver. An actual original history attachment and observer preserving it remains missing.',
38:'The Z times F2 group-ring resolution and character cones are exact for the two-clique receiver. Third overlapping cliques and the actual original group action are still open.',
39:'The fourth original marked residue detects4 of84 and leaves80 kernel directions. An algebraic filtered same-open MHS comparison including boundary specialization has not been produced.',
40:'Two uninterrupted complete-state native macros and their inverse are exact on specified admissible words. A third-step arbitrary-tail first-return characterization and physical itinerary interface remain.',
42:'Actual mod4 geometric pairs, field embedding and degree3 norm square are supplied. Compatible mod8 lifts and inverse-limit Tate marking are not supplied; division3 is legal only at2.',
44:'Branch-floor composition retains complete remainders on its stated cuts. Full native cross-cut log/reciprocal domains and arbitrary iterated inverses remain.',
46:'The signedmod32 annihilator rules out every lower correction for the fixed dense ordinary L3. Altering L3 by an ordinary null-homotopy remains open; this is not a universal signed-lift obstruction.',
48:'The length1 deRham-Witt dlog class retains the critical nilpotent jet but Frobenius kills1forms. Length2 Witt/PD comparison with Frobenius,Verschiebung and filtration remains.',
53:'Shared recorder advance/swap composites have a common admissible domain but different endpoints. Their path difference has nonzero0boundary; an actual connecting1chain is required before any2filler.',
54:'The complete named double-wall fibre and its exact stabilizers are enumerated. Adjacent chambers under two independent perturbations and unrestricted four-period classification remain.',
55:'The marked Gram and denominator-cleared integral filling vary on the certified fixed-sector interval. The next active-face change and a full85/95 geometric attachment remain separate.',
58:'The actual26-tetrahedron fundamental cube and full face bijections are geometric. A D4 image subdivision and swept cover prism retaining metric scaling are not supplied.',
67:'The actual Conduche subdivision repairs two-colour path factorization. Its product adjacency is reducible with13/11/11 components, so phase-aware wavelets and the original metric/G adapters require a new construction.'}
records=[]
for lane,file,key in [('integral-history','per-test-results-v1.json','rows'),('analytic','proposed-records-v1.json','records'),('geometry','per-test-results-v1.json','records'),('root','per-test-results-v1.json','records')]:
 p=f'campaign-code/theory391/{lane}/{file}'
 for i,r in enumerate(read(p)[key]):
  n=r['ordinal'];t=tests[n];ev=r.get('evidence',[]);ev=ev if isinstance(ev,list)else[ev];ev+=r.get('additional_evidence',[])
  guards=r.get('guards',[]);guards=[guards]if isinstance(guards,str)else guards;guards=guards+[t['inherited_hostile_controls']]
  statement=r.get('statement',r.get('changed_result'));gap=GAPS.get(n,r.get('remaining_operand'));assert gap
  if n==69:
   statement+=' The transported half-projector fails integral cohomology because both pushed cycle and norm polarization are primitive; this specific normalization cannot be an integral Chow correspondence.'
   ev+=[pin('campaign-code/theory391/geometry/quotient-primitivity-proof-v1.md'),pin('campaign-code/theory391/geometry/quotient-primitivity-addendum-v1.json')]
  records.append(dict(id=r['id'],ordinal=n,test_ordinals=[n],lane=lane,title=r.get('title',r['id']),statement=statement,remaining_operand=gap,next_exact_test=r['next_exact_test'],parents=r.get('parents',t['missing_registered_producer']['registered_commitment_ids']),guards=guards,evidence=ev,full_original_record_refs=[ptr(p,'/'+key+'/'+str(i))],full_inherited_test_ref=dict(manifest=pp,json_pointer='/tests/'+str(n-1),full_record_preserved=True),consumes_record_ids=t['consumes_record_ids'],source_action_ordinals=t['source_action_ordinals'],actual_receiver=t['actual_receiver'],authority_class=r.get('authority_class',r.get('authority','advisory')),native_composable=False,automatic_promotions=0,full_parent_closed=False))
records.sort(key=lambda r:r['ordinal']);assert [r['ordinal']for r in records]==list(range(1,70));assert len({r['id']for r in records})==69
assert {x for r in records for x in r['consumes_record_ids']}=={x['record_id']for x in P['complete_consumption_mapping']}
cat=save('candidate-catalogue-v1.json',dict(schema='Theory391ContinuityCandidateCatalogue-v1',records=records,counts=dict(records=69,consumed_inherited_clauses=69),authority='Advisory; no root selection, automatic admission or native construction',automatic_promotions=0))
registry=pin('campaign-code/theory391/root/proposed-service-registry-v1.json');S=read(registry);old=S['previous_registry'];old_services=read(old)['services'];assert len(old_services)==177 and len(S['services'])==182 and S['services'][:177]==old_services
save('candidate-freeze-v1.json',dict(schema='Theory391ExactProducerCandidateFreeze-v1',utc=utc(),question_freeze=pin(OUT/'question-freeze-v1.json'),catalogue=cat,registry=registry,current_services=old,counts=dict(candidates=69,current_services=177,new_candidate_contracts=5),existing_prefix_exact=True,search_has_run=False,automatic_promotions=0))
print('Frozen69 new mathematical candidates and177+5 exact service contracts after literal questions.')

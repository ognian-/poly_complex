"""Append the new actual signed-power discovery without changing old evidence."""
from pathlib import Path
from hashlib import sha256
import json,sys
from copy import deepcopy
O=Path(__file__).resolve().parent;R=O.parents[3]
sys.dont_write_bytecode=True
sys.path.insert(0,str(R/'campaign-code/theory368/scope-design'))
from common_v1 import Resolver
from audit_coverage_v1 import required_attempt
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(n):return json.loads((O/n).read_text())
def save(n,v):
    with (O/n).open('x') as f:json.dump(v,f,indent=2,sort_keys=True,ensure_ascii=False);f.write('\n')
new_evidence=[pin(O/n) for n in ['character-indexed-signed-power-proof-v1.md','signed-power-rank-receipt-v1.json','signed-power-rank-goals-v1.json']]
statement='Actual coefficient-changing f_m pullback has top rational rank55 for even m prime to3 and rank1 for even multiples of3; the three top rho cohomology torsion classes vanish in ordinary cohomology. For odd m the actual rho endomorphism has rank81 and integral free determinant m^81 when3 is prime to m, and rank1 otherwise. Original C4 remains absent.'
parent_extras={
 'discrete-lie-boundary-building':'The new literal signed power family computes actual maps rather than a field-rank comparison: even doubling loses26 free cohomology directions and three torsion classes, while odd prime-to3 powers have free determinant m^81. This abelian example remains separate from property-T/building obligations.',
 't356-source-filtration':'The character-indexed actual power family supplies a new integral local-coefficient filtration test. Its top rank changes from81 to55 or1 depending on parity and divisibility by3; no integral Smith cokernel, right-module Schreyer or arbitrary native filtered comparison is inferred.',
 't356-source-inseparable':'Correctly typed even powers go from sign cohomology to ordinary cohomology, with rank55 at doubling and killed top two-torsion. Odd power determinants m^81 differ from the ordinary rank84 scalar/ambient-boundary action. These are actual topological coefficient maps, not field Frobenius or Cartier.',
 'categorical-moment-floer-adapter':'Any local-system Floer/correspondence successor must retain power parity: doubling pulls rho to trivial coefficients and loses26 free top directions. The actual local graph does not repair this loss or supply a character-preserving Floer continuation.',
 'search-prospective-cross-lineage':'A new receiver-local discovery followed the actual original coefficient-twist and power metadata probes: the full signed power family gives exact top ranks55/1 versus81/1. This is constructive feedback with full cell checks, not retrieval confidence, held-out breadth or a native service.'
}
facet_extras={
 't365-full-native-twisted-cohomology-question',
 't365-original-native-coefficient-twist-question',
 't366-native-exterior-periodic-Tor81',
 't366-wrap2-mod3-finite-index-sign',
 't367-integral-unit-sign-derived-Tor',
 't367-central-torus-index2-span',
 't361-source-stack-scaled-central-ray',
 't367-Milnor-graded-Frobenius-crystalline-contrast',
 't365-prime-to-characteristic-Milnor-observer-question',
 't367-full95-integral-truncated-Milnor-adapter',
 't367-history-family-visibility-to-useful-action',
 't362-prospective-query-operand-intent-feedback'
}
packet=deepcopy(read('coverage-v1.json'))
packet['append_only_predecessor']=pin(O/'coverage-v1.json')
packet['later_actual_signed_power_discovery']=new_evidence
changed=[]
for field in ['parent_attempts','receiver_facet_applications','candidate_attempts','auxiliary_attempts','manual_action_attempts']:
    for row in packet[field]:
        extra=None
        if field=='parent_attempts':extra=parent_extras.get(row['parent'])
        elif field=='receiver_facet_applications' and row['facet_id'] in facet_extras:
            extra='New actual signed-power application on '+row['parent']+': '+statement
        elif field=='auxiliary_attempts' and row['request_id'] in ['old-route.t365-wrap2-mod3-local-system-route','topology-test.genuine-span-correspondence-response','topology-test.module-versus-ring-splittings','ranking-test.current-mechanism-diversity-test']:
            extra='Changed watched original local-coefficient producer: '+statement+' The original full auxiliary completion test remains pending.'
        elif field=='manual_action_attempts':extra=parent_extras['categorical-moment-floer-adapter']
        if extra:
            a=row['substantive_attempt'];a['receiver_local_work']+=' '+extra
            a['evidence']+=new_evidence
            a['changes']['inputs']+=[x['path'] for x in new_evidence]
            a['changes']['lines']+=['original-poly character-indexed local coefficients']
            row['preserved_guards'].append('Even powers change rho to trivial coefficients; exact rank55 is on the correctly typed map, not a fixed-rho endomorphism. Free integral determinant applies only to odd m prime to3; complete Smith factors remain pending.')
            row['later_changed_producer_pass']=dict(proof=new_evidence[0],receipt=new_evidence[1],receiver_local_application=extra,authority='Written all-m argument plus actual bounded literal cell/rank checks; root adjudication pending.')
            changed.append(dict(kind=field,parent=row.get('parent'),id=row.get('facet_id') or row.get('request_id') or row.get('parent')))
save('coverage-v2.json',packet)
view=json.loads((R/'campaign-code/theory368/scope-design/assignment-view-v1.json').read_text());resolver=Resolver(view['scopes']);problems=[]
for field in ['parent_attempts','receiver_facet_applications','candidate_attempts','auxiliary_attempts','manual_action_attempts']:
    for i,row in enumerate(packet[field]):required_attempt(row,field+'/'+str(i),resolver,problems,True)
assert not problems,problems
save('scoped-coverage-audit-v2.json',dict(schema='Theory368RootReceiverScopedCoverage-v2',status='PASS',automatic_promotions=0,
    packet=pin(O/'coverage-v2.json'),unchanged_full_expected_sets=pin(O/'scoped-coverage-audit-v1.json'),
    counts=dict(parents=6,receiver_incidences=60,candidates=5,auxiliary=23,manual_actions=1),
    later_receiver_applications=changed,all_original_questions_tests_guards_and_variants_unchanged=True,
    later_producer_math=new_evidence,root_adjudication_pending=True,full_Source_native_postpublication_watch_pending=True,broader_parent_closed=False))

facet=deepcopy(read('discovered-facet-v1.json'))
facet['append_only_predecessor']=pin(O/'discovered-facet-v1.json')
facet['additional_discovery']=statement
facet['additional_evidence']=new_evidence
facet['remaining_operand']+=' Compute complete integral Smith kernels/cokernels for these actual power maps; retain all-m parity, divisor3 rank changes and compatible character-indexed maps.'
facet['additional_successor_questions']=[
    'What are the complete integral Smith kernel/cokernel factors of actual sign-character power maps, and can they be transported through singular/cellular comparison without erasing index-two lattice or top cohomology torsion?',
    'Can composition f_m after f_n be realized coherently in a character-indexed native cochain family, with correctly typed cup and finite-index transfer maps?'
]
save('discovered-facet-v2.json',facet)

guards=[
 'Actual original grid3 X=T4 three-skeleton over Z; rho=-1 on axis0, and no attached source C4.',
 'Based pullback coefficients rho^m retained; chain map C(X;rho^m)->C(X;rho) and cochain variance reversed.',
 'Odd m is the fixed-rho receiver; even m is trivial-coefficient domain. Mod2 identification declares changed coefficients.',
 'Ambient four-cube boundaries are actual three-cycles only. Signed boundary lattice has index2; free determinant is invariant under a rational basis change, not an integral averaging map.',
 'All-m rank/determinant argument is written; actual m1..6 cell/rank checks are bounded computational evidence.',
 'No full integral Smith factors, native coefficient family, field/crystalline comparison, property-T building or benchmark discharge.'
]
debt=[
 'Complete integral Smith kernels/cokernels of these actual maps, with retained torsion and index-two lattice marking.',
 'Coherent character-indexed singular/cellular comparison, composition, cup and finite-index transfer/native filtered adapters.'
]
parents=facet['parents']
def component(slug,title,text):
    return dict(slug=slug,title=title,proof=new_evidence,guards=guards,debt=debt,
        metadata=dict(affected_parent_ids=parents,affected_facet_ids=['t368-power-parity-sign-local-system-variance','t365-original-native-coefficient-twist-question','t367-integral-unit-sign-derived-Tor','t366-wrap2-mod3-finite-index-sign'],
            statement=text,authority='New written receiver-local construction with independently built exact original-cell checks; root mathematical adjudication pending.',
            authority_class='candidate',mathematical_family='character-indexed-original-poly-power',automatic_promotions=0,
            coefficient_and_domain_guards=guards,reopening_conditions=debt,parent_closed=False,
            proposed_atlas_disposition='guarded-candidate',root_receiver_local_adjudication_required=True))
save('science-components-v1.json',dict(schema='Theory368RootReceiverScienceComponents-v1',automatic_promotions=0,atlas_promotions=0,
    coverage=pin(O/'coverage-v2.json'),coverage_receipt=pin(O/'scoped-coverage-audit-v2.json'),
    components=[component('original-poly-power-sign-coefficient-variance','Actual power pullback changes the sign local system',
        'For every m>0 the actual original-poly power map pulls rho back to rho for odd m and to trivial coefficients for even m. The explicit integer signed cell columns commute with those correctly typed boundaries; rho cup rho lands in trivial coefficients.'),
      component('original-poly-signed-power-top-rank55','Exact original-poly signed-power rank and determinant law',statement)],
    persistent_new_residuals=pin(O/'discovered-facet-v2.json'),
    all_six_broader_parents_pending=True,whole_four_campaign_complete=False,
    authority='Advisory proposed mathematical components; one proof family, not two independent training examples.'))
old=read('advisory-packet-v1.json')
old['schema']='Theory368RootReceiverAdvisoryPacket-v2';old['append_only_predecessor']=pin(O/'advisory-packet-v1.json')
old['coverage']=pin(O/'coverage-v2.json');old['audit']=pin(O/'scoped-coverage-audit-v2.json')
old['proposed_new_facet']=pin(O/'discovered-facet-v2.json');old['new_signed_power_written_and_exact']=new_evidence
old['proposed_science_components']=pin(O/'science-components-v1.json')
old['new_result_adjudication_pending']=True
save('advisory-packet-v2.json',old)
print(dict(status='PASS',later_receiver_rows=len(changed),new_actual_rank_family='81,55,1,55,81,1',broader_parent_closed=False))

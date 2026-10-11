"""Root decisions after reading all primary proofs and fresh independent reviews."""
from pathlib import Path
from hashlib import sha256
import copy
import gzip
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory382/'
O = D + 'root/'

def read(p):
    b = (R / p).read_bytes()
    return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)

def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())

def ref(p, ptr=''):
    return dict(manifest=pin(p), json_pointer=ptr, full_record_preserved=True)

def freeze(p, x):
    b = x.encode() if isinstance(x, str) else (json.dumps(
        x, sort_keys=True, ensure_ascii=False, indent=2, allow_nan=False) + '\n').encode()
    f = R / p
    f.parent.mkdir(parents=True, exist_ok=True)
    if f.exists():
        assert f.read_bytes() == b, p
    else:
        f.write_bytes(b)
    return pin(p)

reviews = {
    'geometry': [D+'review-geometry/review-v1.json', D+'review-geometry/review.md'],
    'integral-history': [D+'review-integral/review-v1.json', D+'review-integral/review.md'],
    'analytic': [D+'review-analytic/review-v1.json', D+'review-analytic/fullreview.md'],
}
for p in [D+'review-'+k+'/seal-v1.json' for k in ['geometry', 'integral', 'analytic']]:
    assert (R / p).is_file(), p
G = {q['id']: q for q in read(reviews['geometry'][0])['records']}
I = {q['id']: q for k in ['primary_candidate_records', 'root_packet_qualification']
     for q in read(reviews['integral-history'][0])[k]}
A = {q['record_id']: q for q in read(reviews['analytic'][0])['candidates']}

note = (R / (O+'mathematical-adjudication-draft-v1.md')).read_text()
note = note.replace('# Theory382 root mathematical adjudication draft',
                    '# Theory382 root mathematical adjudication')
a = note.index('This is the root'); b = note.index('Theory381', a)
note = note[:a] + ('Root admits27 receiver-local clauses after reading all sealed primary '
    'proofs, the three fresh independent reviews and their new supplemental derivations. '
    'Public checker activation additionally requires the fresh runtime receipt. ') + note[b:]
note = note.replace('Fresh reviews will qualify these clauses and their complete 2298 inherited\n'
                    'binding applications.',
                    'Fresh reviews qualify these clauses and their complete2298 inherited binding applications.')
note = note.replace('Scoped completion will consume', 'Scoped completion consumes')
note = note.replace('No automatic promotion or native composition is authorized\nby this draft.',
                    'Automatic promotions remain zero, and no native composition is inferred.')
note += ('\nThe independent contact supplement supplies a different quotient sending the '
         'original t1 to Z=[X,Y]. Root accepts its generator-level group proof and central-circle '
         'carrier construction. It preserves the pi1/contact-loop period with strict group '
         'equivariance and carrier equivariance up to based homotopy. Since Z dies in '
         'abelianization and the contact form is not closed, it does not preserve the '
         'original nonzero H1 class. Chosen strict and higher coherent carrier maps remain pending.\n'
         '\nFor logarithmic dominance, boundary resolution preserves the open logarithmic '
         'Kodaira dimension; Q-triviality of the new resolved log canonical divisor is '
         'not assumed. This qualification replaces that possible reading of the primary proof.\n')
math = freeze(O+'mathematical-adjudication-v1.md', note)

services = {
    't382-CM11-square-integral-H4-divisor-products': ['CM11-square-codim2-lattice'],
    't382-CM11-strict-Frobenius-stable-etale-quotient': ['CM11-stable-etale-quotient'],
    't382-integral-cubical-fourary-coherence': ['t382-cubical-fourary'],
    't382-nonprincipal-integral-exterior-syzygy': ['t382-exterior-two-relation'],
    't382-SL3-Q2-lattice-apartment-transport': ['t382-SL3-Q2-building'],
    't382-analytic-unequal-rate-conditional-Gamma-metric': ['unequal-rate-Gamma'],
    't382-analytic-all-shape-Gamma-radial-correlation': ['Gamma-radial-correlation'],
    't382-analytic-actual-Thorin-Mellin-decay-two-leg-Stein': ['original-two-leg-Stein'],
    't382-supersingular-geometric-Nygaard-parity-and-flags': ['supersingular-elliptic-Nygaard'],
}
rs = copy.deepcopy(read(O+'selected-records-draft-v1.json')['records'])
assert len(rs) == 27
for r in rs:
    lane = r['integration_lane']
    if lane == 'geometry':
        q = G[r['id']]; authority = q['authority']; guards = [q['qualification']]
    elif lane == 'analytic':
        q = A[r['id']]; authority = q['review_authority']; guards = q['guards']
    else:
        q = I[r['id']]; authority = q['authority']; guards = [q['qualification']]
    rr = reviews['integral-history' if lane == 'root' else lane]
    r['guards'] += guards
    r.update(authority_class=authority, authority=authority, root_adjudicated=True,
             root_adjudication_required=False, adjudicated_by='root',
             status='accepted-scoped-with-guards', callable_services=services.get(r['id'], []),
             root_mathematical_adjudication=math,
             authority_boundary='Only the stated receiver-local clause; no broader parent completion, native input or automatic composition follows.')
    r.pop('proposed_callable_services', None)
    r['evidence'] += [pin(p) for p in rr]
    r.setdefault('title', r['id'][5:].replace('-', ' '))
idx = {r['id']: r for r in rs}

x = idx['t382-cubic329-actual-tangent-scroll-residual-surface']
x['statement'] = ('The actual tangent-scroll residual surface has integral class9h^2-2[S], '
    'degree21 and pairing13 withS. Its source is P(Kprime), a geometrically irreducible ruled '
    'surface with degKprime=-21, and its map to the integral image is birational. Its class '
    'and Abel-Jacobi class stay in the known span; this family has no outside-span component.')
x['remaining_operand'] = ('Construct a genuinely different actual cycle/Fano divisor outside '
    'the known span, or justify a changed tangent iterate on this literal cubic. The current '
    'residual family is irreducible and supplies no component-splitting escape. Physical target '
    'marking, Chow comparison, descent and integral inversion guards remain.')
x['guards'].append('Uses the completed characteristic-zero no-plane theorem on this exact cubic. '
                   'Birational image need not be smooth or embedded; no generic-cubic algebraic stability is imported.')
x = idx['t382-actual-X3-exterior-chain-comparison']
x['statement'] = ('The actual X3 circle-collapse projection q to the truncated integral exterior '
    'complex is a strict counital coalgebra map, with explicit chain sectioni, qi=id, and dual '
    'unital truncated DGA inclusion. H0,H1,H2 are isomorphisms, while H3 has the eighty-puncture '
    'kernel. The supplied section is not a coalgebra map.')
x['remaining_operand'] = ('Construct twisted/Laurent refinements, explicit higher section '
    'compatibilities and actual marked geometric attachments; the untwisted ordered strict '
    'coalgebra projection is completed and must not be requested again. No homotopy equivalence '
    'or preservation of the eighty top puncture classes is inferred.')
idx['t382-nonprincipal-integral-exterior-syzygy']['remaining_operand'] = (
    'General module presentations, higher syzygies/resolutions, power-natural comparisons and '
    'the source field Groebner proof remain. Consume the separately completed ordinary X3 '
    'coalgebra projection; twisted/Laurent and chosen higher geometric maps remain pending.')
x = idx['t382-original-graph-contact-Nielsen-moves']
x['statement'] += (' A separately reconstructed changed quotient sends the original torus '
    't1 to Z=[X,Y], admits a continuous central-circle carrier map, and preserves strict '
    'group equivariance and based-homotopy carrier equivariance. It retains the central '
    'contact-loop period but kills the source t1 class in targetH1.')
x['remaining_operand'] = ('Construct explicit chosen cellular/cochain and higher coherent '
    'comparisons, a valid original H1/cup/metric/state/heat map, clique-supported elimination '
    'and Work2 relift. Both quotients are nonfaithful; the changed contact period is not a '
    'closed cohomological H1 period.')
x['evidence'] += [pin(D+'review-integral/contact-period-repair-proof-v1.md'),
                  pin(D+'review-integral/contact-period-repair-checks-v1.json')]
x = idx['t382-EML-full-polynomial-signature-parity']
x['remaining_operand'] = ('Consume this polynomial mod2 proof and the stronger separate full '
    'inverse-signature mod3 obstruction. Original geometric semantics, explicitly changed '
    'signatures, scaled coordinates, discrete-state encoders and derivative-register lowering '
    'remain; unscaled multiplication/reciprocal in the exact stated language are answered negatively.')
x['evidence'] += [pin(O+'lean/receipt-v1.json'), pin(O+'eml-inverse/proof-v1.md')]
selected = freeze(O+'selected-records-input-v1.json',
                  dict(root_adjudicated=True, records=rs, automatic_promotions=0))
freeze(O+'reviewed-mathematics-freeze-v1.json', dict(root_adjudicated=True,
    selected=selected, reviews=[pin(p) for rr in reviews.values() for p in rr],
    lane_advisories=[pin(D+p) for p in ['geometry/final-seal-v1.json',
        'integral-history/primary-seal-v1.json','analytic/seal-v1.json',
        'root/nygaard/primary-seal-v1.json','root/eml-inverse/seal-v1.json']],
    runtime_validation_required_for_public_activation=True, automatic_promotions=0))

cv = read(D+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz')
rows = cv['rows']
gp = D+'review-geometry/coverage-family-review-v1.json'
gqs = {j: (i,q) for i,q in enumerate(read(gp)['families']) for j in q['binding_ordinals']}
ap = D+'review-analytic/coverage-family-qualifications-v1.json'
aqs = {q['family_id']: (i,q) for i,q in enumerate(read(ap)['families'])}
ip = D+'review-integral/coverage-family-qualifications-v1.json.gz'
iqs = {(q['commitment_id'],q['facet_id']): (i,q)
       for i,q in enumerate(read(ip)['binding_qualifications'])}
eml = idx['t382-full-inverse-EML-mod3-multiplication-and-reciprocal-obstruction']
for r in rows:
    r['primary_advisory_application'] = r.pop('actual_receiver_application')
    r.update(root_adjudicated=True, adjudicated_by='root',
             status='substantive-bounded-receiver-pass-with-retained-residual',
             independent_experiment_per_binding=False)
    lane = r['lane']
    rp = reviews[lane][0]
    r['review_qualifications'].append(ref(rp))
    if lane == 'geometry':
        j = int(r['primary_binding_pass']['json_pointer'].rsplit('/',1)[1])
        i,q = gqs[j]
        r['review_qualifications'].append(ref(gp, '/families/'+str(i)))
        r['authoritative_application_qualification'] = [q['mandatory_qualification']]
        if q['family'] == 'cubic-Fano-incidence-and-index3':
            r['prior_advisory_residual'] = r['current_residual']
            r['current_residual'] = idx['t382-cubic329-actual-tangent-scroll-residual-surface']['remaining_operand']
            r['supplemental_receiver_evidence'].append(ref(D+'review-geometry/review.md'))
    elif lane == 'analytic':
        i,q = aqs[r['shared_mathematical_family']]
        r['review_qualifications'].append(ref(ap, '/families/'+str(i)))
        r['current_residual'] = q['retained_residual']
        r['authoritative_application_qualification'] = q['theorem_application_guards']
        r['reviewed_receiver_application'] = q['reviewed_receiver_application']
        r['explicit_advisory_overrides'] = q['explicit_advisory_overrides']
    else:
        i,q = iqs[r['commitment_id'],r['facet_id']]
        r['review_qualifications'].append(ref(ip, '/binding_qualifications/'+str(i)))
        r['authoritative_application_qualification'] = [q['mandatory_qualification']]
        r['reviewed_receiver_application'] = q['reconstruction']
    if r['commitment_id'] in eml['parents'] and r['facet_id'] in eml['watched_facets']:
        r['supplemental_receiver_evidence'] += [ref(O+'eml-inverse/proof-v1.md'),
            ref(D+'review-integral/inverse-eml-independent-proof-v1.md')]
        r['root_completed_clause_override'] = eml['statement']
        r['root_supplemental_next_action'] = eml['remaining_operand']
        r['authoritative_application_qualification'].append(
            'The new common-field mod3 theorem supersedes any earlier assertion that unscaled '
            'multiplication/reciprocal remain unattempted in this exact inverse language. '
            'Retain all broader original receiver requirements and all different signature/discrete-state guards.')
    if r['facet_id'] in ('t369-nonsplit-finite-filtered-minor-specialization',
                         't371-finite-DVR-to-actual-prismatic-tower'):
        r['supplemental_receiver_evidence'] += [ref(O+'nygaard/proof-v1.md'),
                                               ref(D+'review-integral/review.md')]
        r['root_supplemental_next_action'] = (
            'Consume the actual supersingular odd Raynaud/Dieudonne receiver, its Hodge line, '
            'finite parity Smith cones, common-flag nullhomotopies and post-specialization '
            'solid limit. Construct the actual before-specialization Ainf source vanishing '
            'or an integral prismatic lift with its generic Hodge filtration; keep CM11 and '
            'original poly realization and perfectoid descent separate.')
    if lane == 'analytic' and q.get('family_index') == 2:
        r['supplemental_receiver_evidence'].append(ref(D+'review-integral/contact-period-repair-proof-v1.md'))
        r['root_supplemental_next_action'] = (
            'Consume the actual graph Nielsen maps and changed central-circle quotient. '
            'It preserves the declared pi1/contact period but kills t1 in H1. Construct '
            'chosen original cochain/strict-coherence and metric/state/heat comparison maps.')

coverage = freeze(O+'complete-receiver-coverage-v1.json', dict(root_adjudicated=True,
    adjudicated_by='root', bindings=len(rows), facets=557, parents=63, source_actions=46,
    lane_family_counts=cv['counts'], independent_math_families_not_binding_count=True,
    rows=rows, source_action_reviews=[pin(gp),pin(ap),pin(ip),
        pin(D+'review-integral/source-review-v1.json'),
        pin(D+'review-geometry/source-review-v1.json'),
        pin(D+'continuity-integration/source-action-coverage-draft-v1.json')],
    all_literal_source_actions_partial=True, automatic_promotions=0))

inv = read(D+'continuity-prep/generated/operative-inventory-v1.json')['incidences']
op = {(r['commitment_id'],r['facet_id']) for r in inv if r['operative_assignment_required']}
targets = {}
for r in rs:
    bs = [dict(commitment_id=c,facet_id=f) for c,f in sorted(op)
          if c in r['parents'] and f in r['watched_facets']]
    assert bs, r['id']
    used = {b['commitment_id'] for b in bs}
    gs = [dict(commitment_id=c,question_guard=r['remaining_operand'],
               reason='Original broader adapter retained without fabricating a duplicate narrow facet.')
          for c in r['parents'] if c not in used]
    targets[r['id']] = dict(candidate_parents=r['parents'], existing_bindings=bs,
        cross_line_guard_bindings=[], parent_question_guards=gs,
        completed_subtests=[r['statement']], literal_remaining_operand=r['remaining_operand'],
        next_action=r['remaining_operand'], remaining_operands=[dict(existing_bindings=bs,
            remaining_operand=r['remaining_operand'], next_action=r['remaining_operand'])],
        disposition='enrich-existing-residuals-with-completed-clause-annotations',
        qualifications=r['guards'], new_pending_records=[], whole_facet_closure_inferred=False,
        full_parent_closed=False, automatic_promotions=0)
res = freeze(O+'root-residual-decisions-v1.json', dict(schema='RootReceiverResidualDecisions-v1',
    root_adjudicated=True, adjudicated_by='root', selected=selected, residual_targets=targets,
    new_whole_binding_closures=0, automatic_promotions=0))
freeze(O+'residual-handoff-v1.json', dict(all_original_parents_pending=True,
    automatic_promotions=0, literal_residual_reuse_not_question_omission=True, standalone_pending=[],
    rows=[dict(scoped_record=i,root_residual_decision=res,root_manual_disposition=True,**v)
          for i,v in targets.items()]))
old = read('campaign-code/theory381/root/local-debt-lifecycle-v1.json')
clauses = [dict(record_id=i,existing_bindings=v['existing_bindings'],
               completed=v['completed_subtests'],remaining=v['literal_remaining_operand'],
               whole_binding_closed=False) for i,v in targets.items()]
freeze(O+'local-debt-lifecycle-v1.json', dict(schema='BindingLocalDebtLifecycle-v1',
    adjudicated_by='root',current_campaign='Theory382',
    parent_lifecycle=pin('campaign-code/theory381/root/local-debt-lifecycle-v1.json'),
    completed_bindings=old['completed_bindings'],
    partial_completed_clauses=old['partial_completed_clauses']+clauses,
    partial_transitions=old['partial_transitions']+[res],new_exact_local_discharges=0,
    current_precise_facet_discharges={},new_completed_scoped_clauses=27,
    root_mathematical_adjudication=math,all_broad_original_parents_pending=True,
    operative_exclusions_are_exact_completed_bindings=True,
    preserve_all_historical_contexts=True,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-MATHEMATICS-FROZEN',records=len(rs),
                      bindings=len(rows),source_actions=46,new_whole_closures=0)))

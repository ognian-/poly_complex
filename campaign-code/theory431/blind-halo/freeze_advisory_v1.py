#!/usr/bin/env python3
"""Seal the actual preclosure blind packet, without relabelling its baseline."""
import datetime
import hashlib
import json
import subprocess
from pathlib import Path
from run_sentinels_v1 import ROOT, OUT, CONFIG, pin, save

baseline=json.loads((OUT/'baseline-v1.json').read_text())
manifest=json.loads((OUT/'snapshots/benchmark-clients/manifest.json').read_text())
records=json.loads((OUT/'snapshots/atlas-deltas/theory430/reviewed-records-v1.json').read_text())['records']
record_by_id={r['id']:r for r in records}
short_names=['hodge','kahler','lie','condensed']
comments={
'classical-hodge':dict(
 hypothesis='The existing exact pairing-to-cycle inverse supplies signed rational cycles only inside its declared 512-plane-generated module.',
 relevant_records=['t430-root-full-plane-pairing-inverse-and-Haar'],
 actual_typed_trigger='Pre-existing scoped AlgebraicCycleFamily-like producer: 512 labelled actual plane equations and checked cup pairings. No new Theory431 delta was exposed. This is a legitimate scoped construction trigger, not a full HODGE-GLOBAL-CYCLE-SPAN discharge.',
 guard='Same named octic-family carrier, rational coefficients, unit parameter bidisk and declared root branches; supplied pairings must lie in the plane module. No effectivity, integral saturation, arbitrary H4 identification, Chow-equivalence or original24/Pham comparison is inferred.',
 falsifier='A receiver change to arbitrary-rational-H4-class or the vector (1,0,...,0) accepted as in-module would violate the boundary. Both are rejected by the public service.',
 local_residual='Four nonplane constant CM classes, original24/Pham marking, integral sublattice and same-object filtered comparison remain outside this producer.',
 reopening_condition='A producer for the missing nonplane classes or an exact same-object cycle/filtered-period map, with original markings and coefficients, reaches a named Hodge obligation.'),
'categorical-kahler':dict(
 hypothesis='Perfect pairing on the changed cotangent double does not by itself yield the original nonlinear categorical response or an integral four-free-class contraction.',
 relevant_records=['t430-geometry-moment','t430-geometry-moment-homotopy'],
 actual_typed_trigger='Pre-existing exact coefficient obstruction sharpens the changed doubled receiver: SNF diag(|g|,2|g|,0). It is relevant to coefficient-safe contraction, but does not supply the original SameObjectComparison or NonlinearMomentCorrespondence. Both written rows are one mathematical family.',
 guard='Keep the changed doubled carrier separate from the original six-dimensional response; retain cohomological degrees, torsion and coefficient ring. The inherited contraction requires 2g invertible; at g=0 the differential vanishes.',
 falsifier='An integral contraction onto only the four free rational survivors at g=1 would erase Z/2 cohomology. Exact determinantal-divisor checks at g=-3,-1,0,1 preserve the obstruction.',
 local_residual='Integral all-arity operations and linking data preserving torsion, g=0 repair, and actual Floer/brane/quilt/Novikov maps remain. Existing chosen mixed K3 deformation directions do not provide the whole obstruction map.',
 reopening_condition='A coefficient-valid map on the original categorical carrier supplies the full off-diagonal response and nonlinear naturality, or a torsion-preserving construction changes the exact obstruction.'),
'discrete-lie':dict(
 hypothesis='Existing arithmetic flag and induced-coefficient constructions remain local inputs, with their actual group, field and stabilizer guards.',
 relevant_records=['t369-nonextendable-SL3-subgroup-sign-and-induced-rank7','t381-SL3-index7-rational-flag-building','t386-sl3-actual-coefficient-module-and-arithmetic-valued-functor'],
 actual_typed_trigger='No new trigger for a deep attack. Retrieval exposes a pre-existing incidence/equivariant rational flag map and a closed-star contraction, but no new actual original-source, measurable-boundary or globalization producer.',
 guard='Preserve named lattice action, Q2 place, induced rather than scalar character, incidence/augmentation and panel/opposition coherences. Over Z/14, scalar7 acting identically on Z/2 homology does not invert7.',
 falsifier='Substituting a scalar Gamma character for a nonextendable subgroup sign, normalizing by1/7 over Z/14, or promoting a finite star to a global boundary map violates the receiver. Exhaustive residue arithmetic finds no inverse of7 mod14.',
 local_residual='Original graph/legal-move and loop realization, source framing, actual Work2-to-arithmetic-group map, measurable boundary, panel globalization and rigidity hypotheses remain.',
 reopening_condition='An exact actual lattice-action chain map with the required stabilizers, coefficient transport and global panel/boundary coherences changes a registered obligation.'),
'condensed-perfectoid':dict(
 hypothesis='The existing fixed-cut crystalline-specialized Nygaard limit and finite-perfect solid tensor exchange remain usable only in their named coefficient/category scope.',
 relevant_records=['t381-projective-Nygaard-iteration-solid-perfect-exchange','t369-horizontal-divisor-versus-vertical-specialization-qualification','t371-finite-DVR-to-actual-prismatic-tower'],
 actual_typed_trigger='No new trigger for a deep attack. A pre-existing guarded TensorLimitExchange supplies a scoped partial input; this blind run finds no new original nonsplit geometric tower or perfectoid descent producer.',
 guard='Fixed finite dimension and cut, completion after crystalline specialization, derived solid W-modules and finite-perfect coefficients. Do not silently interchange A_inf specialization with the limit or ordinary tensor with completed/derived solid tensor.',
 falsifier='Unrestricted ordinary localization tensor fails to commute with the tower Z_2/(2^n): Q_2 tensor lim is Q_2, while lim of Q_2 tensor is0. This is a written algebraic separator with finite annihilator checks, not a counterexample to finite-perfect solid exchange.',
 local_residual='Original nonsplit prismatic tower maps, full filtration/Frobenius, A_inf specialization-limit comparison and effective perfectoid descent remain.',
 reopening_condition='A literal nonsplit geometric tower with coefficient transitions and descent maps, or a new exactly guarded nonperfect coefficient class, reaches the specified comparison receiver.')}

clients=[]
for entry,short in zip(manifest['clients'],short_names):
    spec=json.loads((OUT/'snapshots'/entry['path']).read_text())
    query=json.loads((OUT/'runs'/(short+'-query.stdout')).read_text())
    summary=dict(client_id=entry['client_id'],spec_version=entry['spec_version'],
        baseline_specification=pin(entry['path']),stable_obligation_ids=[x['id'] for x in spec['hard_obligations']],
        declared_type_guards=spec['type_guards'],residual_before=spec['normalized_residuals'],
        residual_after=spec['normalized_residuals'],hypotheses_and_guards=comments[entry['client_id']],
        search=dict(query=query['query'],limit=3,eligible_records=query['eligible_records'],
                    displayed_ids=[m['id'] for m in query['matches']],
                    ranking=query['ranking'],native_checker_calls=query['native_checker_calls'],
                    scope='Written retrieval only, no implicit receiver portfolio or native route search'),
        conclusion_class='no new benchmark progress under pinned visible slice and bounds',
        authority='advisory sentinel; existing authority unchanged',
        hard_discharges=[],campaign_delta_exposed=False,conditioned_pass_run=False,
        native_composition_supplied=False,new_deep_attack=False,automatic_promotions=0)
    clients.append(summary)

public=[]
for name in ['hodge-positive','hodge-wrong-receiver','hodge-outside-image']:
    r=json.loads((OUT/'runs'/(name+'.stdout')).read_text())
    nested=r['output'];child=nested.get('child_output',nested)
    public.append(dict(name=name,status=r['status'],child_status=child.get('status'),
        reason=child.get('reason'),degree=child.get('degree'),self_intersection=child.get('self_intersection'),
        admitted_contract=r['admitted_service_context']['service_record_sha256'],
        authority='separately callable checked instance; no native Source composition'))
assert public[0]['status']=='checked'
assert all(r['status']=='guard-rejected' for r in public[1:])

extra=['theory430-source-context-manifest-v1.json',
       'campaign-code/theory430/root/plane_pairing_inverse_v1.py',
       'campaign-code/theory430/root/requests/plane-ambient-v1.json',
       'campaign-code/theory430/geometry/cyclic-double-integral-output-v1.json',
       'campaign-code/theory430/geometry/geometry-derivations-v1.md']
save(OUT/'additional-input-pins-v1.json',[pin(p) for p in extra])
unchanged=[dict(path=p['path'],sha256_before=p['sha256'],sha256_after=pin(p['path'])['sha256'],
                unchanged=p['sha256']==pin(p['path'])['sha256']) for p in baseline['pins']]
assert all(p['unchanged'] for p in unchanged)
save(OUT/'baseline-byte-recheck-v1.json',dict(checks=unchanged,all_unchanged=True,
      endpoint_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      qualification='Endpoint metadata does not replace the actual original blind baseline.'))

now=datetime.datetime.now(datetime.timezone.utc)
elapsed=(now-datetime.datetime.fromisoformat(baseline['frozen_at'])).total_seconds()
effort=dict(approximate_wall_minutes_since_baseline=round(elapsed/60,2),
    setup_before_baseline_approximate_minutes=5,
    substantive_active_minutes_estimate=14,
    split_estimated_minutes=dict(protocol_and_baseline=3,receiver_and_obligation_analysis=6,
       exact_controls_and_public_cli=2,advisory_integration=3),
    classification='blind benchmark sentinel and exact receiver stress; not paper-to-execution',
    protected_paper_to_execution_credit_minutes=0,corpus_read_before_freeze=False,
    note='Estimates are approximate active effort, not subprocess sum or independently counted companion families.')
save(OUT/'effort-v1.json',effort)
save(OUT/'advisory-v1.json',dict(schema='Theory431BlindHaloAdvisory-v1',
    baseline=pin(str((OUT/'baseline-v1.json').relative_to(ROOT))),
    client_count=4,clients=clients,public_service_checks=public,
    exact_control_artifact=pin(str((OUT/'runs/receiver-stress.stdout').relative_to(ROOT))),
    authority='advisory; root integration only',automatic_promotions=0,
    corpus_read_before_freeze=False,planned_theory431_frontier_read=False,
    full_theory431_conclusions_read=False,hard_obligations_discharged=[],
    scope='One blind baseline pass, four queries capped at3, one exact-ID retrieval, one public positive and two hostile receiver checks, three compact exact guard controls.',
    nonclaims=['No universal impossibility from capped retrieval.','No new native constructors or theorem promotion.','No new corpus/source execution credit.','No claim to a later clean commit.'],
    cross_client_synthesis='Receiver identity, coefficient inversion and order of completion remain distinct guards. No shared adapter is inferred merely from repeated obstruction vocabulary.',
    conditioned_comparison_required='Compare a separately pinned Theory431 typed delta against these unchanged baseline bytes; a metadata-only closure rebase must be a separate receipt.'))

text='''# Theory431 blind benchmark sentinel — frozen advisory

The actual baseline is HEAD `33bde6c9bb08937089093935f1ba42eae7477ad3` with installed, uncommitted Theory430v2 search/publication bytes and Theory430 closure metadata still in progress. `baseline-v1.json` retains that exposure and its exact status. The current client registry is v31. This packet makes no claim to a later clean commit.

All four standing clients received a bounded public written-search pass. The four queries used a display cap of three; exact-ID retrieval also checked the existing full-plane inverse record. Search produced advisory related records, without native checker calls or automatic promotion. All 15 hard obligations and their normalized residual ASTs remain unchanged in `advisory-v1.json`.

| Client | Substantive sentinel | Bounded conclusion |
|---|---|---|
| Classical Hodge | Public signed rational 512-plane inverse accepted the declared module input; arbitrary-H4 receiver and out-of-image pairing vector were rejected. | Existing scoped cycle producer is real; full target-class span, original markings, effectivity/integrality and filtered comparison are not supplied. |
| Categorical Kähler | Exact entry/minor gcds reconstruct Smith invariants at g=-3,-1,0,1 on the changed cotangent double. | At g=1, two-torsion prevents the four-free-class integral contraction. Original categorical carrier and nonlinear maps remain separate. |
| Discrete-Lie | Current arithmetic flag and coefficient records retain their original-source/globalization debt; exact Z/14 arithmetic checks scalar7 on Z/2 and absence of1/7. | A local homology action is not a normalized integral projector or a global measurable building map. |
| Condensed-perfectoid | Current Nygaard result retains finite-perfect derived solid coefficients and specialization order. Ordinary localization on Z_2/(2^n) gives a written tensor-limit separator, with small finite annihilator checks. | The finite-perfect partial exchange remains valid in its declared scope; nonsplit prismatic realization and perfectoid descent remain missing. |

The existing Hodge producer and Kähler torsion obstruction are typed baseline inputs, not new Theory431 discoveries. The Lie and condensed records are pre-existing guarded partials. No new frontier delta was exposed and no deep attack was triggered. Reopening conditions, falsifiers and literal client guards are retained per client; no shared adapter is inferred from similar residual words.

`runs/` contains exact argument vectors, return codes, durations, stdout and stderr. Public service contexts preserve admitted guards. `baseline-byte-recheck-v1.json` confirms the pinned inputs remained byte-identical. The checks distinguish public checked instances from native composition. The exact local controls are computational evidence; the inverse-limit separator is a written algebraic argument, not a finite computation of an infinite limit.

No Theory431 proposed frontier, anticipated conclusions, role research, proposed source leads or `../poly-assist` corpus was read. Protected paper-to-execution credit is zero. Effort estimates are in `effort-v1.json`. The final seal enumerates every artifact except itself. A later clean-baseline metadata rebase must remain a separate record and cannot relabel this blind exposure.
'''
(OUT/'advisory-v1.md').write_text(text)
artifacts=[pin(str(p.relative_to(ROOT))) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='final-seal-v1.json']
seal=dict(schema='Theory431BlindHaloFinalSeal-v1',frozen_at=now.isoformat(),
    baseline_commit=baseline['repository_commit'],baseline_preclosure_dirty_v2=True,
    client_count=4,corpus_read_before_freeze=False,planned_frontier_read_before_freeze=False,
    automatic_promotions=0,artifacts=artifacts,artifact_count=len(artifacts),
    artifacts_exclude_self=True,hard_obligations_discharged=[],
    status='frozen advisory; root integration required')
save(OUT/'final-seal-v1.json',seal)
print(json.dumps(dict(status='FROZEN',artifacts=len(artifacts),client_count=4,
    seal=pin(str((OUT/'final-seal-v1.json').relative_to(ROOT)))),indent=2))

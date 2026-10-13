from pathlib import Path
import hashlib,json
D=Path(__file__).parent;R=D.parents[2]
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p
    b=p.read_bytes()
    try:name=str(p.relative_to(R))
    except ValueError:name=str(p)
    return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,x):
    (D/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
seal=json.loads((R/'campaign-code/theory395/geometry/seal-v1.json').read_text())
verified=[]
for p in seal['artifacts']:
    got=pin(p['path']);assert got['sha256']==p['sha256'] and got['bytes']==p['bytes'];verified.append(got)
records=json.loads((R/'campaign-code/theory395/geometry/per-test-results-v1.json').read_text())['records']
assert len(records)==20 and all(not z['broader_parent_closed'] and not z['native_composable'] and z['automatic_promotions']==0 for z in records)
evidence=json.loads((D/'independent-reconstruction-v1.json').read_text())
assert all(k in evidence for k in ['K3','F3_retract','CM19','AF','binary_alias','marked_DPP','attachment','norm','Rees'])
root_names=['af_martingale_modular_v1','binary_prism_isometry_v1','marked_prism_dpp_v1','concurrent_attachment_transfer_v1','recorder_bar_coherence_v1','perturbation_parallel_metric_v1','odd_chow_extension_v1']
root_inputs=[]
for n in root_names:
    root_inputs.append(pin('campaign-code/theory395/root/'+n+'.py'))
    root_inputs.append(pin('campaign-code/theory395/root/experiments/'+n.replace('_','-')+'.json'))
derivation=R/'campaign-code/theory395/root/root-derivations-v1.md'
(D/'root-derivations-reviewed-snapshot-v1.md').write_bytes(derivation.read_bytes())
source_paths=[R/'campaign-code/theory395/geometry/sources/artebani-sarti-order3.pdf',
    R.parent/'openai/math/preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/03-modular-averaging.tex',
    R.parent/'poly-assist/sources/arxiv/2609.32733/source/qf_tree_arxiv.tex',
    R.parent/'poly-assist/sources/arxiv/2609.27799/source/anghel_aksz_gcorners_V29.tex']
write('validation-v1.json',dict(schema='Theory395GeometryRootReviewValidation-v1',status='PASS',geometry_sealed_artifacts_verified=len(verified),geometry_records_reviewed=20,
    independent_reconstruction_families=9,root_script_receipt_pairs_inspected=len(root_names),source_mirror_mutations=0,automatic_promotions=0,
    finite_exact_evidence=pin(D/'independent-reconstruction-v1.json'),
    reviewer_harness_corrections=['Used matrix(ZZ,d) instead of unsupported Sage integer-matrix .copy().','Filtered the expected seventh zero in the tall norm matrix Smith list; it is the free kernel, not target image torsion.'],
    primary_math_failures_found=0))
write('effort-v1.json',dict(schema='Theory395GeometryRootReviewEffort-v1',measurement='Retrospective estimated substantive independent review/implementation units; not elapsed time or candidate count.',
    substantive_total_units=24,paper_to_execution_units=6,
    units=[dict(family='Independent geometry lattice, CM regular differentials, finite Frobenius and norms',total=8,paper=3),
           dict(family='Independent actual AF counts, modular source execution and operator domains',total=5,paper=2),
           dict(family='Exact marked Fourier, metric alias, integral attachment and Bockstein control',total=5,paper=1),
           dict(family='Bar all-arity and retained-metric proof audit',total=3,paper=0),
           dict(family='New Chow H1 extension review and stronger NS25 obstruction',total=3,paper=0)],
    reading_only_credit=0,administration_credit=0,unchanged_replay_credit=0,peer_primary_implementation_credit=0))
packet=dict(schema='Theory395GeometryRootSkepticalAdvisory-v1',automatic_promotions=0,root_adjudication_required=True,
    disposition='No mathematical blocking defect found in the reviewed bounded claims. Accept only with their explicit receiver, coefficient, source and unfinished-parent guards.',
    reviewed_geometry_tests=[z['ordinal']for z in records],all20_statements_and_guards_reviewed=True,
    binding_predicates_independently_re_adjudicated=False,
    geometry_seal=pin(R/'campaign-code/theory395/geometry/seal-v1.json'),
    geometry_packet=pin(R/'campaign-code/theory395/geometry/advisory-packet-v1.json'),
    independent_evidence=pin(D/'independent-reconstruction-v1.json'),derivations=pin(D/'review-v1.md'),
    root_derivations_observed=pin(derivation),root_derivations_frozen_copy=pin(D/'root-derivations-reviewed-snapshot-v1.md'),
    root_inputs=root_inputs,sources=[pin(p)for p in source_paths],
    source_browser_verification=dict(primary_url='https://sarti.pages.math.cnrs.fr/home/auto3_25gen.pdf',anchors=['Theorem1.4','Theorem2.2','Corollary2.7'],matched_local_pdf=True),
    qualifications=[dict(severity='citation-only',location='campaign-code/theory395/geometry/source-pins-v1.json:/new_primary_source/anchors',finding='Proposition2.2 is displayed as Theorem2.2 in the source; source itself contains inconsistent internal references. No mathematical change.'),
                    dict(severity='proof-explication',finding='F9/F3 trace-zero for new prime11/13 classes uses restriction/corestriction and odd prime torsion, not injectivity of base change without a guard.'),
                    dict(severity='successor-scope-update',location='campaign-code/theory395/root/experiments/odd-chow-extension-v1.json:/guards',finding='The partial-H1 repair suggestion is obstructed too on this same simple J11 receiver if NS rank14 and all degree1 cup identities are retained; see new finding.')],
    new_advisory_finding=dict(name='Nonzero Chow H1 plus full degree1 cup compatibility forces actual NS rank at least25',
        receiver='X=J11 disjoint union J11 over the geometric characteristic3 field',
        hypotheses=['Actual rational Chow correspondence and its Pic^0/Albanese realization','Geometrically simple J11, using the previously proved division End^0','Full geometric NS rank25 per component','Multiplicativity on every degree1 pair, in the actual componentwise cup algebra'],
        argument='A nonzero H1 block is a rational isogeny. Its exterior square equals the corresponding H2 block by all-pair cup compatibility. That block injects NS25, so total NS rank is at least25. It also forces full H2 rank at least45.',
        consequence='Prescribed NS rank14 rules out every nonzero H1 action under those guards, although the new odd-sector idempotent supplies a nonzero linear H1 action after dropping cup multiplicativity.',
        nonclaims=['No original CM15 surface map','No characteristic-zero comparison','No obstruction after changing NS action, cup requirement, or actual receiver']),
    residuals=['Original CM15 H1/cup map remains absent.','K3 rank16 geometric complement and ordered KS normalization remain absent.','The physical/PF original generator and original85/95 maps remain separate.','All broader geometry parents stay open.'],
    validation=pin(D/'validation-v1.json'),effort=pin(D/'effort-v1.json'))
write('advisory-packet-v1.json',packet)
artifacts=[pin(p)for p in sorted(D.iterdir())if p.is_file() and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory395GeometryRootReviewSeal-v1',automatic_promotions=0,packet=pin(D/'advisory-packet-v1.json'),artifacts=artifacts))
print('SEALED geometry/root review',len(artifacts),'artifacts; independent9 families; all20 geometry statements; seven root constructions')

#!/usr/bin/env python3
"""Freeze an advisory geometry packet; never edits authoritative records."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
BASELINE = '41e7f581721a6115b1001485f7c8d9141022e03d'

def pin(path):
    p = ROOT/path
    return {'path': str(p.relative_to(ROOT)), 'sha256': sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}

def load(path):
    return json.loads((ROOT/path).read_text())

def dump(path, data):
    (OUT/path).write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True)+'\n')

clients=[]
for client in ['classical-hodge','categorical-kahler']:
    path='benchmark-clients/'+client+'-v31.json'
    d=load(path)
    clients.append({k:d[k] for k in ['client_id','spec_version','digest','initial_interfaces','target_interface','hard_obligations','normalized_residuals','type_guards','hostile_controls','forbidden_relaxations']}
                   | {'spec_pin':pin(path),'blind_status':'unchanged-open','hard_discharges':[],
                      'residual_after':d['normalized_residuals']})

def candidate(ident, client, records, source, target, construction, guards, residual, falsifiers, trigger):
    return dict(id=ident,client=client,entry_authority='advisory hypothesis/receiver-local audit of accepted records',
                baseline_record_ids=records,source_type=source,target_type=target,construction=construction,
                guards=guards,residual=residual,falsifiers=falsifiers,deep_attack=trigger,
                automatic_promotions=0,native_realization_supplied=False)

candidates=[
candidate('H-CM11-integral-Tate-summand','classical-hodge',
 ['t386-CM11-integral-signed-curve-polarization-retraction','t386-geometry-cm11-A2-42-integral'],
 'A=Jac(y^2=x^11-1), principal Theta, signed CH^4(A) curve Z=2C-(1+zeta^k)_*C, and the retained integral divisor-product block',
 'CycleClassMap / AlgebraicCycleFamily / FilteredPeriodComparison on the prescribed rational Hodge receiver',
 'The already written integral Chow correspondences split the polarization Tate H2 summand; the (4,2) A^2 block supplies a separate saturated rank170 divisor-product lattice. A prospective adapter must construct target classes beyond the polarization summand and prove the same-object comparison.',
 ['Integral signed cycles; Q-cycle coefficients are permitted but effectivity is unproved.',
  'Actual fields Q(zeta11) or F243; a single zeta-dependent correspondence has no automatic F3 descent.',
  'Degree2 Tate realization is not H1, exceptional Hodge production, or all-power integral straightening.',
  'Push/pull correspondence conventions and polarization marking must be fixed before comparison.',
  'Retained invariant-degree ideal5Z concerns only the generated curve-functional lattice.'],
 {'op':'missing-composite-adapter','operands':['prescribed-target-cycle-outside-polarization-line','same-object-Q-cycle-class-square','filtered-period-map','all-power-integral-straightening']},
 ['Use the old C functional: Theta.C=5, not1.', 'Assert the retained C5 invariant-degree5Z obstruction for all Chow cycles.', 'Treat the rank170 block as all powers or a marked H1 bridge.'],
 {'justified':'narrow-existing-opportunity','reason':'Actual integral correspondences and a sharp retained-lattice descent obstruction permit a focused producer-span or descent attack. No new campaign delta is visible; the broad Hodge target is not matched.'}),
candidate('H-CM15-nonzero-common-cover','classical-hodge',['t386-geometry-CM15-reference-parity','t386-geometry-CM19-ample-cover-parity'],
 'Historical CM15 even Schwartz reference and its candidate odd-odd four-coset replacement; separately, the retained CM19 surface',
 'A nonzero rational same-surface H1 correspondence followed by an AlgebraicCycleFamily',
 'Parity removes the original CM15 theta wedge. An odd-odd seed is a prospective input, with nonvanishing still to certify. Smooth ample branched covers of the named CM19 surface preserve H1 and cannot create its six missing odd periods.',
 ['Retain actual quadratic form, isometries, coordinate order, common Weil phases and level.',
  'Analytic nonzero gradient/norm and rational same-surface H1 maps are distinct obligations.',
  'The CM19 cover obstruction assumes characteristic zero and smooth ample branch; it says nothing universal about nonample covers.'],
 {'op':'missing-producer','operands':['certified-nonzero-CM15-gradient','common-cover-rational-H1-map','twelve-exceptional-target-cycles']},
 ['Odd parity alone implies nonvanishing.', 'A new ample cover automatically supplies new H1.', 'A C-valued period replaces the rational cycle map.'],
 {'justified':'conditional','reason':'The parity obstruction justifies testing a genuinely changed odd input; a deep geometric attack requires certified nonvanishing and compatible same-surface data.'}),
candidate('K-actual-ruled-jets','categorical-kahler',['t386-ruled-third-jet-bundle-and-original-law-map'],
 'Three reachable source376 affine germs, compactly supported Hamiltonian routes and a local totally real map into S=P(O_E plus L)',
 'OffDiagonalResponse / GeometricMorphism / SameObjectComparison / NonlinearMomentCorrespondence',
 'The full third jet and branchwise singular law provide actual local data on the ruled carrier. A prospective receiver map must compare this full local construction with the original response and its nonlinear naturality identity.',
 ['Use corrected enlarged chart: width10/64<1, imaginary heightq/2<q, Im(tau)=q>0.',
  'Only three local branches with obstacle clearance; no global holomorphic automorphism or ambient volume law.',
  'Retain tangent/cotangent inverse variance, all lower jet terms, theta frame and discrete history.',
  'A finite third jet has no automatic convergent global nonlinear extension.'],
 {'op':'missing-same-carrier-adapter','operands':['original-response-metric-period-forcing-map','full-off-diagonal-identity','natural-nonlinear-extension']},
 ['Restore the obsolete7/64 unit-square chart.', 'Drop lower third-jet terms.', 'Identify the angular torus with a complex surface without an actual map.'],
 {'justified':'conditional','reason':'The local geometric input is real progress but the broad target requires an explicit original-response map. A deep attack is justified only after naming that receiver and map.'}),
candidate('K-ambient-kernel-and-derived-ghost','categorical-kahler',['t386-geometry-brane-ambient-injection-fails','t386-geometry-marked-derived-ghost'],
 'Actual middle-chamber T^2 times S^2 response and bounded two-term free complexes over F_p[e]/e^n',
 'Faithful native GeometricMorphism or SameObjectComparison',
 'The primitive curvature-torus kernel blocks the proposed ambient homology injection. Separately, p distinct derived parallel maps with identical endpoint cohomology obstruct reconstruction from endpoint observers. These are independent receiver-specific hostile controls.',
 ['Actual four sphere-coordinate maps and unequal-width moment rectangle determine the brane receiver.',
  'Ghost family: p in{3,5,7},2<=n<=12,1<=k<n, full term maps and R-linear homotopies.',
  'No cross-receiver transfer of the finite ghost example is asserted.',
  'Orientation/determinant lines, energy filtrations and naturality remain actual geometric input.'],
 {'op':'blocked-schema','operands':['linked-determinant-lines','actual-same-energy-disks-and-lower-energy-insertions','quilt-or-Maurer-Cartan-response-map','full-marked-derived-data']},
 ['Equal cohomology maps imply equal derived morphisms.', 'Ambient injection follows from equal ranks.', 'An immersed-source cancellation applies to the different retained moment receiver.'],
 {'justified':'schema-change-only','reason':'The injection route is already refuted on its named receiver. Reopen only with extra marked data, a corrected relative receiver or explicit geometric correction; replaying the old test adds no evidence.'}),
candidate('HK-proper-projector-controlled-object','categorical-kahler',['t386-geometry-proper-character-projector','t386-geometry-K3-actual-object-and-component'],
 'Proper rational deck-graph projector on the compact genus7 curve; separately an external-line complex family realizing one algebraic Clifford component',
 'SameObjectComparison and native GeometricMorphism on the demanded carrier',
 'The rank4 primitive-order6 H1 projector and the algebraic degree4 component are genuine scoped objects. They must be equipped with the missing gauge/period or full Mukai/deformation maps before serving either benchmark.',
 ['Least projector denominator6 is essential; retain prime19 centering and integral H1 rank14.',
  'Todd normalization preserves the specified mixed component but not all higher Mukai data.',
  'No chosen section matrix or controlled Ext calculation for the nonsplit family.',
  'Sharing a result library is not a map between the curve and K3 receivers.'],
 {'op':'missing-controlled-realization','operands':['smooth-basepoint-cellular-gauge-comparison','harmonic-period-evaluation','full-three-exponential-Mukai-target','nonzero-transcendental-controlled-object','HH2-to-Ext2-map']},
 ['Forget denominator6.', 'The abstract graph index supplies an entrywise graph.', 'One algebraic component or Ext dimension identifies the full controlled object.'],
 {'justified':'conditional','reason':'Each exact output can motivate its own bounded adapter attempt, but no same-carrier witness currently matches a broad gate.'}),
]

grammar=[]
for path in sorted(OUT.glob('trace-grammar-*.json')):
    d=json.loads(path.read_text());r=d.get('parsed',{}).get('result',{})
    grammar.append({'trace':pin(str(path.relative_to(ROOT))), 'output_sort':path.name.removeprefix('trace-grammar-').removesuffix('-v1.json'),
                    'matched_before_cap':r.get('matched_before_cap'),'records':[x['declaration'] for x in r.get('matches',[])]})

packet=dict(schema='Theory387BlindGeometryAdvisory-v1',role='fresh blind paired-client sentinel',
 baseline_commit=BASELINE,automatic_promotions=0,authority='advisory only; root integration required',
 blind_boundary={'not_read':['next-campaign-after-theory386.md','planning/after-theory386/**','campaign-code/theory386/successor-prep/**','other Theory387 output'],
                 'literature_intake_performed':False,'historical_checks_replayed':False,
                 'note':'The explicitly required current search manual contains a successor-count sentence; no successor scope, test packet or corpus suggestion was consumed.'},
 client_receipts=clients,grammar_searches=grammar,candidates=candidates,
 search_bounds={'reviewed_queries':12,'reviewed_limits':[1,4],'grammar_queries':7,'grammar_limit':16,
                'native_input_objects':[],'native_catalogue':False,'native_checker_calls':0,
                'native_attempts':1,'native_completed_results':0,'native_status':'120-second resource stop; six shared-initialization calls not started; no native no-path claim',
                'route_depth':0,'learned_ranking':False,
                'no_path_scope':'Declaration absence or interface absence is bounded to the frozen configured grammar/native registry and named output sort. No global mathematical impossibility follows.'},
 preserved_separations=['native427 rules/439 interfaces from Theory368','803 qualified reviewed records at Theory386','109 separately callable checked services; not native composition','written accepted proof versus source-scoped hypotheses versus exact computational receipt'],
 overall_conclusion='All seven supplied hard obligations remain open. Existing narrow candidates and obstructions are preserved; no fresh campaign change or new native receiver was supplied.',
 reopening_conditions=['A coefficient-correct actual cycle producer spans the named target and supplies its same-object filtered comparison.',
                      'A native response arrow supplies full off-diagonal data and natural nonlinear correspondence on the original carrier.',
                      'A changed guarded input escapes one named parity, ambient-kernel or retained-lattice obstruction; the escape is checked locally.'],
 runtime_note='The suggested /home/ogi-agent/miniforge3/envs/apoly/bin/python was absent (exit127); documented Theory361 launcher used for grammar searches. Native search receipts record their actual completion/resource status.',
 traces=[pin(str(p.relative_to(ROOT))) for p in sorted(OUT.glob('trace-*.json'))])
dump('advisory-v1.json',packet)
files=[pin(str(p.relative_to(ROOT))) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='freeze-manifest-v1.json']
dump('freeze-manifest-v1.json',dict(schema='Theory387BlindGeometryFreeze-v1',baseline_commit=BASELINE,automatic_promotions=0,
                                  files=files,advisory=pin(str((OUT/'advisory-v1.json').relative_to(ROOT)))))
print(json.dumps(pin(str((OUT/'advisory-v1.json').relative_to(ROOT)))))

"""Freeze the fresh geometry advisory and conditioned standing-client sentinels."""
from pathlib import Path
import json,hashlib,datetime
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2];GEO=OUT.parent/'geometry'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
    b=Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
blind=read(ROOT/'campaign-code/theory374/blind/seal-v1.json')
assert blind['sealed_utc']<now and blind['campaign_frontier_or_conclusions_read_before_seal'] is False
manifest=read(ROOT/'benchmark-clients/manifest.json')
clients={r['client_id']:read(ROOT/r['path']) for r in manifest['clients']}
frozen=ROOT/'campaign-code/theory374/blind/frozen'
for r in manifest['clients']:
    assert pin(ROOT/r['path'])['sha256']==pin(frozen/r['path'])['sha256']

rows=[
 {'client_id':'classical-hodge','delta_class':'new rational Hodge receiver and bounded producer-class separators; hard obligations unchanged-open',
  'typed_trigger':True,'trigger_obligation_ids':['HODGE-GLOBAL-CYCLE-SPAN','HODGE-CYCLE-CLASS-PASSAGE'],
  'trigger':'The actual polarized primitive CM19 abelian receiver supplies a new rational six-dimensional H6 Hodge-support space, directly sharpening the algebraic-cycle-production question in codimension3. The new translated W5 effective family also gives a uniform exclusion of an actual CH2 producer family in all12 CM15 exceptional directions.',
  'actual_bounded_attack':'Independently reconstructed full18-conjugate balance, all512 type controls, the integral polarization and dual Riemann matrix, and all36 coefficients of six rational invariant wedge vectors. Checked translated W5 against the actual ordinary/exceptional decomposition and checked the CM15 Fourier/chirp input/source-period distinction.',
  'guard_rejections':['A rational invariant H6 vector is not an actual CH3 cycle.','A codimension3 CM19 cycle, if produced later, is not a codimension2 cubic329 or KS target map.','Nonzero finite Schwartz input and existence of a deeper cover do not construct rational surface H1 maps or a nonzero ordered surface period.','Translation preserves the ordinary W5 cohomology class and produces no exceptional gluer.'],
  'remaining_exact_inputs':['Actual CH3 cycle-class realization spanning the six rational CM19 directions.','A graded proper correspondence with full marked coefficients for any original cubic329/octic/KS receiver.','Actual same-surface rational H1 image maps, ordered nonzero period, and variance-correct filtered comparison.'],
  'hard_discharges':[], 'source_evidence':['primitive-CM19-polarization-Hodge-supports-v1.json','CM19-six-support-rational-descent-v1.json','translated-Abel-Uc-bn-and-W5-v1.json','CM15-common-arithmetic-Schwartz-v1.json.gz']},
 {'client_id':'categorical-kahler','delta_class':'receiver-local spin/domain/metric guards sharpened; hard obligations unchanged-open',
  'typed_trigger':True,'trigger_obligation_ids':['KAHLER-SAME-OBJECT-COMPARISON','KAHLER-NONLINEAR-MOMENT'],
  'trigger':'The original ruled moment carrier has nonzero w2 while its signed graph admits a specified asymmetric relative-spin background. This changes an orientation prerequisite on the actual moment receiver and provides an exact source-domain rejection.',
  'actual_bounded_attack':'Read the actual closed-connected-spin source theorem and proof. Reconstructed w2 from the ruled tangent sequence, checked pullback to the degree1 section, and distinguished the middle-factor background from the cancelling equal-factor sum. Checked the two embedding metrics and complete third-jet inversion terms.',
  'guard_rejections':['A relative-spin graph does not satisfy the source closed-spin Y hypothesis.','Factor exchange changes the ambient twisting; graph restrictions agreeing do not identify the two brane categories.','Metric coefficients5/9 have volume densities sqrt5/3; duplicated output changes the pulled metric and density.','The translated Abel law is partial, has no unit and fails on opposite pairs.'],
  'remaining_exact_inputs':['Compatible global carrier and marked metric/response comparison.','Twisted brane data, Novikov coefficients, common disk potential, actual disk/quilt/continuation counts.','Off-diagonal response matrix and same-object naturality, including all lower jet terms.'],
  'hard_discharges':[],'source_evidence':['receiver-local-guards-v1.json','extra-exact-coefficient-jet-guards-v1.json','translated-Abel-Uc-bn-and-W5-v1.json']},
 {'client_id':'discrete-lie','delta_class':'no change in named standing output types',
  'typed_trigger':False,'trigger_obligation_ids':[],
  'sentinel':'The exact SU(V) arithmetic lattice preservation and existence of a common congruence Weil stabilizer supply arithmetic/compiler inputs. They supply no action-compatible chain comparison on a named building or boundary, no measurable boundary map, no apartment overlap/opposition gluing, and no rigidity realization.',
  'guard_rejections':['Multiplicity W and surface V are distinct; the indefinite switch plane cannot be made positive definite at the other places by adjoining a line.','Arithmetic lattice stabilization is distinct from full oscillator-input stabilization.','Principal cover existence is not a Property-T/ICC, building, or action-groupoid transport theorem.'],
  'remaining_exact_inputs':['A specified lattice/building/boundary receiver and actual equivariant chain/incidence maps.','Boundary measurability, panel/opposition coherences and precise lattice/field rigidity hypotheses.'],
  'hard_discharges':[],'source_evidence':['CM15-common-arithmetic-Schwartz-v1.json.gz']},
 {'client_id':'condensed-perfectoid','delta_class':'no change in named standing output types',
  'typed_trigger':False,'trigger_obligation_ids':[],
  'sentinel':'Finite Witt-GF4 branch calculations, a flat polynomial multi-Rees chart and the squarezero alpha2 Hopf arrow are concrete algebraic inputs. None provides a finite-free condensed comparison, solid base-change theorem, completed tensor/limit exchange or effective perfectoid-tower descent.',
  'guard_rejections':['The GF4 mod3 Milnor class is nonzero while mod2 de Rham one-forms vanish; these receivers cannot be identified.','The nonzero nilpotent Hopf arrow is not the source formal-Lie/derived Cartier realization.','Affine polynomial flatness and a finite exact ring do not certify uniform amplitudes or completed infinite exchanges.','Exhaustion at orders13/17 is bounded to the specified fields/charts; it is not an infinite lift/classification theorem.'],
  'remaining_exact_inputs':['Named solid/condensed coefficient ring, topology and completed tensor.','Actual natural finite-free comparison and base-change morphisms.','Uniform completeness/amplitude bounds and effective descent on a specified perfectoid tower.'],
  'hard_discharges':[],'source_evidence':['GF4-complete-new-orders-v1.json.gz','receiver-local-guards-v1.json']},
]
for r in rows:
    spec=clients[r['client_id']]
    r['standing_spec_pin']=pin(ROOT/next(x['path'] for x in manifest['clients'] if x['client_id']==r['client_id']))
    r['standing_spec_digest']=spec['digest']
    r['unchanged_spec_from_blind']=True
    r['hard_obligation_statuses']=[{'id':o['id'],'expected_type':o['expected_type'],'status':'open','discharge_certificate_produced':False} for o in spec['hard_obligations']]
    r['evidence']=[pin(GEO/f) for f in r.pop('source_evidence')]
    r['automatic_promotions']=0
halo={'schema':'Theory374FreshGeometryConditionedStandingClientSentinels-v1','time_utc':now,
      'role':'fresh skeptical reviewer; conditioned mathematical/source/receiver sentinel',
      'blind_packet_seal':pin(ROOT/'campaign-code/theory374/blind/seal-v1.json'),
      'blind_sealed_utc':blind['sealed_utc'],'sequence':'frozen blind -> final geometry packet -> independent exact/source checks -> conditioned sentinels',
      'clients':rows,'all4standing_clients_passed':True,'hard_discharge_count':0,'all15hard_gates_open':True,
      'deep_attack_policy':'Only Hodge and categorical moment guards trigger the bounded local attacks described. Discrete-Lie and condensed-perfectoid receive compact unchanged-client receipts.',
      'benchmark_registry_mutated':False,'automatic_promotions':0,'native_ports':0}
(OUT/'conditioned-standing-client-sentinels-v1.json').write_text(json.dumps(halo,indent=2)+'\n')

sourcebase=Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
review={'schema':'Theory374FreshSkepticalGeometryFinalAdvisory-v1','time_utc':now,
 'status':'PASS-SCOPED-WITH-OPERATIVE-QUALIFICATIONS','role':'fresh bounded skeptical mathematical/source/coverage reviewer',
 'authoritative_changes_made':False,'root_sole_admission':True,'geometry_packet':pin(GEO/'advisory-packet-v2.json'),'geometry_seal':pin(GEO/'seal-v2.json'),
 'exact_receipts':[pin(OUT/n) for n in ['independent-kernels-v1.json','gf4-selected-boundary-reconstruction-v1.json','coverage-and-source-provenance-v1.json','conditioned-standing-client-sentinels-v1.json']],
 'mathematical_findings':[
  {'claim':'Actual CM15 lattice nesting and full rank48 symplectic transport','review':'Both rational48x48 matrices were independently reconstructed column by column from actual E-vectors, including TraceF/Q position coordinates. All2304 entries per matrix match. L2/L1 has Smith31,31; total index24025. All-place signature separation rejects any rank3 positive-definite extension of the switch plane at three places.','authority':'independent exact computation plus the written restriction-signature argument'},
  {'claim':'Genuine finite Weil inputs and common cover existence','review':'M1 requires Fourier/chirp/linear transport with invertible C. The exact Gauss formula follows by partitioning Zhat24 into dZhat24 cosets, testing the annihilator and using the self-dual volume d^-24. M2 is genuinely linear. The additive character, determinant normalization and paired metaplectic phase remain retained. Smoothness of the actual pinned SU(V) finite action supplies existence of some principal Gamma(3N), without numerical N.','authority':'written reconstruction with named source smooth-action/metaplectic imports','source_pin':pin(sourcebase/'04-theta.tex'),'anchors':[[58,124],[284,306],[410,449],[518,596],[674,690]],'not_supplied':['numerical level and local phases','actual same-surface H1 maps','nonzero ordered theta period','exceptional cycle or index5 gluer']},
  {'claim':'Complete bounded GF4 continuation','review':'The code enumerates all four affine kernel digits in the original nine free chart coordinates, correctly uses the Witt quadratic relation and exact inverse-unit carries, starts changed rings at order1, and never hits its4096 state cap. Lossless rows include all1600 final failing parents over ten rings. Thirty selected final failures were independently reconstructed by exact number-field substitution, avoiding the submitted carry evaluator. The supplied564640 carry/companion ideal comparisons remain computational receipts, not independent families.','authority':'bounded computational exclusion with selective independent reconstruction','guards':['actual corrected seed2 chart','two inherited pure rings plus eight specified nonmonomial Witt rings','orders13/17','no unrestricted valuation/residue/chart classification']},
  {'claim':'Primitive polarized CM19 and six rational H6 supports','review':'Full18-conjugate equations give rank7 and counts9/36/90, with84 divisor supports and6 exceptional degree6 supports. All512 CM19 types and64 CM13 controls were independently counted. Exact integral trace Gram, dual Riemann matrix/type and224-bit Arb embedding signs match. The eta minpoly, all36 ordered wedge coefficients, six sigma invariances and nonzero rank6 basis were independently reconstructed. Canonical idempotents exist because the source rational Hodge structure is U(v)=E; the semilinear action must transport both coefficients and ordered wedge signs.','authority':'independent exact/rigorous interval corroboration, source-scoped Riemann realization','source_pin':pin(sourcebase/'02-tensors.tex'),'anchors':[[196,243],[243,289]],'guards':['abelian dimension9, not genus9','conjugation sigma^9, residue exponent18','E-split rational descent, not physical integral Betti marking','no CH3 cycle, norm-tensor construction, or standing-target map']},
  {'claim':'Translated Abel and W5 families','review':'The translated law x+y-c on the exact open product domain satisfies the Abel divisor-addition identity. Opposite pairs return the removed point c and B0 is empty; B2 is an isomorphism after removing the actual exceptional fibre. Translation is homotopic to identity, so every effective tau_c W5 retains ordinary class theta^2/2 and vanishes in each exceptional direction.','authority':'written parameter-uniform derivation from actual predecessor algebraic maps','guards':['different genus2 and genus7 Jacobians','cohomology invariance does not claim Chow equality','no original Fermat/native comparison']},
  {'claim':'Receiver-local source and coefficient guards','review':'The stable genus2 node sheaf requires rigidification of O(1)/O(2); the equal-constant kernel is locally free and has chi=-1 with q_i=-1/2. The valuation inequality must quantify all functions: y-x defeats generator tests. The proper toric logCY pair and affine Rees chart are separate. Full unequal Clifford matrices, GF4 mod3-vs-deRham, nonzero squarezero Hopf map, nonintegral centered cocycle, ruled nonspin/relative-spin distinction, double-cover centre parity and full nonlinear jets all preserve their receiver scopes.','authority':'written source/receiver-local derivations with exact algebraic hostiles','guards':['no stack-wide cycles','no global proper Rees family','no Floer counts or closed-spin source theorem','no full derived Cartier/native or prescribed KS map']},
 ],
 'coverage_review':{'all517_literal_guard/history_comparisons':'pass','all172_individually_authored_tests':'reviewed as local tests or exact missing-producer investigations','all16_parent_passes':'completion tests retained pending','all12_GLOBAL_actions':'original guards and distinct source-receiver applications retained','source_primary_spans_checked':[545,784],'source_proximity_promotes':False},
 'operative_qualifications':['Consume geometry operative-baseline-and-descent-qualification-v1.json: clean373 ef40bbad; opening374 d375d919; completed scalar-rational descent distinct from pending physical/CH3 descent.','Facet145 requires metric-coefficient terminology: metric5/9, volume sqrt5/3. The correct exact values are already in the proofs and receiver receipt; this advisory supplies the operative correction.'],
 'unresolved_blockers_for_broader_goals':['Actual exceptional cycle production and graded marked correspondences.','Numerical full Weil stabilizer and same-surface H1/nonzero ordered period producers.','Global proper Rees/nearby maps; stack closure-cycle matrices; actual twisted Floer/response and native comparison maps.','Integral physical Betti marking and actual polarized weight3 norm/determinant comparison for CM19.'],
 'new_mathematical_blockers_to_scoped_packet':[],
 'strongest_successor_frontier':'Construct the actual CM19 rank3 E/K determinant/norm weight3 module with ordered signs, Hodge types and polarizations, and seek CH3 algebraicity; separately compute local finite Weil phases and numeric level while retaining the independent H1-map/ordered-period debt.',
 'all_broader_parents_pending':True,'all15hard_gates_open':True,'native_ports':0,'automatic_promotions':0,'formal_verification_claimed':False,
 'writes':'Only campaign-code/theory374/review-geometry; no commits or atlas/grammar/ledger/config/mirror writes.'}
(OUT/'final-advisory-v1.json').write_text(json.dumps(review,indent=2)+'\n')
files=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v1.json']
seal={'schema':'Theory374FreshGeometryReviewSeal-v1','time_utc':now,'advisory':pin(OUT/'final-advisory-v1.json'),
      'files':files,'geometry_seal_reviewed':pin(GEO/'seal-v2.json'),'root_sole_admission':True,'automatic_promotions':0,'native_ports':0}
(OUT/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
print(json.dumps({'status':review['status'],'advisory':pin(OUT/'final-advisory-v1.json'),'seal':pin(OUT/'seal-v1.json'),'standing_clients':4,'hard_discharges':0}))

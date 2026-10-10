"""Full literal coverage plus explicitly prospective original-receiver tests."""
import gzip,hashlib,json,tarfile
from collections import Counter
from pathlib import Path
ROOT=Path.cwd();O=ROOT/'campaign-code/theory371/analytic'
AP=ROOT/'campaign-code/theory371/root/assignment-analytic-v1.json'
A=json.loads(AP.read_text());SA=json.loads((ROOT/'campaign-code/theory371/root/source-actions-analytic-v1.json').read_text())
FZ=json.load(gzip.open(O/'questions-proposals-frozen-v1.json.gz','rt'))
CP=json.load(gzip.open(O/'both-corpora-before-constructor-v1.json.gz','rt'))
def canon(o):return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
PC={}
def pin(p):
 p=Path(p);key=str(p)
 if key not in PC:
  b=p.read_bytes();PC[key]=dict(path=str(p.relative_to(ROOT)) if p.is_absolute() and p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=sha(b))
 return PC[key]
def write(name,obj):
 p=O/name;p.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
def ref(p,ptr,obj):return dict(manifest=pin(p),json_pointer=ptr,canonical_sha256=sha(canon(obj)),full_record_preserved=True)
CACHE={}
def resolve(r):
 p=ROOT/r['manifest']['path']
 assert pin(p)['sha256']==r['manifest']['sha256']
 if str(p) not in CACHE:CACHE[str(p)]=json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else p.open())
 o=CACHE[str(p)]
 for key in r['json_pointer'].strip('/').split('/'):
  key=key.replace('~1','/').replace('~0','~');o=o[int(key)] if isinstance(o,list) else o[key]
 if 'canonical_sha256' in r:assert sha(canon(o))==r['canonical_sha256']
 return o
READS=[];RC={}
def read_anchor(a,context):
 p=ROOT/a['path'];key=(str(p),a.get('archive_member'))
 if key not in RC:
  b=p.read_bytes()
  if a.get('archive_member'):
   with tarfile.open(p,'r:*') as t:b=t.extractfile(a['archive_member']).read()
  RC[key]=(b,b.decode(errors='replace').splitlines())
 b,lines=RC[key];lo=a.get('start_line',a.get('first_line',1));hi=a.get('end_line',a.get('last_line',lo))
 piece='\n'.join(lines[lo-1:hi]).encode();expected=a.get('sha256')
 assert expected is None or sha(b)==expected,(a,sha(b))
 item=dict(context=context,original_anchor=a,file=pin(p),member_sha256=sha(b) if a.get('archive_member') else None,
           captured_range_sha256=sha(piece),captured_lines=len(lines[lo-1:hi]),native_literal_range_read=True,
           source_theorem_imported=False,source_guards_not_transferred=True)
 READS.append(item);return len(READS)-1
def anchors(o):
 if isinstance(o,dict):
  if 'path' in o and ('start_line' in o or 'first_line' in o):yield o
  for v in o.values():yield from anchors(v)
 elif isinstance(o,list):
  for v in o:yield from anchors(v)

qi={q['address']:(i,q) for i,q in enumerate(FZ['queries'])}
facet_sources={}
for q in FZ['queries']:
 rr=[]
 for rank,c in enumerate(q['fresh_literal_source_proposals']):
  for a in c['full_record'].get('anchors',[])[:2]:rr.append(read_anchor(a,dict(query=q['address'],rank=rank,phase='before-constructor-native-reader')))
 facet_sources[q['address']]=rr
for q in CP['queries']:
 for rank,c in enumerate(q['display']):
  for a in c['full_record'].get('anchors',[])[:1]:read_anchor(a,dict(query=q['address'],library=q['library'],rank=rank,phase='separate-corpus-native-reader'))

PARENT={
'376-rdic-smooth-core':('PDE','On a proposed weighted original smooth core, compare its density/force/boundary energy identity with the normal-state reference needed by B. Compute div(μv), both adjoint pairings and the prescribed work term before any clock contraction is transported. A skew half-density action that moves1 fails the unital condition.','Actual weighted tensor/core, initialized force and boundary/prism map remain missing.'),
'cosine-metric-gamma-native-adapter':('A/B','Seek a smooth original81 replacement for the Borel seam image. For each proposed matrix unit check R/S positivity, trace, original E81 and A0/Psi(A0) domains independently; use B only after an actual intertwining Fourier band is supplied.','Actual cosine/arcsine and original81 state/E/core map; Borel seam obstruction retained.'),
'foxh-positive-heat-producer':('C','Apply C to a declared physical r>0 inverse-moment box first, then compare it with the proposed Fox-H contour formula with identical branch and residue conventions. Crossing r=0 or r=u0/2 leaves C and requires a new contour/tail argument.','Original positive-cut contour, all-u branch and analytic-continuation remainder evaluator.'),
'gamma-diffuse-torus-subordination':('A/B/C','Use the actual S-range density and true G_u clock for B; separately approximate the clock by C while tracking endpoint Araki entropy and integrated jump energy independently. Compare the full fixed free fibre with the scalarized S-image.','Full original/native core and integrated nonlocal entropy-energy equality, rather than a finite-band endpoint bound.'),
'gamma-native-finite-ancilla':('A/B','Amplify the actual S-range channel by the existing original M3⊗M3 test algebra. Check the original E81 reference and each noncommuting BKM corner before importing the complete A/B bound. Finite normal ancilla is allowed; its native map is still a producer.','Original M3⊗M3 native state/E/generator interface and corner/core classification.'),
'gamma-relative-optimal-entropy':('A/B','Compare actual q1,q2,q3 spectral decays and the proved row-reset coefficient with a two-mode noncommuting BKM tangent ratio under the SAME Ediag reference; demonstrate that a valid contraction upper bound is not an optimal entropy-production constant.','Original full variational/coercivity optimization and accessible-corner density/domain classification.'),
'gamma-stein-charts':('C','Instantiate the64 positive scale/time atoms, then compare fusion/permutation and total shape with the inverse-moment normalization. Introduce the actual selected chart density before a Hessian or score comparison; equality of finite coordinates cannot identify the original measure.','Intrinsic selected-law loss-fibre/chart map, constrained Hessian and independently certified TV/density bounds.'),
'gamma-stein-jump':('C','Use the r=1/2 physical tail floor as one integrability operand, then reapply the ORIGINAL nonlocal Stein operator to the weighted feature on each independent shifted leg. Test the original370 nonzero weighted-mean hostile rather than assuming a reweighted feature is Stein-zero.','Both original shifted-leg Fubini/domain estimates, independent stochastic producer and actual test dispatch.'),
'metric-attachment-response':('metric','Retain the derivative-output multiplicity in the actual graph tensor and normalized Z law. Compare the new clock observer only after fixing the SAME prior and form domain; construct an attachment response rather than identifying equal output values.','Original attachment/prior interface, global closedness and sharp best-approximation response.'),
'object-jacobian-metric-gamma-rdic':('metric/B','For the retained cubic inverse graph compare one output and duplicate outputs, including g,J,Z and the fixedprior compensator. Attempt a diagram into the finite normal S-range with declared state and E; its entropy contraction cannot erase the already nonzero graph heat defect.','Original object/metric/prior and common-domain heat map; value or determinant equality is insufficient.'),
'object-variety-law-adapter':('metric/D','On the actual ruled surface, keep full ordinary third-jet transition and lower jets, then compare with the retained unitary moment completion from D. A top quotient or one numerical dimension cannot select a full law/history object or an extension at degree7.','Actual nonlinear transition gluing and original EML/object law map with retained operation and branch data.'),
'poly-affine-metric-distortion':('poly/D/E','On the marked native chain/cochain carrier, preserve integral deck labels and both affine metric norms. Test a prospective normal observer on a central degree7 history: two moment completions agree in degrees≤6 and disagree in7, so truncation cannot certify full marked naturality.','Original full chain-to-normal-state/metric map and common-domain integral/prism comparisons.'),
'rdic-normalized-diffuse-gamma':('A/B','Use the declared actual G_u S-range reset and p(4)≤1393/5832 as a receiver-local RDIC test. Demand a separate map preserving the full free E_G fibre and original81 core before claiming the registered normalized receiver is constructed.','Original native state/E/generator/normalization and uniform operator-sector bounds outside the finite band.'),
'ricci-integral-period-heat-bridge':('contact/C','Apply the same C atom-law evaluator to a DECLARED finite contact spectral window at fixed h, then vary the full tensor and integral period marking separately. Record Λ(h), multiplicities and geometric-volume normalization; equal periods alone do not transport heat.','Actual integral cycle/period-to-heat/state/domain map with h-dependent cutoff and trace choice.'),
'ricci-normalized-spectral-trace-choice':('contact/C','At u>3 and fixed h, compare the finite-atom multiplier with the complete contact spectrum using a genuine summable majorant. For u=3+d/√h retain the moving X,Y,V/sign addresses; C on a fixed compact window cannot justify a fixed normal trace limit.','Uniform full-spectrum trace/entropy majorant and actual moving-observer normal-state/reference interface.'),
'ricci-spectral-rdic-bridge':('contact/A','Compare the two actual gap branches with q=exp(-uPsi(gap)) and the normalized Z weight away from a crossing. At the crossing preserve the right-minus-left gap jump and opposite-sign normalized-weight jump; finite-band contraction does not smooth this response.','Original branch-aware metric/spectral-state/reference map and nonsmooth response contract.'),
'semigroup-difference-regularity':('A','For the actual finite Schur band test u||Psi(H)exp(-uPsi(H))||∞ and then increase the visible band. Retain row-reset constants and degrees when comparing with a global weak-star sector/resolvent estimate; L2 scalar eigenvalue bounds are not operator-norm analyticity.','Uniform original operator-sector/domain/resolvent and regularity constants on the genuine native receiver.')}

# Each named facet has a receiver-specific second test, not merely a parent essay.
RULES=[
 (('original81','crossed-carrier-seams','faithful-full-group-to-original81','accessible-character'), 'A/B', 'Inspect the actual original81 matrix-unit image against the Sobolev seam and E81 corner; a smooth repair must recompute trace/E and clock squares, not inherit Borel equalities.', 'finite-band B does not repair the original81 seam/core or preserve the full fixed algebra'),
 (('contact','spectral-trace','trace-crossover','gap-cusp','gap-weight','invariant-spectrum'), 'contact/C', 'Keep the exact contact central multiplicity2n and the h-dependent moving address. Test the atom-law clock error only on a declared Λ(h) window, with an independent full-spectrum majorant and branchwise Z derivative.', 'fixed finite labels lose mass and the critical u=3 moving law is not a fixed normal state'),
 (('Mellin','Thorin','Gamma-sum','positive-mixture','selected-gamma','selected-TV','selected-total-variation','TV-certified','positive-cut','FoxH','signed-cut'), 'C', 'Instantiate the rational schedule at the facet’s actual positive inverse-moment strip; verify u0W≥p0>r, both actual/atomic tails and shared normalization before introducing any density, TV or contour claim.', 'compact Laplace fit cannot bound inverse moments or TV; finite sums are not Gamma products or analytic continuation'),
 (('stein','Stein','jump-discrepancy','acceptance-resource'), 'C/Stein', 'Use the actual supplied inverse-weight tail only as a new integrability operand. Recompute the nonlocal weighted test on two independent shifted legs, its mean and weighted Gram; preserve the nonzero Exp hostile and positive acceptance floor.', 'one inverse moment does not supply both shifted-leg domains, a zero mean or independent stochastic primitives'),
 (('weighted-PDE','weighted-recorder','half-divergence','constructed-force','conservative-transport','normal-compensated','full-field-energy'), 'PDE', 'Try a periodic/higher-dimensional conserved flux with the actual μ-weighted divergence and prescribed force. Compare its unit action, boundary/prism terms and state reference before any use of the new normal CP entropy bound.', 'finite-band normal channels do not supply a PDE forcing map or convert skew half-density transport to a unital action'),
 (('entropy-tail','unbounded','entropy-convergence','order-bounded','Fejer-relative','upper-bounded','fullmetric-original-clock-entropy','variational','entropy-defect'), 'A/B/entropy', 'Supply a state-specific eK for the original density and carry it through the actual finite-band S channel. Distinguish its complete endpoint contraction from integrated jump-energy convergence, lower bounds or an optimal variational constant.', 'new p(4) is an endpoint upper bound, not uniform entropy-tail effectivity or energy/optimality'),
 (('metric','graph','Jacobian','density-tensor','Fermat','quantile','Nambu','nambu','third-jet','threejet','spin-fibre','rootcurve','root-pair','root-conic'), 'metric', 'Keep the actual graph/output list, full pullback tensor, J/Z density and chosen prior. Compare a prospective state map into S-range after recomputing all jets and heat forms; test duplicate-output and nonlinear-lowerjet controls separately.', 'presentation equality and retained Betti/period values do not identify normalized graph laws or heat domains'),
 (('recorder','Fold','checkpoint','topological','Milnor','Q-power','prism','refined-cover','period-radius','angular','filtered-localization'), 'poly/D/E', 'Test the actual free-fibre polynomial observer on word-ballN through degreeN, and separately probe a degree7 marked history against two moment extensions that agree in degrees≤6. Check deck labels, orientation, grading and integral coefficient transport before passing to any normalized normal-state observer.', 'bounded finite moments cannot certify full native history, cup/naturality or marked chain-to-state maps'),
 (('EML','eml','hsi','HSI','germ','algebraic','inverse-boundary','Gamma-normalization'), 'EML/C', 'Bind an actual guarded shared S/field DAG to the receiver and propagate an outward compact Gamma/clock normalization enclosure. Keep exact finite-word generation, certified limits, branch guards and retained graph metric as separate typed questions.', 'the exact finite Gamma separator survives; rational schedules with huge n do not constitute a practical compiled native evaluator'),
 (('difference','regularity','Campanato','positive-rate','branch-controlled','fixed-projection'), 'A/regularity', 'Test the new actual-clock row coefficients on a declared finite band, then ask whether constants remain uniform as the band grows and the original L∞/weak-star core is restored. Retain high-degree moment-extension hostiles.', 'finite-dimensional reset or scalar spectral bounds do not establish whole native operator-sector/regularity estimates'),
 (('CP','cp','UCP','von-Neumann','full-group','scalar-twirl','anchored-phase','expectation','poisson-channel','poisson-higher','Gamma-jump'), 'A/B', 'Use Ediag as the actual Schur fixed algebra and construct the Gram/unitary lift retaining its choice. Check the actual state/E and G_u squares on S-range, then test a free fixed-fibre input and an off-band central degree7 input.', 'scalarization loses the noncommuting fixed fibre; the reset identity is confined to S-range and does not represent signed uniform dynamics'),
 (('AST','cost-prototype'), 'ATS/D', 'Give the finite Gram extension and atom-law schedules explicit typed transitions, resource accounting and malformed/cyclic/Boolean-index rejection. Separate one mathematical family of companions from independent training or holdout examples.', 'written finite producers do not create a generic native parser, independent training ESS, learned proof authority or equal-budget gain'),
]
facets=[]
for fid in A['facet_ids']:
 matches=[(terms,component,probe,guard) for terms,component,probe,guard in RULES if any(t in fid for t in terms)]
 if not matches:
  matches=[(('fallback',),'A/D','Propose an actual receiver map to the normal seven-mode band, check state/E/core first, and expose its degree7 completion ambiguity before treating the bounded observer as a full original construction.','no unnamed receiver/field/degree cast is licensed')]
 # Multiple matching rules are retained, so no facet is reduced to one favored lineage.
 rr=[(i,r) for i,r in enumerate(A['incidences']) if r['facet_id']==fid]
 qidx,q=qi[fid]
 facets.append(dict(facet_id=fid,parents=sorted({r['commitment_id'] for _,r in rr}),
  individual_new_receiver_tests=[dict(proof_component=c,prospective_original_receiver_probe=probe,changed_guard_or_falsifier=guard) for _,c,probe,guard in matches],
  exact_original_remaining_operands=[r['remaining_operand'] for _,r in rr],
  new_proposal_freeze=ref(O/'questions-proposals-frozen-v1.json.gz',f'/queries/{qidx}',q),
  fresh_native_source_range_indices=facet_sources[fid],
  actual_named_component_proofs=['A','B','C','D','E'],
  original_target_probe_executed=False,shared_component_not_independent_example=True,
  full_parent_closed=False,automatic_promotions=0))
fi={f['facet_id']:f for f in facets};rows=[]
proof=pin(O/'proofs-v1.md');checks=pin(O/'exact-checks-v1.json')
for i,r in enumerate(A['incidences']):
 cid=r['commitment_id'];fid=r['facet_id'];component,pp,missing=PARENT[cid]
 f=fi[fid]
 rows.append(dict(commitment_id=cid,facet_id=fid,guards=r['guards'],prior_receiver=r['prior_receiver'],
  remaining_operand=r['remaining_operand'],original_binding=ref(AP,f'/incidences/{i}',r),
  receiver_local_result=f'New shared {component} construction/source-guard analysis is compared with {fid}. '+
    ' '.join(t['changed_guard_or_falsifier'] for t in f['individual_new_receiver_tests'])+'. '+
    'The original guarded receiver remains pending; actual A/B contraction and C schedules are component receipts, not execution of this original target.',
  next_probe=dict(parent_specific_new_test=pp,facet_specific_new_tests=f['individual_new_receiver_tests'],
                  original_receiver_execution='prospective; actual target operand not supplied'),
  missing_operand=dict(full_original=r['remaining_operand'],current_component_boundary=missing),
  evidence=[proof,checks],fresh_source_range_indices=f['fresh_native_source_range_indices'],
  source_proximity_does_not_promote=True,all_original_fields_retained=True,
  shared_component_not_independent_proof=True,original_target_probe_executed=False,
  broad_parent_closed=False,automatic_promotions=0))
assert len(rows)==502 and len({(r['commitment_id'],r['facet_id']) for r in rows})==502
assert len(facets)==158 and {r['facet_id'] for r in rows}==set(A['facet_ids'])
write('individual-facet-passes-v1.json',dict(schema='Theory371AnalyticIndividualFacetPasses-v1',rows=facets,
 count=158,all_original_targets_prospective=True,actual_component_proofs=5,automatic_promotions=0))
write('receiver-passes-v1.json',dict(schema='Theory371AnalyticFull502ReceiverPasses-v1',rows=rows,count=502,
 assignment=pin(AP),facets=158,parents=17,authority='advisory receiver/source/prospective-probe pass',automatic_promotions=0))
parents=[]
for p in A['questions']:
 cid=p['commitment_id'];component,probe,missing=PARENT[cid]
 parents.append(dict(commitment_id=cid,original_question=p['question'],original_completion_test=p['completion_test'],
  original_parent_record_sha256=sha(canon(p)),component=component,receiver_specific_new_probe=probe,
  missing_original_operand=missing,incidence_indices=[i for i,r in enumerate(rows) if r['commitment_id']==cid],
  all_facets_retained=True,broad_parent_closed=False,automatic_promotions=0))
write('parent-passes-v1.json',dict(schema='Theory371Analytic17ParentPasses-v1',rows=parents,count=17,automatic_promotions=0))
source_rows=[]
for i,item in enumerate(SA['source_actions']):
 cid=item['parent'];a=item['literal_action']['full_root_retained_source_action']['action'];reads=[]
 for native in a.get('source_anchors',[]):reads.append(read_anchor(native,dict(source_action_parent=cid,phase='carried-source-action')))
 for sr in a.get('source_refs',[]):
  full=resolve(sr)
  for native in list(anchors(full))[:4]:reads.append(read_anchor(native,dict(source_action_parent=cid,phase='carried-source-action-reference')))
 component,probe,missing=PARENT[cid]
 source_rows.append(dict(commitment_id=cid,literal_action=item['literal_action'],
   literal_original_action_ref=ref(ROOT/'campaign-code/theory371/root/source-actions-analytic-v1.json',f'/source_actions/{i}',item),
   actual_native_range_reads=reads,new_component=component,
   receiver_local_result='The new '+component+' component supplies only its declared normal-state or physical inverse-moment operand. '+missing,
   next_probe=probe,missing_operand=missing,
   source_hypotheses_and_full_original_guards_retained=True,source_action_closed=False,
   original_target_probe_executed=False,automatic_promotions=0))
assert len(source_rows)==12
write('source-action-passes-v1.json',dict(schema='Theory371Analytic12SourceActionPasses-v1',rows=source_rows,count=12,
 source_assignment=pin(ROOT/'campaign-code/theory371/root/source-actions-analytic-v1.json'),automatic_promotions=0))

# Necessary-input primary reads and newly selected corpus native passages.
for native in [dict(path='../poly-assist/sources/arxiv/2610.01132/source/NC_Torus_Truncations.tex',start_line=378,end_line=399),
               dict(path='../poly-assist/sources/arxiv/2609.20753v1/source/HC_EC_AT.tex',start_line=763,end_line=837),
               dict(path='../poly-assist/sources/arxiv/2609.30014v1/source/Wandering_06_09_4_NEW_23_09_2026_2_.tex',start_line=867,end_line=937)]:
 if (ROOT/native['path']).exists():read_anchor(native,dict(phase='new-proof-or-orthogonal-read'))
write('source-readings-v1.json',dict(schema='Theory371AnalyticExactSourceRanges-v1',rows=READS,count=len(READS),
 distinct_files=len(RC),mirror_read_only=True,source_theorem_automatic_promotions=0,
 primary_foundations=[dict(source='Araki1977',pdf=pin(ROOT/'campaign-code/theory369/analytic/coverage-addendum/sources/araki1977-relative-entropy-II-primary.pdf'),
 url='https://ems.press/content/serial-article-files/41913?nt=1',article='https://ems.press/journals/prims/articles/2844',
 new_primary_browser_read='printed180/181, Theorems3.7(1),3.8(1), proof page181; necessary input to new reset construction',
 guards='normal positive functionals including nonfaithful; faithful normal state exists; no generalCP claim from3.8(2)',
 local_pdf_text_extract_attempt='pdftotext and Python PDF packages absent; browser primary read completed'),
 dict(source='Petz1985',root_foundation=pin(ROOT/'campaign-code/theory370/root/normal-CP-foundation-review-v1.json'),
 pdf=pin(ROOT/'campaign-code/theory370/analytic/sources/petz1985-quasi-entropy-primary.pdf'),
 new_literal_text_pages_read=[791,792],guard='operator-monotone logarithm regularization,2positive unital normal states; inherited exact primarysource foundation used for new proof')],
 automatic_promotions=0))
write('coverage-validation-v1.json',dict(schema='Theory371AnalyticCoverageValidation-v1',status='PASS',
 parents=17,facets=158,unique_bindings=502,source_actions=12,
 all_literal_guards_remaining_prior_receiver_preserved=True,
 source_read_ranges=len(READS),source_files=len(RC),
 individual_tests_not_claimed_as_independent_constructions=True,
 original_native_target_constructions=0,all_parents_pending=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS',parents=17,facets=158,bindings=502,source_actions=12,source_ranges=len(READS),source_files=len(RC))))

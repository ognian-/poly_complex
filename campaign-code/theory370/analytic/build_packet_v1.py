"""Assemble advisory evidence without changing any root-owned authority record."""
import csv
import gzip
import hashlib
import json
import tarfile
from collections import Counter
from pathlib import Path

ROOT=Path.cwd()
OUT=ROOT/'campaign-code/theory370/analytic'
AP=ROOT/'campaign-code/theory370/root/assignment-analytic-v1.json'
A=json.loads(AP.read_text())
ROWS=list(csv.DictReader((OUT/'individual-passes-v1.tsv').open(),delimiter='\t'))
POOL=json.load(gzip.open(OUT/'questions-proposals-frozen-v1.json.gz','rt'))
assert len(A['facets'])==len(ROWS)==129 and len(A['incidences'])==434
assert len(A['parents'])==17 and len(A['source_actions'])==12

def sha(data): return hashlib.sha256(data).hexdigest()
def canon(obj): return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
PIN_CACHE={}
def pin(path):
    p=Path(path);stat=p.stat();key=(str(p),stat.st_size,stat.st_mtime_ns)
    if key not in PIN_CACHE:
        data=p.read_bytes()
        PIN_CACHE[key]=dict(path=str(p.relative_to(ROOT)) if p.is_absolute() and p.is_relative_to(ROOT) else str(p),bytes=len(data),sha256=sha(data))
    return PIN_CACHE[key]
def write(name,obj,compressed=False):
    p=OUT/name
    data=json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2).encode()+b'\n'
    if compressed:
        with p.open('wb') as f:
            with gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0) as g:g.write(data)
    else:p.write_bytes(data)
    return pin(p)
def reference(path,pointer,obj):
    return dict(manifest=pin(path),json_pointer=pointer,canonical_sha256=sha(canon(obj)),full_record_preserved=True)

CACHE={}
def resolve(ref):
    m=ref['manifest'];p=ROOT/m['path']
    assert sha(p.read_bytes())==m['sha256'],str(p)
    if str(p) not in CACHE:
        CACHE[str(p)]=json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else p.open())
    obj=CACHE[str(p)]
    for seg in ref['json_pointer'].strip('/').split('/'):
        seg=seg.replace('~1','/').replace('~0','~')
        obj=obj[int(seg)] if isinstance(obj,list) else obj[seg]
    if 'canonical_sha256' in ref: assert sha(canon(obj))==ref['canonical_sha256']
    return obj

SOURCE_READINGS=[]
SEEN_EXCERPT=set()
def read_anchor(anchor,context):
    p=ROOT/anchor['path'];data=p.read_bytes()
    if anchor.get('archive_member'):
        with tarfile.open(p,'r:*') as archive:
            data=archive.extractfile(anchor['archive_member']).read()
    lines=data.decode(errors='replace').splitlines()
    lo=anchor.get('start_line',1);hi=anchor.get('end_line',lo)
    captured='\n'.join(lines[lo-1:hi]).encode()
    expected=anchor.get('sha256')
    r=dict(context=context,anchor_original=anchor,actual_file_pin=pin(p),
           anchor_sha256_matches=(expected is None or expected==sha(data)),
           anchor_hash_plane='archive member bytes' if anchor.get('archive_member') else 'native file bytes',
           actual_member_sha256=sha(data) if anchor.get('archive_member') else None,
           captured_range_sha256=sha(captured),captured_line_count=max(0,min(hi,len(lines))-lo+1),
           native_source_read=True,source_theorem_imported=False,
           authority='exact-byte source range read; applicability separately adjudicated',
           full_source_guard_preserved=True)
    # A tiny native fragment is retained once per file; all ranges retain hashes.
    if str(p) not in SEEN_EXCERPT:
        SEEN_EXCERPT.add(str(p));r['native_excerpt']=' '.join(captured.decode(errors='replace').split()[:10])
    SOURCE_READINGS.append(r)
    return r

qindex={q['address']:q for q in POOL['queries']}
FACETS=[]
MISSING=[]
for i,(fid,row) in enumerate(zip(A['facets'],ROWS)):
    assert int(row['index'])==i+1
    q=qindex[fid]
    src=[]
    for j,candidate in enumerate(q['fresh_literal_source_proposals']):
        full=candidate['full_record']
        anchors=[read_anchor(an,dict(facet_id=fid,proposal_rank=j,kind='fresh-facet-source-hypothesis'))
                 for an in full.get('anchors',[])[:2]]
        src.append(dict(frozen_proposal=full,source_range_reads=anchors,
                        source_applicability='The original source guards remain required. This literal ranked proposal is not itself a semantic or native map certificate. The individual new receiver analysis below decides the tested scope.'))
    original_pairs=[(j,inc) for j,inc in enumerate(A['incidences']) if inc['facet_id']==fid]
    assert original_pairs
    item=dict(facet_id=fid,index=i+1,parents=[inc['commitment_id'] for _,inc in original_pairs],
              new_receiver_hypothesis=row['new_receiver_hypothesis'],
              actual_new_pass_or_prospective_probe=row['actual_new_pass_or_prospective_probe'],
              substantive_new_mathematical_feedback=row['feedback_and_guard'],
              registered_missing_producer=dict(id=f't370-analytic-operand-{i+1:03d}',operand=row['registered_missing_operand'],
                  status='pending-actual-operand',next_actual_test=row['actual_new_pass_or_prospective_probe']),
              proof_component=row['proof_component'],
              authority='new advisory receiver-local analysis; component written proof and exact pilot are separately pinned',
              operative_original_binding_refs=[reference(AP,f'/incidences/{j}',inc) for j,inc in original_pairs],
              original_guards_and_provenance_unchanged=True,
              frozen_question_proposal_ref=reference(OUT/'questions-proposals-frozen-v1.json.gz',f'/queries/{POOL["queries"].index(q)}',q),
              fresh_source_hypothesis_passes=src,
              target_execution='actual named component receiver where instantiated; every unsupplied original/global target remains prospective',
              broad_parent_closed=False,automatic_promotions=0,native_ports=0)
    FACETS.append(item);MISSING.append(dict(facet_id=fid,parents=item['parents'],**item['registered_missing_producer']))

# These are parent-specific interpretations, not closures derived from a local pilot.
PARENT_NEW={
'object-variety-law-adapter':('B; ordinary-jets','Two presentations of inverse(y+y³) have identical retained values and different graph-volume laws; fixedprior compensation gives an actual normal state map, and y=w+w² retains critical lowerjet terms2,6.','Global ruledS weight5 transition, retained operation/prior interface, original native object/law map.'),
'gamma-relative-optimal-entropy':('A,F; finite deficit','Actual normal CP squares now connect fullG and original81 through M7, with exact fixed-fibre losses. New noncommuting faithful finite deficit input passes PSD/source guards; no scalar optimality follows.','Original generator/core BKM/entropy-production variational optimum and recovery/defect analysis on all normal modes.'),
'gamma-native-finite-ancilla':('A,F,C','Normal ancillary amplification is explicit for both actual CP pairs. Tail truncation gives state-specific finite-tracial entropy error; original81 clock intertwinement fails for the chosen seam image.','Native original marked channel/core evaluator, full M3×M3 receiver and nonnormal/typeIII extension if requested.'),
'rdic-normalized-diffuse-gamma':('A,F,B,E','Actual reference/normal-state diagrams exist, while literal clock squares fail. Graph forms have explicit bounds; contact probability needs moving addresses rather than a fixed normal limit.','Original normalized RDIC generator, state, E81, metric and domain adapter, with uniform operator-sector bounds.'),
'ricci-spectral-rdic-bridge':('E','Actual contact Ω_h is normalized on the full spectrum, loses fixed finite-label mass, and admits rescaled probability. Its normalized lowest-gap weight still has an exact derivative cusp.','Declared original RDIC observable/reference/address map and branch/domain controls away from or across the cusp.'),
'foxh-positive-heat-producer':('D','The true inverse-moment strip0<r<u/2 and finiteatom strip0<r<p_atom give new tail tests for positive-cut proposals. They do not construct a branch-safe all-u FoxH representation.','Actual positive-heat contour cut, continuation and outward tail/remainder evaluator with literal original branch.'),
'376-rdic-smooth-core':('interval-transport;B,C','The actual compact graph with positive state and closed endpoint flux has only zero conservative transport. Effective endpoint entropy control does not give integrated jump or PDE energy equality.','Original full weighted tensor/core, prescribed force, pressure, boundary/prism work and initialized higher-dimensional transport.'),
'gamma-stein-jump':('D; inverse-weight hostile','Two-tail Mellin comparison supplies one inverse-weight integrability operand. Exact Exp finiteatom test gives nonzero weighted mean -rΓ(1-r)/(1+s)^(2-r), so reweighting a zero Stein feature is invalid.','Original infinite-mean nonlocal generator/core, both independent shifted-leg Fubini bounds, endpoint certificate and native test dispatch.'),
'gamma-stein-charts':('D,B','Finiteatom totalshape and tailconstant survive atom fusion/permutation, but the observer fails at r>=p_atom. Equal value charts can also carry different graph laws.','Complete measure/chart loss-fibre map, intrinsic inverse-weight tests, Hessian/coercivity and native representative interface.'),
'semigroup-difference-regularity':('A,B','Each finite Schur frequency has sup_u uλe^-uλ=1/e, but finite-coordinate triangle bounds grow. Graph Psi form order does not imply exponential operator order.','Actual original L∞ weak-star sector/resolvent bounds and common derivative/difference test core with constants.'),
'object-jacobian-metric-gamma-rdic':('B','Presentation multiplicity changes full graph metric and normalized probability. Compensated fixedprior state transport is explicit, and the Neumann heat defect is nonzero.','Global original expression/graph metric/prior declaration and actual RDIC heat/domain/filler map.'),
'poly-affine-metric-distortion':('B;A,F','Graph identity gives quantified form distortion while preserving chosen base prior. Normal CP pairs are lossy nonmultiplicative state observers and do not retain integral affine-chain naturality.','Actual full marked affine-cover norm/metric map with all integral/deck data and original normal state/core diagram.'),
'metric-attachment-response':('B','Derivative/output attachments change g,J and probability; spectral comparison is bounded by exact min–max form constants. Value equality cannot erase attachment response.','Original addressed differential/metric attachment map, prior rule, closedness and sharp best-approximation witness.'),
'ricci-integral-period-heat-bridge':('E','The new h-dependent spectral lattice address and state normalizer distinguish real probability rescaling from integral period marking. Full contact multiplicities are retained in the crossover law.','Original integral cycle/period map, full product native heat/domain/trace and uniform convergence bridge.'),
'gamma-diffuse-torus-subordination':('C;A','Actual fullG Gamma/Fejer channels support the new finite-tracial entropy-tail bound, uniform for u>=u0>0 with supplied effective e_K. No integrated jump-energy equality follows.','Actual original native state/channel binding and separate integrated jump-energy uniform-integrability certificate.'),
'ricci-normalized-spectral-trace-choice':('E','Actual normalized full contact spectral state has no fixed normal trace-norm limit. Changed multiscale observable has a base law and explicit critical Exp/Pareto/Uniform/sign central law.','Original fixed normal-state/RDIC expectation, address, trace and domain adapter; no-mass-loss hypotheses for any fixed carrier.'),
'cosine-metric-gamma-native-adapter':('A,F,B','A new actual normal CP correspondence exists toward original81, with exact reference squares and seam-clock failure. The cubic inverse presentation comparison is a changed chart with explicit prior and heat losses.','Literal cosine/arcsine inverse chart, original marked expression/client, full metric and endpoint-domain/Gamma square.'),
}
PARENTS=[]
for p in A['parents']:
    cid=p['commitment_id'];comp,result,missing=PARENT_NEW[cid]
    PARENTS.append(dict(commitment_id=cid,original_full_parent_ref=reference(AP,f'/parents/{A["parents"].index(p)}',p),
        original_question=p['question'],literal_parent_completion_test=p['completion_test'],
        original_parent_remaining_operand=p.get('current_parent_remaining_operand'),
        new_parent_receiver_analysis=result,proof_components=comp,registered_missing_operand=missing,
        facet_pass_ids=[f['facet_id'] for f in FACETS if cid in f['parents']],
        disposition='pending-full-original-parent; scoped advisory advances',parent_closed=False,automatic_promotions=0))
pmap={p['commitment_id']:p for p in PARENTS};fmap={f['facet_id']:f for f in FACETS}
PAIRS=[]
for i,inc in enumerate(A['incidences']):
    f=fmap[inc['facet_id']];p=pmap[inc['commitment_id']]
    PAIRS.append(dict(index=i,facet_id=inc['facet_id'],commitment_id=inc['commitment_id'],
        full_original_incidence=inc,full_original_guards_retained=True,
        individual_facet_pass_ref=dict(facet_id=f['facet_id'],index=f['index']),
        new_receiver_hypothesis=f['new_receiver_hypothesis'],new_actual_or_prospective_test=f['actual_new_pass_or_prospective_probe'],
        individual_new_feedback=f['substantive_new_mathematical_feedback'],
        parent_receiver_interpretation=p['new_parent_receiver_analysis'],
        remaining_facet_producer=f['registered_missing_producer'],remaining_parent_operand=p['registered_missing_operand'],
        literal_parent_question=p['original_question'],literal_parent_completion_test=p['literal_parent_completion_test'],
        actual_original_pair_completion=False,disposition='pending-original-pair; tested scope separately stated',automatic_promotions=0))

ACTION_PASSES=[
('Ordinary nonlinear coordinate w→w+w², distinct from old square chart.', 'Read native weight5 order-three quotient proof and its dual convention; compute ordinary derivatives through3, critical locus-1/2, lower terms2,6.', 'Highest quotient excludes lowerjet terms; local chart off critical locus does not supply full ruledS cocycle or global law. New peer full metric transport is separately guarded.', 'Actual ruledS lower/top/full weight5 cocycle, gluing/prior and original object/EML/376 map.'),
('Faithful σ=diag(1/2,3/2,1,…), ρ=σ+(E01+E10)/4, C=3/2; σ-preserving Schur half-dephasing.', 'Read finite-defect/BKM comparison and corrected real-PSD KMS graph prerequisites. Check exactρ>0,Cσ-ρ>0 and noncommutator; numerically estimate entropy defect and source bound.', 'New finite input meets domination/reference conditions. Full induced Schur fixeddiag is nonprimitive; new CP compression does not preserve arbitrary nonscalarσ. The finite lower bound leaves optimum pending.', 'Original generator/core finite-defect differentiation; primitive base graph constants and full variational optimum.'),
('New M7 Schur corner and actual original81 CP pair, with scalar reference E7.', 'Read accessible-corner endpoint gates and full finite-QMS bounds; compute diagonal traceless versus offdiagonal mode action under RS and Schur heat.', 'Diagonal centered fixed modes and offdiagonal1/7 modes have different kernels. R(A) is an operator system rather than an algebra; a source full-matrix QMS theorem cannot be applied to it without its gate.', 'Full original M3×M3/angular/deck endpoint decomposition, accessible corners and common normal core.'),
('Actual finite Schur spectral slice plus graph Psi form-order receiver.', 'Read weak-star bounded analyticity angle/sector contour requirements; compute finite frequency uλe^-uλ maximum1/e and growing matrix triangle budget.', 'Scalar derivative bound and finite slice budget do not supply original L∞ sector/resolvent constants. State/expectation CP squares do not change that missing operand.', 'Uniform actual original weak-star resolvent/sector K and angle<π/2, native domain/norm interface.'),
('Actual contact normalized lowest-gap weight q_u(gap)/Z_h.', 'Read three-level spectral gap/simple branch/compact interior interval conditions. Differentiate actual crossing A/h=π²h+2π/h; use summable trace derivative majorant.', 'Raw derivative jump2π² survives normalization as -2π²uΨ′q/Z≠0. Source C1 separated-branch hypothesis fails at the actual cusp; an away-from-cusp adapter is prospective.', 'Actual native metric/period RDIC branch map with separation/domain/trace hypotheses.'),
('Actual compact inverse graph state μ and closed conservative B=v∂.', 'Read weighted transport/viscous cancellation, positive coefficient and transpose/boundary-work conditions; solve (μv)′=0 with zero endpoints.', 'v=0 is the exact interval obstruction. No changed velocity or force manufactured from a field substitutes for prescribed original forcing; min(viscosity,1) remains the source coefficient.', 'Original higher-dimensional full tensor/state/test core, prescribed force, all seam/boundary work and legitimate weak energy tests.'),
('Negative-Mellin integrability and actual independent finite Exp atom.', 'Read independent-leg/Fubini/finite-mean source hypotheses, then compute inverse-weighted Laplace Stein feature expectation exactly.', 'For0<r<1 it equals -rΓ(1-r)/(1+s)^(2-r), despite original zero mean. Original law has infinite mean; source finite-mean theorem is not imported there.', 'Original infinite-mean shifted nonlocal operator/core, independent two-leg Fubini and endpoint/test-domain bounds.'),
('Finiteatom fused/permuted Gamma chart with observer r and totalshape p_atom.', 'Read atom fusion/permutation nonidentifiability and local Hessian/first-coordinate gap conditions. Check p_atom,C_atom invariant, then reject r>=p_atom.', 'Compact chart proximity does not imply inverse-moment closeness; source smooth identifiability does not create uniform Hessian nonsingularity or a native law chart.', 'Intrinsic measure/chart loss fibres, original selected normalizer and actual test/Hessian/native maps.'),
('Moving contact Ω_h and real spectral address rescaling.', 'Read native three-dimensional geometric heat coefficient/rigidity premises; compare Z_h with geometric volume and retain h-dependent lattice address.', 'Z_h is a normalizer for Gamma spectral probability, not geometric a0 or integral period. Varying metrics/multiplicities and mass escape fail a compact isospectral application gate.', 'Original integral-period/metric/native heat map with actual trace/domain and uniform convergence.'),
('Finite-tracial density with supplied effective entropy-tail e_K, actual fullG Fejer cb modulus.', 'Read closed Dirichlet-form versus diffusion carré-du-champ energy equality hypotheses; derive alpha/beta truncation, mixture h2 and bounded entropy modulus.', 'Endpoint entropy has a new effective bound including zeros. Source diffusion square-root identity does not become a jump identity; integrated defect needs separate uniform integrability.', 'Actual original native normal channel and separate integrated jump-energy/core tail certificate.'),
('Actual full contact Ω_h and critical multiscale label probability.', 'Read Kähler/RCD common compact carrier/density/no-mass-loss and capacity/compact-resolvent requirements; evaluate every fixed finite spectral projector.', 'Fixed-label probability tends0. New disjoint rescaled law exists, including critical Exp/Pareto/Uniform/sign central component, but does not meet a fixed-carrier normal-state no-mass-loss gate.', 'Actual Kähler adapted density/Ricci/class completion and original normalized RDIC state/address/domain.'),
('New fullG and literal original81 compression/synthesis normal CP maps.', 'Read finite torus compression/synthesis positivity and shared scalar Lip-norm γ_R prerequisites; check49 expectation basis images,2401 trace words and91854 Fourier phases.', 'Normal signed state/E squares hold with exactRS loss. UnsignedP hostile, unequal fullG energies and original81 H1 seams reject the chosen clocks. No Lip-ball/order-isomorphism estimate or native map is inferred.', 'Original cosine/arcsine native chart, scalar Lip-ball constants and full state/E/Gamma endpoint-domain map.'),
]
ACTIONS=[]
for i,(original,new) in enumerate(zip(A['source_actions'],ACTION_PASSES)):
    act=original['literal_action']['full_root_retained_source_action']['action']
    refs=act.get('source_refs',[act['selected_source_candidate']] if 'selected_source_candidate' in act else [])
    sources=[]
    for ref in refs:
        source=resolve(ref)
        if 'record' in source and 'anchors' not in source:source=source['record']
        # Historical query envelopes retain the complete mechanism inside a hit.
        anchors=source.get('anchors',[])
        if not anchors and 'mechanism' in source:anchors=source['mechanism'].get('anchors',[])
        captures=[read_anchor(an,dict(source_action_index=i,parent=original['parent'],kind='individual-action-native-reread')) for an in anchors]
        sources.append(dict(original_candidate_reference=ref,complete_candidate=source,native_range_reads=captures))
    for an in act.get('source_anchors',[]):
        if isinstance(an,dict) and 'path' in an:read_anchor(an,dict(source_action_index=i,parent=original['parent'],kind='literal-action-anchor'))
    hyp,test,feedback,missing=new
    ACTIONS.append(dict(index=i,parent=original['parent'],full_original_action=original,
        original_action_fields_unchanged=True,new_receiver_hypothesis=hyp,new_source_and_construction_pass=test,
        new_receiver_feedback=feedback,remaining_actual_producer=missing,source_candidates_full=sources,
        source_pass_completed=True,actual_named_local_probe_completed=True,
        full_original_target_completed=False,status='pending-original-target-after-new-source-and-local-pass',
        automatic_promotions=0,new_native_ports=0))

PRIMARY=[
dict(paper='Petz1985 Quasi-entropies',url='https://math.bme.hu/~petz/pdf/26quasi.pdf',pdf=pin(OUT/'sources/petz1985-quasi-entropy-primary.pdf'),
     anchors=['printed788 Section2 relative-modular form','printed790 Section3 unswapped logarithmic entropy','printed791–792 Theorem4'],
     inspected_literal_render=pin(OUT/'sources/petz1985-page5-literal.png'),
     native_display_equations_transcribed='f(0)>=0; omega∘alpha<=omega0; phi∘alpha<=phi0; Sf^k(phi0,omega0)>=Sf^{alpha(k)}(phi,omega)',
     imported_foundation='f_e(t)=log(1+t/e) Th4 then constant cancellation and spectral convergence; no -tlogt operator-monotone substitution',
     exact_guards=['normal states mass1','Heisenberg normal UCP; density trace-adjoint separately specified','spectral first moment<=phi(1)','extended entropy/support infinity retained'],
     formally_verified=False),
dict(paper='Araki1977 Relative entropy II',url='https://ems.press/journals/prims/articles/2844',
     pdf=pin(ROOT/'campaign-code/theory369/analytic/coverage-addendum/sources/araki1977-relative-entropy-II-primary.pdf'),
     imported_foundations=['Theorem3.7(1) normal-state lower semicontinuity','Theorem3.8(1) joint convexity'],
     guard='Theorem3.8(2) only states specified restricted subalgebra classes; it is not the arbitrary normal CP DPI citation.',formally_verified=False),
]
sources_pin=write('source-readings-v1.json',dict(schema='Theory370AnalyticIndividualSourceReadings-v1',
    native_range_reads=SOURCE_READINGS,primary_foundations=PRIMARY,Source_instances=0,native_checker_calls=0,
    automatic_promotions=0,mirror_read_only=True,source_guard_retention=True))
facet_pin=write('individual129-feedback-v1.json.gz',dict(schema='Theory370AnalyticIndividual129Feedback-v1',
    assignment=pin(AP),facets=FACETS,counts=dict(facets=129,parents=17,operative_pairs=434),automatic_promotions=0),True)
pair_pin=write('all434-parent-facet-feedback-v1.json.gz',dict(schema='Theory370AnalyticAll434Bindings-v1',
    assignment=pin(AP),receiver_incidence_feedback=PAIRS,counts=dict(operative_pairs=434),automatic_promotions=0),True)
parent_pin=write('all17-parent-feedback-v1.json',dict(schema='Theory370Analytic17ParentFeedback-v1',parents=PARENTS,
    broad_parent_closures=0,automatic_promotions=0))
actions_pin=write('all12-source-action-feedback-v1.json',dict(schema='Theory370Analytic12SourceActionFeedback-v1',
    source_action_feedback=ACTIONS,all_original_source_fields_retained=True,automatic_promotions=0))
missing_pin=write('missing-producers-v1.json',dict(schema='Theory370AnalyticMissingProducerRegister-v1',
    individual_operands=MISSING,parent_operands=[dict(parent=p['commitment_id'],operand=p['registered_missing_operand'],
    literal_completion_test=p['literal_parent_completion_test']) for p in PARENTS],automatic_promotions=0))

CANDIDATE_DATA=[
('normal-fullG-rank7-cp-pair','A','Actual fullG normal UCP trace/state/E pair; induced Schur heat; RS=E7+offdiag/7.','Actual free generators and distinct central marks; normalized finite traces; scalarizes fullB, not multiplicative; ancillary density adjoints exact.'),
('normal-original81-rank7-and-composed-fullG-pair','F','Actual Borel original81 normal CP pair and fullG↔original81 composites, with Sidon and noncommuting Weyl images.','Literal361 matrix units, Fourier convention and Borel seam retained; fixedN lost; no original Gamma square.'),
('chosen-normal-cp-clock-obstructions','A,F','Rank6 equidistance obstruction for7 central marks inR3; literal original81 seam-eigenvector obstruction.','Specified CP pair/class only; no universal no-correspondence theorem; logarithmic domain not equated to H1.'),
('presentation-aware-graph-state-and-form-comparison','B','Different normalized graph laws, fixedprior compensated state isomorphism, exact Neumann heat defect and bounded Psi form/spectral comparison.','Real cubic inverse on[-2,2]; graph-output multiplicity explicit; Neumann common formdomain; no exponential operator order.'),
('effective-unbounded-finite-tracial-entropy-adapter','C','State-specific Gamma/Fejer entropy error from e_K, bounded modulus and h2(t), including zeros.','Actual finite faithful normalized trace and E-preserving normal approximants; supplied effective entropy-tail, u>=u0>0; no typeIII/integrated energy/native inference.'),
('physical-negative-Mellin-two-tail-adapter','D','Whole inverse-moment error from compact Psi certificate and genuine original/atom polynomial tails.','0<r<min(u/2,p_atom); actual sums independentGamma, positive scales; Gamma/constants certified for effectivity; no TV/continued pole/random port.'),
('contact-rescaled-normalized-spectral-probability','E','Actual Ω_h normal at finiteh, no fixed normal limit, changed base rescaling has q_u(4pi²|z|²)/A_u law.','Full spectrum/multiplicity, fixedell>0 andu>3; Hilbert-trace spectralstate differs from grouptrace/RDICstate.'),
('contact-critical-multiscale-product-law','E','At u=3+d/sqrt(h), central rescaled law is Exp×Pareto×Uniform×sign; explicit base/central mixture weight.','d>0, full2n multiplicity, h-dependent address and observable spaces; uniform actual clock remainder; no fixed normal limit or original law identification.'),
('normalized-gap-weight-cusp','E','Normalized lowest-gap probability retains a nonzero exact derivative jump.','Fixedu>3 compact positiveh interval for C1 Z; actualbranchcrossing; no global C1 source gate atcusp.'),
('closed-interval-conservative-transport-obstruction','Foundation','Positive state plus weighted skew and zero endpointflux force v=0 on the actual graph interval.','Smooth positive density, one-dimensional closed interval; higher-dimensional/periodic/open carriers remain possible.'),
('inverse-weighted-Stein-feature-hostile','F','A meanzero finiteExp Laplace Stein feature has nonzero inverse-weighted mean.','0<r<1,s>=0; actual finite-mean atom; weighted originalnonlocal operator must be recomputed; not infinite-mean original identification.'),
]
CANDIDATES=[dict(candidate_id='t370-analytic-'+cid,proof_section=sect,claim=claim,guards=guards,
    proof=pin(OUT/'receiver-proofs-v1.md'),exact_control=pin(OUT/'exact-controls-v1.json'),
    authority='advisory-written-receiver-local-proof; imported-primary-foundations explicitly pinned',
    root_independent_adjudication_required=True,formally_verified=False,automatic_promotions=0,native_ports=0,
    broad_parent_closed=False,first_origin_claim=False)for cid,sect,claim,guards in CANDIDATE_DATA]
LEADS=[dict(id=c['candidate_id']+'-successor',question=q,watched_producer=w,next_actual_test=t,status='persistent-pending-root-registration')for c,q,w,t in zip(CANDIDATES,[
 'Can a nonmultiplicative normal correspondence retain a noncommuting subalgebra of fullB rather than scalarize it?',
 'Can smoothing the actual81 Weyl images repair a domain while retaining normal unit/trace/E squares?',
 'Which guarded CP class can preserve the original clock without equal-energy central marks?',
 'Can an operation-level presentation/prior metric rule coexist with inverse/derivative/EML semantics?',
 'Can actual energy or selected-state data produce an effective e_K uniformly over a useful original class?',
 'Can tail-preserving atom schemes optimize whole inverse-moment error and selected normalization?',
 'Can rescaled spectral probability feed an addressed normal RDIC observable?',
 'What entropy/relative-information limit belongs to the critical product mixture?',
 'Can an away-from-cusp branch/state derivative adapter be glued with an exact junction residual?',
 'Which actual higher-dimensional or periodic state carrier supplies nontrivial initialized conservative transport?',
 'Can the actual infinite-mean shifted Stein operator act on an inverse-weighted test with both independent legs controlled?'],[
 'Original81 matrixunits and fullG fixed algebra','Smooth original81 angular formdomain','Literal originalΨ and fullG central tensor','Native operation/compiler metric annotations','State energy/tail or selection certificate','Certified compactΨ and positiveatom tails','Original state/E81/address map','Criticalcrossover fullmultiplicity producer','Actual gapbranches and C1 fullZ','Original prescribedforce and history carrier','Original jump core and inverse-moment certificate'],[
 'Build a normal CP pair preserving one specified noncommuting fixed corner and compute its product/recovery losses.',
 'Replace one seam unitary by a named smooth matrix kernel and recompute positivity/unit/trace/E and all required frequencies.',
 'Freeze a new class and evaluate actual generator action on each addressed coefficient before declaring intertwinement.',
 'Use new peer real-DAG compiler on a derivative/inverse/duplication fragment, retain branch/prior and compute graphmetric.',
 'Derive e_K from a specified energy/Orlicz bound and test escaping-spike hostile with the same constants.',
 'Choose totalshape>r, preservecompacterror, evaluate two tail terms and selected normalizer at the same cutoff.',
 'Define exact pushforward observable/reference and test E/state/domain squares on addressed finite projectors.',
 'Specify the changing algebra/probability reference, compute entropy tails in X,Y,V and reject fixed-normal-state substitution.',
 'Compute one-sided derivatives of normalized addressed gapweights and all branch sums at the crossing.',
 'Supply real nonzero weighteddivergencefree field with boundary/prescribedforce/initialized recorder and test exact energy balance.',
 'Apply the original nonlocal operator to the weightedtest, retain shifted weights, and certify both endpoint/Fubini integrals.'])]

PEER_AFTER=[]
geo=ROOT/'campaign-code/theory370/geometry/receiver-controls-proof-v1.md'
integ=ROOT/'campaign-code/theory370/integral-history/advisory-proof-v1.md'
for ids,inputpin,producer,feedback,test in [
 ([3,97,98,110],pin(geo),'Actual compatible changed theta-square metric h_p=|r0|²h_b and Chern A_p=A_b+r0^-1dr0; affine spinQ→MQ+P has2fixedchoices, preferredroot exchanged; ordinary y=w+w² lowerjet terms.',
  'Connection operand exists for the changed metric; fixedprior originalheat/state/RDIC remains unsupplied. Full spin data are retained rather than called absent. Own ordinaryjet control atcritical-1/2 independently retains2,6.',
  'Declare same original prior and generator before heat comparison; compute actual density normalization and full lower/top jet cocycle.'),
 ([5,8,21,27,35,39,57,68,93,103,125],pin(integ),'New operation compiler handles full arithmetic/exp/log/positivepower with S+1 and noLog0; actual1198 DAGnodes17targets.',
  'Compiler supplies a real presentation operand, allowing concrete derivative/inverse/duplication metrics; it supplies no operation-invariant metric or prior rule and no complex/log0 branch.',
  'Retain outputs and derivative nodes in the compiler graph; compute exact J and compensated fixedprior density before comparing heat.'),
 ([6,24,38,64,84,87,100,102,104],pin(integ),'New14 globally sharp rays on original324, full marked power/naturality compiler and physicalchain history remain separate.',
  'Sharp native metric bounds and integral action are useful genuine producers. CP1/7 normalization and graphform2/3…17/18 neither transport integral units nor supply prescribed-force energy coercivity.',
  'Construct actual marked norm/state/core map; compare all edgeweights and integralunits, then compute boundary/energy work.'),
]:
    for n in ids:
        f=FACETS[n-1];PEER_AFTER.append(dict(facet_id=f['facet_id'],facet_index=n,changed_input=inputpin,
           actual_changed_producer=producer,new_after_change_feedback=feedback,next_receiver_test=test,
           original_binding_refs=f['operative_original_binding_refs'],parent_closed=False,automatic_promotions=0))
for n in [2,4,14,17,23,25,28,64,72,85,86,95,99,101,108,109,111,116,119,120,123,126,128]:
    f=FACETS[n-1];PEER_AFTER.append(dict(facet_id=f['facet_id'],facet_index=n,
        changed_input=pin(OUT/'receiver-proofs-v1.md'),actual_changed_producer='§F actual original81 normal CP pair, literal Fourier inverse and exact seam-eigenvector obstruction',
        new_after_change_feedback='The actual original81 normal state/E operand is now supplied in this lossy CP class; original fixedN is scalarized, RS=E7+offdiag/7, and chosen signedGamma intertwinement fails by actualH1 seams. This refines the individual required original adapter rather than declaring all CP maps absent.',
        individual_remaining_operand=f['registered_missing_producer'],next_receiver_test='Test the original guarded target '+f['actual_new_pass_or_prospective_probe']+'; preserve fixedN/domain/recovery requirements beyond the new lossy state square.',
        original_binding_refs=f['operative_original_binding_refs'],parent_closed=False,automatic_promotions=0))
for n in [90,91,97,114,115]:
    f=FACETS[n-1];PEER_AFTER.append(dict(facet_id=f['facet_id'],facet_index=n,changed_input=pin(OUT/'receiver-proofs-v1.md'),
      actual_changed_producer='§E criticalcrossover central Exp/Pareto/Uniform/sign multiscale probability and normalizedgap cusp',
      new_after_change_feedback='An explicit changed rescaled probability exists, while fixed normal-state mass escapes. The h-dependent labels and full2n multiplicity are necessary, and normalization retains the gap derivative cusp.',
      next_receiver_test='Bind the original marked target '+f['registered_missing_producer']['operand']+' to the changed observable with explicit reference/address and domain.',
      original_binding_refs=f['operative_original_binding_refs'],parent_closed=False,automatic_promotions=0))
for n in [16,32,52,80,96,121]:
    f=FACETS[n-1];PEER_AFTER.append(dict(facet_id=f['facet_id'],facet_index=n,changed_input=pin(OUT/'receiver-proofs-v1.md'),
      actual_changed_producer='§F inverse-weighted finiteExp Stein feature exact nonzero expectation',
      new_after_change_feedback='Inverse-moment integrability does not preserve a previously zero Stein feature under multiplication. Apply the original operator to weightedtest again and keep both shifted independent legs.',
      next_receiver_test=f['actual_new_pass_or_prospective_probe'],original_binding_refs=f['operative_original_binding_refs'],
      parent_closed=False,automatic_promotions=0))
after_pin=write('after-change-watches-v1.json',dict(schema='Theory370AnalyticAfterChangeWatches-v1',watches=PEER_AFTER,
    actual_changed_guard_feedback=True,automatic_promotions=0))
leads_pin=write('persistent-new-leads-v1.json',dict(schema='Theory370AnalyticPersistentNewLeads-v1',new_leads=LEADS,
    discovery_during_probe_record='Criticalcrossover product law and inverse-weighted Stein hostile emerged during the frozen broad question probes; no retroactive before-freeze claim is made.',
    automatic_promotions=0))

CLIENTS=[
dict(client='discrete-Lie-group/marking/building',feedback='Normal CP state squares lose marked multiplicative/integral group data and supply no standing quotient/building hard gate.',deep_attack=False),
dict(client='categorical-Kaehler/Floer',feedback='Changed theta metric/Chern transport and graph state comparison supply no original brane, continuation or quilt count.',deep_attack=False),
dict(client='Hodge/cycle',feedback='Spectral probability and positive CP averaging supply no primitive integral cycle or regulator hard gate.',deep_attack=False),
dict(client='condensed/solid',feedback='Finite matrix/diffuse normal algebra comparison supplies no native profinite/solid realization or standing hard gate.',deep_attack=False),
]
client_pin=write('conditioned-four-client-receipts-v1.json',dict(schema='Theory370AnalyticConditionedClients-v1',
    blind_packet=pin(ROOT/'campaign-code/theory370/blind/advisory-v1.json'),conditioned_clients=CLIENTS,
    benchmark_native_success=False,automatic_promotions=0))

counts=dict(parents=len(PARENTS),facets=len(FACETS),operative_bindings=len(PAIRS),source_actions=len(ACTIONS),
    individual_missing_operands=len(MISSING),fresh_source_range_reads=len(SOURCE_READINGS),candidates=len(CANDIDATES),
    after_change_watches=len(PEER_AFTER),persistent_new_leads=len(LEADS))
assert counts['parents']==17 and counts['facets']==129 and counts['operative_bindings']==434 and counts['source_actions']==12
assert len({(p['facet_id'],p['commitment_id'])for p in PAIRS})==434
receipt=write('coverage-validation-v1.json',dict(schema='Theory370AnalyticCoverageValidation-v1',counts=counts,
    exact_assignment_order_preserved=True,full_original_incidence_objects_preserved=True,
    source_action_full_original_objects_preserved=True,individual_receiver_tests_present=all(f['actual_new_pass_or_prospective_probe'] for f in FACETS),
    each_individual_missing_operand_registered=all(f['registered_missing_producer']['operand'] for f in FACETS),
    literal_parent_completion_tests_preserved=all(p['literal_parent_completion_test']==A['parents'][i]['completion_test'] for i,p in enumerate(PARENTS)),
    source_range_sha_mismatches=[r for r in SOURCE_READINGS if not r['anchor_sha256_matches']],
    parent_closures=0,automatic_promotions=0,root_authoritative_closure_checker_not_run_by_lane=True))
packet=dict(schema='Theory370AnalyticAdvisory-v1',baseline_commit='5b2af526b365d28151e7edc3e0c809cad55ec84a',
    blind_packet=pin(ROOT/'campaign-code/theory370/blind/advisory-v1.json'),assignment=pin(AP),counts=counts,
    artifacts=[facet_pin,pair_pin,parent_pin,actions_pin,sources_pin,missing_pin,after_pin,leads_pin,client_pin,receipt,
               pin(OUT/'receiver-proofs-v1.md'),pin(OUT/'exact-controls-v1.json'),pin(OUT/'exact_controls_v1.py'),
               pin(OUT/'questions-proposals-frozen-v1.json.gz'),pin(OUT/'second-round-question-proposal-freeze-v1.json.gz')],
    candidates=CANDIDATES,primary_source_foundations=PRIMARY,
    scientific_outcome='New actual normal CP/state/E correspondences, exact clock losses, presentation-aware probability/form comparison, quantitative finite-tracial entropy tails, physical inverse moments, contact multiscale probability and independent hostile controls.',
    strongest_successor_frontier='Recover a noncommuting retained fixed corner or smooth original81 core in a normal CP class; supply original native state/E/Gamma maps and effective tail or energy producers before any entropy/RDIC response transport.',
    authority='advisory only; root alone performs independent adjudication and authoritative atlas/grammar/work changes',
    automatic_promotions=0,first_origin_claims=0,native_ports=0,benchmark_native_success=False,broader_parent_closures=0,
    source_instances=0,native_checker_calls=0,formal_proof_claims=0,
    recurrent_lanes=dict(blind_halo='root frozen fourclient packet before corpus',literature='fresh atlas+19117-source mechanism proposal pass, native source ranges and exact primary foundations',
        orthogonal_surprise='presentation state/form, closedgraph transport, contact multiscale product probability and inverseweighted Stein hostile',
        conditioned_halo='four compact guarded no-native-success receipts',trajectory='new exact hostile/partial traces exported; ranking/admission/training remains root-owned; no readiness gate inferred',
        selective_Lean='evaluated; analytic normality/unbounded forms require genuine foundations; no finite shadow mislabeled as kernelproof'),
    unresolved_scope='Every original broad parent remains pending; each facet and all434 operative incidences retain full guards/provenance and registered missing producers. Numerical estimates and source foundations are distinct from exact finite controls.')
write('advisory-v1.json',packet)
print(json.dumps(dict(counts=counts,source_sha_mismatches=len([r for r in SOURCE_READINGS if not r['anchor_sha256_matches']]),automatic_promotions=0)))

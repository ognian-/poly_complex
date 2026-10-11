"""Serialize reviewer decisions; never mutates authoritative campaign records."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent; ROOT=P.parents[2];A=ROOT/'campaign-code/theory381/analytic'
def pin(path):
    path=Path(path);path=path if path.is_absolute() else ROOT/path
    raw=path.read_bytes();return {'path':str(path.relative_to(ROOT)),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def write(name,value):
    (P/name).write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')

guards={
1:[
 'Common rate, positive rational shapes and supplied total; ideal independent fair-bit coupling only. The seed gives reproducibility, not certified randomness.',
 'Success-conditioned output is not exactly Dirichlet. A zero fallback requires an ambient nonnegative-domain observer; for a simplex-only observer use a fixed simplex fallback such as g e1.',
 'External runtime, arithmetic or hardware failures are excluded from the probability bound. Unequal-rate finite-prefix rejection and original forgotten history remain pending.'
],
2:[
 'Actual retained smooth branch and angular core, normalized trace and E81 reference; directed bound is a variational upper witness, not an optimum or whole-algebra lower bound.',
 'Ancillary noncommuting block requires epsilon squared less than 1/5; finite pinching calculation is not a complete ancilla optimization.',
 'Angular perturbation size exists by continuity but no optimal explicit epsilon is supplied; spectral bounds concern L2, not cb, weak-star or Lp endpoint estimates.'
],
3:[
 'Same original invariant metric and deck-equivariant geometric heat; amplification estimates use the regular matrix-field operator Lipschitz norm.',
 'Quotient seminorm retains its nonscalar angular-constant kernel. This is a relative CP approximation, not the source Dirac C1 or a compact metric on all states.',
 'Heat smoothing repairs domains while strictly losing exact return off the geometric kernel; it supplies no multiplicative, force, period or exact generator intertwiner.'
],
4:[
 'Canonical stationary nonnegative CIR/Wright-Fisher processes with A>1; individual simplex faces may be hit when component shapes are below one.',
 'Retain the actual radial path and additive random clock. One-time independence does not imply an averaged-clock Markov process.',
 'At A=2 the first form moment is finite but second spectral moment diverges; (C(2t)-2C(t)+C(0))/t^2 tends to infinity. No finite Var(S^-1) formula; A<=1 boundary choices remain open.'
],
5:[
 'Actual beta=1/2 marked contact family, full signed central multiplicity, and moving disjoint observation; all nonzero integer q rows remain.',
 'Keep Bstar_u until u approaches three. Central uniform label law is a pinned historical input, not a second new family.',
 'Varying ell=sqrt(h) is not the fixed-lattice Ricci flow, which has ell prime zero. No original81 state, normal fixed-label limit, or period map is inferred.'
],
6:[
 'Strictly positive damping and the actual original infinite-mean law. PSD is the same-sample L2 Gram statement; arbitrary entrywise choices from intervals need not be PSD.',
 'Source24681 undamped first-moment hypothesis fails; the receiver is proved by damped Laplace differentiation and explicit tails, not by importing that theorem.',
 'Absolute Mellin strip is 1-u/2<Re(z)<3/2 with both endpoints divergent; no Fox-H parameters, vertical-line contour estimate, two-sample discrepancy or native inverse-Mellin evaluator.'
],
7:[
 'Characteristic-zero ordinary derivatives on actual local charts; full f(t)=t^3+t+1 plus subtraction and one supplies cubic expressions and polarizations.',
 'The restricted 12xy-only coefficient obstruction is a hostile for that smaller interface, not an obstruction to the original full EML signature; do not carry the supplied cubic expression as still missing.',
 'Unscaled overlap multiplication, inverse 1/t, actual derivative registers and global operation gluing remain. Also require w+12t^2 nonzero on the supported G_m open.',
 'Local determinant/alternating-form preservation is not original metric, state or force preservation; source invariant completeness is not imported. Original initializer obstruction has integral-lane provenance.'
]}
families=json.loads((A/'actual-guard-probe-groups-v1.json').read_text())
familyrows=[]
for family in families:
    sections=[int(x.strip()) for x in family['proof_sections'].split(',')]
    g=[text for s in sections for text in guards[s]]
    familyrows.append({'family_id':family['probe_id'],'retained_residual':family['exact_remaining_operand'],'theorem_application_guards':g+['All inherited historical and Theory380 receiver qualifications remain binding; no broad parent or literal source action closes.'],'facet_indices':family['facet_indices'],'verdict':'bounded-application-accepted-with-retained-residual','independent_result':False,'automatic_promotions':0})
write('coverage-family-qualifications-v1.json',{'schema':'Theory381AnalyticCoverageReview-v1','families':familyrows,'family_count':44,'facet_count':258,'binding_count':953,'parent_count':17,'binding_count_not_independent_results':True,'original_broad_parents_pending':True,'automatic_promotions':0})
actions=json.loads((A/'actual-source-action-probes-v1.json').read_text())
write('source-action-review-v1.json',{'schema':'Theory381AnalyticLiteralSourceActionReview-v1','actions':[{'inventory_ordinal':a['inventory_ordinal'],'commitment_id':a['commitment_id'],'family_id':a['new_receiver_probe']['probe_id'],'verdict':'new-bounded-receiver-pass-accepted-literal-action-remains-pending','retained_residual':a['new_receiver_probe']['exact_remaining_operand'],'qualifications':next(r['theorem_application_guards'] for r in familyrows if r['family_id']==a['new_receiver_probe']['probe_id']),'source_theorem_automatically_imported':False,'automatic_promotions':0} for a in actions],'action_count':12,'fresh_literal_excerpts_verified':25,'all_literal_actions_pending':True,'automatic_promotions':0})

old=json.loads((A/'callable-contracts-v1.json').read_text())['services']
contracts=[];registry=[]
for i,(s,stem,sections,mechanisms) in enumerate(zip(old,['rational_gamma_bridge','original_damped_stein'],[1,6],[['2609.27752 independent Gamma ratio; receiver reconstructed under common-rate and failure guards'],['2609.24681 damped Laplace/Stein mechanism; undamped first-moment theorem not imported']])):
    constructor=s['implementation'];s=dict(s)
    s['implementation']=pin(P/(stem+'_v2.py'))
    s['sealed_constructor']=constructor
    s['review_proof']=pin(P/'fullreview.md')
    s['review_checks']=pin(P/'service-checks-v1.json')
    s['literal_resource_guard']='100000 actual bytes; duplicate keys, JSON floats/nonfinite and oversized integers rejected in direct CLI; bounded upstream rational literal grammar'
    s['public_invocation']='./campaign-code/theory361/run-python.sh '+s['implementation']['path']+' --input '+s['positive_input']['path']
    contracts.append(s)
    registry.append({'id':s['service_id'],'name':s['service_id'],'implementation':s['implementation'],'environment':'sage','arguments':['--input','{input}'],'input_schema':s['input_schema'],'output_schema':s['output_schema'],'max_input_bytes':s['max_input_bytes'],'timeout_seconds':s['max_seconds'],'positive_example':s['positive_input'],'changed_example':s['changed_input'],'dependencies':[constructor,pin('campaign-code/theory380/review-analytic/gamma_fixed_bits_v2.py')],'evidence':[pin(P/'fullreview.md'),pin(P/'independent-checks-v1.json'),pin(P/'service-checks-v1.json')],'guards':guards[sections]+[s['literal_resource_guard']],'source_mechanisms':mechanisms,'native_source_port':False,'capability':'checked-instance','automatic_promotions':0,'root_adjudication_required':True})
write('callable-contracts-v2.json',{'status':'reviewed-v2-services-awaiting-root-admission','services':contracts,'native_ports':0,'automatic_promotions':0})
write('reviewed-service-contracts-v1.json',{'schema':'Theory381AnalyticReviewedServiceContracts-v1','services':registry,'root_adjudication_required':True,'automatic_promotions':0})

candidates=json.loads((A/'candidate-records-v1.json').read_text())
rows=[]
for i,c in enumerate(candidates,1):
    rows.append({'record_id':c['record_id'],'verdict':'accept-scoped-result-with-explicit-guards','review_authority':'independently-reconstructed-written-proof-and-exact-checks','guards':guards[i],'remaining_operands':[c['remaining_operand']],'source_scope':'selected pinned passages only; no whole-paper certification','broader_parent_closed':False,'formal_Lean_verified':False,'automatic_promotions':0})
write('review-v1.json',{'schema':'Theory381AnalyticIndependentReview-v1','status':'complete-recommend-seven-scoped-results-and-two-v2-services','reviewer':'fresh-skeptical-analytic','primary_seal':pin(A/'seal-v1.json'),'primary_files_changed':False,'candidates':rows,'service_admission':[{'service_id':r['id'],'verdict':'recommend-admit-reviewed-v2-separately-callable-only','implementation':r['implementation'],'input_schema':r['input_schema'],'output_schema':r['output_schema'],'native_ports':0,'automatic_promotions':0} for r in registry],'mathematical_blockers':[],'required_publication_qualifications':['Gamma zero fallback only for ambient-domain observers; for a fixed-total simplex observer use g e1.','CP comparison is relative to nonscalar kernel.','Canonical Wright-Fisher component boundaries retained; total A>1 only.','A=2 has infinite second spectral moment, with the explicit second-difference convention.','Original damped law does not meet source undamped first-moment hypothesis.','Full EML supplies the cubic expression; restricted macro obstruction cannot become a whole-signature obstruction.'],'coverage':json.loads((P/'independent-checks-v1.json').read_text())['coverage'],'evidence':[pin(P/f) for f in ['independent-checks-v1.json','service-checks-v1.json','coverage-family-qualifications-v1.json','source-action-review-v1.json','callable-contracts-v2.json','reviewed-service-contracts-v1.json','fullreview.md']],'recurrent_lanes':'Bounded fresh skeptical review of analytic author packet; campaign-wide recurring lanes remain root-owned.','root_adjudicated':False,'automatic_promotions':0})
write('seal-v1.json',{'schema':'Theory381AnalyticIndependentReviewSeal-v1','artifacts':[pin(p) for p in sorted(P.iterdir()) if p.is_file() and p.name!='seal-v1.json'],'root_adjudicated':False,'automatic_promotions':0})
print('Sealed fresh independent analytic review and normalized service contracts')

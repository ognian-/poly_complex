from pathlib import Path
import json,gzip,hashlib,datetime
P=Path(__file__).resolve().parent; ROOT=P.parents[2]; A=P.parent/'analytic'; R=P.parent/'root'
def pin(p):
    p=Path(p);b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)) if p.is_absolute() else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,x): (P/n).write_text(json.dumps(x,indent=2,ensure_ascii=False))
author=json.loads((A/'candidate-records-v1.json').read_text())
audit=json.loads((P/'input-byte-and-coverage-audit-v1.json').read_text())
proof=pin(P/'independent-reconstruction-v1.md')
controls=pin(P/'independent-controls-v1.json')
observer=pin(R/'analytic-proof-qualification-v1.md')
marks=pin(R/'retained-chart-mark-qualification-v1.md')
coverage=pin(P/'actual-binding-probes-v1.json.gz')
notes=[
 ('sound-scoped-proof',
  'Uniform midpoint and multiplier bounds, fixed-ell toral tail control, critical two-sector normalization, zeta logarithmic escape and copy weak limit independently reconstructed.',
  ['ell is fixed; u>3 at every finite stage; exactly u=3 has divergent trace.',
   'The TV statement compares declared binned label laws. Copy/n convergence is weak, and fixed finite-n projectors still lose mass.',
   'No fixed-Hilbert normal-state, original RDIC, period, Kahler/RCD or noncommutative heat map.']),
 ('sound-scoped-proof',
  'Positive tilt changes the full kernel; the bounded fractional feature and differentiate-first inversion prove characteristicness on all probability measures for fixed c>0 and 0<r<1.',
  ['Operator first; independently sampled shifted legs in randomized products.',
   'Finite truncations are not proved characteristic. r=1 and arbitrary infinite mixtures need separate integrability.',
   'No hard-selector characteristicness or native stochastic/RKHS port.']),
 ('sound-scoped-proof',
  'Renewal and compact Fubini give d_a=x-J_a/p. Exp(1) gives exact drift x-a and positive naive residual a E f.',
  ['0<a<b and positive continuous original density; actual selected normalizer.',
   'This is a corrected identity and PSD feature family, not a hard-selection uniqueness theorem.',
   'Density/flux evaluation, a-down-to-zero uniformity and native execution remain missing.']),
 ('sound-scoped-proof-with-effectivity-boundary',
  'Countable-support TV obstruction, dyadic rounded-table bound and terminating interval-CDF recursion reconstructed; 84 exact categorical perturbation controls pass.',
  ['TV is to Q_*P; TV to the continuous law is 1 for finite-string outputs.',
   'Cost is b fair bits plus m CDF-oracle calls. Termination is not an implemented sampler or practical polynomial bit bound.',
   'Tail-moment q must satisfy 0<q<1/2. Native random and outward CDF routines remain missing.']),
 ('sound-after-required-root-observer-qualification',
  'Common-low cancellation makes equation (4) finite for all 0<p<1 despite divergent marginal moments at p>=1/2; total Thorin mass separates the literal laws.',
  ['Attach root/analytic-proof-qualification-v1.md: ordinary expectation error is for bounded or both-marginal-integrable p-Holder observers.',
   'For unbounded x^p at p>=1/2, only the coupled increment can be integrable; subtracting infinite expectations is undefined.',
   'No continuous TV, entropy, Mellin continuation or useful outward numerical error bound is supplied.']),
 ('sound-scoped-proof',
  'Whole-Levy rate is finite and positive; cutoff UCP remainders prove the actual Markov factorization; same-reference entropy and the free-generator tangent give alpha_R<=alpha_opt<=2Psi(1).',
  ['Actual LF570 word marking, flat I4 torus metric and scalar E.',
   'The ancillary reference is the same actual input marginal.',
   'No optimal entropy/complete LSI/fixed-B/original E81 inference. Optional derivative characterization remains candidate-only.']),
 ('sound-bounded-obstruction',
  'A heat intertwiner injective on the whole changed system would inject 82 fixed independent projections into the original 81-dimensional fixed range.',
  ['Unamplified original system and whole-system injectivity are necessary hypotheses.',
   'Does not exclude enlarged ancillas, noninjective or state-specific maps, correspondences or restricted finite subsystems.',
   'Existing changed-system entropy equality is an input, not a missing original-system map.']),
 ('sound-after-required-full-mark-qualification',
  'Gamma/CP decomposition, common physical sum and deterministic coarsening reconstructed. The full B2 mark law additionally needs the root qualification.',
  ['Attach root/retained-chart-mark-qualification-v1.md: extra b mark is U/theta, auxiliary R is log-uniform, and ordered lists use proper exchangeable interleaving or explicit retained tags.',
   'A supplied old Gamma value still lacks an effective conditional forward bridge.',
   'Full metric and retained count/history change; no single fixed native variety or ring/heat inverse.'])]
verdicts=[]
for a,n in zip(author,notes):
    verdicts.append(dict(candidate_id=a['id'],verdict=n[0],independent_reconstruction=n[1],
                         required_qualifications=n[2],literal_author_guards=a['guards'],
                         source_candidate_pin=pin(A/'candidate-records-v1.json'),
                         evidence=[proof,controls]+([observer] if len(verdicts)==4 else [])+([marks] if len(verdicts)==7 else []),
                         recommendation='Eligible for manual root admission only in the stated scoped form.',
                         full_parent_closed=False,automatic_promotions=0))
ninth=json.loads((P/'ninth-scoped-candidate-v1.json').read_text())
verdicts.append(dict(candidate_id=ninth['id'],verdict='new-independent-scoped-construction-recommended',
                     independent_reconstruction=ninth['statement'],required_qualifications=ninth['guards'],
                     evidence=ninth['evidence'],recommendation='Publish a root-authored ninth scoped candidate; discharge only the same-L selected L2 graph-domain clause.',
                     parents=ninth['parents'],remaining_operand=ninth['remaining_operand'],
                     full_parent_closed=False,automatic_promotions=0))

resolved=[
 dict(issue_id='analytic-observer-infinity-subtraction',original_defect='Unqualified p-Holder expectation discrepancy includes x^p with both marginal expectations infinite.',resolution='Required append-only root qualification restricts ordinary discrepancies and distinguishes coupled increment expectation.',evidence=[observer],status='resolved-for-qualified-publication'),
 dict(issue_id='analytic-retained-reference-full-marks',original_defect='Scalar coupling alone does not specify the full old/extra Thorin marks and ordered B2 list.',resolution='Independent b~U/theta marks and correct marked-Poisson interleaving are now explicit.',evidence=[marks],status='resolved-for-qualified-publication'),
 dict(issue_id='analytic-prospective-coverage-not-execution',original_defect='All 258 author facet rows and 953 binding rows explicitly describe unexecuted prospective tests; substantive_attempt_refs did not establish substantive coverage.',resolution='Independent 44-family actual guard-probe supplement covers each of the 258 facets and all 953 full literal bindings. Root inspected and accepted it as bounded current-producer/premise comparison, including exact missing-input dispatches.',evidence=[coverage,pin(P/'actual-coverage-summary-v1.json'),pin(P/'actual-guard-probe-groups-v1.json')],status='resolved-conditional-on-mandatory-publication-binding',mandatory_publication_binding=coverage,author_plans_remain_historical=True)
]

local=[
 dict(facet_id='t376-analytic-fractional-characteristic-Stein-RKHS-remaining-original-receiver',discharged_clause='Exponentially selected fractional identity and characteristic family at each fixed c>0,0<r<1.',remaining='Arbitrary/hard selectors, infinite-mixture envelopes, numerical and native execution.'),
 dict(facet_id='t376-analytic-cusp-exact-Gamma-Poisson-physical-law-remaining-original-receiver',discharged_clause='Literal original/changed equality is refuted; fractional coupling and rounded finite-bit contract are supplied.',remaining='Continuous TV/density/score, FoxH identification, practical outward cost and native ports.'),
 dict(facet_id='t376-analytic-contact-conditioned-full-label-TV-remaining-original-receiver',discharged_clause='Uniform near-critical full-multiplicity trace, legitimate label TV and two-sector central-mass crossover.',remaining='Exactly critical trace is divergent; fixed-Hilbert/noncommutative/native/period maps absent.'),
 dict(facet_id='t376-retained-Gamma-Poisson-chart-metric-fibres-remaining-operand',discharged_clause='Full marked reference-change generative coupling and deterministic reverse coarsening, with the required root marking qualification.',remaining='Effective conditional forward bridge and actual native operation/history/integral maps.'),
 dict(facet_id='t368-Gamma-L2-allorder-difference-domain',discharged_clause='Every same-L selected L2 graph domain and explicit weighted norm comparison for m>=0.',remaining='Other norms, weak-star/L-infinity, cb/sector estimates and actual original metric/core/native comparison.')]

summary=json.loads((P/'actual-coverage-summary-v1.json').read_text())
out=dict(schema='Theory377IndependentAnalyticFinalAdvisory-v1',
         reviewer_role='fresh skeptical mathematical reviewer',input_author_seal=pin(A/'seal-v1.json'),
         draft_is_not_admission=pin(R/'mathematical-adjudication-draft-v1.md'),
         blocking_issues=[],resolved_issues=resolved,
         required_publication_conditions=[
             'Bind the exact actual-binding-probes-v1.json.gz pin as coverage evidence; author prospective rows alone remain insufficient.',
             'Attach both root analytic proof qualifications to all corresponding admitted candidates.',
             'Keep all 17 original parents pending and preserve every remaining original guard/context.',
             'Do not label these 44 shared probe families as 953 independent discoveries or training examples.',
             'Run the repository closure/commitment checker on the actual root publication and successor; this review has not claimed that checker pass.'
         ],per_candidate_verdicts=verdicts,local_clause_recommendations=local,
         proof_reconstruction=proof,exact_controls=controls,
         byte_and_literal_audit=pin(P/'input-byte-and-coverage-audit-v1.json'),
         source_pins=audit['primary_spans'],
         source_premise_review=dict(
             finite_first_moment='2609.24681v1:1007-1111 explicitly requires int||s||nu(ds)<infinity. The unselected original clock fails; positive exponential selection satisfies the needed finite mean. The proof uses damping where required.',
             analytic_semigroup='2609.22898v1:340-433 requires bounded weak-star operator-norm analyticity/sectorial resolvents. Scalar L2 graph inequalities do not establish it.',
             other_source_actions='Pinned source spans and literal action guards are retained. The supplement performs receiver-input compatibility tests and does not promote the external source theorems or certify their unreviewed dependencies.',
             source_theorems_auto_imported=0),
         coverage=summary,coverage_artifacts=[pin(P/n) for n in ['actual-guard-probe-groups-v1.json','actual-facet-probes-v1.json','actual-binding-probes-v1.json.gz','actual-parent-probes-v1.json','actual-source-action-probes-v1.json','completed-input-audit-v1.json']],
         recurrent_lane_note='This is the fresh independent review lane. Existing blind halo, corpus packet and trajectory evidence remain inputs; the review does not rerun them as a trust ritual. No hard benchmark gate is closed. The ninth graph-domain derivation is one additional mathematical trajectory family; duplicated coverage companions remain one family per shared derivation.',
         native_execution_added=False,formal_kernel_proof_claimed=False,
         root_adjudication_required=True,authoritative_atlas_mutations=0,commits_created=0,automatic_promotions=0)
dump('final-advisory-v1.json',out)
files=[pin(p) for p in sorted(P.iterdir()) if p.is_file() and p.name!='seal-v1.json']
dump('seal-v1.json',dict(schema='Theory377IndependentAnalyticReviewSeal-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=files,
                        advisorypins=[pin(P/'final-advisory-v1.json'),pin(A/'advisory-v1.json'),pin(A/'candidate-records-v1.json'),pin(A/'seal-v1.json'),observer,marks],
                        blocking_issues=[],required_publication_binding=coverage,
                        authoritative_atlas_mutations=0,commits_created=0,automatic_promotions=0))
print(json.dumps(dict(candidates=len(verdicts),blocking_issues=[],files=len(files),coverage_binding=coverage,advisory=pin(P/'final-advisory-v1.json'),seal=pin(P/'seal-v1.json'))))

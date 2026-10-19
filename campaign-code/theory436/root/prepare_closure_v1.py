"""Root's concrete Theory436 closure plan; does not install ledger events."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3]
def pin(p):
    b=(ROOT/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):
    q=ROOT/p; raw=json.dumps(x,indent=2,ensure_ascii=False)+'\n'
    assert not q.exists() or q.read_text()==raw
    q.write_text(raw)
prefix='campaign-code/theory436/'
P=lambda p:pin(prefix+p)
opening=json.loads((ROOT/prefix/'continuity/execution-scope-v1.json').read_bytes())
backlog=json.loads((ROOT/'theory436-discovery-backlog-v1.json').read_bytes())
backlog['active'][0]['pending'][-1]='Further external/editorial paper review and user satisfaction; independent campaign draft review passed'
(ROOT/'theory436-discovery-backlog-v1.json').write_text(json.dumps(backlog,indent=2,ensure_ascii=False)+'\n')
common=dict(atlas_publication=[pin('theory436-scoped-math-publication-v1.json')],root_adjudication=[P('root/mathematical-admission-v1.json'),P('review-math/review-manifest-v1.json')])
def attempt(result,next_action,evidence,ids,triggers,search,source):
    return dict(outcome='partial',result=result,next_action=next_action,evidence=[P(p) for p in evidence],atlas_disposition=dict(status='published',record_ids=ids),revisit_triggers=triggers,prospective_search=[P('root/search/'+search+'-v1.json')],source_mechanisms=[P(p) for p in source],**common)
attempts={
'paper-detour-octic-orbit-lattice-marking':attempt(
'Proved the actual primitive diagonal orbit lattice has rank eight and Gram1024I8, and is saturated relative to the actual rank36 Aoki residual orbit lattice. Derived a global Segre-scroll origin and exact linkage certificate. Identified the separately permuted and projected surface with4A in the original24 marking. Produced a self-contained octic draft with independent mathematical/source review and rendering correction. Ambient H4 saturation and broad novelty remain open.',
'Compare the exact relative-lattice theorem with primary literature; compute ambient primitive saturation and Galois/descent data where feasible. Retain the unpermuted marking question and distinguish the calibrated4A receiver. Refine the reviewed manuscript with these results; user acceptance remains pending.',
['octic/orbit-and-marking-proof-v1.md','octic/source-and-origin-v1.md','octic/linkage-scroll-certificate-v1.json','octic/orbit-lattice-output-v1.json','paper/manuscript-v2.md','review-math/paper-review-v2.json'],
['t436-octic-full-diagonal-primitive-orbit','t436-octic-Aoki-relative-saturation','t436-octic-permuted-e-original24','t436-octic-scroll-origin-linkage-certificate'],
['ambient integral comparison or complementary cycles','Galois action and field descent','primary theorem matching the actual lattice','calibrated geometric intersection producer'], 'octic',['octic/source-execution-v1.json','octic/question-proposal-probe-feedback-v1.json']),
'paper-detour-k3-correspondence-projector':attempt(
'Constructed the actual symplectic cyclic-four quotient and identified its known quadratic-base-change model. On the nonisogenous locus, proved detT(Q)=9 and v3(detT(S))=2, excluding standard product-derived Fn models n=1..6. Rejected the nonsymplectic rational quotient shortcut. The remaining two-primary index, full integral T(S), nonproduct Kummer alternatives and CM fibres are not settled.',
'Apply the integral order-four quotient machinery of Piroddi2208.01962 to this action, fixed points and resolution to determine the two-primary index and full T(S); then compare actual nonproduct Kummer/order-four families. Treat CM fibres separately and check exact-carrier prior art.',
['k3/quotient-discriminator-v1.md','k3/validation-v1.json','k3/manifest-v1.json'],
['t436-k3-actual-cyclic-four-quotient','t436-k3-integral-product-discriminator'],
['integral quotient lattice maps','fixed-locus resolution computation','actual nonproduct abelian surface model','CM rank specialization'], 'k3',['k3/investigation-feedback-v1.json','k3/sources/manifest-v1.json']),
'paper-detour-curved-octic-effective-cycles':attempt(
'Proved the two actual cone ideals are linear sections in Chow, hence Xi=S_D-112h². Constructed equation-defined relative rational cycles Z,Z-prime spanning the actual native V1 Hodge plane, with Gram12288I2. The individual original24 coefficients remain a,b with a²+b²=128. Recorded a cross-line calibration through the independently marked4A and4B cycles.',
'Compute the oriented pairings (Z,4A)=128a and (Z,4B)=128b using actual residual surfaces and the resolved cylinder, checking properness and excess. Compare the potentially cheaper inherited complete-intersection representatives of A,B. Carry integral saturation, descent and broader inverse-construction exceptional corrections forward.',
['root/curved/marked-plane-derivation-v1.md','root/curved/projector-output-v2.json','root/successor-marking-route-v1.md'],
['t436-curved-actual-cones-are-linear-sections','t436-curved-explicit-cycle-basis-V1'],
['oriented geometric pairings with marked A,B','proper or excess intersection certificate','integral or field-descent comparison'], 'curved',['root/curved/prospective-v1.json','root/curved/investigation-feedback-v1.json'])}
plan=dict(schema='Theory436DetourClosureRootPlan-v1',adjudicated_by='root',approved=True,template_only=False,automatic_promotions=0,opening_scope=P('continuity/execution-scope-v1.json'),expected_manifest=opening['opening_prefix']['manifest'],successor_scope_id='theory437-paper-detour',new_questions=[],change=dict(reason='New actual geometric, integral and searchable producers refine all three existing paper commitments; watched full-frontier questions remain deferred without execution credit.',changes=dict(lines=['hodge','geometric-compiler','literature','search'],inputs=['t436-octic-permuted-e-original24','t436-curved-explicit-cycle-basis-V1','t436-k3-integral-product-discriminator'],commitment_ids=list(attempts)),evidence=[P('root/mathematical-admission-v1.json'),pin('theory436-scoped-math-publication-v1.json'),pin('theory436-discovery-backlog-v1.json')]),attempts=attempts,paper_to_execution=dict(actual_units=26,implementation_units=8,rationale='Conservative bounded substantive-work estimates: source adapters contribute3 octic,3 K3 and2 moving-projector implementation units;26 total includes mathematical research and necessary independent review. No writing, administration or reading-alone credit.',administration_and_writing_excluded=True,evidence=[P('root/effort-reconciliation-v1.json')]),four_client_halo=[P('blind-halo/advisory-v1.json'),P('root/conditioned-halo-v1.json')],fresh_source_readers=[P('root/source-context-v1.json')],skeptical_review=[P('review-math/review-manifest-v1.json'),P('review-math/paper-review-v2.json'),P('review-runtime/public-review-v1.json')],trajectory_evaluation=[P('root/trajectory-evaluation-v1.json')])
dump(prefix+'root/closure-plan-v1.json',plan)
print('Root closure plan written; three partial attempts, no new questions.')

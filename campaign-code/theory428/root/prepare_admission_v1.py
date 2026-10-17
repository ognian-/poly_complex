"""Root's explicit receiver-local decisions after reading both sealed reviews.

This is an authored decision record, not an inference or automatic promotion.
"""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=D.parent/'publication-engineering'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
reviews=[pin(D.parent/'review-root-geometry/review-v1.json'),pin(D.parent/'review-analytic-integral/advisory-review-v1.json')]
qual=json.load(open(D/'receiver-qualifications-draft-v2.json'));qual.update(schema='Theory428RootReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',note='Root-admitted exact scope qualifications after the two independent mathematical reviews; original sealed candidate bytes are retained.')
qual['decisions'].extend([
 dict(id='PPT-reset-corner-tangent',record_ids=['t428-analytic-npt'],tests=[9,45],decision='Full tracezero gradient is full within the declared1457-dimensional M27 direct-sum M27 reset-corner Hermitian tangent, not unrestricted M54. Actual simple-kernel PPT boundary fails stationarity; no global minimum asserted.'),
 dict(id='geometry-direct-service-boundary',record_ids=['t428-geometry-support','t428-geometry-octic'],tests=[],decision='Sealed direct geometry servicev1 lacked duplicate-key/nonfinite JSON rejection and dependency checks. Root append-only v2 adapter supplies those checks before/after construction;13 actual CLI calls pass,4 positive outputs equal sealed mathematics,9 hostile refusals, plus isolated dependency-corruption rejection. Originalv1 bytes and limited tests remain history; public registration requires the pinned v2 adapter.'),
 dict(id='root-review-depth',record_ids=[],tests=[],decision='Independent root/geometry reviewer reconstructed the three root mathematics records and strongest octic result, with explicit foundational premises. Analytic/integral reviewer inspected all17 records and independently reconstructed named finite operands. Other geometry breadth receives root full-proof/code inspection and original author exact checks, not a blanket independent reconstruction claim. No new formal kernel proof or literature-priority assertion.')])
put('receiver-qualifications-v1.json',qual)
a=json.load(open(P/'root-inputs-v1/normalization-admission-template.json'))
receivers={
'conductor-resolution':'Actual local conductor module B=Q[r,t] over A=Q[r,v,u,s], v=t^m,u=r*t,s=t^(m+1), characteristiczero; formal companion/Koszul deformations.',
 'theta':'Actual degree72 isogeny phi:G to F, divisor Gamma(-phi)-63V+8H on G x F and degree81 cover (x,y) to(9x,y-phi(x)).',
 'filtered-crystal':'Entire fixed-X normal-coefficient averaging families for actual unramified Q3 A5(N24) and J7(N12), with retained Frobenius/Verschiebung lifts and Hodge blocks.',
 'moment':'Actual six-dimensional Q(g) response L-infinity receiver with H0=K*E,H1=K*F and retained l1 throughl8; g nonzero.',
 'moment-homotopy':'Same actual Q(g) response receiver with its chain-degenerate degree-1 beta pairing and retained binary cyclic homotopy.',
 'cubic':'Actual exceptional b7=-1 eight-parameter cubic receiver at a=(1,2,3,1,-1/3+e,2,-1,-1), row-saturated quadratic family over its DVR.',
 'mixed':'All9472 actual degree5 second generators in128 blocks and all151552 degree6 multiples of the retained mixed-map receiver.',
 'support':'Actual K3 double cover V^2=t*z*(t^2-z^2)*(t^2-4*z^2)-u^6, literal174 catalogue,132 missing uniquely irreducible classes and originalNS18 marking.',
 'cm19':'Actual genus9 involution quotient of the CM19 curve and the real-cyclotomic deck-plus-inverse correspondence operator.',
 'cm15':'Actual full genus7 C15:y^2=x^15-1 Jacobian compared with the newly constructed octic CM-i elliptic quotient donor, at good reductions31 and151.',
 'cm11':'Actual C11 x C11 over k=F_(3^10), ordinary MilnorK2 subfield k(h), h=xP/xQ, and its finite tame valuations.',
 'conic':'Actual selected-place conic pairs54/72 and69/80 on the retained K3 receiver, with t/z=-i*sqrt2 and the original phase choices.',
 'prym':'Root actual positive-complex integral98 C49 homology, rational rank30 graph envelope and genuine degree18 quotient C49 to E0; shared producer only.',
 'octic':'Actual smooth complex two-parameter octic fourfold and rational36-dimensional marked span of64 central presentations; flat Hodge classes along entire base/branch germs.'}
for k,v in receivers.items():a['record_overrides']['t428-geometry-'+k]={'actual_receiver':v}
a['record_overrides']['t428-geometry-octic'].update(statement='Within the actual rational36-dimensional marked span, precisely10 flat classes remain Hodge along the whole smooth local two-parameter germ; all10 are algebraic by explicit elliptic/surface correspondences and exceptional resolution. On each precise k1/k2 curved germ, precisely12=constant10 plus inherited V_k rank2 remain Hodge. Ten additional tangent directions obstruct at cubic order. These are germwise spaces: all36 central classes are Hodge at Fermat, and isolated fibrewise jumps are not classified.',additional_consumer_test_ordinals=[79,88])
a['record_overrides']['t428-root-actual-geometric-map-composition']={'authority_class':'root-adjudicated-scoped-typed-execution-and-software-boundary'}
for ident in a['record_ids']:
 family=ident.replace('t428-','')
 if ident=='t428-geometry-prym':family='root-c49-polarized-algebraic-envelope'
 a['record_families'][ident]={'id':family,'kind':'software'if ident=='t428-root-actual-geometric-map-composition'else'mathematical'}
decisions=[]
for ident in a['record_ids']:
 authority='root-adjudicated-scoped-software'if ident=='t428-root-actual-geometric-map-composition'else'root-adjudicated-receiver-local-written-and-computational'
 decisions.append(dict(record_id=ident,decision='ADMIT-SCOPED-WITH-EXACT-GUARDS',authority=authority,full_parent_closed=False))
math=dict(schema='Theory428MathematicalAdjudication-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,decisions=decisions,independent_reviews=reviews,receiver_qualifications=pin(D/'receiver-qualifications-v1.json'),root_reasoning='Root read the complete root, analytic, integral-history and geometry derivations, actual source/application packets, relevant constructor code and both sealed independent reports. The strongest octic/C49/integral claims have independently reconstructed comparisons. Root additionally checked the theta vertical divisor cancellation, monic conductor deformation proof, categorical obstruction degree vanishing, CM donor/language exclusions and exact deck-reflection marking argument. Admit each literal receiver-local statement with all original interfaces and full parents pending. Germwise12 and distinct H1/H3 grades are mandatory. Mathematical acceptance does not register services or publish the atlas.',review_depth='Use exact bounded per-record review depth in the two packets. Other geometry breadth has root proof/code inspection, not whole-table independent reconstruction. Interval certificates, exact algebraic calculations and written general arguments retain their different roles.',novelty_boundary='Established theta, Tate, affine CW, residue, blowup, CM elliptic divisor, Koszul and source-paper mechanisms are applications on our actual receivers. The specific constructions and germwise classification are recorded Hodge-adjacent candidates for further literature comparison; no literature-priority or general Hodge claim is made.',counts=dict(scoped_records=35,canonical_family_clusters=34,mathematical_family_clusters=33,software_family_clusters=1),family_counting_boundary='Construction-topic accounting only, not an ontology or independent sample count. C49 envelope/push/typed graph share one statistical lineage; geometry-prym has zero duplicate credit. All paired same-receiver companion tests remain dependent evidence.',selective_formalization='Evaluated: exact geometric marking and analytic domains dominate current proof obligations. No new Lean or kernel-checked claim. Stable reusable kernels remain eligible in successors.',original_parent_closures=0,software_extension=pin(D/'runtime-independent-review-v1.json'))
put('mathematical-adjudication-v1.json',math)
a.update(root_adjudicated=True,adjudicated_by='root',receiver_qualifications=pin(D/'receiver-qualifications-v1.json'),mathematical_adjudication=pin(D/'mathematical-adjudication-v1.json'),independent_reviews=reviews)
a.pop('missing_current_fields',None)
a['root_reasoning']='The exact35 record IDs, explicit actual receiver descriptions and family groups are manually adopted after mathematical review. Old75 completed operands and879 qualifications remain prefix evidence. Octic whole-germ wording and completed422 precedence are mandatory. Shared C49 producer is not counted twice; all original parents stay pending.'
put('normalization-admission-v1.json',a)
print('Explicit root mathematics/guard/normalization admissions written; publication still separate.')

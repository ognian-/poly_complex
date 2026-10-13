"""Root's explicit current mathematical adjudications; historical packets stay sealed."""
from pathlib import Path
from hashlib import sha256
import json,argparse,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory397/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,z):
 b=z.encode()if isinstance(z,str)else(json.dumps(z,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists():assert q.read_bytes()==b,p
 else:q.write_bytes(b)
NOTES='''1|Work2 next multiplier wall and independent phase certificate|The actual next event is the all-multiplier wall at1679.849151291603, before the inactive primal hit at2725.4530937412246. All80 secondary gaps,162 primary exclusions and243-sector coverage are retained; a changed84-parameter input passes separately.
2|Signed original power maps and puncture parity|The topological selfmaps i P_m r are actual maps of U. Algebraic multiplication does not preserve U for absolute m>1: even m has81|m|^4 offending preimages, so m=±2 gives1296; odd m has81(|m|^4-1). The incorrect even subtraction remains historical.
3|Original signed boundaries in every cell degree|The signed addressed boundary identities and84 marked columns are exact. Their historical word realization and native higher naturality still require the original word producer.
4|Actual arithmetic Fox complex and equivariant Lie cup image|The literal22/31 presentation yields the stated integral homology and full Fox derivatives. Its mod5 cup/Bockstein image is the dual sl2 bracket, equivariant under all120 quotient elements and factoring through PSL2(F5). Full cellular action, nine complementary H2 directions and noncyclic two-primary transgression remain.
5|Integral higher syzygies and obstruction to ordinary cup realization|The degree8 kernel has rank95 with112 saturated relations among207 generators. Same-degree graded commutativity prevents a faithful ordinary integral cup realization of the full skew coefficient ring; noncommutative endomorphisms remain eligible.
6|Two native independent selectors and growing input|All2916 initialized states realize the exact product law in each original graph-pair fibre, with retained inverse. Arbitrarily many selectors require growing storage; this does not supply a physical stopping law.
7|Original residue forms and weighted minimal domain|The80 normalized residue and four torus classes have the stated maximal weighted realization for alpha>2; compact-core approximation requires alpha>=4, with logarithmic cutoffs at equality. The original finite Work2 mass matrix is a separate operand.
8|Exact native two-bit law and diffuse boundary|The two finite selectors are actual producers with independent4/9 laws. Exact diffuse primitives and the original physical clock remain distinct; the finite law is not promoted to them.
9|Local entropy minimum for full-entry phases|Phase the entire off-diagonal entry, including epsilon g and epsilon eta. This family has two exact diagonal-unitary gauges and one positive flux curvature, giving the qualified local minimum. Phasing only constant coefficients with the spatial profile fixed has one gauge and an unresolved extra curvature.
10|Infinite PF module and positive spatial returns|A single compatible finite-level unitary transports the actual infinite module and declared product cores. Positive hat returns preserve the actual conditional state with explicit two-sided bounds; they do not identify the original scalar generator or ordered source Lp realization.
11|Measurable lower excursion from retained diffuse state|The digit splitting and almost-sure Levy-Ciesielski construction realize the lower post-anchor law and Lamperti clock from external diffuse state. Pre-anchor history, upper Doob law and deterministic physical semiconjugacy remain separate.
12|Infinite matrix extension and corrected anisotropic heat|The full seam coefficients and declared anisotropic product domains extend compatibly. Use the review's corrected n4/5 heat tail enclosures, not the primary discarded add_error returns. No original scalar or Robin-gap adapter follows.
13|Four-scale certified Mellin family and two independent rejections|All2400 boxes are independently reconstructed from saved rational data; inverse Jacobians are reconstructible rather than literally all saved. Corrected original p1 contains the interval used in the certificates; corrected p2 and sixth residue exclude this constructed branch, not every positive mixture.
14|Thorin damping threshold with dependency guards|The strict checker distinguishes sharp p>1+3a/2 trace integrability from sufficient p>1+2a uniform derivative control. Distinct labels alone are not product-law evidence; runtime policy evaluation is separately completed.
15|Actual CM5 common-open cube|The three specified endomorphisms give all eight maps and the integral cube relation on the actual common open W5. Total maps on U5 cubed, the original monic ideal and characteristic-three marking are not inferred.
16|Negative-power cup homotopies with reversal terms|Weakly ordered reversed edge pairs, including diagonal pairs, repair the failed strict-order trial. The2430 identities and67288 marked nonzero triple coefficients are exact; a common higher diagonal remains necessary.
17|Original Gaussian H1 obstruction and changed CM5 donor|All rational Hodge maps from the original Gaussian H1 to every original J15 factor vanish. The changed J5 surface preserves marked topology and maps to the lower5 factor with rank4; it supplies no primitive15 map or original four-switch tensor.
18|Unsymmetric CM19 donor and bounded Frobenius obstruction|The literal new donor has no rational eigenline for its computed rank2 Frobenius polynomial at191. Extension powers and other characteristic-zero donors remain open; a single finite-field test does not exclude them.
19|Actual scroll cylinder remains in old span|The degree3 Plucker curve has the literal scroll as its incidence cylinder, so the amplification seed remains zero. Other marked surfaces outside V remain untested.
20|Changed Blaschke Jacobian and failed Hamiltonian hypothesis|The actual changed chart has Jacobian5/3 relative to z squared. Compact J5 is spin but its translation action is not Hamiltonian; the original Fourier normal data and moment-Floer adapter remain missing.
21|Rational bridge plumbing and conductor sign|The actual smoothing t=t1t2 yields cross coefficient2 and opposite Gm weights. The universal conductor determinant retains its S2 sign and Poincare contribution; the full compactified CH2 push still requires the actual stack and normal lines.
22|Integral local nearby-node attachments and relative punctures|Both local node stars now have integral maps and retained sheet homotopy. The256-puncture carrier is relatively X wedge175 spheres, but global branch gluing and strict integral filtered cup comparison remain.
23|Literal K3 symmetry and twelve algebraic directions|The order4 symplectic action gives rho>=18 and twelve rational algebraic directions in the rank16 sigma coinvariant. Literal Euler period integrals exist. Ordered integral divisors, gluing, branch-normalized period comparison and KS marking remain; the literal Picard rank is18 or20, not the source's19.
24|All-kernel obstruction on the fixed non-CM elliptic donor|Every homogeneous cap-trace component vanishes on the literal S times E0^512, by the simple transcendental Hodge structure and non-CM elliptic constituent mismatch. This is a fixed-donor exclusion, not a no-go for compatible KS donors.
25|Actual toric bundle and valued framing indices|The three-chart bundle has c1=0,c2=-1,h0=4. The determinant-one valued framing changes every retained lattice and has equal nontrivial indices; determinant one does not preserve the fixed lattices.
26|Kernel-retaining Ainf insertion|The actual separated common-denominator product topology gives inverse limit ker delta for the unweighted insertion and all E for the weighted3 insertion. The original cokernel and full derived/solid comparison remain unsupplied.
27|Derived zero Frobenius and unavailable Verschiebung functor|The actual e-Frobenius chain map is zero while H-minus-one remains nonzero. Verschiebung is not a unital ring map, so ordinary cotangent functoriality does not create its derived operator.
28|Full declared deck coherence and256-sheet energy scaling|All declared vertex stars and paired outer faces satisfy the exact coordinate transports and higher bar checks. Global D4 is a Haar L2 isometry with anisotropic energy rescaling, not an onto unitary or an original native observer.
29|Degree-two K3 quotient with retained marking debt|The explicit symplectic involution quotient has eight A1 points and K3 resolution. Its twelve algebraic coinvariant directions do not give an ordered integral Kummer configuration or full original period gluing.
30|Changed nonautonomous kick rejected by original force|The specified density-preserving kick has nonzero acceleration-force curl under the fixed original force. Only that candidate is rejected; other nonautonomous or higher-dimensional prescribed-force realizations remain eligible.
31|Polarized crystalline normal form remains a candidate|The declared integral3-adic normal form matches the literal de Rham reduction, Weil polynomial, cup and F,V identities. The geometric eigenbasis/unit cocycle is missing, so this is not yet the actual marked crystalline lift.
32|Full homogeneous cap-trace obstruction and donor change|The source's whole homogeneous degree range is covered by the fixed-donor Hodge obstruction. A compatible abelian donor and one simultaneous full18 object with the required Ext/support/tau remain necessary.
33|An actual obstructed K3 line deformation|The line has square-24 and nonzero Atiyah trace in an explicit K3 deformation direction. Its preserving tangent is a19-dimensional hyperplane. The completed B-Picard mixed family remains valid on its own receiver.
34|Infinite PF cores and single-filtration sector bound|The compatible PF module, expectation exhaustion and transported cores are supplied. Each sector bound uses one correctly nested filtration; noncommuting filtrations cannot be silently merged.
35|Finite rank-deficient entropy with no initial atom|The specified M9 pinching fills the needed blocks for positive time, giving floor(1-exp(-lambda t))/9. Fixed-dimension L1 continuity and positive-time differentiation remove an initial entropy atom; infinite amplification and nonfilling pinchings remain open.
36|A changed periodic shear with exact zero holonomy|The displayed density, force and stress yield a genuine periodic shear with zero force and velocity holonomy. Its changed force does not solve the original open-strip force problem.
37|Connected graded correspondence with explicit tree paths|Use the review's80 lexicographic cubical paths and three constant connectors for the83 tree edges. This preserves literal component inclusions and the split ranks1,4,6,84, with lower kernels168 and166; the whole tree cannot simultaneously be constant.
38|Actual RAAG to Heisenberg cells and arithmetic consumer|Two explicit words and two3-cells construct the declared nilmanifold from the path RAAG. The literal arithmetic cup/Bockstein receiver is separate; neither provides the missing original recorder attachment by dimensional agreement.
39|Residue core and nonabelian secondary-operation boundary|Original Green residue forms and the connected graded correspondence are actual inputs. Reverse nilmanifold Massey detectors do not become original triple products, and the Gaussian H1 obstruction persists on the original complex structure.
40|Growing native selectors with retained history|The finite-m encoder and actual inverse through16 selectors are supplied. Macro stuttering retains physical cuts; the infinite source, stopping law and prescribed-force observation square remain separate.
41|Changed four-observer global compactified optimum|The quartic supporting polynomial proves the unique two-atom boundary optimizer for this literal changed objective. Its atom at infinity prevents finite-valued attainment; it does not establish full original-law equality.
42|Prime-five81 sections and integral residue variance|Actual3-torsion over F_(5^8) gives81 sections and the saved Frobenius permutation. Cohomology residues are ker(sum Z_ell(-2)^81 to Z_ell(-2)); the quotient by the diagonal is the homology linking lattice, not canonically the same integral permutation module at ell=3.
43|Changed lower-factor projector and original rank guard|The actual J5-to-J15 projector has denominator3, is integral at5 and has H1 rank4. It cannot replace the original rank10 coefficient state; the compatible J11 product image remains a separate available input.
44|Precision-indexed real marker and inverse branch|The rational interval observer for actual x+x^x and20-step target3 bracket are valid in the declared branch and precision semantics. They do not create a new unchanged-language primitive or public native real-observer rule.
45|Finite coupled NPT improvements|Three exact finite steps improve the inherited witness for every lambda>=17/10 and retain positivity and actual partial-transpose negativity. No all-direction stationary point or global optimum is proved.
46|Complete marked negative-power comparison|All84 original cycles and their dual pairs participate in the signed triple homotopies. A full geometric/bar comparison needs the actual common diagonal; graded rank equality does not supply it.
47|Good two/three spread and special divisor obstruction|The explicit elliptic spread has the desired good special fibers, but generic NS rank3 versus special rank6 prevents all six special classes from extending as flat divisors. This does not transport the completed F2 index-one map to the original F3 receiver.
48|Complete V-squared necessary relations and cotangent guard|All90 projection pairs include n=2 modulo4 and give Smith2^27,4^6,8^2 per basis. These are necessary relations, not Witt initiality; zero e-Frobenius does not remove negative cotangent cohomology.
49|Native shared-numerator covariance and damping dependency|The actual two-selector receiver gives covariance1675/19683. Shared factors remain shared; the checker rejects unsupported independence rather than inferring a product law from labels.
50|Original unmultiplied Chow class has exact order two|Finite-field CH0/Albanese proves2Delta_v=0, and the corrected nonzero divisor detector proves exact order2. Theta alone gives4t on J11 and misses its2-part; use the stated extra divisor over F243.
51|Prime-five compatible factor with original state debt|The denominator3 projector preserves the declared5-torsion but its rank4 and complex structure do not identify the original rank10 state or connecting class. The original characteristic-three puncture collapse is not repaired.
52|Metric invariance, actual Work2 form and smooth adapter|Translation reduction of a scalar weighted Laplacian requires both metric and density invariance. The actual finite Work2 metric and rational85-mark SDR are now inputs, while a smooth marked metric realizing them and the correct closed domain remain open.
53|Full shuffle histories and separate higher attachments|Distinct schedules have different terminal histories even at common coarse endpoints. Contractible stuttering fibres do not kill physical time or attaching degree. The arithmetic and RAAG cells are concrete separate consumers of signed bar constructions.
54|Original central total via exact separator slices|The26-variable separator leaves blocks17,17,1. Two disjoint slices give a rigorous3018752 lower bound and two hostile slices vanish; the full61-variable total remains unresolved.
55|Original Work2 metric and weighted geometric periods|The next actual wall and changed84-phase certificate are complete inputs. The weighted residue core distinguishes alpha>2 from alpha>=4, so matching the original finite objective to smooth geometry requires an actual mass metric and domain map.
56|Actual concurrent graph Hodge section and forest excess|The specified unit-edge metric gives cycle Gram[[4,-1],[-1,4]], Cayley-Menger determinant-60 and critical group Z/15. Its rational Hodge section has denominator15; both integral forests retain nonzero rank2 energy excess. This metric is not an unprovided physical pullback.
57|All rational J11 translations with corrected detector|The entire F3 point-translate span is Z[C11] plus Z/67 plus(Z/2)^2. Theta gives4t and sees only the67-part; D=(1-zeta)^*Theta over F243 has detector(11I-(1-zeta)^dagger(1-zeta))t, invertible mod2, completing the classification.
58|Original seam support and changed Einstein extension|Exact declared deck/bar coherence and D4 closed-form rescaling are supplied. The separate4-dimensional solvable extension has Ric=-3/2 g and trace ad H=2, so it has no compact lattice; no original compact Ricci receiver is inferred.
59|Corrected anisotropic heat on the infinite matrix module|Corrected returned-ball tail bounds validate the n4/5 toral and central heat comparisons. PF entropy and Hilbert heat multiplicities remain different traces, and the original full scalar graded map is absent.
60|Rational85-mark retract with175 retained top classes|The explicit tensor SDR and changed square-zero cup/positive graded metric retain all85 marks and the175 extra classes. The new cup does not descend the old Serre diagonal; integral geometric linking-sphere comparison remains necessary.
61|Actual weighted Work2 Gram and minimum section|The cochain form diag(w^-2) has dual chain form diag(w squared). Its84-mark Gram and equality minimum are exact, with translation stabilizer27; the distinct Theory348 local metric has only identity. Box/sector optimality and smooth polarization are separate.
62|Infinite Haar conditioning and spatial observer growth|The labelled PF extension has exhaustion and retained noncommuting memory. Positive conditional-H returns add actual spatial information; no common original scalar state, physical clock and AF/PB generator is inferred.
63|Native itinerary law feeding a signed bar checker|Actual restriction and section between the788-by500 itinerary and its first2-by1 rectangle are cubical DGA maps. The initialized native law feeds arities2..4 with real positive-degree outputs. Input sampling differs from occupation, and concurrent cells are not primitive single-recorder physical cells.
64|Nonconstant log-periodic AF heat with corrected tails|Normal convergence and nonzero Fourier coefficients prove a nonconstant leading coefficient, while corrected interval tails certify changed phases. Hilbert trace is not PF probability or the original Gamma law.
65|Growing native prefixes and measurable external tail|The two selectors, inverse and growing storage are actual native inputs. Diffuse residual splitting supplies external independent blocks, not the original infinite post-stop native history or physical clock.
66|Finite-field Chow inverse and common NS25 image|Finite-field CH0/Albanese proves[J11[2]]=1024[0], giving the two-sided Chow inverse of[2] over Z[1/2] and Z5. Diagonal/addition maps compare the disjoint and product NS25 cup images with retained component choice. Inverting2 kills the order2 classes; no characteristic-zero CM15 map follows.
67|Actual matrix-valued H sections and source-core guard|Changed polynomial H sections retain the actual base PF factor and exact N9/27 bin errors. Smooth H1 and step-cylinder operator cores remain distinct, despite their common finite law.
68|New order53 translated cycle with genus-correct detector|The actual J13 point has order106 and its double produces exact order53. The genus6 theta detector is5t, not6t; the prime53 conclusion and product push survive. Rational Chow still kills the cycle.
69|Bounded even-degree curve classes and spread residual|Diagonal complete intersections and quadratic norms have even F3 divisor degree on the actual quotient. Arbitrary curves, mixed complete intersections, full NS40/isogeny equations and original CM15 comparison remain open.
70|Improved sufficient survival buffer|The exact cycle potential supplies floor c0 sqrt(P01 P10)^(n-1) and the strict31/20 bound. This improves sufficient form/norm-resolvent estimates, without a sharp necessity claim or equality of full generator domains.
71|Two certified producers for the same AF zeta sort|Expansion handles the declared compact continuation and removable integers-8..0; direct spectrum handles5/2<=Re<=4 with a rigorous tail. Changed overlaps agree. Real poles, nonpositive Gamma products and Hilbert-versus-PF traces retain their guards.
72|Prescribed conditional DPP has no chain partner|The actual conditioned graph kernel fails the constant-unit criterion and the gasket kernel fails cycle preservation, excluding any partner in the adjacent degree. A different two-axis average is coherent and positive but loses marks, integrality and cup; it is not that conditional DPP.
73|Literal mod-five cup bracket with quotient equivariance|On the original22/31 arithmetic complex, beta(a)=-b cup c,beta(b)=-2a cup b,beta(c)=2a cup c. All120 quotient elements act equivariantly on this three-dimensional image, with contravariant pullback convention and image PSL2(F5). Nine further H2 directions and the full cellular lift remain.
74|Faithful PF tail action and actual adapted-noise subspace|The all-odd-prime SL2 block action is faithful and preserves PF state and base modular bands, obstructing source amenability and failing interior filtration commutation. Separately, binary-diagonal conditional noise with a base matrix unit satisfies the exact source memory law with rho_bb/2^d scaling; arbitrary off-diagonal tails remain outside it.'''
notes={};titles={}
for line in NOTES.splitlines():
 n,t,s=line.split('|',2);titles[int(n)]=t;notes[int(n)]=s
assert set(notes)==set(range(1,75))
bridge=' The actual216-coordinate prime-five PF permutation lattice has a marked F5 quotient onto arithmetic H1 and its cup/Bockstein image via H-to2a,E-to-c,F-to-b. Its213-dimensional kernel restricts to23J5+J2+96J1; no equivariant section exists. This modular quotient is not a positive complex PF channel.'
for n in [4,73,74]:notes[n]+=bridge
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root-adjudicated',action='store_true');args=ap.parse_args();assert args.root_adjudicated
 paths={'analytic':'analytic/per-test-results-v1.json','geometry':'geometry/per-test-results-v1.json','integral-history':'integral-history/proposed-records-v1.json','root':'root/per-test-results-v1.json'}
 proofs={'analytic':['analytic/primary-proofs-v1.md'],'geometry':['geometry/geometry-derivations-v1.md'],'integral-history':['integral-history/derivations-v1.md'],'root':['root/current-root-derivations-v1.md','root/chow-comparison-upgrade-v1.md']}
 reviews={lane:D+('review-analytic'if lane=='analytic'else'review-geometry'if lane=='geometry'else'review-integral-root')+'/advisory-packet-v1.json'for lane in paths}
 for p in reviews.values():pin(p)
 aq={q['ordinal']:q for q in read(D+'review-analytic/advisory-packet-v1.json')['tests']}
 gq={q['ordinal']:q for q in read(D+'review-geometry/per-test-review-v1.json')['records']}
 iq={q['ordinal']:q for q in read(D+'review-integral-root/advisory-packet-v1.json')['tests']}
 corrections=read(D+'admission-review/draft-corrections-v1.json')['changes']
 qualifications=read(D+'review-integral-root/qualification-register-v1.json')['qualifications']
 correction_map={}
 for change in corrections:correction_map.setdefault(change['ordinal'],[]).append(change)
 primary={};assignment={};refs={}
 for lane,p in paths.items():
  for t in read(H+'assignment-'+('root-cantor'if lane=='root'else lane)+'-v1.json')['tests']:assignment[t['ordinal']]=t
  for i,c in enumerate(read(D+p)['records']):
   n=c['ordinal'];assert n not in primary;primary[n]=(lane,c);refs[n]=dict(manifest=pin(D+p),json_pointer='/records/'+str(i),full_record_preserved=True)
 assert set(primary)==set(notes)
 text='# Theory397 root mathematical adjudication\n\nRoot has read all four current mathematical derivations, source applications and independent review qualifications. The decisions below admit scoped written mathematics and selectively reconstructed exact/interval evidence on their actual receivers. No global Lean proof, native composition, whole binding, broader parent or benchmark hard gate is inferred. Automatic promotions remain zero. Original predicates are preserved in historical references and current residuals. Completed producers are inputs, not reasserted as missing.\n\nCurrent evidence supersedes discarded RealBall error returns, the fixed-profile phase overclaim, genus-off-by-one theta detectors, the even-power puncture count, the constant connecting-tree assertion and cohomology/homology residue variance. Sealed primary evidence is never rewritten. The positive finite-field Chow inverse and quotient cup-image action are explicitly adopted with their narrower receiver scope.\n\n'+ '\n\n'.join(f'{n}. **{titles[n]}.** {notes[n]}'for n in range(1,75))+'\n'
 freeze(H+'mathematical-adjudication-v1.md',text)
 rows=[];decisions=[]
 for n in range(1,75):
  lane,original=primary[n];c=copy.deepcopy(original);t=assignment[n]
  for change in correction_map.get(n,[]):
   field=change['field'];assert c[field]==change['old_primary_value'],(n,field)
   c[field]=copy.deepcopy(change['proposed_current_value'])
  receiver=c.get('actual_changed_receiver',c.get('actual_receiver'));remaining=c['remaining_operand'];nxt=c['next_exact_test'];statement=c['statement']
  # Current guards come from current primary scope, never copied inherited controls.
  guards=copy.deepcopy(c.get('guards',[]));extra=[];depth='Independent written review and selective exact reconstruction at the depths stated in the pinned review; no full formal proof.'
  if n in aq:
   q=aq[n];depth=q['review_depth'];extra += q['mandatory_corrected_evidence'];guards.append('Current analytic qualifications: '+q['status'])
  if n in gq:
   q=gq[n];guards.append(q['remaining_guards']);depth=q['status']+': '+q['reviewed_conclusion'];extra += ['campaign-code/theory397/review-geometry/required-correction-v1.json','campaign-code/theory397/review-geometry/mathematical-review-v1.md']
  if lane in ['integral-history','root']:extra += [D+'review-integral-root/qualification-register-v1.json']
  if n in correction_map:extra += [D+'admission-review/draft-corrections-v1.json']
  if n in iq:
   depth=iq[n]['review_depth']+': '+iq[n]['reviewed_conclusion'];extra += [q['path']for q in iq[n]['evidence']]
  for q in qualifications:
   if n in q['affected_tests']:guards.append(q['correction']);extra.append(q['evidence']['path'])
  if n==9:
   statement=notes[n];remaining+=' The fixed-real-profile complex-constant family has one exact gauge and needs the extra second variation.'
   nxt+=' Separately compute the formerly gauge curvature with epsilon g and epsilon eta held real and fixed.'
   receiver+=' Full-entry phases multiply both constant and spatial corrections, as specified by independent review.'
  if n==13:statement+=' The original integral enclosures are the corrected review values; the whole-law rejections are restricted to the2400-cell constructed family.'
  if n in [12,35,59,64]:statement+=' Operative full-series interval evidence uses the additive returned-ball corrections.'
  if n in [50,57,68]:statement=notes[n]
  if n in [2,3]:extra += [D+'review-integral-root/original-power-parity-correction-v1.json'];guards.append(notes[2])
  if n in [37,39]:extra += [D+'review-integral-root/connected-y-basepoint-repair-v1.json'];guards.append(notes[37])
  if n==42:statement+=' '+notes[n]
  if n in [4,38,53,56,73]:
   extra += [D+'review-integral-root/quotient-cup-action-v1.json'];statement+=' The literal mod5 H1 and three-dimensional cup/Bockstein image now carry the verified quotient action; full cellular action and the other nine H2 directions remain.'
   remaining=remaining.replace('ActualSL2F5 action on the S-integer torsion module','Full22/31 cellular quotient action, the nine complementary H2 directions')
  if n==56:nxt=nxt.replace('compute quotientSL2F5 action on the actual31-word cup/Bockstein complex','extend the completed H1/cup-image quotientSL2F5 action to the full actual31-word complex')
  if n==73:
   statement=notes[n];guards=[notes[n],'Original arithmetic and physical recorder receivers remain distinct. Mod3 and integral torsion guards are retained.']
   nxt='Extend the completed quotient action on H1 and its cup/Bockstein image to the full22/31 cellular model and the nine free H2 directions, with integral3-primary and original building/recorder adapters separate.';remaining=nxt
  if n==66:extra += [D+'review-geometry/finitefield-chow-inverse-v1.json',D+'root/chow-comparison-upgrade-v1.md']
  if n in [4,73,74]:
   if bridge not in statement:statement+=bridge
   receiver+=' The F5 reduction of the literal216-coordinate prime-five PF diagonal permutation lattice is compared by the explicit trace pairing to arithmetic H1 and its cup/Bockstein image.'
   extra += [D+'root/sl2-pf-marked-adjudication-v1.md',D+'continuity-review/sl2-pf-modular-quotient-proof-v1.md',D+'continuity-review/sl2-pf-modular-quotient-v1.json',D+'review-integral-root/review-addendum-v2.json',D+'admission-review/independent-pf-quotient-v1.json']
   guards.append('The completed marked modular quotient kills the unit and is not a positive/CP channel of the complex PF algebra; no equivariant section exists on this exact F5 receiver.')
   debt=' Compute the full SL2(F5) extension class of the213-dimensional kernel beyond its completed C5 Jordan type, retaining the full cellular, other nine H2, integral, state and filtration guards.'
   remaining+=debt;nxt+=debt
  if n==14:guards=[g.replace('and equal-budget public policy evaluation belongs to root','and the completed candidate-policy evaluation is a runtime result')for g in guards]
  evidence=list(c.get('evidence',[]))+[pin(D+p)for p in proofs[lane]]+[pin(reviews[lane]),pin(H+'mathematical-adjudication-v1.md')]+[pin(p)for p in extra]
  if lane=='analytic':evidence.append(pin(D+'review-analytic/required-qualifications-v1.md'))
  unique=[]
  for e in evidence:
   z=pin(e['path']if isinstance(e,dict)else e)
   if z not in unique:unique.append(z)
  parents=c.get('parents')or t['missing_registered_producer']['registered_commitment_ids'];tr=copy.deepcopy(t.get('full_inherited_question_and_guards_ref',t.get('full_test_ref')))
  assert tr
  r=dict(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory397',id=c['id'],ordinal=n,title=titles[n],lane=lane,integration_lane=lane,actual_receiver=receiver,statement=statement,remaining_operand=remaining,next_exact_test=nxt,guards=list(dict.fromkeys(guards+[notes[n],remaining])),candidate_guards_preserved=copy.deepcopy(original.get('guards',[])),candidate_guards_are_historical=True,consumes_record_ids=list(dict.fromkeys(c.get('consumes_record_ids',[])+t['consumes_record_ids'])),parents=parents,test_ordinals=[n],source_action_ordinals=t['source_action_ordinals'],full_original_record_refs=[refs[n]],original_candidate=refs[n],full_inherited_test_ref=tr,current_receiver_ref=t.get('current_scoped_input_ref'),inherited_receiver_description=t['actual_receiver'],inherited_receiver_reference=tr,historical_inherited_hostile_controls=t.get('inherited_hostile_controls',[]),historical_controls_not_reasserted_as_current=True,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',reviewed_verdict=notes[n],independent_review_depth=depth,semantic_executable=False,native_composable=False,native_ports=0,native_input_inferred=False,full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',original_completion_tests_pending=True,callable_services={14:['t397-thorin-damping-threshold'],63:['t397-native-itinerary-signed-bar'],71:['t397-two-producer-af-zeta']}.get(n,[]),callable_service_admission='Separate reviewed runtime/root contract required',no_global_formal_proof_inferred=True,written_proof=pin(D+proofs[lane][0]),current_guard_adjudication=pin(H+'mathematical-adjudication-v1.md'),evidence=unique)
  assert receiver and parents and remaining;rows.append(r)
  decisions.append(dict(ordinal=n,decision='admit-scoped-with-guards',root_reason=notes[n],independent_review=pin(reviews[lane]),actual_receiver=receiver,statement=statement,remaining_operand=remaining,next_exact_test=nxt,guards=r['guards']))
 freeze(H+'selected-clause-decisions-v1.json',dict(schema='Theory397RootClauseDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=decisions,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md')))
 freeze(H+'selected-records-input-v1.json',dict(schema='Theory397RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,fresh_reviews=[pin(p)for p in sorted(set(reviews.values()))],root_decisions=pin(H+'selected-clause-decisions-v1.json')))
 print('Root selected74 reviewed scoped results;3 services require separate runtime admission.')
if __name__=='__main__':main()

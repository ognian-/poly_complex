"""Explicit manual partition of the557 read facet questions into interface tests.

The integer lists are reviewed catalogue addresses, not keyword classification.
The output tests applicability of actual425 donors and names the precise missing
source hypothesis. It does not claim independent experiments or parent closure.
"""
import json
import hashlib
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent


def seq(a,b): return list(range(a,b+1))
def pin(p):
    raw=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def main():
    catalogue=json.loads((OUT/'facet-catalogue-v1.json').read_text())['rows']
    families=[]
    def add(name,ids,donors,comparison,missing,next_test):
        families.append(dict(id=name,facet_numbers=ids,current_donor_ordinals=donors,actual_changed_producer_comparison=comparison,exact_missing_source_hypothesis=missing,next_receiver_test=next_test))

    add('prism-seams-full-tensor',[0,2,3,4,6,7,8,9,10],[6,7,20,36,59],
        'The new A=0,D=exp(r²/2) interval obstruction eliminates one candidate physical branch; cable Hplus tensor I has a real retained-domain memory term. Neither is a cell-addressed prism. The determinant-one shear control changes its pulled-back metric, so a volume certificate cannot fill this gap.',
        'Original addressed F_k,P_k with dP+Pd=F1-F0 at every wrap seam, plus original full metric, forcing and observation pullbacks on the same chart.',
        'Compute one original wrap-seam prism and its full tensor identity before extending over all1215cells. Do not return to the excluded Gaussian branch.')
    add('retained-history-admission-and-update',[1,5,11,14,19,40,41,42,43,46,47,48,49,50,51,52,53,54,56,60,61,62,64,68,89,92,318,325,326,334,431,453,454,487,488],[2,40,44,63,75,87],
        'The new GEM proof preserves its declared iid streams and gives written a.s. stopping, while the actual CLI remains capped. It does not change the original instruction transition system. xyyx/yxxy have equal class-two data and different third Magnus terms; C49 Heisenberg pairings therefore cannot certify faithful ordered-history decoding. An invertible ambient branch does not certify a nonempty constrained fibre.',
        'The original admitted initialized full-tail state, instruction/head/guard map, update square, retained choice or degree7 extension, and physical observer/clock. Finite-prefix compatibility is required independently of stopping in the changed iid process.',
        'Bind one concrete original initialized instruction pair to the retained history, check both admissions, update composition and the finer observer; preserve failed original source-state guards as precise blocked results.')
    add('EML-Fold-operation-language',[12,13,15,16,17,18,20,21,22,25,28,29,30,31,36,55,219,221,351,353,354,355,357,358,359,360,361,364,365,366],[8,11,13,14,40,44,49,64,87],
        'The new Gamma-selection construction uses a positive integral and differentiation of L^m. It is not automatically an AST term in the original finite algebraic/differential language. Equal order4 jets of x and x+x^5 cease to be equal after differentiation at the same order. The new typed service validates a fixed receiver, not an original operation-congruence theorem.',
        'A declared original DAG/operation signature including any integral or limit extension, branch/unit guards, argument sharing and costs, and either all-germ equality or precision-aware differentiation. Smooth flat germs require a different equality receiver from analytic Taylor germs.',
        'Lower one actual original expression containing a selected integral/inverse into the declared syntax or reject its missing primitive; test derivative, unit division and marked inverse congruence on exact hostile germs.')
    add('object-full-jet-density-metric',[24,26,27,32,33,34,122,123,124,137,138,139,140,141,217,218,220,368,374,480,484,500,501],[3,14,38,52,53,84,85],
        'Actual C49/Q8 cup data and the selected octic period multiplier retain their own marked receivers. They supply no original ruled-surface/object argument map. A determinant-one shear changes the full metric; lower jet/connection terms cannot be inferred from its top symbol. Selected period transport is not the coordinate-transition tensor.',
        'Original object/376 argument DAG and both overlap charts, all lower jet coefficients, density/prior and connection transformations, signed boundary comparison and analytic remainder where a real metric is claimed.',
        'Use one actual original overlap to compare the complete lower-jet/bracket transformation, density and signed boundary square, retaining presentation choices rather than replacing them by an invariant.')
    add('Fermat-SNC-compact-integral-marking',seq(95,111)+[114,115,116,117,118,119,160,161,162,163,164,228,230,283,284,285,286,288,289,292,295,296,297,515],[2,3,16,23,38,46,53,60,77,79,83,89],
        'The new C49 coordinates are actual98-dimensional homology data, but are not the historical Fermat84/95, compactGL10/74 or K3/product134 basis. Localized octic monodromy only inverts2; it cannot repair an original prime3 index or boundary Tate shift. Pairing and dimension agreement are insufficient to identify marked cycle or Chow projectors.',
        'Literal proper maps/oriented chains between the named compact and affine carriers; full integral push/pull matrices, exceptional terms, SNC normal-circle/residue maps, coefficient fields, markings and any required Chow/rational-equivalence homotopies.',
        'Choose one original compact or residue basis vector and compute its actual chain/cycle image and period pairing through a named geometric map, preserving prime3 and2-primary saturation separately.')
    add('poly-power-cup-and-coefficient-variance',[23,65,66,67,70,71,75,76,77,78,129,130,131,135,136,260,265,266,287,290,339,340,341,342,345,346],[3,5,16,38,39,42,48,73,83],
        'The new signed22 filler acts in a specific finite PBW/Moore strand; Q8 lattice-torus maps and C49 pairings act on different complexes. A scalar degree or determinant does not determine the original eighty-boundary matrix. Even powers change the sign local system; finite-field Frobenius changes coefficients and is not a fixed integral cochain power map.',
        'Named original cell-address matrices in each degree and each coefficient/local-system object, chain and cup naturality, deck/whisker data, and original puncture preimages. Any DGA or geometric comparison must retain the full95 algebra, not only periods.',
        'Check one nontrivial original power map against the complete retained boundary/cup matrices, including an even-power coefficient change and one nonzero top class.')
    add('categorical-Floer-realization',[35,120,121,125,126,127,128,132,133,134,142],[20,33,86],
        'The new arity7 operation is proved over Q(g) for the declared Hom contraction. A rational operation does not produce branes, holomorphic disk/quilt counts, a Novikov completion or cyclic metric. Its denominators also do not give the integral or g=0 operation. Same-W puncture descent is a different geometric receiver.',
        'Actual named categorical response object, ambient compact/support data, spin/brane choices, bounding/common-potential hypotheses, disk/quilt and continuation maps, and the original physical normal-insertion adapter.',
        'Select one actual compact moment brane pair and formulate a single Floer product/continuation operation with all analytic and spin hypotheses; compare it to the retained algebraic arity7 operation only after the adapter is explicit.')
    add('same-nonzero-object-global-deformation',[143,144,145],[15,21,24,32,33,80,81,86],
        'The new same-W triple and Atiyah identities are on D(r),D(v),D(r+v). At r=v=0 all three functions vanish. Thus the cover still omits the conductor and cannot compute the global Ext/d2 map or its sixteen directions. A different compatible perfect object is not supplied by changing the local resolution of this one.',
        'An algebraic cover containing conductor and eight double points, exact restrictions and global Cech/Ext data for the same nonzero object, or a genuinely different full compatible object with its own nonzero class.',
        'Add one actual conductor chart and compute its overlap cocycle and obstruction direction; then distinguish restricted unobstructed directions from full semiregularity.')
    add('CM11-ordered-target-and-regulator',[146,147,148,149,172,173,174,175,186,478,479],[31,43,50,51,57,69],
        'Current CM11 detector/regulator probes and C11 semilinear torsion computations preserve source markings. A target Frobenius module, rational Chern expression or Clifford support count is not a proper codimension2 correspondence to the original target. A mod3-zero reduction of a mod9 Hom solution is not a zero Hom group.',
        'The requested actual target/KS tensor, ordered rational H1/cycle maps, regulator preimages or55 cochain homotopies, exact twist/field descent, and full integral Betti marking with correct codimension.',
        'Pick one ordered target tensor or one regulator preimage and compute its actual proper-cycle or cochain image; reject a graph of the wrong dimension or a source-only coefficient identity.')
    add('CM15-common-surface-and-Weil-input',seq(150,159)+seq(176,185)+seq(187,200)+[204,211,212],[17,68],
        'The new Picard-bundle GRR result is a rational cohomological Chern calculation in the divisor-generated span. It neither establishes indecomposability nor creates the exceptional twelve-direction CH2 classes. Target lattice/Schwartz/Weil input existence is distinct from a nonzero rational H1 image and ordered surface period; a current divisor calculation cannot select the missing local splitting phase.',
        'One actual common projective surface, verified local Weil phases/common stabilizer and finite inputs where requested, rational H1 maps with nonzero ordered period, then exceptional CH2 images including the index5 gluer and original markings.',
        'Test one exact local splitting ratio or one original same-surface H1 image; compute its exceptional projection rather than treating nonzero input vectors or theta-divisor classes as the target cycle.')
    add('CM7-Rees-proper-comparison',seq(165,171),[43,47,69],
        'The new actual J7 F,V at precision75 is a target crystalline computation. It is not a proper comparison among the60 CM7 models, a Rees valuation, or an exceptional-component composition formula. The marked AS3 source matrix and source-to-J7 coefficient also remain absent.',
        'Actual valuations and proper compactification maps between the named CM7 models, exceptional/excess corrections and integral nearby-cycle data; separately source AS3 operators, coefficient choice and polarized marking for any crystalline map.',
        'Compute one actual model-to-model exceptional component or one AS3 Frobenius column, then verify the relevant proper composition or semilinear square.')
    add('CM19-outside-census-proper-seed',[201,202,203,205,206,207,208,209,210,213,214,215,216],[18,68],
        'All232 height<=8 quadratic donors are now excluded in the bounded census. This changes the allowable donor search domain but supplies no genus9 realization, proper mixed CH2 seed or rational H1 map. A rational weight6 tensor or induced weight3 elliptic module is not itself an algebraic cycle, metric or brane.',
        'A genuinely outside-census donor or proper same-surface/cross-cycle, its actual H1/CH2 image with prescribed D projection, integral Betti and polarization/field comparison; any metric/spin map has separate named carriers.',
        'Choose a new degree/height or proper surface family, compute one actual marked mixed projection, and stop before promoting a rational tensor to a cycle.')
    add('inverse-equations-and-compatible-Hodge-transport',[63,223,224,225,226],[19,23,24,29,76,77,78,79,82,88],
        'The actual original Z obstruction uses its unselected component; a selected V1 witness is not enough. Theory296 relative existence survives. The132 support existence/irreducibility and fixed174/312 witnesses are completed, while uncubed conic identities, multiplicities, effective equations and marked transport remain distinct from interval resultants containing zero.',
        'A compatible full marked class, ideal containment/dimension/multiplicity checks, exact selected component/phases, inverse precision/degree criterion and retained factorization/Chow data on the same family.',
        'Test the full unselected first obstruction for an original compatible combination, or construct equations for one already established support with exact class and multiplicity; do not reopen proved relative existence.')
    add('integral-retained-splitting-and-descent',[227,231,232],[3,4,16,73,83,89],
        'The new Q8 retractions are integral choices on their rank8 lattice and C49 has an index2 saturation. These actual splittings do not annihilate a separate integral character-centering Z/2 cocycle or identify a harmonic-Laurent target. Inverting2 or passing to complex coefficients would erase the guarded obstruction.',
        'A coefficient-preserving original target map, actual cocycle/gauge coboundary computation and retained splitting fibre; both complementary projectors must remain explicit.',
        'Transport one original nonzero cocycle along a named integral map and test its coboundary equation before accepting a centered gauge.')
    add('higher-integral-chain-and-Postnikov',[233,234,235,236,237,242,249,250,251,252,253,255,257,261,262,264,267,268,269,270,271,272,273,378,379,380,531],[5,39,42,48,83,89],
        'The425 signed22 H3 section checks d4b=z in one1206/768-coordinate strand and proves lower homology vanishing there. It does not construct a uniform all-strand contraction, a source field-left to integral-right exterior resolution, or an original Z[Z4] Ext4/Whitehead comparison. C49 homology coordinates likewise do not emit cellular2-chain homotopies.',
        'The full named differentials, coefficient variance and module action, degree-compatible homotopies with degeneracies/endpoints, and actual original Laurent/bar/Koszul comparison; retain nonflat Tor terms and all native higher attaching maps.',
        'Build one original lower or higher chain map and verify dH+Hd literally, or compute the all81 cube-boundary Ext4 representative with its nontrivial deck module rather than only downstairs periods.')
    add('ordered-group-building-higher-maps',[238,239,240,241,243,244,245,246,247,248,254,256,258,259,468,473],[2,4,16,38,46,73,83,89],
        'The new C49 primitive pairing and Q8 lattice-torus maps supply actual lower-dimensional ordered/cup data, but neither gives original Work2 attaching words, principal5 nerve factorizations or arithmetic4-cell maps. The Magnus hostile preserves degree3 word information lost by class-two normal form. A lower group action does not certify PBW-module or Conduche factorization lifts.',
        'Exact original based words and source functor, subgroup indices/cocycles, all required factorization lifts/identity reflection, higher-cell attaching/classifying maps and the original coefficient-module action.',
        'Evaluate one original ordered relator or literal arithmetic4-cell through the proposed map, checking orientation, whiskers and the corresponding higher obstruction before using its cup detector.')
    add('genus2-rigidified-stack-descent',[274,275,276,277,278,279,280,281],[15,21,22,24,86],
        'The actual analytic Theta9 basis and chosen shifts are completed on their central line bundle; punctured same-W cocycles are also new. They do not supply the original genus2 six/unmarked or fifteen/marked localization pairings, global node/cusp sheaf-stack descent, genus10 map or full Picard/spin transport. Multiplication on a Jacobian does not become multiplication on the original punctured three-skeleton.',
        'Actual rigidified conductor restriction/gluing maps, algebraic section and multiplication coefficients, original6/15 closure-cycle pairings and target images, with full Picard/marking and spin data.',
        'Compute one original marked closure-cycle intersection or conductor restriction in the algebraic model, using the analytic basis as an input rather than requesting it again.')
    add('Rees-nearby-integral-family',[113,291,293,294,298,299,300,301,302],[19,76,77,78,79,82],
        'The new octic monodromy is primitive only over Z[1/2]. This is not a strict integral Rees map, a flat ideal limit or a logCY/Fano compactification with ample boundary. A limit of four-planes does not give the whole flat-limit ideal; localization can erase exactly the2-primary strictness defect the old facets retain.',
        'Actual finite-generation/flatness and irreducibility certificates, oriented proper/common-open and exceptional maps, integral central fibre and full nearby/weight/thickness maps before any original filtered comparison.',
        'Choose one named positive DVR arc or Rees ideal and test its integral strictness/flatness before localization, retaining any2-primary defect and original orientation.')
    add('physical-forcing-domain-and-adjoint',[79,80,81,82,84,87,88,93,481,486,499,530],[6,7,8,11,12,30,36,59,63,71],
        'The actual prescribed-force Gaussian branch A=0,D=exp(r²/2) is excluded on every positive interval; a compatible four-jet cannot be extended on this branch. Cable amplification preserves its declared selfadjoint domain but has strictly positive compressed memory. Neither result proves an unforced decay statement, a weighted PDE adjoint identity or all twelve initialized endpoints.',
        'A changed leading/general-time flow, actual original force/pressure and boundary/initial data, full weighted norm and moving adjoint-density evolution, then the initialized observation map on the same domain.',
        'Prolong the full compatibility equations on one genuinely different branch and evaluate its original adjoint moment/forcing before imposing the initialized endpoint constraints.')
    add('entropy-endpoints-versus-sharp-and-infinite-domain',[83,85,86,90,91,304,305,306,307,308,314,317,320,323,324,327,330,331,412,413,414,415,416,417,418,420,423,424,425,426,427,428,429,430,432,433,435,438,440,441,442,443,444,445,447,448,450,455,459,464],[9,10,30,34,35,45,52,62,65,70],
        'The new entropy theorem is on the actual81-head/UHF compatible semigroup, finite relative entropy and fixed finite ancilla. E_n must commute with the same semigroup and retain2^-n L_D. It supplies AC and canonical monotone-limit production; it does not identify an unbounded log trace, infinite-ancilla theorem, sharp LF570 LSI, full-metric reset constant or arbitrary different original-clock receiver. The NPT descent is an upper-bound witness after normalization, not an optimum.',
        'Same receiver/reference/expectation/generator squares for transfer; effective entropy-tail and energy bounds where quantitative output is requested; actual unbounded logarithmic domain or infinite amplification and sharp coercivity proof for the stronger claims.',
        'Take the specific original state/operator in the facet, check the finite-entropy/commuting-expectation hypotheses and omitted-tail term, then either apply the completed theorem or exhibit the exact missing domain/reference map. Test sharp constants separately.')
    add('normal-CP-state-core-and-memory',[282,312,313,315,316,319,321,322,328,329,332,333,335,336,337,348,419,421,422,434,436,437,439,446,449,451,452,456,457,458,460,472,517],[9,10,12,28,37,56,58,59,61,66,67,70,75],
        'The current positive ports have real Stinespring amplifications on original cable copies. Their exact quartic/sextic memory residual is positive. Thus PF/D² preservation or a CP head map does not supply a generator intertwiner or faithful compressed return. The separate boundary invariant measure is singular, and a state-preserving amenable F2 action is obstructed under the source hypothesis; these cannot be relabelled as a normal faithful original PF state.',
        'An actual normal bimodule/UCP pair with unit, state/reference and conditional expectation diagrams, original domain/core and clock intertwiners, and quantitative cb/metric approximation on the named full group/finite receiver.',
        'Test the proposed original state/core map on a retained bubble or noncommuting input and compute its memory/expectation defect; require normality on the original receiver before entropy transfer.')
    add('discrete-Lie-full-building-coefficients',[338,343,344,347],[4,25,28,58,66,67,73],
        'The new original P2(Q2) state obstruction uses the specified diagonal/shears; it is not the full rank3 building coefficient kernel. The separately suspended Z carrier changes the action. Q8 torus maps supply no SL3 flag-chain map, rank7 induced-coefficient comparison or finite-index cocycle.',
        'Actual ordered subgroup indices/cocycles, panel/overlap/opposition and flag-boundary maps with the original rank3 or induced coefficients, plus the normal original PF/state/clock comparison.',
        'Compute one original panel-overlap square and its coefficient action, checking a central scaling and sign-induction guard before any global building claim.')
    add('Gamma-whole-law-and-observer-domain',[369,370,371,372,373,375,377,382,383,384,385,389,391,392,393,394,395,396,397,398,409,465,466,467],[8,13,14,41,49,64],
        'The new positive real-shape selection identity is a written operator for a>0 and the nine separators have fixed declared parameters. The source noninteger entire claim fails at the exhibited pole. These facts do not prove whole Fox-H identity, all Mellin contour strips, a global81 observer map or an inverse-weighted Stein/RKHS domain. Compact Laplace control alone does not imply tail moments.',
        'The exact original or selected law and normalizer, parameter/branch/contour and inverse-weight integrability hypotheses, full characteristic observer or native stochastic map, with separate tail and density/score control.',
        'For one original parameter outside the nine separators, instantiate the positive operator or selected Stein test, verify both shifted/tail domains and compare the actual law rather than only compact transforms.')
    add('effective-whole-Mellin-FoxH-EML-service',[310,352,356,362,363,367,376,381,386,387,388,390,399,400,401,402,403,404,405,406,407,408,410,411],[8,13,14,41,49,64,87],
        'The new Gamma all-shape integral is not an implemented arbitrary-parameter quadrature service. The three425 public services cover C49, signed22 and selected octic transport. The GEM CLI keeps32/256/10000 caps. No new native integral/arctan/EML port or whole inverse-Mellin tail/score evaluator is implied.',
        'Literal requested parameter/error/cost input, outward-rounded both-tail and normalizer bounds, shared original DAG/stochastic primitives, and a native law/state attachment; an integral identity alone does not discharge the implementation predicate.',
        'Run one named original whole-Mellin request with both shifted legs and outward widths, or return an explicit unsupported parameter/primitive/cap result; never count the unrelated octic CLI as this service.')
    add('same-event-prior-geometric-law',[303,309,483,493,494,497,550],[13,14,41,49,56,72],
        'The new Gamma selector and positive M81 port preserve their own laws. The exact density-tilt hostile gives event probabilities1/2 versus5/12, so common event labels do not identify uniform Fermat pushforward with graph-volume tilt. A higher-rank tangent/metric map has not been emitted by a scalar sampler.',
        'Original Fermat cube map and actual Jacobian density/prior, the identical selected event with its normalized kernel, higher-rank tangent information and original poly/state/metric readout.',
        'Compute one original event under both declared priors and carry its exact conditional state and tangent tensor through a named map.')
    add('source46-exact-hypothesis-scope',[263],[5,15,17,18,20,21,26,43,77,79,83,87],
        'Current source executions are mathematical families: integral filling, actual F/V, rational arity, theta sections, localized monodromy and selected period service have distinct inputs. The source consumers themselves assign zero duplicate execution credit. A source theorem cannot be triggered merely by its citation being attached to a current record.',
        'For each original46 action, its exact source version, receiver and missing producer/hypothesis, then an actual adapter or a source-specific mismatch. The complete46 action list is not replaced by a new source watch identity.',
        'Apply the source-specific typed guard to its literal receiver; retain failed guards as blocked and count only the actual shared implementation family once.')
    add('typed-search-actions-and-verification-lifecycle',[349,350,510,545,546,547,548,549],[87],
        'Six frozen questions expose a real historical-document visibility failure and pin-checked repair; manual contracts recover scoped targets but do not train a model or generate a general construction AST. Endpoint hashing rejects persistent drift but cannot see restored A-B-A mutation or atomically capture external packages. Whole-family exclusion is measured with exact registry removals, not inferred from a label.',
        'Generic typed action/source interpreter and independent episodes, proof-equivalent reuse proof, permanent mutation history or atomic package snapshot where requested; preserve equal checker budgets, abstention and family holdouts.',
        'Use one fresh original receiver question before annotations and test exact malformed/guard/mutation cases; record the bounded miss or useful partial without automatic promotion.')
    add('contact-Ricci-curvature-spectral-state',[471,485,489,490,491,492,495,496,498,502,516,532,533,534,535,536,537,538,539,541,542,543,544],[9,35,52,59,62,65,70,84,85],
        'The new actual octic selected-form multiplier and81-head entropy theorem are not the old contact/Ricci full curvature or moving spectral receiver. In particular, octic k0 has constant total period despite changing Haar detail. Cable memory and boundary normality controls show why a spectral law or equal volume cannot stand in for a fixed normal state/domain map. No universal contact P3/P4 coefficient follows.',
        'The original full contact metric/connection and curvature contractions with source normalization, actual moving/rescaled spectral-state and expectation map, tightness/no-mass-loss and native period/core/RDIC comparison; retain criticalu3 and both sectors.',
        'Evaluate one required original curvature contraction or one moving spectral-state pushforward with actual normalization/domain, then check its native period/trace square; do not transfer the octic multiplier by analogy.')
    add('original-full-metric-variational-gap',[311,461,462,463,540],[9,45,52,59,84,85],
        'The new normalized NPT quotient decreases on its actual finite two-corner state. It is not a full-metric eigenvalue enclosure or lower spectral gap. The selected octic period quadrature also integrates a different operator and measure. A trial Rayleigh ceiling and a positive variance do not certify a matching lower bound.',
        'The original weighted Dirichlet form and full metric/domain, addressed trial/eigenfunction or variational enclosure with certified normalization and lower bound, and the actual entropy-state comparison.',
        'Compute a verified form residual or complementary lower eigenvalue bound on the named original metric, retaining quadrature error and nonflat coefficients.')
    add('Work2-original-phase-families',[112,469,470,482,503,504,505,506,507,508,509,511,512,519,520,521,555,556],[1,54,55],
        'The new202-release chamber has full85 equations and80 competing-sector lower bounds over its fixed one-parameter interval. That is a real exact result, but it does not vary the independent original84 phase coordinates, cover old unequal/mixed-star cones, or provide a generic complexity theorem. The next3/18 boundary is a different event.',
        'Exact original changed input/weights, full primal and global integer-sector dual/cut certificate on its complete parameter region, retained secondary optimizer and original marking; numerical solver optimality is not a certificate.',
        'In addition to the next3/18 event, test an original transverse rational mixed-star input from a retained cone and produce its full exact primal-dual witness or violated cut.')
    add('integral-period-choice-entropy',[57,58,59,69,72,73,74,513,514],[1,3,28,54,56,66,67],
        'The Work2 chamber optimizes one original weighted slice; normal-state entropy and Gamma selection optimize different objects. C49 or Q8 alternating pairings are not symmetric metric tensors. A positive map on one chosen orbit does not become an all-input period-preserving Markov map, and retaining a minimizer does not classify all minimizer orbits.',
        'The full original compact/puncture period profile, integral subgroup/divisibility and all optimizer orbit constraints, retained ties and actual positive law/readout map, with distinct state/reference and geometric energy.',
        'Choose one non-ray original period profile, enumerate/certify its admissible integral orbit and compare both tie-side laws before any universal minimum-entropy or selector claim.')
    add('finite-Nygaard-to-derived-solid',[222,518,522,523,524,525,526,527,528,529],[15,22,26,27,31,42,43,48,51,69],
        'The new PD structures are an explicit noncanonical family on a singular target ideal and the Witt root formulas do not prove V-injectivity. A5/J7 target F,V is not the missing AS3 source. None supplies an actual filtered prismatic comparison, derived homotopy, strict transition system or uniform solid tensor/limit bridge. Localization or ordinary cohomology can erase retained torsion/ghost data.',
        'Named original filtered complexes, source Frobenius/coefficients, strictness/support/perfection and semilinear maps at every finite level, coherent transition homotopies and uniform bounds for the specific inverse limit/solid tensor operation.',
        'Construct one non-split original filtered comparison and compute its finite minor/Smith/strictness defect, then identify the exact missing compatible next-level or derived homotopy before taking any limit.')
    add('prime-to-p-Milnor-versus-smooth-crystal',[551,552,553,554],[15,22,26,27,31,42,43,47,48,51],
        'The actual target crystalline F,V and singular Witt identities do not identify prime-to-p Milnor grading with de Rham degree or source AS3 operators. Inseparable Frobenius can kill differentials while multiplying prime-to-p symbols by degree-dependent units; a unit-Jacobian or numerical rank coincidence cannot repair that variance.',
        'An actual coefficient/graded ring or DGA map on the named field/carrier, all Steinberg/dlog/Cartier and residue compatibilities, original AS3 source operators and filtered markings where a crystalline comparison is requested.',
        'Evaluate one nonzero degree1 and degree2 symbol and its dlog/Frobenius images through the proposed map, explicitly checking degree, prime and imperfect-field hypotheses.')
    add('Hermitian-Chow-numerical-and-target',[474,475,476,477],[43,47,69],
        'The new actual J7 crystalline target and retained Hermitian lattice do not make the Chow-to-numerical kernel vanish or produce a characteristic-zero cubic329 class. Numerical saturation/parity and a Frobenius comparison are filters; they do not supply a proper geometric surface with the target marking.',
        'Actual proper cycle/correspondence, integral numerical/Chow comparison and any characteristic-zero specialization, with full23-plane pairing, h² characteristic guard, source field and marked target image.',
        'Evaluate one actual candidate surface against the full retained pairing and target class, or compute one explicit Chow-kernel/regulator obstruction before claiming generation.')
    add('geometric-Haar-retained-detail',[94],[35,52,65,70,84,85,87],
        'The current varying octic x² forms give an actual geometric adapter. k0 has constant total period, and the selected multiplier is not a full connection. The two-child hostile shows arbitrary boundary averaging need not commute and integral Haar coordinates have an index2 issue.',
        'A same-integral quantitative error/usefulness comparison at equal cost, and separately full de Rham connection/integral cycle transport for a Gauss-Manin or chain claim.',
        'Compare k1/k2 certified continuation with a direct method under equal verifier budget, retaining k0 and the exact branch/domain guards.')
    add('Kummer-collar-versus-compact-cycle',[37,38,39],[19,23,24,32,33,39,47,57],
        'Current conic/support and signed22 results do not change the original compact-to-affine boundary map. A compact class or integral module filler has no specified image in each of the five original section tori. In particular a conic interval resultant containing zero does not produce the collar normal trivialization or pair-intersection2-chain required to cancel a nonzero Kummer charge.',
        'Actual twelve puncture windings and five signed section-charge maps on the original cubic Kummer cover, all pair-intersection transports/bidisks/orientations and2-chain boundaries, preserving compact image and original SNC Z3/native84 comparison.',
        'Choose one original loop with nonzero individual Kummer charge and compute its complete five-torus boundary; test an explicit pair-intersection collar chain instead of substituting the finite signed22 filler.')
    add('Nielsen-contact-metric-and-integral-gauge',[44,45],[2,9,12,16,38,52,59,65,73,83,89],
        'The current primitive C49 pair retains its actual intersection and Heisenberg central value. It does not select the original contact connection or full Work2 metric. The integral determinant-one shear changes S^T S, and a half-integral gauge period is not made integral by preserving a central commutator. The new cable memory also precludes replacing generator dynamics by energy agreement.',
        'A named original forward/inverse groupoid map with all loop marks, full tensor and connection pullback, integral gauge periods, original state/domain/clock and initialized-history square.',
        'On one actual original Nielsen generator compute the full metric and connection pullbacks, then the ordered history and cable-domain maps; retain a failed gauge-period or memory identity as the exact obstruction.')
    add('cubic329-new-class-versus-bounded-plane-limit',[229],[19,23,24,32,33],
        'The425 cubic boundary four-plane calculation concerns a bounded chart and does not provide the full flat-limit ideal or a new marked class outside the inherited span. The current octic class obstruction is on another variety, and cannot serve as a cubic329 surface producer.',
        'An actual characteristic-zero cubic329 ideal/surface family with containment, dimension and full flatness where needed, followed by its marked target pairings and a nonzero projection outside the old span.',
        'Construct or reject one different literal cubic329 plane/surface family using the original cubic equation and complete target pairing; do not infer producer growth from a Grassmannian plane limit.')

    by={}
    for f in families:
        for n in f['facet_numbers']:
            if n in by: raise AssertionError(('duplicate',n,by[n],f['id']))
            by[n]=f['id']
    missing=sorted(set(range(557))-set(by))
    if missing:
        print(json.dumps(dict(missing=[catalogue[n] for n in missing]),ensure_ascii=False))
        return
    selected_path='campaign-code/theory425/root/selected-records-input-v2.json'
    selected=json.loads((ROOT/selected_path).read_text())['records']
    selected_index={r['ordinal']:i for i,r in enumerate(selected)}
    p=pin(selected_path)
    for f in families:
        f['current_donor_records']=[dict(manifest=p,json_pointer=f'/records/{selected_index[n]}',ordinal=n)for n in f['current_donor_ordinals']]
        f.update(analysis='Fresh explicit source-hypothesis/receiver applicability screen; no original construction or full closure inferred.',automatic_promotions=0,independent_execution_credit=0,source_execution_credit=0)
    family_index={f['id']:i for i,f in enumerate(families)}
    outpath='campaign-code/theory425/review-continuity-semantic/full-facet-interface-families-v1.json'
    (ROOT/outpath).write_text(json.dumps(dict(schema='Theory425ManualFacetInterfaceFamilies-v1',families=families,all557_catalogue_questions_read=True,assignment_method='Explicit reviewer-authored integer lists after reading every unique facet question; not lexical or automatic ontology inference.',automatic_promotions=0),indent=2)+'\n')
    fp=pin(outpath)
    rows=[]
    for r in catalogue:
        fid=by[r['facet_number']]
        rows.append(dict(**r,interface_family=fid,family_probe=dict(manifest=fp,json_pointer=f'/families/{family_index[fid]}'),classification='specific-changed-donor-hypothesis-screen',original_full_predicate_executed=False,original_full_predicate_closed=False,root_substantive_adjudication_required=True,independent_execution_credit=0,automatic_promotions=0))
    (OUT/'full557-facet-applicability-classification-v1.json').write_text(json.dumps(dict(schema='Theory425All557FacetApplicabilityClassification-v1',rows=rows,facets=len(rows),binding_occurrences=sum(len(r['current_array_indices'])for r in rows),family_probes=len(families),generic_unassigned_facets=0,semantic_coverage_is_not_original_predicate_execution=True,automatic_promotions=0),indent=2)+'\n')
    print(json.dumps(dict(facets=len(rows),occurrences=sum(len(r['current_array_indices'])for r in rows),families=len(families))))

if __name__=='__main__':main()

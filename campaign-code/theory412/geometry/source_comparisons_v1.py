from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory412/geometry')
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
S={
'0':'The actual selected degree6 surface has class3h^2-S, still in V. Its weak-del-Pezzo geometry and(-2)conic do not activate nonzero-complement cycle-span amplification.',
'1':'The actual selected non-CI component gives zero complement modulo V. Rational descent requires a different marked outside-span target, not this new surface geometry.',
'2':'The new cusp basis and smooth CM lattice do not alter the repaired genus-two double-cover multiplicities. The separate Kummer normalization explicitly resolves(1,2)/(2,2)branch crossings, but is not that original same-open semistable family.',
'9':'The new conjugate-grade images preserve the negative cotangent degree and Frobenius coefficient twist. The retained two-term fibre, original1215-cell chain map and integral CM11 connecting square are not supplied by these graded images.',
'10':'The same-W punctured transition is now a gauge coboundary, but this does not repair the separate prescribed-p KS Ext/tau cap-trace bound. Ordered contractions and the joint corrected-HKR object remain literal requirements.',
'11':'Unipotent local holonomy is executed on T5xS2 with integral Tor, but supplies neither the required ambient spin/retraction nor global disk/MC perturbation and all same-energy insertions. A killed H2 class is not a pi1 noninjectivity proof.',
'13':'Smooth CM integral Nygaard lattices and finite regular-base Cech arrows are new exact operands. They do not instantiate the original K_n differentials, Ainf residue map or completed tensor-limit cone; Bhat[3],Bhat/3 and completed H1 remain distinct.',
'35':'The new toric Rees valuations give an actual degree8 slice; original octic saturation gives distinct length2/4 charts. None supplies the inverse-direction log-CY support containment on a common original open.',
'36':'The actual cusp limit is the nontrivial Atiyah E2 with doubled-conductor derivative d_q-d_b. This first-jet calculation does not supply global rigidified compactified-Jacobian CH2 ranks15/6 or a separating-node theorem across a cusp.',
'37':'The actual Hermitian weighted traces now determine degree1323. This is stronger than a real Gram matrix, but not original NS/state saturation or the K3 residual3^12 marking; those receivers require their literal integral comparisons.',
'41':'The root conic family now extends in original a, while the octic retains its exact slice multiplicities. Neither turns a prime19 isogeny into a gauge identity or supplies the prescribed higher Gale target-cycle map.',
'42':'Actual CM15 primitive type is unbalanced and all balanced-A10 quotient determinant pushes vanish; CM19 finite sieves have unbounded survivors; CM11 weighted degree is1323. These concrete results preserve the different fields/types and do not identify one common four-map surface.',
'ozeki-2209.01811v2':'The source comparison is rational. New integral Nygaard valuations come from actual smooth CM idempotent eigensummands and Hodge type, with unit/original-basis debt retained; they cannot be inferred from a rational companion matrix.',
'ferrand-2003':'Actual node-to-cusp divided-difference coordinates produce the Atiyah extension, and doubled-conductor descent uses d_q-d_b. Full simultaneous rigidification and global pushout descent remain beyond this first jet.',
'stacks-0ECH':'The doubled-conductor equalizer is checked on beta=b+q with the correct derivative. Equalizer descent beyond first jets still needs the full sheaf gluing data on the actual family.',
'beauville-1986-chow-fourier':'All surjective balanced-A10 quotient pushes annihilate the pure determinant because a K-stable kernel direction is missing from it. Proper Fourier/correspondence operations on a mixed nonproduct carrier may differ; no arbitrary Chow vanishing is inferred.',
'steinberg-yale-notes-unitary-generation':'Actual CM15 type and universal kernel contraction obstruct this quotient-determinant route. Abstract unitary generation does not construct four rational H1 maps on a common geometric carrier.',
'conductor-extension-2609.12854-version-unresolved':'The unresolved source version remains unresolved. Actual cusp, same-W, cubic and conic computations have their own pinned proofs; none is promoted by the provisional conductor-source association.',
'catanese-dettweiler-2016-semipositivity':'The all-height congruence progression proves finite-sieve insufficiency for the actual CM19 donor family. It does not supply the required CM type, nonzero mixed support or global geometric monodromy argument.',
'huybrechts-K3-Picard-injectivity-Chow':'Root original-a character geometry supplies local flat Hodge conics and finite ample-marked NS monodromy. Picard/divisor injectivity does not prove arbitrary CH2 identities or substitute for CM detector maps.',
'bruin-flynn-testa-1401.0580-genus2-3torsion':'The root actual divisor identity q*T_i=f_i*(e-O) realizes the nine-point dual kernel. It is distinct from the full81 genus-two gluing and from CM11 degree1323 or an arbitrary finite-group isomorphism.',
'2609.18454v1':'Normal-cone/refined-Gysin mechanisms are executed on the actual degree8 toric slice and normalized Kummer resolution. Their exact multiplicities and zero exceptional CH1 push do not identify all original octic E labels or all55 detector terms.',
'WW0905.1370v2':'The exact unipotent local-system complex respects commuting torus holonomy and derived Tor. Quilted composition requires its actual transversality, compactness, brane and bubbling hypotheses; the local cotangent model does not establish them.',
'WW0708.2851v3':'Integral holonomy supplies a declared local coefficient complex, not a global generalized Lagrangian composition or the original physical six-insertion correspondence.',
'floer-1712.02252v3-intersection-complex':'Parallel transport becomes the actual five commuting unipotent matrices and their Koszul differential. Noncommuting controls fail, and eigenvalue1 does not mean a trivial local system; global Floer conditions remain.',
'BFmath9912245v1':'For actual W, the punctured full connection-change matrix is a gauge Cech coboundary, with eight closed extension jets. Source Atiyah trace still needs the global O_W object, global overlap/d2 and reduced obstruction; normalization alone is insufficient.',
'artebani-sarti-2008-order3-fixed-lattice':'The actual order12 automorphism is computed directly: its Phi3 summand has rank4 and its Hodge complement rank18. No source classification table or numerical rank alone is used to identify integral monodromy or all markings.',
'pham-explicit-cycles-2609.27301':'Root geometric kernel and original-a conic continuation preserve actual finite divisor data. A full rational/integral bridge from original Pham cycles to all geometric cycles still requires its marked matrix and higher comparison.',
'lipman-1969-rational-singularities':'The Kummer cover is explicitly normalized at the crossing types and resolved by A1 charts. The same-W punctured module is a different receiver; rational-singularity behavior does not replace its global Ext calculation.',
'schuett-shioda-2010-elliptic-surfaces':'Fixed conic/divisor functions and local original-a continuation are supplied. Global elliptic-fibration labels, sections, integral saturation and monodromy require their literal surface data, not just equal rank.',
'pichon-pharabod-2401.05131v2':'Certified actual Betti maps and root divisor identities now constrain the original marking problem, while all-order conic lifting gives local continuation. Numerical period proximity alone is not primitive lattice identification or the full134 comparison.',
'huybrechts-k3-nef-pencil-proposition3.10':'An irreducible(-2)conic with H-degree2 has h0=1,h1=0 and continues locally under the actual flat Hodge class. This is not a nef isotropic pencil or a claim that every catalog divisor stays irreducible globally.',
'vertical-line-bundle-sign-2609.38442v1':'The selected conic sheet and positive hyperplane degree are retained in local continuation. The theta conductor uses translation -q and d_q-d_b; neither sign can be inferred from an unmarked vertical line-bundle class.',
'villaflor-loyola-1812.03964v5-conic-periods':'The actual original-a continuation is now proved by a family automorphism, Hodge character and the existing etale equations. Finite third/fourth jets and source period formulas are checks, not the all-order proof.',
'stacks-03PA-06NE-etale-conic-lifting':'The actual26-equation etale model over five free coefficients algebraizes the unique analytic original-a Hodge lifts; its two dependent coefficients vanish on the chosen local component. This is local etale continuation, not a global monodromy trivialization.',
'kedlaya-2001-monsky-washnitzer':'New integral CM Nygaard lattices use smooth CM eigensummands; rational MW/crystalline Frobenius does not determine the original integral basis, unit coefficients or singular Witt comparison.',
'2609.29011v1':'The CM11 normalized cover and resolution provide an actual proper geometric carrier, but the original55 oriented Gysin terms and integral Bockstein/NS detector remain to be computed. Boundary4T does not choose a preimage.',
'kerz-saito-2015-finitefield-chow-modulus':'The new proper cover resolution preserves branch inertia and closed-field orbit debt. Rational or finite-coefficient class existence does not compute the specified integral detector or its modulus/support conditions.',
'fu-herbaut-2007-hyperelliptic-chow':'The actual Kummer exceptional curves push to points, hence vanish in CH1. This does not determine the full original hyperelliptic signed55-term functional or every higher Chow push.',
'tate-1966-integral-hom':'The weighted trace fixes b=0 and degree1323; integral Tate comparison still requires the actual lattice/kernel scheme and expanded homomorphism. Rational Frobenius data alone does not give the integral3/7-primary kernel.',
'schur-2609.34751':'Actual CM exterior Nygaard exponents and shifted cotangent divided powers retain their distinct gradings. A Schur label or rank count supplies no original ordinary-Witt filtered chain comparison.',
'MS1908.03221v2':'Actual octic q-saturation and toric slice principalization retain nonreduced multiplicities. The degree8 slice is not automatically a named global exceptional divisor or a complete24-column reconstruction.',
'CPS2104.05576v1':'The new exact local normal-cone data preserve length2/4/8 distinctions. A global specialization/correspondence still needs literal original overlap maps and exceptional labels; source proximity cannot glue different receivers.',
'DFV2112.14818v2':'The actual local cones and same-W module supply changed operands, but reduced/derived global obstruction requires the original O_W complex and transition data; a conic deformation normal space cannot substitute.',
'Pridham1208.3111v4':'A punctured Atiyah gauge and local-system derived Tor are exact local inputs. A global derived moduli/descent comparison needs the actual global dg object, higher overlap coherences and receiver maps.',
'BFmath0606730-version-to-pin':'The unresolved version-to-pin remains unresolved. Same-W global reduced obstruction is not inferred from a local conormal computation, source title or candidate virtual-cycle theorem.'}
for k,v in {
 't408-compactified-cusp':S['ferrand-2003'], 't408-cm15-all-endomorphisms':S['42'],
 'zarhin-2609.32065-Smith-difference':S['tate-1966-integral-hom'],
 'oai-split-abelian-eightfolds-2026-09-18':S['steinberg-yale-notes-unitary-generation'],
 't408-floer-cotangent-global':S['floer-1712.02252v3-intersection-complex'],
 't409-same-W-module-source-adapter':S['BFmath9912245v1'],
 't408-neighbor-pencil-labels':S['schuett-shioda-2010-elliptic-surfaces'],
 't408-filtered-obstruction-global':S['DFV2112.14818v2'],
 't408-tate-weil-explicit':S['42']}.items():S[k]=v
rows=json.load(open(D/'source-consumer-passes-v1.json'))['rows']
assert not {str(r['source_id'])for r in rows}-set(S),{str(r['source_id'])for r in rows}-set(S)
out=dict(schema='Theory412GeometrySourceSpecificReceiverComparisons-v1',primary_receipts=pin(D/'source-consumer-passes-v1.json'),rows=[dict(source_id=r['source_id'],consumer_test_ordinal=r['consumer_test_ordinal'],exact_original_source_consumer=r['exact_original_source_consumer'],current_actual_receiver_pass=r['current_actual_receiver_pass'],source_specific_receiver_comparison=S[str(r['source_id'])],original_source_predicate_closed=False,independent_execution_credit=0)for r in rows],automatic_promotions=0)
(D/'source-specific-comparisons-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(len(rows),len(S))

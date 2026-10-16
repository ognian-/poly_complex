"""Root's explicit mathematical successors; no generated inference or promotion."""
from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory422');H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n;b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
rows=[]
def add(id,cs,question,done,completion,guards,ev):
 rows.append(dict(id=id,consumer_test_ordinals=cs,question=question,next_exact_test=question,completed_scoped_input=done,completion_test=completion,guards=guards,evidence=list(map(pin,ev)),question_status='pending',reopening_conditions=['A changed exact geometric, period, integral, branch, coefficient or source producer supplies the specified missing input.'],automatic_promotions=0,full_parent_closed=False))
add('t422-original-C49-full49-geometric-periods-and-marking',[83,88,89,4,16,17,18,23,24,29,35,43,62,68,70,73,76,78,80,82,84,85],
 'Use the now complete49 compact-regular differentials on the ORIGINAL C49 to build actual98 oriented geometric cycles, their tethers and period/cup matrices; compare the original18/84/134, Work2, K3 and octic receivers.',
 'E0(h,s,p) reconstructs the original field. All25 even and24 odd forms are explicit; the six odd p-invariants are included. The B2(Sigma49,1) Fox/bar2 packet is algebraically checked but geometric tethers are not supplied.',
 'Produce certified periods of the actual forms on actual closed marked cycles and integral cup/polarization comparison. Open path integrals and formal surface labels alone do not meet this test.',
 ['C49 H1, K3 H2 and octic H4 remain different receivers.','Rational character projectors do not remove integral gluing.','Do not reopen the now complete24 odd form construction.'],[H/'ns-elliptic-rr-output-v2.json',H/'ns-elliptic-derivation-v1.md',D/'integral-history/ns-full-braid-v1.json'])
add('t422-elliptic-C3square-Prym-producers-and-new-Hodge-targets',[83,88,89,17,18,23,24,29,35,70,76,78,80,82,84,85],
 'Construct equations/polarizations for the four norm-kernel Pryms of dimensions12,12,16,8 over Eprime; test actual correspondences or factor decompositions useful for compiler transfer beyond the old two elliptic factors.',
 'Four degree3 quotient curves have genera13,13,17,9. Rational orthogonal group-algebra projectors split Jac(C49) up to isogeny. The new elliptic factor is not C-isogenous to Eplus or Eomega, by ordinary/supersingular reduction at5.',
 'Construct an actual map or divisor/cycle producer with verified receiver, class and polarization; otherwise retain the exact obstruction and inspect a genuinely different factor or tensor receiver.',
 ['Eprime need not have a chosen Q-rational origin.','Nonisogeny to two factors is not a universal absence of higher tensor correspondences.','No integral direct product, degree of isogeny or polarized splitting is supplied.'],[H/'ns-field-quotients-output-v1.json',H/'ns-elliptic-derivation-v1.md'])
add('t422-octic-smooth-equation-family-to-integral-marking',[77,79,19,23,24,29,52,76,78,82,84,85,88,89],
 'Use the admitted finite-flat smooth selected octic family and rational V1 inverse to compute explicit expanded ideal examples, verify original24 integral/Pham marking and sharpen degree, denominator and precision bounds.',
 'The origin inverse transports over the declared8-puncture parameter curve and selected finite etale cover. Neron extension, finite flatness, horizontal closure and multiplicities are proved. At most65536 raw support terms have degree896; coefficient clearing2^19D and weighted degree112max(|r|,|s|) are established for the displayed signed recipe.',
 'Supply actual independently checked ideal/class examples and the original24 integral comparison; distinguish displayed coefficient clearing from lattice saturation and effective complexity.',
 ['Theory296 relative existence is an input, not reopened.','Horizontal closure must saturate base denominators before specialization.','Cohomological equality is not unrestricted Chow equality or ambient rationality.','No full24 integral marking or general inverse precision bound is supplied.'],[H/'octic-family-derivation-v2.md',H/'octic-family-guards-output-v1.json',H/'octic_family_recipe_v2.py'])
add('t422-octic-first-boundary-local-to-global-vanishing',[77,79,23,24,29,52,76,78,82,84,85,88,89],
 'At ell^2=3, specialize the actual flat correspondence ideals with multiplicities; construct local-to-global vanishing-cycle maps, limiting original24 marking and monodromy/descent on the same family.',
 'The source degenerates into two smooth quartics of genus3 with four length4 intersections. The target fourfold has four isolated weighted homogeneous singularities, each local Milnor number2401; t^2=4 is a separate nonisolated hostile.',
 'Give specialized equation-cycle ideals and an actual comparison from the local Milnor lattices to the global marked cohomology, identifying relations rather than adding four local ranks as independent global classes.',
 ['Local Milnor rank2401 does not imply four independent global2401-dimensional subspaces.','No limiting mixed Hodge, integral saturation or specialized marked cycle is inferred from topology alone.'],[H/'octic-boundary-output-v1.json',H/'octic-boundary-derivation-v1.md',H/'sources/octic-boundary-source-read-v1.json'])
add('t422-polarized-central-quotient-and-original-marking',[17,18,23,24,29,35,70,76,78,80,82,83,84,85,88,89],
 'Turn the actual degree8 central graph quotient GxF and transported type(1,9) form into explicit divisor/projective equations and the original E^2/Work2 marking comparison.',
 'The exact graph kernel, Velu maps and period-basis transport are computed. The transported polarization has nonzero cross block relative to the displayed GxF factorization.',
 'Construct an algebraic line bundle/divisor with verified polarization and a projective realization, then the original marked comparison.',
 ['Nonproduct is relative to this displayed factorization, not absolute indecomposability.','An unpolarized product isomorphism is not a product-polarized identification.'],[D/'integral-history/central-graph-quotient-v1.json',D/'integral-history/central-polarization-transport-v1.json'])
save('new-discovery-questions-v1.json',dict(schema='Theory422RootNewDiscoveries-v1',automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',questions=rows,original_broad_predicates_unchanged=True))
sources=[]
def src(sid,cs,mechanism,done,nextstep,ev):
 sources.append(dict(id=sid,source_id=sid,consumer_test_ordinals=cs,producer_implementation_ordinals=[n for n in cs if n in [77,79,83,88,89]],source_mechanism=mechanism,completed_scoped_input=done,next_source_application=nextstep,guards=['Receiver-local derivation and exact review are required; source proximity never promotes a claim.','Propagation is one implementation family, with no duplicate effort or novelty credit.'],actual_execution=list(map(pin,ev)),automatic_promotions=0,source_first_appearance_credit=0,canonical_identity_note='Existing source identity reused; new receiver application, not a new paper.'))
src('openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026',[83,88,89,23,24,29,35,70,76,78,80,82,84,85], 'Local uniformizers, character divisors and rational Hodge idempotents; the sphere-base theorem is not imported onto an elliptic base.', 'Receiver-local elliptic Riemann-Roch yields all49 forms and four actual quotient projectors.', 'Construct marked periods, Prym equations and integral/polarized comparison using these completed forms.',[H/'ns-elliptic-derivation-v1.md',H/'ns-elliptic-rr-output-v2.json',H/'ns-field-quotients-output-v1.json'])
src('maxim-vanishing-2020-Thom-Sebastiani',[77,79,23,24,29,52,76,78,82,84,85,88,89], 'Isolated weighted homogeneous singularity Jacobian length and local Milnor-fiber homology.', 'Four actual first-boundary singularities have local Milnor number2401; exact changed fibers and nonisolated hostiles checked.', 'Construct local-to-global maps, specialized cycle ideals and limiting original marking.',[H/'sources/octic-boundary-source-read-v1.json',H/'octic-boundary-derivation-v1.md',H/'octic-boundary-output-v1.json'])
save('new-source-followups-v1.json',dict(schema='Theory422RootSourceFollowups-v1',automatic_promotions=0,questions=sources,additional_source_followups=sources,root_adjudicated=True,adjudicated_by='root'))
print(json.dumps(dict(discoveries=len(rows),source_applications=len(sources))))

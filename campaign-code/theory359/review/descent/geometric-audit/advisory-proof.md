# Bounded independent geometric descent audit

This packet is advisory. The parent reviewer and root integrator retain the mathematical adjudication boundary; `automatic_promotions = 0`. No producer file, corpus mirror, atlas, grammar, or benchmark record was changed.

## Frozen question, scope, and provenance

`frozen-question.txt` and `input-freeze.json` were written before semantic reading or probing. The baseline is repository commit `ea2c4353ba1e3549634367c8bbd9f81e67ebc894`, with the producer artifacts untracked in that working tree. The frozen bytes, rather than the changing working tree, are the inputs audited:

| Input | SHA256 |
|---|---|
| descent advisory | `2f89904204082996527228ad90835f04d5428196206b3bf461ade317cf444de1` |
| standalone descent module | `96871ef952f2008a313db8ce09af6fc278d12cfb627a1033e546526dddc7e5ae` |
| complete Hermitian plane corpus | `cbe72ace4f2cc212fcbf3e3e195feaeab00f5335bc2aa7301bfbfbe0a3dd471c` |

The arithmetic helper was additionally frozen before reading it; its digest is in `dependency-freeze.json`. This review asks whether the claimed geometric trace is an actual finite étale base-field cycle construction, whether one nonfixed orbit has an actual integral F2 producer, whether absolute Frobenius multiplicities are kept separate, and whether the code silently consumes the complete 891-plane census or promotes authority. It does not repeat the parent campaign's complete-lattice Smith calculations or independently certify numerical saturation, the full middle-Betti premise, or the complete census.

Success criteria were an independently checked nonfixed orbit ideal, generic-point multiplicities for fixed and nonfixed planes, a code dependency audit, and hostile schema/authority tests. The finite characteristic, coefficient extension, supplied marking, numerical/Chow distinction, and root-only promotion boundary are explicit guards.

## Independent finite étale proof

The cubic X0 is smooth: in characteristic two its six partial derivatives are Zi², which cannot vanish simultaneously at a projective point. The projection p:X0×F4→X0 is the base change of the separable quadratic field extension F4/F2, hence finite étale of degree two. The coefficient involution sigma fixes the Zi and squares constants. It is a semilinear automorphism, of order two, over X0.

The fiber product X×X0 X is the disjoint union of the identity and sigma graphs. Flat base change for proper cycle pushforward therefore gives

    p^* p_*[P] = [P] + [sigma P]

as an identity on actual algebraic cycles, and consequently on Chow groups and numerical cycle classes. This proof does not require a plane-lattice basis, a Gram matrix, the 891-plane census, or the middle-Betti upper bound. Conversely p_*p^*=2 on base cycles.

For a fixed plane, the coefficient-fixed RREF is an F2 frame, so P=P0×F4. Its generic field extension over P0 has degree two, giving p_*[P]=2[P0]. Pullback of [P0] itself has multiplicity one. Thus the norm of an already descended fixed class is twice that class, even though the base cycle P0 realizes the invariant class directly.

For a nonfixed plane, the stable intersection I(P)∩I(sigma P) descends under finite Galois extension. Its two geometric components are permuted transitively. Reducedness descends faithfully flat, and transitivity rules out a proper base-field irreducible component; the descended closed scheme is therefore integral over F2. Its generic residue field agrees with that of P, so p_*[P]=[V0] with coefficient one. The word integral refers to V0 over F2: V0 is not geometrically integral. The component intersection may make V0 singular and p|P its normalization; neither smoothness nor geometric integrality of V0 is needed for the cycle trace.

## One literal orbit ideal, independently computed

The frozen corpus's first plane P0 has only F2 coefficients. The next two frames are

    P1: rows (1,0,0,0,0,1), (0,1,0,0,1,0), (0,0,1,a,0,0),
    P2: rows (1,0,0,0,0,1), (0,1,0,0,1,0), (0,0,1,a+1,0,0),

where a²+a+1=0. These are conjugate because a²=a+1. Their ideals are

    I1=(Z0+Z5, Z1+Z4, Z3+a Z2),
    I2=(Z0+Z5, Z1+Z4, Z3+(a+1) Z2).

Sage 10.9 independently derives each ideal from the right kernel of its literal frame and computes

    I1 intersect I2
      = (Z0+Z5, Z1+Z4, Z3²+Z2 Z3+Z2²).

The product identity

    (Z3+a Z2)(Z3+(a+1) Z2)=Z3²+Z2 Z3+Z2²

shows the F2 coefficients directly. The probe checks the exact ideal equality, invariance under coefficient squaring, containment of the cubic equation, primality of the F2 ideal, failure of primality after F4 base change, and the common geometric line Z2=Z3=0 after the two shared linear equations. The two factors are distinct and occur once, so the base-changed cycle has multiplicity one on each plane.

There is also an elementary proof of primality and the generic degree. Eliminate the two shared linear equations. The binary quadratic Z3²+Z2 Z3+Z2² is irreducible over F2 because t²+t+1 is irreducible there and there is no Z2 factor. On Z2≠0 put u=Z0/Z2, v=Z1/Z2, t=Z3/Z2. Then

    k(V0)=F2(t)(u,v)=F4(u,v)=k(P1).

Thus p|P1 has generic degree one, despite the ambient p having degree two, and p_*[P1]=[V0]. This independently verifies the specific geometric producer instead of identifying an orbit sum only in a lattice.

## Absolute Frobenius is a different map

Absolute Frobenius F_X squares variables and coefficients and fixes the underlying topological space. For a plane surface P its generic pushforward degree is [k(P):k(P)²]=2²=4, so (F_X)_*[P]=4[P]. Since X is smooth of dimension four, Frobenius is finite flat of degree 2⁴; the generic pullback multiplicity on a codimension-two plane is also 2²=4. These coefficients do not describe the degree-two base-field projection or the coefficient automorphism.

The probe checks the pullback length for the actual fixed plane P0 directly. In a generic affine chart, let l0=Z0+Z5, l1=Z1+Z4, l2=Z2+Z3 and u,v be the two generic plane coordinates. Modulo l0²,l1²,l2², the cubic becomes the nonzero linear relation u² l0+v² l1+l2. The quotient over F2(u,v) therefore has vector-space dimension four. This is a geometric multiplicity check, not an analogy with coefficient conjugation.

If one instead uses the F4-linear coordinate-squaring map obtained by base-changing Frobenius of X0, the plane's geometric image is sigma P and its surface pushforward multiplicity remains four. Naming the map is necessary; neither that map nor absolute Frobenius can replace sigma in the degree-two trace.

## Lattice, actual cycle, and invariant-class boundaries

An integer coordinate vector in the supplied basis represents an actual signed sum of the retained planes. Applying coefficient conjugation produces the actual signed conjugate sum, and its norm is an actual signed cycle trace. This part is geometric and does not require numerical faithfulness.

Expressing that conjugate cycle back in 23 coordinates uses the clean-intersection formula and the written smooth-hypersurface middle-Betti upper bound. Gram rank alone proves independence of the retained numerical classes but does not, by itself, prove that all conjugate classes lie in their rational span. The module correctly states this written premise in its docstring and `source_betti_authority`. The parent must retain that premise when integrating the coordinate operator.

The separate orbit-generator reconstruction can show that every invariant element of the plane-generated numerical lattice has some signed F2 cycle representative. This does not identify the original signed basis representative with a descended cycle in the integral Chow group; numerical equality can be weaker than Chow equality. It also says nothing by itself about invariant elements of a larger full numerical lattice or integral Chow group, a canonical section, effective representatives, or functorial choices.

At rational coefficients the general finite Galois push-pull identity does imply descent of invariant Chow classes using (1/2)p_*; this does not supply an integral division-by-two operation. The producer's restricted integral claim and its no-full-integral-descent guards are coherent.

## Standalone code and hostile controls

The probe imports only the frozen standalone module and its frozen arithmetic helper. AST inspection finds imports from `itertools`, `math`, `fractions`, the helper, and Sage; the helper has no top-level I/O. Neither file contains census/file reads, dynamic imports, eval, or exec. The helper contributes only literal GF4 multiplication and rank to the descent function. The live code therefore has no hidden complete-891-plane operand at the audited bytes. The corpus is used explicitly by this review to prepare the supplied frames, not by the native function.

Runtime reconstruction on the frozen retained basis passes:

- nonfixed input e1 produces norm coordinates e1+e2 and the literal conjugate frames;
- fixed input e0 produces 2e0;
- signed input -e0+2e1-3e2 produces -2e0-e1-e2;
- `automatic_promotions=True`, `automatic_promotions=1`, a full-Chow output-sort cast, and an absolute-Frobenius coefficient-action literal are rejected.

All audited output flags remain false: full numerical saturation, full invariant F2 realization, characteristic-zero Hodge comparison, absolute-Frobenius multiplicity, and native benchmark output. The result retains its separate construction output sort, actual frames, source-Betti premise, and marking guards. The output does not claim that its supplied lattice is the complete plane lattice.

The supported environment recipe is

    sage -c "import runpy; runpy.run_path('/home/ogi-agent/github/poly_complex/campaign-code/theory359/review/descent/geometric-audit/probe.py')"

The environment's Sage wrapper does not accept `-python` and changes its command execution directory, so the absolute probe path is needed. The final exact probe completed with exit code zero. See `independent-geometric-receipt.json` for the computed ideal, flags, frame pins, and import list.

## Bounded verdict, residuals, and reopening

No mathematical correction to the frozen producer's geometric trace or its restricted invariant-plane-lattice realization statement is required. The integration should retain two clarifications: the descended nonfixed orbit scheme is integral over F2 and geometrically reducible; invariant numerical classes realized by signed base cycles are not a theorem about arbitrary integral invariant Chow classes.

This packet independently reconstructs one geometric producer and the code boundary. It does not promote a census, a source premise, all orbit-generator Smith identities, saturation, or a functorial descent section. A changed descent/helper module requires a fresh dependency check; a changed corpus frame or encoding requires a new literal ideal probe. A stronger integral full-numerical or Chow descent claim requires its own cycle producer and obstruction analysis. The four standing benchmark clients remain unchanged: this packet supplies no client-native output sort or gate.

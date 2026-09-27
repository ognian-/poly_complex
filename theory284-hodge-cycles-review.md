# Theory284 — independent Hodge-support and total-pencil review

Reviewer: native-solid author, not the author of either reviewed lane.
Advisory verdict: ACCEPT both scoped written arguments. Main alone admits
claims; `automatic_promotions=0`. No correction to either paper is required.
No author checker is imported, and no native MHS or Chow computation is
represented as executed by the finite companion.

Reviewed complete manuscripts, pinned before reviewer execution:

* theory284-hodge.md SHA256
  `104981c981d3ff870218a646e5ca03c42c401e130f983de0f491786c3e570e08`.
* theory284-cycles.md SHA256
  `18cb333cb13765b8e86f5fd0fafeaf81ff4ae2c3ed0bedac023955aec57ff96b`.

The independent design is theory284-hodge-cycles-review-design.json; its
first execution passed and its stdout is theory284-hodge-cycles-review.json.

## 1. Projected H3 and the actual support receiver

The necessary inherited input is explicitly equivariant, not just a Betti
number: theory278-hodge.md105-126 states the global TS comparison and its
naturality for factorwise automorphisms. Its independent review101-134
reconstructs the global/local passage and the reduced degrees. I checked
these inputs because the present proof actually depends on them; no old
experiment was rerun.

For gamma=(1,7,0,0), the stabilizer equation is satisfied; b^4 and d^4
both change sign. Hence b^4-d^4 changes sign, the two connected components
of g=1 exchange, and the f factor is fixed. Thus gamma is minus identity
on the inherited H3 tensor product. This proves H3(X)^G=0. It is stronger
than a character count around the four isolated projective singularities
and does not use that local inventory. Applying e to the support
localization sequence therefore really makes H_D^4 -> H^4 injective.

The projector is legitimate although tau has order4 on the whole space:
tau^2 belongs to G, so tau^2 is identity on the G-invariant summand. Its
anti-invariant factor is an idempotent there. All maps are equivariant on
the supplied equivariant resolution and are rational MHS morphisms.

## 2. SNC grading, purity and Hodge-cycle lifting

I independently reconstructed the SNC homological double complex. A simplex
lying in several boundary components has an exact augmented index-simplex
complex. The resulting E1_(p,q)=H_q(D^[p]) has total degree p+q and weight
-q. Its d1 preserves q; all higher differentials change the pure weight
and vanish. On total degree4 the only nonzero possibilities have
(p,q)=(0,4),(1,3),(2,2). Quadruple strata are points and cannot contribute
H1. There is no omitted incoming H3 from triple curves or H2 from points.

Duality H_D^4=H_4(D)(-4) adds eight to homological weights. Thus the weight4
presentation comes from H4 of the boundary threefolds modulo H4 of their
surface intersections, namely H2(D_i)(-1) modulo H0(D_ij)(-2). A connected
intersection has opposite divisor Gysin classes in its two components.
If a group element reverses the ordered pair, the source sign reverses;
ignoring that sign would break equivariance.

Because the projected support injects into pure H4 of the smooth projective
fourfold, the entire projected support is pure weight4. Therefore its
weight4 presentation is the entire I_e, not just its associated graded
or an image with an unexamined ambient kernel. This conclusion relies on
the H3 vanishing above. The nonprojected extra kernels remain allowed.

The pure-Hodge quotient step is sound: a rational sub-Hodge structure of a
polarizable pure structure has nondegenerate restricted polarization, and
its rational orthogonal complement is a Hodge complement. Every rational
(2,2) class in the quotient therefore has a rational Hodge lift. Each lift
in H2(D_i)(-1) is a divisor class by Lefschetz(1,1); proper pushforward and
the algebraic projector retain its support on D. Combining this with the
inherited algebraic rank-two Tate section proves the stated SURJECTIVITY
onto rational Hodge classes of the specified e-projected projective H4.

Source checks were exact and narrow: Vial coniveau11.tex534-544 proves the
restricted-polarization lemma; Dimca--Saito main.tex503-519 states weight
strictness and pure polarizable semisimplicity. Voisin main.tex247-263 starts
with an already algebraic cycle class; the author correctly does not quote
that lemma as proving the new arbitrary-Hodge-class lifting statement.

This is not full unprojected Hodge, an explicit Picard/Gysin matrix, a
dimension computation of I_e, or algebraicity of non-(2,2) pieces. The full
SNC boundary, not the six curves of the cycle closure, remains essential.

## 3. Tame signs, total graph and renormalization

For the surface S=P1_u x P1_t, put c=a-b and ell=u/((t-a)(t-b)). Using
the source convention partial(pi wedge v)=v, the formula for valuations
(m,n) is beta0^m/alpha0^n. At T_a the unit factors are u/c and1/c,
with valuations(-1,1), giving c^2/u. At T_b they are u/(b-a) and b-a,
with valuations(-1,-1), giving u/c^2. The order-two sign is rationally
torsion. U0 gives f, Uinfinity gives f^-1, and Tinfinity gives1.
The four point boundary cancellations follow with precisely the displayed
signs. Removing the two vertical curves would destroy closedness.

The graph resolution has the claimed four point blowups. At (0,a) and
(0,b), one blowup separates the ratio of two local parameters. At
(infinity,infinity), ell=y^2/(xF(y)); the x=s*y chart leaves y/(sF), with
one further basepoint, while the other chart has no basepoint. The second
blowup gives z/F(zs) or1/(zF(y)), now regular P1-valued maps. This is a
resolution of the actual parameter graph, not proof of Bloch admissibility.

I independently checked exceptional tame functions: c/s, s/(b-a), c^3*s,
and1/((b-a)^3*s) in the four nontrivial charts. They are nonconstant.
Their vanishing after contraction to a point is a different rational
Lambda relation: push a nonconstant g through its finite map to P1,
then inversion identifies [P1,z,P] with its negative; for constant g a
degree-two self-map gives x=2x. Neither argument says the raw function
vanishes, or that the exceptional cycle vanishes before pushforward.

For finite parameter L, r_L=ell/(ell-L) has only the two nontrivial
residues [U0,f] and [D_L,f^-1]. At mu=1/L tending to0, r_mu has mu-order1.
The counterterm mu wedge f removes exactly that central valuation, and
r_mu/mu specializes to -ell. Since -1 is torsion, this gives the stated
rational total-sweep primitive. Its generic differential changes by the
two explicitly retained constant vertical functions. The same boundary
class is preserved; the chain is not falsely claimed unchanged.

## 4. The failed Bloch/modulus receiver is still failed

Each corrected one-cube curve/function graph meets zero and infinity in
finitely many points, so the closed one-cube chain is admissible. The
displayed global Milnor symbol makes it a Gersten boundary under the
inherited smooth-surface interpretation, but no admissible two-cube
primitive is thereby exhibited.

In the total two-function graph, generic T_a maps to (infinity,0) and
generic T_b to (infinity,infinity). These codimension-two faces contain
one-dimensional intersections instead of the allowed zero-dimensional
ones. Point blowups are isomorphisms at those generic points. For a modulus
containing either divisor, neither cube coordinate equals1 generically;
the pullback of its one-divisor has order0 even for a pole, using
ord(g-1)-min(ord(g),0). The modulus inequality is therefore m<=0 with m>0.

I checked the actual source definitions: Bolbachan main.tex118-149 and
237-291 allow the strictly regular wedge in Lambda, and supply only a
one-way Bloch-to-Lambda map with quasi-isomorphism conjectural. Rulling--Saito
MilnorChowModulus-v3.tex506-517 retains BOTH face properness and the modulus
inequality. Its2238-2255 theorem is top motivic degree d+r=4 here, not the
degree3 cycle or degree2 primitive. The manuscript observes these guards.

## 5. Independent finite execution and authority

The reviewer companion imports no author module. It exhausts512 group
elements and49 H3 characters using integer phase counts, reconstructs
the three SNC degree/weight slots, rejects unoriented-pair and removed-
vertical hostiles, and checks tame-unit exponents and counterterm signs.
All checks passed on the first invocation, Python3.11.15, standard library.

```text
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory284_hodge_cycles_review.py
```

Working directory was `/`. These checks supplement the independent written
arguments, not formal proofs of MHS or Chow results. They cover two related
mathematical families and are not separate training observations. No new
authority file, source mirror, benchmark verdict or old proof was changed.

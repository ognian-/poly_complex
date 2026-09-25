# Theory266 — independent join/retraction review and frozen requests

Advisory review at commit `0808f2dd27a488138a7fb8fce2490ccc8b31eb44`.
The reviewer previously constructed the separate Theory266 solid lane, but
did not construct the Hodge producer or its mathematical packet. Mathematical
claims were visible; this is **not a blind pass**. Independent request
construction is a narrower claim than mathematical-family independence.
No atlas/grammar change or automatic promotion is authorized here.

## Disposition

The rational nearby-coinvariant conclusion is supported, conditional on the
named inherited surface/divisor input, and with the two wording guards below.
The source-scope distinction between general admissibility and Sasaki's
restricted residue/support comparison is correct. The matrix producer is an
honest exact supplied-data test, not a constructed variation of Hodge structure.
No functional guard bug was found in the reviewed producer.

Two scope corrections were sent to the integrator:

1. Unique recovery from two nonzero coordinate blocks holds over the
   **punctured smooth base**, or outside the exceptional locus of
   \(S\to C\times C'\). At a central node pair, that morphism has an
   exceptional projective line, and the join map can have that fibre while
   both coordinate blocks remain nonzero. This does not invalidate proper
   birationality onto the relative join image; its proof only needs the
   indicated dense open set.
2. The source-review identity \(N_Ee=\beta\) requires a defined unipotent
   monodromy logarithm, or an explicitly restricted unipotent nearby summand.
   If an extra base change \(R=u^e\) is used to ensure unipotence, it also
   multiplies the Kummer branch by e. The main argument in T-coinvariants
   does not need this extra assumption and should remain its primary receiver.

## Geometry reconstructed independently

Use the **lines** convention for \(\mathbb P(L\oplus L')\). Pullbacks of
the two tautological sub-line-bundles land in disjoint rank-three coordinate
blocks, so their sum embeds in the trivial rank-six bundle. Projectivizing
therefore gives an everywhere-defined map, including the two endpoint
sections of the projective-line bundle. The degree-eight equations imply
\((f+g)(\lambda u,\mu v)=\lambda^8f(u)+\mu^8g(v)=0\).
With the quotient convention for projectivization one must dualize; the
notation alone must not reverse the tautological map.

The projective-line bundle is smooth over regular S, hence regular, and its
central fibre locally pulls back the reduced normal-crossing equation on S.
For example \(R=uay\) remains the product of three distinct local parameters
after adjoining the projective-line chart coordinate. Properness and the
dense open inverse just discussed make it a resolution of the **join image**.
The relative dimensions are 2 for S, 3 for W, and 4 for X; W cannot resolve
the whole fourfold. These assertions do not smooth or semistabilize the
ambient octic total space.

The punctured split octic is smooth when both plane curves are smooth:
a singular point would satisfy \(\nabla f(u)=\nabla g(v)=0\). Euler's
homogeneous identity forces each corresponding form to vanish. Smoothness
of each projective plane curve then forces each coordinate block to be zero,
impossible in projective space. Thus the smooth-family VHS hypothesis is
present on the actual punctured receiver, not merely on a Fermat fibre.

The inherited relative divisor is genuinely available: Theory248 uses
\(a^4(1-t^2/4)=1\) and the reciprocal isomorphism
\((X,Y)\mapsto(a/X,ia^2Y/X^4)\) of complete genus-three curves, then
pulls back its graph and applies \((1-\tau_1^*)/2\). On the selected
R-cover, \(1-t^2/4=R^8\), so \(a=R^{-2}\) is a global choice on the
punctured base. The rational divisor coefficients and the chosen complex
cover/branches must both be retained. This does not descend the equations
to the smaller parameter field.

The grading audit is:

| Operation | Input | Output |
| --- | --- | --- |
| Smooth pullback along p | divisor \(D\), codimension 1 | codimension 1 on W |
| Proper pushforward along j | codimension 1 on the threefold W | codimension 2 on X |
| Unit product and join | \(CH^2(S_R,1)\) | \(CH^3(X_R,1)\) |
| Central smooth pullback/proper push | \(CH_1(S_0)\) | \(CH_2(X_0)\) |
| Cohomological join | \((H^1(C)\otimes H^1(C'))(-1)\) | \(H^4_{\rm prim}(X)\) |
| Higher-normal-function coefficient | \(p=3,n=1\) | \(H^4(X,\mathbb Q(3))\), weight -2 |

The homological central boundary map is therefore meaningful without any
claimed flat map from S to the singular octic. Its existence alone does not
detect its image; the nearby split-injection argument is a separate proof.

## Polarization, monodromy and source review

I independently read the ruled incidence construction and injectivity
statement in [Ran, §4, pp. 138–141](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf).
The theorem applies to smooth same-degree hypersurfaces, and its proof
constructs a morphism of universal local systems. Ran uses complex
coefficients; the algebraic correspondence is rational, so injectivity
after extension to complex coefficients implies rational injectivity.
No central-fibre injectivity is imported.

For an injective rational VHS morphism J of the indicated equal weight,
its image is a sub-Hodge structure in each fibre. The Weil operator and
complex conjugation preserve that image. If a nonzero image vector were
in the radical of the restricted polarization, its pairing with its
Weil-transformed conjugate would vanish, contradicting Hodge positivity.
Hence the restricted Gram matrix is invertible. Flatness of both the
polarization and image makes the orthogonal complement flat; rationality
makes it rational. This supplies a monodromy-equivariant retraction,
not a separately chosen complement on each fibre.

The induced coinvariant injection has a direct proof: from
\(Jv=(T_H-1)w\), application of r gives
\(v=(T_V-1)rw\). Composing Theory265's odd-projector/degree-64 trace
detector with r preserves its nonzero evaluation. The source H1-tensor
dimension is \(42^2=1764\); the primitive target H4 dimension is
\((7^6+7)/8=14707\). The five-dimensional numerical pilot does not
purport to calculate either geometric matrix.

For comparison, independently take \(T(e_1)=e_1\),
\(T(e_2)=e_2+e_1\), with source the invariant line \(\mathbb Qe_1\).
Its source coinvariant is nonzero, but its target image equals
\((T-1)e_2\). Thus a merely invariant or fibrewise-injective class is
insufficient. An isotropic restriction is another real obstruction to the
particular Gram-retraction producer, even if some other retraction exists.

The mirrored source files were independently checked read-only:

- Sasaki `Limits_and_Singularities_of_Normal_Functions.tex`, lines
  360–510; SHA256
  `4cb32cbd2a536929c1af343b464813b75705534b341904843c0e19364e384764`.
- KLM `AJKLM.tex`, current/product discussion in §§5.3–5.4 and
  §5.6 lines 1160–1231; SHA256
  `b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e`.
- Elevator `Kelevator082418.tex`, §5.2 lines 1438–1501; SHA256
  `2dc32cb203c499ef7980fe3d6a63c224b310dfef37998b18f5b506fcf65b909e`.

Sasaki's theorem `Zucker` states admissibility for a global fibrewise-primitive
higher cycle without the later dimension inequality. Rational generalized
Hodge classes vanish by weight for smooth projective fibres and n>0.
By contrast, proposition `cd for sing` explicitly requires n≥p or p≥d;
both fail at (p,n,d)=(3,1,4). That proposition cannot identify the present
central support class with the singularity without extra work.

For this **specific decomposable cycle**, the KLM current is a logarithm
times the cycle current. Since R is constant on each geometric fibre,
its relative differential vanishes. The associated class is also the
pushout of the admissible Kummer extension by the flat Hodge map
\(\mathbb Q(1)\to H^4(X,\mathbb Q(3))\). This identifies its topological
branch with the coinvariant of the cycle class, under the supplied positive
loop/Tate normalization. It does not remove Sasaki's dimension guard for
arbitrary higher cycles, construct an ambient central support comparison,
or produce an indecomposable regulator.

## Frozen independent requests and observed guard outcomes

The accompanying JSON is intentionally left as its immutable **freeze-phase
packet**, including its historical `review_status`. Its SHA256 is
`59ea027571a7868bf5ed0c650c18ed02f569de28b198140aa29ff304a1358427`.
It was frozen and communicated before the new SearchEngine bindings; this
document records the completed review without modifying that input packet.
The producer digest at freeze was
`f4693705669dcf7fe1bd82babe95a1862b1422fd13ef9d3a4371a15c3b7011fa`.

All nine frozen requests were executed directly against the named native
functions with assertions of their predeclared outcomes. Three accepted:
the independently constructed semisimple rational retraction, a negative
unit exponent at the other collision, and the zero-unit control. Six were
rejected as expected: isotropic restriction, missing equivariance,
unpreserved pairing, degenerate ambient form, unsupported collision, and
boolean exponent. No pilot supplied by the construction agent was used
as a substitute for these independently constructed requests.

The positive retraction input has
\(J=\left(\begin{smallmatrix}1&0\\0&1\\1&0\end{smallmatrix}\right)\),
\(T_V=\operatorname{diag}(1,-1)\),
\(T_H=\operatorname{diag}(1,-1,1)\), and Q=I. It yields
\(r=\left(\begin{smallmatrix}1/2&0&1/2\\0&1&0\end{smallmatrix}\right)\).
This deliberately checks that the **linear T-coinvariant receiver** does
not impose an unwarranted ambient-unipotence restriction.

Five additional detector assertions passed after the freeze:

- detector (1,0) on vector (3,0) detects 3 and records invariance;
- the same detector on (3,5) still detects 3 but records noninvariance;
- the zero detector is accepted only as inconclusive, not as vanishing;
- detector (0,1), which fails to annihilate T−1, is rejected;
- modifying the supplied retraction to a forged value is rejected by
  reconstruction from the original input matrices.

The noninvariant positive is legitimate linear algebra, **not** valid input
for the flat algebraic/Kummer construction. Search bindings must retain
that distinction. Likewise a zero detection does not prove a zero class.

The requested `apoly/test_theory266_hodge.py` path was absent. The integrator
subsequently identified the actual suite at `tests/test_theory266_hodge.py`;
it was then read and run independently, with all eight tests passing.
Those supplied tests are separate from the independent direct harness
(nine frozen requests plus five detector controls). The integrator owns
subsequent search assessment.

## Remaining authority boundary

The native producer enforces exact rational inputs, bounded dimensions,
pairing symmetry/nondegeneracy, pairing invariance, intertwining, and an
invertible restricted pairing. It reconstructs supplied retractions before
detector use. Preserving a nondegenerate form already forces the transport
to be invertible, so no separate determinant guard is missing. Positivity,
Hodge decompositions, geometric smoothness and admissibility are deliberately
not inferred from these matrices.

The review leaves the named nearby geometric conclusion intact, subject to
the explicit wording repairs and inherited input provenance. The unresolved
ambient fourfold semistable model, its weight/exceptional coordinates,
coefficient-correct central comparison, nonsplit deformations, integral
saturation and global Hodge span remain unresolved.

# Theory325 — independent matching-period and exactness-wall review

Role: independent receiver-local mathematical review after the blind freeze.
No constructor artifact was edited by this reviewer. Verdict: **accepted in
the stated local scope after one API-certification naming correction**.
This review does not promote a source theorem or discharge a standing gate.

## Pins and checked source scope

| Artifact | SHA256 |
|---|---|
| `theory325-hodge.md` | `4cee6c7c0fc07499e61fb1b339d062f347f15a37b784266da34ca36c672ad04c` |
| `apoly/theory325_hodge.py` | `9898afcede2bd5f544c97b0db9868988714be72c9207cdf1cb8fc10383da8f8b` |
| `apoly/test_theory325_hodge.py` | `ed3ba454682cda1e815a7a7d1418525b9f869274408bbb8ff772684c6e1f92a8` |
| `theory325-hodge.json` | `7aeb5bcd6cb9ba7c1a3c4715ce0c491e1d5df6b3a2eabdb8d065b32968f5fb96` |
| `theory325-corpus-hodge.md` | `d2fc841765e520f68e17323a2234310df686f416c198a1206718f302a66cb591` |
| `theory325-corpus-hodge.json` | `b10c0b5ef0dba59eeae7359682d06bbe7b998efb332f04af28b7248e6946683b` |

Independently read and hashed, in place without corpus writes:

- Asakura `1402.0074v2/source/main.tex`, SHA256
  `eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a`,
  lines180–220 and695–765: smooth-projective hypotheses, actual Kummer
  family/model, singular-fibre list and nearby NF/non-CM guards.
- Lekili `2609.23884v2/source/kodaira.tex`, SHA256
  `06e5c99b6623361254e5c5e68589a6b19ef635ddce5c0efc77a7afa2627fea59`,
  lines785–830 and2820–2865: sufficiently small isolated-fibre Weinstein
  neighborhood, skeleton, I_n plumbing, component homology and bulk data.

The KLM membrane normalization is retained from the constructor's pinned
corpus packet, not independently re-audited here. No new KLM theorem is
needed for the closed-cycle integral calculation. The written distinction
between a closed cycle and a moving membrane is separately checked below.

## Mathematical checks

1. The bounds `|a^2-1|<=17/64` and `|a-1|>=15/8` leave no critical
   fibre on the fixed boundary `|t-1|=1/2`. Correcting a parameter lift
   using the vertically surjective differential of f gives boundary-tangent
   lifts. Properness then supplies the asserted smooth domain bundle.
   The regular central annulus is a collar by radial horizontal transport;
   it adds no homotopy. The isolated I4 skeleton has four sphere components
   and one graph loop, giving H2=Z4 and H1=Z. This uses no symplectic
   trivialization and transfers no primitive from the source neighborhood.

2. The component classes obey their one fibre relation and span the kernel
   of `(x0,x+,xn,x-)->x+-x-`. The displayed decomposition proves saturation
   integrally. Gamma maps to 1, beta to 2, so the index-two statement is
   exact even though beta itself is primitive in Z4. The two-I2 union is
   neither disjoint nor a basis of the full domain homology. The positive
   transvection product has trace `2-4k^2`; outer T4 forces k=0. The
   common primitive slope follows in rank two but is only boundary/linear
   monodromy information, not contact or categorical transport.

3. For the graph calculation, `g*omega=i omega`, `g_*alpha=b`, and
   `g_*b=-alpha` give the Riemann bilinear graph period
   `A*(-A)-B*B=-(A^2+B^2)`. The opposite graph changes its sign.
   Each strict graph maps to its Kummer component with degree two, so
   taking the graph difference cancels that factor exactly. The coordinate
   change gives `dx1 wedge d(x1*x2)/(x1*w1*w2)=omega1 wedge omega2`.
   Exceptional corrections have zero period. Thus the closed flat beta
   period has the claimed sign and factor, not twice or half that value.

4. Substituting x=a*u into the doubled interval [a,0], and using the
   consistently oriented doubled interval [0,1], yields the literal A,C
   integrals. At the CM point their periods are A>0 and B=iA. All chosen
   square roots remain away from zero on the complex disk. Expanding their
   difference gives positive d_n and the bound `d_n<=2*n*c_n*d1`.
   Summing its derivative generating series gives the stated tail
   `(1-r)^(-3/2)-1`. The independent triangle estimate for A+C, plus
   `J0>=2pi/3` and `d1>=pi/6`, gives the factor `4/9` and
   `L(1/8)=272/1029>1/4`. The simple zero, punctured-disk nonvanishing
   and real-segment sign follow without numerical elliptic integration.

5. Global form normalization also checks: if `h=Im(bar A B)>0`, then
   `integral_E omega wedge bar omega=-2ih`; reordering the product wedge
   gives 4h^2 upstairs and the degree-two Kummer quotient gives D=2h^2.
   The integral upper bounds imply `D<=32pi^4/(1-r)^2`. Dividing the
   squared beta-period lower bound by 2D yields the stated refinement,
   including the weaker rational coefficient `49/65536`. This improves
   the Hodge residue coefficient only, not the regular extension term.

6. Since V is represented by nearby complex components, its holomorphic
   periods vanish; gamma has period Z/2 and completes the integral basis.
   De Rham theory on the compact domain with boundary therefore gives
   exactness of Re(lambda Omega) precisely when Re(lambda Z)=0. The
   real punctured segment is obstructed at the given phase. On the complex
   punctured disk the phase `i bar Z/|Z|` is valid, but its winding is -1;
   no continuous nonvanishing scalar making the real form exact extends
   over the center. Neither this argument nor the source supplies boundary
   convexity, a Weinstein structure at the rotated phases, or a wrapped
   equivalence. Changing the actual symplectic form/domain remains open.

7. The differential identity independently reduces to numerator
   `-x^2+2(1-a)x+a` over `4(x-a)^2`. For its scalar equation write
   `D=a(1-a)`, `p=D'/D`, `q=-1/(4D)`. The symmetric-square coefficients
   are `3p`, `p'+4q+2p^2` and `2q'+4pq`; multiplying by D^2 gives
   exactly the three displayed polynomial coefficients. This verifies
   the third-order equation without fitting period samples. Applying it
   to a membrane leaves boundary/moving-chain terms. Homogeneous addition
   preserves forcing, so normalized extension initial data cannot be
   recovered from that equation or from the effective closed period.

8. The constant-Tate shift family preserves residue/admissibility while
   moving a scalar zero to any prescribed radius. It is expressly not a
   regulator computation for the fixed geometric cycle. The actual flat
   translation analogy likewise records missing extension normalization,
   not permission to alter that cycle or ignore discrete membrane periods.
   Multiplicity scaling does not improve the zero locus for nonzero m.

## Validation, correction and residuals

`PYTHONPATH=apoly python apoly/test_theory325_hodge.py -v` passed all ten
focused tests on the final pinned files. They verify rational companions
and hostile input rejection, not the analytic/topological theorems.

Review found that the draft boolean `given_real_form_nonexact=False` at
generic complex inputs could be misread as an exactness claim. The owner
renamed it to `given_real_form_nonexact_certified`, preserving its explicit
real-segment scope, and updated tests and evidence. The final pins above
include this correction. No other mathematical correction was needed.

Outstanding obligations remain actual normal-function forcing and regular
extension normalization/error control, native symplectic/categorical
comparison including full matching/bulk data, and the old-octic receiver
map. No numeric regulator radius or value at a=3, arbitrary full-NS claim,
global category equivalence, or standing hard-gate discharge is admitted.
`automatic_promotions=0`.

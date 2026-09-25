# Theory259 — sealed post-blind 2026 corpus review

Status: advisory exact-source and orthogonal-adapter packet. The Theory259
blind questions were frozen at SHA256
`629b8d80657397380f495e34fd8be6acbab03bc1b30fb1ffaad2008ee82548da`
before corpus access. No Theory259 implementation, frontier, results, or
other agent's conclusions were read. This packet must remain unavailable as
implementation tuning input until the root declares its implementation freeze.
`automatic_promotions = 0`; no authoritative atlas/grammar change is made here.

## Read boundary and provenance

The same execution-slot-constrained instance combined exact-source,
atlas-adapter, and orthogonal-surprise roles after its blind packet was sealed.
Its retained Theory258 context is disclosed in `theory259-halo-blind.md`;
whole-lineage blindness is not claimed. The read-only `../poly-assist` mirror
was searched through derived metadata for screening, then actual primary TeX
was read for the statements below. Screening extractions have no theorem
authority. No archive was downloaded, extracted, rewritten, or managed.

The Theory258 corpus integration, review, and 2026 addendum were read only
after the blind freeze to avoid repeating their anti-unification, DPO/SCFA,
trace-action, and condensed-configuration intake. Their SHA256 values are,
respectively, `1f43546ed7908e7cbde7895a4c81f94410c2b3963e43dced8d654f16ceb85117`,
`3637e55ab8042a6699dbae0e5129c0e78d08d61bedca1d024342a088b1396f88`, and
`85fbd077725dcbb9a9be6d616346db47ed7de6617c6134838b9612d75f9af300`.
The two sources here are different from that intake. They were already
mirrored; no claim of first discovery of either paper is made.

All mirror paths below are relative to `../poly-assist/sources/arxiv/`.

| Source artifact | SHA256 |
|---|---|
| `2609.10110v1/source.tar` | `44eb43af756bebfa06dd5b6caa3238a63e72e45620e103eda931549aae355eef` |
| `2609.10110v1/metadata.md` | `d3fc8745cd761816a168cc5d5e733b9de062428c6de422dcf779c779169868a0` |
| `2609.10110v1/source/main.tex` | `e407e58cda04300653fb0ffb53e3e566ff09536076b8646ea3c0835e22a5027e` |
| `2609.10110v1/source/Raccolta_teoremi_UDE.tex` | `a9f2c56feac339e2f828810c2a95d56520f5a2e0318ea8d88640f87a10e63076` |
| `2609.10110v1/source/teorema_principale_e_conseguenze.tex` | `e194e139d293f6667c798a49b7bf30b1e995855005f8f5c88b2b08c383b44a49` |
| `2608.06551v1/source.tar` | `30cbd2d991180546ed6f3fb780a309273d24d418e331c1044fef7844478c13aa` |
| `2608.06551v1/metadata.md` | `6a16a5e977c10fe3ba9c1fe5330022bacd277b2f7d04530a1b84e0c41da392ef` |
| `2608.06551v1/source/On_Cofiltered_Limits_of_Infinity-Categories_and_Adjunctions.tex` | `7f991bb00ad933cb26eb30ff66dfb0646799c1e0c1f1d0868a74a4bf13ef9937` |

Both archive hashes equal their mirrored metadata pins. Only selected theorem
interfaces and their local arguments were read, not all conclusions of either
paper. No PDF rendering, external source refresh, or bibliography dependency
reconstruction is claimed.

## 1. An admissible cut is reconstructive data, not just a poset similarity

Chiara Ascenzi, *Derived equivalences between diagram categories of finite
posets*, [arXiv:2609.10110v1](https://arxiv.org/abs/2609.10110v1), submitted
2026-09-09. Read the complete 71-line preliminary section, and the definition,
recognition proof, negative-poset construction, reversibility proof and
compatibility hostile in the main theorem file (through line 205).
The actual central file has lowercase `teorema...`; the main TeX input spells
its initial letter uppercase. The central primary file was located and read
directly, not presumed present in a derived concatenation.

For a finite poset P with a **retained labelled partition** P=A disjoint-union B,
give A and B their induced orders and put

    M(a) = minimal elements of {b in B : a <=_P b}.

Definition `def admissible cuts` imposes all three conditions:

1. A is an order ideal and B an order filter.
2. For distinct m,n in each M(a), their upper sets in B are disjoint, and
   their lower sets in B are also disjoint.
3. If a<=a' in A, each m in M(a) lies below an element of M(a').

Theorem `generalizzazione teomio` proves that these are precisely the intrinsic
conditions recovering the data of the recalled Ladkani construction. The
load-bearing local argument upgrades (3) to a unique order-compatible
bijection M(a)->M(a'): disjoint lower sets give uniqueness, disjoint upper sets
give injectivity, and finiteness plus a<=a' give surjectivity by taking a
minimal element beneath each m' in M(a'). Endpoint counts alone prove none
of these claims.

The associated negative poset preserves the internal orders and has mixed
relations

    b <=_- a  iff  b <=_B m for some m in M(a).

The source's corollary identifies the derived diagram categories
`D(Abl^P)` and `D(Abl^(P^-))` for every abelian coefficient category Abl.
This universal derived equivalence uses Ladkani's cited theorem; that older
theorem and its implementing functor were not independently reconstructed
here. It is not an isomorphism of P and P^-, an equivalence of their ordinary
diagram categories, or an identification of native geometric objects.

Proposition `Reversibility of the construction` separately recovers

    M(a) = maximal elements of {b in B : b <=_- a},
    a <=_P b iff m <=_B b for some recovered m in M(a).

This finite combinatorial reconstruction is understood directly from
minimal/maximal elements. The partition is part of the input and output; it
must not be erased on the grounds that a derived invariant survived.

### New finite pilot and two falsifiers

Use A={a0<a1} and B the disjoint union of chains m0<m1 and n0<n1.
Besides these internal relations, generate P by

    a0<m0, a0<n0, a1<m1, a1<n1.

Then M(a0)={m0,n0}, M(a1)={m1,n1}; the compatible bijection advances each
chain once. All upper/lower separation tests hold. The negative mixed
relations are m0,n0 below a0, and all four B-elements below a1. Retaining
the partition recovers the original P exactly. P has one minimal element,
whereas P^- has two, so even this positive pilot is not a poset-isomorphism
claim. A fresh integer/Boolean enumeration checked both partial orders,
the separation conditions, the compatible bijection, and exact reconstruction.

New separation hostile: add a B-element t above both m1 and n1. The two
upper sets above M(a0) now meet at t. Reject the admissible-cut adapter;
do not infer that every possible derived equivalence has been excluded.

The source also supplies a sharper compatibility hostile at lines 198–202:
A={a<a'}, B={u,v,w} with v<w and u isolated in B; add a<u, a<v, a'<w.
The first two conditions hold, but u in M(a) has no upper partner in
M(a')={w}. The proposed negative relation has u<=_-a<=_-a' but not
u<=_-a', so it is not even transitive. This explains why testing only
ideal/filter and local separation is insufficient.

Proposed contract: `FiniteAdmissibleCutMutation` accepts the complete finite
order, addressed A/B partition, coefficient-category declaration and all
three guard certificates. It emits P^-, the M(a), bijections and an explicit
combinatorial inverse with the partition retained. Its derived-equivalence
annotation remains source-scoped until a target-specific functor is supplied.
The next implementation pilot should apply actual cone/reflection functors to
a small chain-valued diagram and check units/comparison maps; a changed index
poset alone is not that implementation.

## 2. Strict compatible sections are a guarded reflection of oplax sections

Thorger Geiß, *On Cofiltered Limits of infinity-Categories and Adjunctions*,
[arXiv:2608.06551v1](https://arxiv.org/abs/2608.06551v1), submitted 2026-08-06.
Read conventions at lines 248–263, the main construction and proof at
330–425, dual theorem and explicit unit/counit at 430–455, and adjunction
passage at 489–578. General higher-category dependencies, including relative
Kan extension and unstraightening results cited there, remain attributed.

In Theorem `MainThmDual`, I is a **small filtered** infinity-category and
C:I^op -> Cat takes values in categories admitting I-shaped colimits, with
every transition functor preserving those colimits. Then inclusion of the
actual limit in the oplax limit has a left adjoint L, with

    pi_i L(t) = colim_(i->j in I_(i/)) (i->j)^* t_j.

The proof first constructs the dual coreflection by relative right Kan
extension. Cofilteredness supplies the relevant coinitial slice functors;
preservation of limits makes its new section cocartesian. Mapping-space
universal properties establish the adjunction, and dualization gives the
displayed reflector. It is not a theorem that arbitrary levelwise objects
already satisfy strict compatibility. The unit is generally not an equivalence.

Theorem `AdjunctionDual` further starts with two such diagrams and a genuine
natural transformation R:D->C whose components are right adjoints, requiring
D and its transitions to admit/preserve the filtered colimits in question.
Its induced left adjoint on limits is

    pi_i L = colim_(i->j) (i->j)^* L_j pi_j.

Thus one cannot replace the formula by an unverified levelwise list of
left adjoints. The preceding lax-limit discussion identifies adjoint mates /
Beck–Chevalley compatibility as the obstruction to the naive componentwise
restriction. This report does not separately promote the source remark's
full necessity-and-sufficiency wording; the guarded theorems and explicit
unit construction are the interfaces being proposed.

### New finite pilot and a preservation falsifier

Take I=[0->1] and the constant diagram at FinSet with identity transition.
In the source's oplax convention a section is an arrow u:X0->X1. The actual
limit is FinSet, embedded as identity arrows. The formula gives

    L(u) = X1,       unit u -> id_(X1) = (u,id).

Use X0={a}, X1={b,c}, u(a)=b. For any finite set S, an arrow-category map
u->id_S is a pair (f0,f1) satisfying f0=f1 u, hence is uniquely determined
by f1:X1->S. This proves the ordinary finite adjunction directly. At a
two-element S, enumeration gives four such morphisms, whereas incorrectly
returning X0 would give only two. The unit is not invertible at X0. This is
an orientation/coherence pilot, not a proof of the infinity-categorical
theorem or a nontrivial infinite completion result.

Cheapest preservation hostile: for the filtered sequence X_n={0,...,n}
under inclusions, the covariant power-set functor does not preserve the
colimit. The union of P(X_n) contains exactly the finite subsets of N,
while P(colim X_n)=P(N) also contains N. A proposed diagram with this
transition cannot pass the theorem's colimit-preservation guard merely
because every fibre admits colimits. The witness is an explicit missing
element, not a finite numerical failure extrapolated to infinity.

Proposed contract: `GuardedOplaxSectionReflection` retains the index category,
diagram variance, actual transition functors, existence/preservation
certificates, section maps, and the undercategory-colimit construction with
its unit. A further `LimitAdjunction` adapter also requires component
adjunction data and coherent naturality/mates. It must refuse a bare list of
objects, a family of similarly named adjoints, or an unspecified category.
No condensed/solid coefficient functor, completed tensor exchange, site,
untilt, or effective perfectoid descent is supplied by this source alone.

## Probe receipt and bounded disposition

One fresh read-only elementary script passed 16 assertions across the
admissible-cut pilot, its separation hostile, the recovered order, and the
finite arrow-adjunction Hom count. These are correlated family checks, not
16 independent theorem confirmations. The power-set failure and general
source hypotheses are mathematical arguments, not results of that finite
enumeration. No historical generator or large mathematical replay ran.

The frozen investigation shape is:

| Question | Proposal | Exact probe | Feedback |
|---|---|---|---|
| Can a changed finite order retain reconstructible comparison data? | Admissible-cut mutation with retained partition | Six-element cut and seven-element common-upper hostile | Finite mutation/inverse works under all guards; no ordinary object identity or implemented derived functor follows |
| Can local section data be repaired into an actual limit object? | Undercategory-colimit reflector | One-to-two-point arrow; four-vs-two Hom counts; power-set filtered-union hostile | Unit and variance are real data; transition preservation must be separately certified |

Authority levels remain distinct: primary-source theorems are source-scoped;
the two small finite pilots and their displayed arguments are independently
reconstructed; target adapters are proposals. No formal verification is claimed.
Neither source discharges any of the fifteen hard standing-client obligations.
Classical Hodge and discrete-Lie receive no new native-cycle/globalization
proof; categorical Kähler receives no same-object geometric arrow; the
condensed-perfectoid client still needs its named topology/coefficient/limit
comparison. A deep attack is justified only when an actual receiver supplies
the missing typed inputs.

Strongest bounded successor: construct and check one chain-valued admissible-cut
equivalence, preserving its inverse and coefficient category, while keeping the
oplax-section theorem as a separately guarded descent mechanism. These are not
the same kind of equivalence, and neither is an automatic atlas promotion.

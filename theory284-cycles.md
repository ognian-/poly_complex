# Theory284 — an actual total-sweep boundary and a renormalized pencil limit

ADVISORY mathematical reconstruction, pending independent review. Baseline
`98e56028ecf097520d1746e9d0a3da106a7d81a4`; `automatic_promotions=0`.
The design preceded finite execution. Mirror sources are read-only and
pinned in the companion receipt. This is the actual Theory149 rational
surface pencil, NOT the octic Hodge fourfold or its infinity divisor.

## 1. Receiver and orientation

Let S=P1_u x P1_t over C, with distinct finite a,b; set c=a-b!=0 and

    A(t)=(t-a)(t-b),       ell=u/A(t),       f=(t-a)/(t-b).

The finite pencil member is D_L:{u=L A(t)}, L in C*, so ell is literally
the parameter of its total sweep. The graph of the rational map ell:S-->P1
is birational to S, not an unrelated model introduced through shared words.
Distinguish the rational function ell on S from a fixed parameter L.

Use Bolbachan's rational complex Lambda(S,2): in degree j its generators
are proper maps Y->S with dim Y=4-j and a wedge of 4-j nonzero rational
functions on Y. In particular [S,ell wedge f,id] is a legitimate degree2
generator. Its terms of degree3 are proper curves with one nonzero rational
function, and degree4 consists of points. Nothing here permits an entry
identically zero or infinity in a function field.

Our convention is partial(pi wedge v)=v for a uniformizer pi and a unit v.
Writing alpha=pi^m alpha0, beta=pi^n beta0 gives

    partial(alpha wedge beta)=beta0^m / alpha0^n.       (1)

The order-two sign in the usual multiplicative Milnor convention disappears
after tensoring with Q. This convention is implemented by the source
`2311.07567v2/source/main.tex:191-198`. It can differ by a global sign from
an ordering of the native notation {f,r}; use r wedge f below, which gives
the inherited printed functions on D_0 and D_L exactly.

## 2. All divisors of the total primitive

The complete divisor support of ell and f on S is

    div(ell)=U_0-U_infinity-T_a-T_b+2T_infinity,
    div(f)=T_a-T_b,

where U_v={u=v}, T_v={t=v}. This union is SNC already: distinct fibers in
either ruling do not meet and fibers of different rulings meet transversely.
Hence the wedge is strictly regular in the source's sense; no alteration
is needed to define its differential on S.

Applying (1) at every divisor gives

| divisor | ord ell | ord f | tame function |
|---|---:|---:|---|
| U_0 | 1 | 0 | f |
| U_infinity | -1 | 0 | f^-1 |
| T_a | -1 | 1 | c^2/u |
| T_b | -1 | -1 | u/c^2 |
| T_infinity | 2 | 0 | 1 |

At T_a, ell*f=u/(t-b)^2, so the residue is 1/(ell*f)=c^2/u.
At T_b, ell/f=u/(t-a)^2, so the residue is u/c^2. At T_infinity,
f specializes to1. Off the five divisors both valuations vanish. Thus

    d[S,ell wedge f] = Z_infinity^ren
       :=[U_0,f]+[U_infinity,f^-1]
         +[T_a,c^2/u]+[T_b,u/c^2].                    (2)

The last two functions look inverse but belong to DIFFERENT curves.
Discarding them would not leave a closed chain. Their codimension-two
boundaries are exactly

| point | horizontal contribution | vertical contribution | total |
|---|---:|---:|---:|
| (0,a) | +1 | -1 | 0 |
| (0,b) | -1 | +1 | 0 |
| (infinity,a) | -1 | +1 | 0 |
| (infinity,b) | +1 | -1 | 0 |

These are all nonzero incidences. Therefore d^2=0 here by a complete
receiver-local computation, not just by quoting the general theorem.
Each of the four curve/function graphs in (2) is individually admissible
in the one-cube Bloch group z^2(S,1), and the table proves its closedness.
It is a Gersten boundary of the displayed global symbol, so under the
same smooth-surface Gersten interpretation used in Theory149 its CH^2(S,1)
class is zero. We have not exhibited an admissible TWO-cube Bloch primitive;
the direct two-function graph is inadmissible, as proved below.

## 3. An explicit graph resolution, with exceptional residues retained

The rational map ell is represented by

    [U_0 T_1^2 : U_1(T_0-aT_1)(T_0-bT_1)].

Its basepoints are (u,t)=(0,a),(0,b),(infinity,infinity). At the first,
put x=u,y=t-a. Then ell=x/[y(c+y)], f=y/(c+y). The ordinary blowup chart
x=s y gives ell=s/(c+y), f=y/(c+y); the other chart y=w x gives
ell=1/[w(c+wx)]. These are regular P1-valued maps, so one blowup resolves
that basepoint. At (0,b) the same formulas hold with c replaced by b-a
and f replaced by (b-a+y)/y. One blowup again suffices.

At (infinity,infinity), put x=1/u,y=1/t and F(y)=(1-ay)(1-by). Then

    ell=y^2/[x F(y)],             f=(1-ay)/(1-by).

The chart x=s y leaves ell=y/[s F(y)], with one residual basepoint s=y=0.
The other first chart y=w x has ell=w^2 x/F(wx) and no residual basepoint.
Blow up s=y=0. Its charts y=z s and s=z y give, respectively,

    ell=z/[(1-azs)(1-bzs)],      ell=1/[z F(y)].       (3)

Both are regular as maps to P1; at the second exceptional divisor the
first has value z. This proves that FOUR stated point blowups resolve the
actual total graph. The first two exceptional curves carry a varying ell
and f identically0 or infinity; these are legitimate graph components
only in the resolved TOTAL surface, not standalone function-field entries
[E,f] in Lambda. At infinity f has value1, the excluded cube value.

For an additional hostile, blow up ANY of the six crossings U_0/U_infinity
with T_a/T_b/T_infinity. Let x=u or1/u, y=t-a or t-b or1/t, and x=s y.
The nontrivial exceptional tame functions of ell wedge f are

| center | exceptional function, s=x/y |
|---|---|
| (0,a) | c/s |
| (0,b) | s/(b-a) |
| (infinity,a) | c^3 s |
| (infinity,b) | 1/((b-a)^3 s) |
| either u-end, t=infinity | 1 |

The companion derives these from valuations in BOTH charts and verifies
their agreement under s=1/w. They are genuinely nonconstant in the first
four rows and must not be deleted as zero rational functions.

What happens after pushforward to S is different. Each exceptional P1 maps
to one point P of S. For a nonconstant rational g on P1, the proper finite
map g:P1->P1 and the alteration relation identify

    [P1,g,P] = deg(g)[P1,z,P].

Inversion z->1/z over the same point identifies the last generator with
its negative. It is zero over Q. For constant g, a self-map of degree2
identifies the generator with twice itself, so it is also zero. Therefore
every such exceptional term vanishes in Lambda(S,2)_3 AFTER the proper
pushforward and rational quotient. It need not vanish in the complex of
the blowup itself, where the exceptional curve is embedded rather than
contracted. This direct argument is the source's dimension-degeneracy
mechanism (`main.tex:345-383`), not a claim of raw-function vanishing.

Consequently the computed residues are consistent with the alteration
relation for the total primitive. This works for further point blowups
as well: their exceptional curves map to points and the same proof applies.
It neither proves an integral vanishing nor repairs cubical face dimensions.

## 4. The corrected limit really comes from the inherited finite pencil

For fixed L!=0 define

    r_L=u/[u-L A(t)]=ell/(ell-L).

Its tame differential, in the same convention, is exactly

    d[S,r_L wedge f]=[U_0,f]+[D_L,f^-1]=Z_L.           (4)

All other residues are1: at T_a and T_b the function r_L specializes to1;
at T_infinity f specializes to1; along U_infinity r_L is a unit. The
companion checks the complete table, including D_L by the local parameter
u-LA(t). Thus the original generic member is not turned into a nonzero
Lambda class by changing the complex.

Put mu=1/L. On the actual product family S x A1_mu,

    r_mu=mu*ell/(mu*ell-1).

At the generic central divisor mu=0 this has valuation1, whereas f is a
unit. Its tame residue is f on the central surface S. Therefore naive
specialization of the raw wedge is undefined: one entry tends identically
to0. Subtract the explicit parameter wedge BEFORE specialization:

    r_mu wedge f - mu wedge f
          = (r_mu/mu) wedge f,
    (r_mu/mu)|_(mu=0)=-ell.                           (5)

The right-hand wedge has two mu-adic unit entries and specializes to
ell wedge f in the rational complex, since -1 is torsion. Its differential
is exactly the four-curve correction (2). This is a specified, checked
renormalization of PRIMITIVES; it is not an asserted general specialization
functor for improper cycles.

The counterterm changes the generic CHAIN, and that change must be visible.
For fixed mu!=0,

    d[S,mu wedge f]=[T_a,mu^-1]+[T_b,mu],
    d[S,(r_mu/mu) wedge f]
      = Z_(1/mu)+[T_a,mu]+[T_b,mu^-1].                (6)

The difference is a displayed boundary, so the generic Chow/Lambda class
is unchanged, but the chain is not the unmodified original family.
On S x A1_mu the central term [S_(mu=0),f] in the counterterm differential
has boundary +T_a-T_b; the vertical terms have the opposite two residues
at mu=0. This is a second explicit codimension-two reciprocity check.

The naive central divisor of the original pencil is
D_infinity=U_infinity+T_a+T_b. Thus (2) uses the SAME limiting support
together with U_0, but replaces its two meaningless restrictions of f^-1
by the unit-ratio functions c^2/u and u/c^2. The support agreement and
identity (5) are the concrete transfer from the actual family, not just a
model analogy. Changing the parameter mu by a nonzero constant unit can
change the renormalized primitive by a constant wedge f and hence changes
its boundary chain by a decomposable boundary. No canonical chain-level
normalization independent of the parameter is claimed.

## 5. Face and modulus obstructions remain exact

The total two-function graph has dimension2. At generic T_a its coordinates
are ell=infinity,f=0; at generic T_b they are ell=infinity,f=infinity.
These are codimension-two cubical faces met along curves of dimension1,
where properness requires dimension at most0. The four graph blowups are
isomorphisms at those generic points, so the strict transforms still fail.
No point blowup at a basepoint removes a generic codimension-two face.
The corrected closed one-cube chain (2) therefore does not claim that this
particular total two-cube graph is an admissible bounding chain.

For a putative effective modulus containing T_a or T_b with positive
multiplicity, pull the modulus inequality back to the normalized total
graph. At the generic point of either curve, the left side has positive
order, while BOTH pullbacks of the cubical divisors ell=1 and f=1 have
order0. Hence the required inequality has the false form m<=0, m>0.
These orders are unchanged by graph resolution at isolated basepoints.
For a coordinate g with valuation v, the order of the P1-divisor g=1 is
ord(g-1)-min(v,0); the companion checks zero for both coordinates here.

This is a specific failed modulus receiver, not a universal impossibility
for all corrected higher cycles or all pairs. Modulus cycles additionally
retain ordinary face properness; they cannot rescue this graph by name.
Rulling--Saito `1504.02669v2`, lines506-517, supplies exactly those two
conditions. Its lines2238-2255 compare motivic degree d+r with degree d
relative Milnor K. For d=r=2 that is degree4, NOT degrees3 or2 relevant
to the one-cube cycle and its two-cube primitive. No comparison theorem
is invoked outside its range, and hypercohomology is not replaced by the
global homology of the naive modulus complex.

## 6. Source authority, discoveries and residual

Bolbachan `2311.07567v2/source/main.tex`: lines105-149 define the rational
receiver and its ONE-WAY Bloch-to-Lambda map; quasi-isomorphism is a
conjecture. Lines183-198 fix units and tame orientation; lines237-291 fix
strict regularity and differential; lines345-383 give the contracted-term
mechanism; lines804-811 construct the comparison. Its polylog comparison
in lines163-178 is over Spec(field), not the present surface. No reverse
Bloch map or surface polylog comparison has been silently added.

Kimura's semialgebraic moving lemma is not used to produce an algebraic
moving family. Its relative-cycle model, lines1957-1979, is a possible
successor framework with its own SNC/proper-face inputs; it is not a
theorem that the displayed bad graph becomes admissible. All three source
files are pinned; none computes these residues or renormalization for us.

New receiver-local output: the full total-sweep residue chain, all its
codimension-two cancellations, a four-blowup graph resolution, nonzero
exceptional functions with an explicit rational pushforward-vanishing
proof, and a counterterm connecting the inherited finite primitive to the
corrected limiting chain on the actual limiting support. This is productive
partial construction, not just a new name for the old obstruction.

Remaining: an explicit admissible two-cube Bloch representative/family,
a genuinely applicable relative or modulus correction map if wanted, and
any nontrivial class/regulator on a different nonexact receiver. The present
generic and corrected limiting classes are exact; no nonzero invariant,
K1 class, octic transport, integral repair or global hard-gate discharge is
claimed. Candidate-family generation and source proximity never promote it.

Execution note: the inherited apoly-audit4 Python3.11 executable could not
start in this host (missing ELF interpreter). The first invocation exit127
is retained in `theory284-cycles-attempt-001.json`. Available Python3.14.6
with the existing environment's pure-Python SymPy1.14.0 modules ran every
check successfully; no package or mirror modification was needed. The
actual runtime and package path are recorded in the successful JSON.

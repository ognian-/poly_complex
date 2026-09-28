# Theory306 — executable separate-univariate rational native jets

Baseline `7167b0488ef73250facf822c724368dd04055ffe`. Theory305 proved that
the actual subalgebra W_rat of the ordinary completion A-hat may contain
q(C)^-1 for nonzero univariate q, but its executable grammar stopped at
C^-1. This packet supplies a bounded rational-prefix constructor. It does
not add mixed-prefix inverses, s/e inverses, a full-A presentation, or an
oracle for equality/nonzero in the actual coefficient field E. No source
mirror was read; the inherited native realization theorem is a necessary
input to this new executable adapter, not a replay performed as a ritual.

## 1. Native receiver and declared parser

Use the exact Theory304/305 relations

    [s,C]=-u^-1 e², [s,e]=-u C e, eu=-ue, [C,u]=[s,u]=0.

Theory305 constructs q(C)^-1 INSIDE A-hat by lifting the nonzero residue
q(b) and using two-sided geometric inverses. Its independent-prefix theorem
then identifies the e-count-n coefficient space with the localization of
E[X0,...,Xn] at separate univariate denominators. This inherited theorem
supplies actual realization and faithfulness; finite matrix checks alone do
not establish them. Every denominator maps nontrivially under diagonal
evaluation Xi=b, so the prior three-jet coefficient-section obstruction
survives this executable enlargement. No inverse of Xi-Xj is permitted.

The new literal grammar accepts C,Cinv,e,s,u,uinv, polynomial tokens
`{"polynomial":[a0,...,ad]}`, and inverse tokens
`{"inverse":[a0,...,ad]}`. Coefficients are exact bounded integer/rational
literals, q(T)=sum a_i T^i is nonzero, and d<=4. Thus this executable subset
uses Q[T], not every polynomial in E[T]. It accepts words with several such
inverses separated by native e letters and moves s past them with its true
curvature. Precision p is 1..5, there are at most16 terms, eight tokens per
word and48 total tokens. Rational coefficients use the existing bound10^6;
normal-expression and layer budgets are additional explicit refusals.
An inverse of a word such as C-e, a prefix difference, or a supplied free-form
SymPy string is rejected before mathematical execution.

## 2. Prefix normal forms and exact multiplication

A normal term is f(X0,...,Xn,u)s^j with n native e letters. The meaning of
a separated tensor f0(X0)...fn(Xn) is

    f0(C)e f1(C)e ... e fn(C),

with coefficient u on the LEFT. Finite sums give general rational prefix
functions whose denominator factors remain separately univariate. Store
one rational function per (n,j), cancel it exactly, and retain the named
prefix variables: they are not independent commuting native C generators.

Concatenation of an n-prefix function f and an m-prefix function g is

    f(X0,...,Xn,u) g(Xn,...,X_(n+m),(-1)^n u).

It merges exactly one endpoint and transports coefficients by e-parity.
This is the associative tensor-localization multiplication of the reviewed
native presentation; no commutative reordering across an e is performed.

For the derivation delta=[s,-], existing e letters contribute

    -u sum_(i=0)^(n-1) (-1)^i Xi f

in the SAME e-count n. Differentiating the coefficient at prefix i instead
inserts two e letters. Shift all old variables Xj with j>i to X_(j+2), and
let f_left,f_right substitute respectively Xi and X_(i+2) at the old i-slot.
Its contribution in e-count n+2 is

    -(-1)^i/u * (f_left-f_right)/(Xi-X_(i+2)).          (1)

For a monomial c^k this is the finite sum from differentiating its k
factors, so (1) follows by Leibniz. For f=q^-1, the inverse rule
delta(q^-1)=-q^-1 delta(q)q^-1 gives the same rational divided difference.
Products and linear combinations extend the identity to the entire allowed
separate localization. The apparent mixed difference denominator cancels:
for rational P/Q, the numerator P(x)Q(y)-P(y)Q(x) is divisible by x-y.
The remaining denominator is Q(x)Q(y), not x-y. The executable constructor
also factors every final denominator and checks that it uses at most one
prefix variable; the computation retains this native-localization guard.

Finally the Ore product is

    (f s^j)(g s^k)=sum_(r=0)^j binom(j,r) f delta^r(g) s^(j-r+k).

Terms with e-count>=p vanish. Delta never lowers e-count, so truncating
before or after a product/derivative is compatible. The inherited
associative Ore presentation proves the general law; finite associativity
tests provide independent software controls rather than a proof by samples.

## 3. A genuinely new executable inverse

For q(C)=C²+1, the parser now constructs the actual inverse in W_rat and
checks both q q^-1=1 and q^-1 q=1. Its curved commutator is

    [s,(C²+1)^-1]
      =u^-1 (C²+1)^-1(C e²+e² C)(C²+1)^-1.

The corresponding exact e-count-two prefix coefficient is

    (X0+X2)/(u (X0²+1)(X2²+1)).                       (2)

Formula (2) is nonzero as a rational prefix expression and maps to the
actual native receiver through the inherited injectivity theorem. It is
not a Laurent polynomial in X0,X2, so this is a genuine executable
enlargement beyond Theory305's Laurent-C service. An ordinary commutative
derivative -2C/(C²+1)² multiplied by e² would move the right prefix to the
left illegally and does not replace (2).

## Evidence and honest remaining scope

`apoly/theory306_native.py` implements the constructor and
`apoly/test_theory306_native.py` has nine tests. Controls include both inverse
orders for several polynomials, both inverse-derivative identities, parity,
the exact curved relations,64 generator-level associativity triples,
precision compatibility, malformed/mixed denominators, and six finite native
matrix reconstructions. The matrix check uses Theory300's alternating
receiver at explicit rational parameters and compares literal q(C) matrix
inverses with independently reconstructed rational prefix normal forms.
The finite matrices are a companion, not the all-degree native injection
proof. `theory306-native.json` freezes the deterministic receipt.

All nine initial native tests pass in0.713s in the audited `apoly-audit4`
interpreter through `glibc-local-run`, bytecode disabled. Main-agent
adjudication and independent review remain separate. The callable grammar
does not handle arbitrary E-coefficient polynomial syntax, mixed denominators,
general rational functions of s,C, all conormal directions of A, or solid
completion. Its coefficient shadow is Laurent Q[u], not an E nonzero oracle.
`automatic_promotions=0`; no atlas or grammar files are changed by this packet.

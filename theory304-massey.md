# Theory304 — literal Heisenberg triple sets and a complex lattice guard

Authority: independently reconstructed finite mathematics and explicit native
geometry, with inherited Theory299 topological input identified below. The code
is an exact rational checker, not a formal proof or automatic atlas promotion.
Baseline `1e4646c5e02f3f5e6da64ddc0c2181cb1a5788e3`; `automatic_promotions=0`.

## 1. Inherited result and the actual delta

Theory299-native §4 already constructed the compact real Heisenberg quotient,
proved its invariant forms compute de Rham cohomology, and exhibited
`<a,b,a>={2[ac_old]}` for `dc_old=-ab`. No new discovery of Heisenberg
nonformality is claimed here. We set `c=-c_old`, so `dc=ab`. The new finite
constructor accepts literal closed one-forms, calculates their entire triple
Massey set, and rejects an undefined product. The geometric extension is the
circle product with a fixed invariant integrable complex structure and an
exact holomorphic-versus-lattice-preserving scaling test.

The two literature inputs are distinct. 2609.26768 supplies a degree-eight
**a-Massey** source mechanism: kill full indeterminacy, then pair with a closed
complement. It does not identify our ordinary triple with that operation.
2609.31516 supplies the source theorem that a holomorphic map of complex
nilmanifolds admits a holomorphic affine lift `R_h composed with Phi`, with
`Phi(Gamma) subset Lambda`. This necessary shape does not make every
lattice-preserving homomorphism holomorphic. Our diagonal maps below are
checked directly without using that classification as a converse.

## 2. Full triple set, not one representative

Over Q let `A=Lambda(a,b,c)`, all generators of degree one, with
`da=db=0`, `dc=ab`. Its differential ranks are `(0,1,0)` and its cohomology
bases are `1`; `a,b`; `ac,bc`; `abc`. In degree one there are no boundaries.
In degree two the only boundaries are multiples of `ab`.

Our degree-one convention is `dU=xy`, `dV=yz`, representative `xV+Uz`.
Indeed `d(xV+Uz)=-xyz+xyz=0`. For `<a,a,b>`, choose `U=0,V=c` and obtain
`ac`. Every defining system is

    U=u_a a+u_b b,       V=c+v_a a+v_b b.

Its representative is `ac+(v_b+u_a)ab`. Thus the entire product is the
singleton `{[ac]}`, not merely a set containing a nonzero class. Equivalently
the full indeterminacy `[a]H1+H1[b]` is zero. The class `[ac]` survives because
`ac` is not a multiple of the sole boundary `ab`.

Now tensor with `Lambda(t)`, `dt=0`. The Betti numbers become `(1,3,4,3,1)`;
`H1=<a,b,t>` and `H2=<ac,bc,at,bt>`. All defining systems are now

    U=u_a a+u_b b+u_t t,
    V=c+v_a a+v_b b+v_t t,
    xV+Uz = ac+(v_b+u_a)ab+v_t at-u_t bt.

Therefore

    <[a],[a],[b]> = [ac]+span_Q([at],[bt]).

The indeterminacy has dimension two, but zero is still excluded. This is an
important distinction from the original three-dimensional receiver. A hostile
control is `<a,0,b>`: it contains `[at]` using `U=0,V=t`, yet also contains
zero using `U=V=0`. A nonzero chosen representative is not a nonformality test.

For arbitrary supplied closed one-forms the checker solves the two primitive
equations exactly. Their complete solution spaces are affine translates of
`Z1=H1`; applying `x(-)+(-)z` and quotienting by all degree-two boundaries
therefore calculates the whole indeterminacy. A rank test decides whether
the representative lies in that indeterminacy subspace. There is no bounded
enumeration substituted for the full set of defining systems.

## 3. Native realization, orientation and complex structure

Use the simply connected group `G=R4` with multiplication

    (x,y,z,t)(x',y',z',t')
      =(x+x',y+y',z+z'+x y',t+t').

Its integer points form the lattice `Gamma`. The quotient is the actual
Heisenberg nilmanifold of Theory299 times `S1`, with invariant forms
`a=dx`, `b=dy`, `c=x dy-dz`, and `t=dt`. The repeated letter denotes the
coordinate and its one-form in the last expression only. The action has the
same twisted face gluing as Theory299. Its compactness and de Rham model are
inherited from that explicit quotient; tensoring its quasi-isomorphism with
the circle model gives the displayed product cohomology. Alternatively,
Nomizu's theorem gives the invariant-model comparison, but no new blanket
classification is needed here.

The embedded torus `y=0`, circle coordinate fixed, has `ac=-dx dz` and
`at=bt=0`. Give it orientation `dz wedge dx`; its pairing with every class
in our Massey affine set is one. The torus detects the class only after the
full indeterminacy computation. Thus the obstruction also survives in actual
smooth forms; the standard Massey-formality obstruction rules out de Rham
formality. Its existence on the product is not a new proof of the inherited
three-dimensional nonformality theorem.

Set `omega1=a+i b`, `omega2=c+i t`, declaring these to be (1,0)-forms.
Their real and imaginary parts are a coframe and

    d omega1=0,      d omega2=ab=(i/2) omega1 wedge conjugate(omega1).

There is no (0,2) component, so the invariant almost complex structure is
integrable and descends under the left lattice action. This is a compact
complex nilmanifold of real dimension four, not a complex structure on the
odd-dimensional Heisenberg manifold. On cotangent vectors,
`J*a=-b,J*b=a,J*c=-t,J*t=c`. The native complex receiver is not a general
Torelli or complex-moduli classification.

## 4. Exact lattice map and hostile control

For nonzero integers `p,q,s` define

    F_(p,q,s)(x,y,z,t)=(p x,q y,pq z,s t).

The group law verifies it is a homomorphism; integer coordinates show that
it maps Gamma into Gamma. It is a real-group automorphism but usually not
an automorphism of the lattice. On the compact quotient it is a covering
of degree `|p q (pq) s|`; this follows either from the lattice index or from
the invariant volume pullback. Its cotangent pullback is
`D=diag(p,q,pq,s)`. Because it is a group homomorphism between left-invariant
complex structures, holomorphicity is equivalent to `D J*=J* D`, namely

    p=q,             s=pq.

Thus `F_(m,m,m^2)` is holomorphic and has degree `m^6`; `m=2` gives degree
64. In contrast `(p,q,pq,s)=(2,1,2,2)` preserves the lattice and is a
degree-eight covering but fails the horizontal complex-line test.
The constructor bounds each of the four integer scales by absolute value64;
the written argument proves the displayed family for all nonzero integers.
The code does not claim to enumerate all holomorphic maps or affine lifts.

## 5. Constructor, validation and debt

`apoly/theory304_massey.py:construct` takes exactly the keys `coefficient`,
`circle`, `triple`, and optionally `scaling`. Coefficients must be Q, numbers
must be integers or rational strings, triple rows have length3 or4, and
all inputs must be closed with adjacent products exact. Unknown fields,
floating values, undeclared integral receivers, failed group-law scaling,
and complex scaling without the circle are rejected. The two CE algebras
have total dimensions8 and16; this is a literal bounded receiver, not an
arbitrary atlas-record-to-port binding.

Run:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest test_theory304_massey -v

The tests include exhaustive basis-pair Leibniz/graded-commutativity checks,
all basis `d²` checks, Betti numbers, both whole indeterminacies, the
zero-containing hostile Massey set, literal input rejection, complex
integrability, and lattice-map separation. The first environment attempts
failed before tests because system Python lacks SymPy and the Conda binary
needs the local glibc runner; the runner changes directory, so absolute paths
and `PYTHONPATH` are required. These were invocation failures, not mathematical
test failures.

Residuals: literal ordered simplicial comparison and old shifted-sign adapter;
native-H or infinite-word completion; comparison of Theory303 curvature with
any higher product; BG-family transport; classification beyond the diagonal
map family. No broad benchmark gate or AC claim is discharged. Source claims
and their precise contracts are in theory304-corpus-agent.md/.json.

# Theory 249 — finite-target FilteredSPC certificate

`FilteredSPC` is the name of this new filtered-dependency certificate;
`SPC` alone already denotes shrink-packet composition elsewhere in the
repository. The [handoff](/home/ogi-agent/tmp/filtered-spc-handoff.md) and
its [commit-pinned manuscript](https://raw.githubusercontent.com/mikecreation/ZotBot/8d24c0f819c550c87eca4d60e522198859d03b75/research/navier-stokes-spc/paper/main.tex)
inspired the distinction between same-grade solving and positive-grade
returns. No conditional Navier–Stokes estimate is imported. The
[advisory proof and client packet](theory249-filtered-spc-agent.md)
contains the full mathematical derivation; this record adjudicates its
scope. The source pins are in [the plan](theory249-plan.md).

Let \(X\) be a filtered abelian group with decreasing \(F^rX\), and
consider \(x=b+D_0x+R(x)\) on an invariant domain \(B\). A finite typed
same-grade dependency DAG is useful **only when each diagonal/local
problem is solved**. In the additive off-diagonal case, the resulting
filtration-preserving \(D_0\) is nilpotent, and
\(S_0=(1-D_0)^{-1}=\sum_{j<m}D_0^j\). Require an effective quotient
\(X/F^AX\) for the requested grade and a uniform difference gain

\[
x-y\in F^rX\quad\Longrightarrow\quad
R(x)-R(y)\in F^{r+\delta}X,\qquad \delta\ge1,
\]

on admissible points. Put \(T(x)=S_0(b+R(x))\). If \(T(B)\subseteq B\)
and \(T(x_0)-x_0\in F^{r_0}X\), induction gives
\(x_{n+1}-x_n\in F^{r_0+n\delta}X\). At any finite target \(A\),
\(N\ge\max(0,\lceil(A-r_0)/\delta\rceil)\) gives a stable class
\([x_N]\in X/F^AX\) and \(x_N-T(x_N)\in F^AX\). If \(D_0\) preserves
the target filtration, the original equation residual also lies in
\(F^AX\). Completion and separatedness, a closed invariant domain, and
a common starting bound are *additional* conditions for a unique formal
limit; analytic convergence and native geometric realization do not
follow. Effectivity requires actual quotient presentations and terminating
local solvers, not just the abstract filtration.

[`FilteredSPC249.lean`](env-lean/EnvLean/FilteredSPC249.lean) kernel-checks
the finite horizontal solver/uniqueness, gain composition, residual and
stable-tail statements. It also proves a separate weighted-path lemma:
when zero-weight edges strictly ascend an \(n\)-rank potential, every
path of total weight \(<A\) has length \(<nA\). This retains the path
object and does not quotient parallel histories. The complete-limit
corollary and geometric clients are *not* formalized.

Two unlike receiver-local examples pass the
[exact client receipt](theory249-filtered-clients.json):

- In \(\mathbf Q[[t]]\), the frozen-derivative lift
  \(u\mapsto(t-u^2)/2\) on \(t\mathbf Q[[t]]\) has gain one; three
  iterations solve \((1+u)^2=1+t\) modulo \(t^4\).
- In a two-term contractible chain pair, the perturbation return
  \(z\mapsto e-h\Delta z\) has gain one and finite target transfer
  \(D z_3\equiv(-t^2+t^3)f\pmod{t^4}\). Basis checks verify
  \(D^2=0\) and \(dh+hd=1-ip\) in this example.

These do not establish general Hensel or homological perturbation
theorems. The [mirrored Han finite-poset source](theory249-corpus-surprise-agent.md)
offers an independent all-path transfer comparison, but its complex
Moore–Penrose splitting is not an integral Smith solver or an automatic
proof-forest quotient. Resonant Poincaré–Dulac and obstructed
Maurer–Cartan examples return named residuals, not fake fillers. An
unsolved diagonal, near-unit squaring, zero gain, nonuniform gains and a
multiple root are explicit hostile controls.

The Matrix–Schubert ETP archive has a well-founded leading-term order,
**not** a certified positive additive return filtration. It therefore
remains a no-FilteredSPC instance at this scope. Its 256 complete routes,
34 critical-peak cells and 46 parallel comparisons remain available to
lossless search; the omitted `1342` generator still has nonzero remainder.
This negative certificate may be reopened if a receiver-local grade,
effective quotient and difference gain are constructed. The theorem's
portable contribution is a checkable finite-target interface, not a
universal compression of all terminating proofs. `automatic_promotions=0`.

# Theory335 — conditioned uniform/source challenge

This is the second, explicitly **conditioned** role of the fresh
`/root/t335_blind_halo` agent. The blind packet remains unchanged:
JSON SHA256 `aeb3d40a86513e781e0d718737e54f2472e1eaf4bb604b95320ee70060e13dd0`;
Markdown SHA256 `9aa9c13a2d796d12c1f09f54bb0c6a791c44634d3a64ab9c30b79b5893e2e8ff`.
Only existing read-only mirror files were consumed. `automatic_promotions=0`;
all source mechanisms and native proposals remain advisory for main adjudication.

## 1. AB6 is independent-stage exchange, not a common support bound

Brav–Konovalov, *Beilinson-Parshin adeles via solid algebraic geometry*,
2403.08472v3, `general_solid.tex` was read in full. Its archive SHA256 is
`220b7f33232e66e06b144fb1fd805abd15c1e26bdd4647e590d640deb6035611`;
TeX SHA256
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
Exact passage pins and labels are in the companion JSON.

The section starts with a static commutative A finite type over Z. Its discrete
embedding into solid modules is explicitly not infinite-product preserving.
The derived AB6 formula takes its colimit over the **full product**
of the filtered indexing categories I_j; it permits independent choices i_j.
The subsequent compact tensor/product lemma additionally requires compact C
and a uniform cohomological upper bound on every M_j. Complete t-structure,
exact products/filtered colimits and controlled compact/truncation approximations
are the proof mechanism.

Cheap falsifier: the diagonal N into N^N is not cofinal, since the tuple i_j=j
has no common bound. In the ordinary support model, the row family e_j lies in
product_j colim_n k^{0..n} but not colim_n product_j k^{0..n}. This does not
refute the correctly indexed source result. It prevents silently replacing
independent stages by a common finite support bound.

Neither compactness of the topological parameter T nor finite support of each
value proves compactness of a solid object. Native A=F_ell[[x]] is not directly
the source's finite-type A. A category/analytic-ring extension and actual
section/product maps remain missing.

## 2. Norm-stack convergence has real receiver guards

Hauck, *Locally analytic representations in mixed characteristic via stacks*,
2609.28141v2, was read at the norm-stack, active contraction, Mahler evaluation,
finite-ball decomposition and supporting valuation passages. Archive SHA256:
`00f9acf856d667fbcd022be9da2d2bec02e385c8dbdc0a520ac6c6c3a1cd108a`;
TeX SHA256:
`b5748d2e7aa5e7a5abba05c8659ae8328193d1d4f44888e4658bd0d43f0f66bf`.
No full-paper/six-functor audit is claimed.

The source norm is analytic-stack data, not an arbitrary metric on section
modules. The active extra codegeneracy selects matching exponents and drops
one exponent coordinate; its convergence check uses a nonincreasing absolute
exponent cost. The analogous earlier proof is inside a disabled comment.
The printed active coefficient loses its m index on the right; a literal
formula compiler must reject or explicitly repair this source notation.

The more substantial portable mechanism is the genuine Mahler/radius
construction. Input coefficients have positive linear pi-adic decay. Evaluation
and the finite p-coset inverse are constructed after base change to the ring
containing p^k/pi as a powerbounded element. The inverse coefficients b_mn vanish
outside n<=(m-a)/p and satisfy

    v_p(b_mn) >= (m-pn)/(p-1)-1.

With v_pi(c_n)>=epsilon*n-C and epsilon<1/k, this yields output growth
at least epsilon*m/p-C'. Completed/separated targets and dense-basis inverse
identities are indispensable. Formal series, radius terminology or source
proximity do not provide native convergence by themselves.

There is a source-index caution: the evaluation proof writes total binomial
degree |j|=n, while its appendix permits |j|<=n. The exact identity

    binom(2x,2) = 4 binom(x,2) + binom(x,1)

rejects equality at p=2,n=2. The convergence mechanism can be reconstructed
without this equality: integral expansion coefficients and the p^k/pi
conversion give a uniform outer-n valuation lower bound v_pi(a_n)→infinity;
the weighted digit-position estimate controls the inner tail. This is an
advisory repair, not an unqualified source-verified formula or authority upgrade.
The native ordinary-support image theorem does not depend on these passages.

## 3. Independent native check of the communicated image criterion

For the same compact ordinary-section receiver as Theory334, the communicated
criterion is sound:

    [q] in im(F)
      iff exists weak c and uniform inner bounds b_r
          such that for every t, eventually in r,
          support(q_r(t)-c(t)) is contained in [0,b_r].

Necessity: write q-u=w+Delta(c). Compactness gives each discrete-continuous u_r
a finite image and hence one inner-support bound b_r valid for all t. The weak
support correction w eventually vanishes at each fixed t.

Sufficiency: take u_r=P_{b_r}(q_r-c). A finite collection of continuous discrete
inner coordinates is discrete-continuous, so u_r is a genuine uniform row.
The residual w_r=q_r-c-u_r is weak-continuous and pointwise eventually zero
in r; therefore its coordinatewise-continuous map lands in W^w with the subspace
topology. This constructs the full quotient decomposition, including the weak
diagonal, rather than testing a finite prefix.

Keep the quantifiers: b_r is uniform in t; the eventual cutoff may depend on t.
One global outer cutoff, one bounded b, or finitely tested points is a different
claim. This review reconstructs the root-message sketch; exact root-file
version review is pending and will be appended separately.

## 4. Uncountable parameter, genuine nonzero positive family

Fix one coordinate s of T=(omega+1)^N and nonzero d. For finite n=t_s let

    q_r=e_{n+r}d,
    u_r=q_r if n<=r, otherwise 0,
    b_r=2r,

and set q_r=u_r=0 when n=infinity. Weak-coordinate continuity follows from
clopen singleton cylinders. Each u_r has finite clopen support in n and finite
image, so it is discrete-continuous with inner support at most 2r. At each
finite n, q_r-u_r=0 for r>=n; at infinity it always vanishes. Hence the correction
is a real W^w section and supplies the uniform lift.

The weak class is nonzero: at t_s=0, its values e_r d cannot eventually agree
with one finite-inner-support diagonal value. Thus this is a nonzero image
family on an uncountable parameter, not universal surjectivity.

A useful family-level extension is common countable factorization: if all rows
pull back along one continuous f:T→S with S countable compact, pull back the
Theory334 lift on S. Separate countable factorization for each row is not
enough—the independent-coordinate escape family is its cheapest falsifier.

## 5. Missing solid adapter and closure of this source scope

The two sources suggest respecting independent stages and proving convergence
in an actual completion. They do not identify ordinary Hu/Hw with a solid
derived quotient or construct a perfectoid realization. Required inputs remain
an analytic/solid A; compatible incarnations of D^u,D^w,W^u,W^w; actual section,
product, support, diagonal and Roos/derived-limit comparisons; category-local
exactness/completion and functoriality; then any finite-free or perfectoid target.

The four condensed-perfectoid gates stay open. No mirror mutation, download,
atlas/grammar change, commit or child agent occurred. Root independently reads
the pinned sources before authoritative integration (required; not certified by
this advisory packet).

## 6. Root-origin strengthening: remove c from the image criterion

After the source packet was drafted, root supplied a stronger theorem and
withdrew an initial claim in its own unfrozen draft that weak c was essential
for necessity. The earlier c-dependent iff above remains true but is not the
strongest result. This append-only receipt independently reconstructs the
correction; agreement among agents is not its authority.

For any c in Xw define the actual A-linear finite-projection sequence

    S(c)_r=P_r c.

Every S(c)_r is discrete-continuous: it retains finitely many discrete inner
coordinates. At each fixed t, c(t) has finite inner support, so
c(t)-P_r c(t)=0 for all sufficiently large r. The coordinate-continuous residual
therefore belongs to Ww. Consequently Delta(c)-S(c) lies in Ww, and S(c) absorbs
the weak diagonal in the image problem without identifying preimages.

The exact compact criterion becomes

    [q] in im(F)
      iff exists b_r, for every t eventually in r,
          support(q_r(t)) is contained in [0,b_r].

Necessity: in q=u+w+Delta(c), choose b'_r=max(b^u_r,r). At each t, eventually
w_r(t)=0 and r covers the finite support of c(t), so q_r(t) is supported within
b'_r. Sufficiency is the direct constructor u_r=P_{b_r}q_r; its residual is
pointwise outer-finite and weak-continuous. The same independent b_r and
point-dependent eventual cutoff guards remain; compactness is needed for
necessity to bound every uniform row. It is not a claim for arbitrary
noncompact parameters or solid sections.

There is a distinct preimage/kernel statement. F([S(c)])=0. In fact, for compact
T, [S(c)]=0 in Hu exactly when c belongs to Xu. If c is uniform, compactness
gives one global inner bound and S(c)-Delta(c) has globally finite outer
support. Conversely, if S(c)=v+Delta(a) with v in Wu and a in Xu, then compactness
forces v to vanish in all sufficiently large outer rows. Thus P_r c=a as
sections for all large r, and their pointwise eventual values force c=a, hence
c is uniform. A nonuniform weak c gives a genuinely nonzero kernel class.

Accordingly, the original representative-with-diagonal lift and the
absorbed-diagonal lift may differ by [S(c)] and must not be collapsed. This
agrees with the inherited compact split kernel by explicit mathematics, not
by importing its name. Source product/valuation mechanisms still do not
supply the missing solid adapter or discharge a standing hard gate.

## 7. Version-pinned skeptical native-file receipt

Read the complete proof, backend and tests at SHA256, respectively:

    c5ddddf7add19a3fd538747770759930e9389666262814d10ac7c495bb175539
    092b88438b9d43ae61b46a1e3c5dbf454f4ca36401f38c97debbae9325662833
    d5ea33f1bd37e3b2b77d5e81bfbc9c2990c2615b08fa7da3181d55801bbe5113

The complete ordinary-compact arguments reconstruct correctly, including
representative invariance, the nonzero S(c) kernel distinction and the
common/independent parameter separator. The new native suite ran read-only:
12/12 tests pass. Its finite values do not certify generic continuity or
replace the written all-point proof. Blind packet hashes were rechecked intact.

One backend completeness suggestion was sent to root: the representative-change
route emits an absorbed weak residual but only one named point outer bound,
which belongs to the original residual. For default n=3 and c supported at
inner index5, the original bound is2 while the absorbed residual persists at
r=3,4. Keep a separate absorbed bound max(original_bound,max_inner(c)-1) and
test both. This is not a false original-residual bound or a fatal theorem issue;
it is unresolved in the exact reviewed backend version. No colleague file was
edited. A later receipt should pin and verify any root correction.

## 8. Final root-correction rereview

The earlier version/issue receipt is preserved. Root's corrected proof,
backend and test SHA256 are now, respectively:

    f967ca1b984a94851fd81d307613dbb454dbb1954627b46abcf15444f5069e74
    4e26f8cfbf2afccc258fcb89f0939ff877b5db1e408d18d2c92842187b7a9e3e
    fbec3c3d7f62109fa2f4d675b77163ef50dce408220a0856389e1d16df12f616

The backend now explicitly retains original bound2 and absorbed bound4; the
added test checks r3 and the distinct lift formulas. The prior completeness
issue is resolved. The final suite passes13/13. This rerun is the same
mathematical family, not an independent calibration/training sample.

The added noncompact hostile example is exact: on T=N^N with the discrete
topology every q_r(t)=e_(t_r)d is uniform-continuous and q is its own lift,
but for any b_r the single point t_r=b_r+1 violates the eventual support
condition at every r. Thus compactness is genuinely necessary for the stated
necessity direction, without broadening the backend to noncompact inputs.

No unresolved issue was found in this native receiver. The fixed category,
topology, support axes, preimage ambiguity and all standing/solid debts remain.

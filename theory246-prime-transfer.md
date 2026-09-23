# Theory 246 — conditional adaptive normality transfer with addressed boundaries

This is an elementary **implication theorem**, not a proof of its analytic
hypothesis.  Fix an integer base \(b\in\mathbf Z_{\ge2}\),
\(0<\gamma<1/2\), \(C>0\), and one
sequence \(P_k\in\mathbf Z[x]\) with \(\deg P_k=k\) and coefficient height
\(H_k\le e^{Ck^2}\).  At each prime \(p\) an adversary may select any
\(1\le k_p\le K(p+2):=\max(1,\lfloor(\log(p+2))^\gamma\rfloor)\), even
using earlier digits or the value at \(p\).  Write \([|P_{k_p}(p)|]_b\)
for the ordinary nonnegative base-\(b\) numeral, with \([0]_b=0\), and
concatenate these numerals in increasing prime order.

For a fixed base-\(b\) word \(w\) of length \(r\) and tolerance
\(\varepsilon>0\), let \(\nu_w(n)\) count overlapping internal occurrences
of \(w\) in the numeral of \(|n|\), and let
\[
E_k(X;w,\varepsilon)=\left\{1\le m\le X:
\left|\nu_w(P_k(m))-b^{-r}\ell_b(|P_k(m)|)\right|
>\varepsilon\ell_b(|P_k(m)|)\right\}.                 \tag{1}
\]
Here \(\ell_b\) is numeral length.  A sufficient analytic hypothesis is
\[
\boxed{\sum_{1\le k\le K(X+2)} k\,#E_k(X;w,\varepsilon)
=o(X/\log X)}                                         \tag{U}
\]
for every \(w\) and every positive rational \(\varepsilon\).  The
\(X+2\) in the upper limit is deliberate: replacing it by \(K(X)\) can
miss a floor jump allowed by the selector near \(X\).

## Transfer theorem

**Theorem.** Under the conditions above, (U) implies that the concatenated
real is normal to base \(b\) for **every** admissible adaptive selector.

**Proof.** The leading coefficient of \(P_k\) is a nonzero integer, so has
absolute value at least one.  If \(p>2H_k+1\), the geometric-series bound
on lower coefficients gives
\[
\tfrac12p^k\le |P_k(p)|\le2H_kp^k,
\qquad
\ell_b(|P_k(p)|)=k\log_b p+O_{b,C}(k^2+1).       \tag{2}
\]
Because \(k\le(\log(p+2))^\gamma\) and \(2\gamma<1\), the first condition
holds uniformly after a fixed prime threshold.  Thus zeros and sign
changes at small starts have finite total digit mass.  By the prime number
theorem and \(k_p\ge1\), total *completed* digit length up to \(X\) is
\[
L(X)=\sum_{p\le X}\ell_b(|P_{k_p}(p)|)\ge c_{b}X
\quad(X\text{ large}),                                  \tag{3}
\]
regardless of the selector.

For a fixed \(w,\varepsilon\), the completed blocks selected from their
bad sets have total digit length at most
\[
O_{b,C}(\log X)
\sum_{k\le K(X+2)} k\,#E_k(X;w,\varepsilon)=o(X).  \tag{4}
\]
Each good block's internal discrepancy is at most
\(\varepsilon\) times its own length.  At most \(r-1\) occurrences of
\(w\) start close enough to each boundary to cross it, so all boundary
corrections are \(O_r(\pi(X))=o(X)\).  A prefix ending inside the next
block differs by at most its length; the next prime is at most \(2X\)
by Bertrand's bound, and (2) makes that length
\(O((\log X)^{1+\gamma}+(\log X)^{2\gamma})=o(X)\).
Divide by \(L(X)\), take \(X\to\infty\), and then let rational
\(\varepsilon\downarrow0\).  This gives the frequency \(b^{-r}\)
for each word \(w\), including arbitrary digit-prefix cutoffs. ∎

The genuinely weaker, prime-local sufficient condition is
\[
\sum_{p\le X}
\max_{\substack{k\le K(p+2)\\p\in E_k(X;w,\varepsilon)}}
\ell_b(|P_k(p)|)=o(X),                               \tag{U}_{\rm prime}
\]
with an empty maximum interpreted as zero.  It considers only actual
prime starts and takes the worst admissible option rather than summing
all options; the same proof applies.  A convenient stronger surrogate is
\(\sum_{p\le X}\max_{k\le K(p+2)}k\,1_{p\in E_k}
=o(X/\log X)\).  Neither condition is currently established for the
target growing family.

The argument is robust to negative leading coefficients because of the
absolute-value convention.  Without a coefficient-height guard, it fails:
an index-dependent family \(F_n(x)=b^n x\) pads every numeral with \(n\)
zeros and can overwhelm the digit stream.  Treating every numeral as a
separate word and ignoring the concatenation boundaries is also wrong;
the explicit \(O_r(\pi(X))\) term is what makes the global observer legal.
The finite boundary and rising-factorial checks in
[`theory246-prime-transfer.json`](theory246-prime-transfer.json) are hostile
controls, not evidence for (U).

For clarity, the logical status is
\[
\text{proved elementary length/boundary transfer}
\quad+\quad\text{unproved uniform exceptional-mass input}
\quad\Longrightarrow\quad\text{conditional normality}.  \tag{5}
\]
The \(1/2\) threshold is a sufficient **elementary height/length** range,
not a claimed analytic normality range.  The handoff's \(\gamma<1/3\)
remains an unproved candidate for an analytic argument, not a theorem.

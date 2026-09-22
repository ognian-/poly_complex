# A local Mellin–Fourier period that remembers the selected 49 directions

Work in the analytic germ used by Theory 240,
\[
 f=x^2+y_1^8+y_2^8+y_3^8+y_4^8=t,
 \qquad \zeta=e^{2\pi i/8}.
\]
Its four-variable degree-12 Jacobian middle band contains the **selected**
49-dimensional tensor packet
\[
 U=\operatorname{span}_{\mathbb C}
 \{p_{ab}=y_1^a y_2^{6-a}y_3^b y_4^{6-b}:0\leq a,b\leq6\}.
\]
The two binary degree-six factors are the same seven-dimensional factors as
the labelled plane-difference augmentation packet. This is a local analytic
receiver on the named collision; it is not the whole 231-dimensional middle
minus-one band or the whole 301-dimensional minus-one eigenspace.

For an eighth-power coordinate, let `R_m` be the ray from zero to infinity in
direction `zeta^m`, oriented away from zero. Put `C_m=R_m-R_(m+1)`; for the
square coordinate put `C_x=R_+-R_-`, with both rays oriented away from zero.
The product of these five differences is a rapid-decay chain. Every finite
coordinate-boundary face occurs twice with opposite coefficients. Since each
eighth power and the square is nonnegative real on its chosen rays, the slice
`delta_mn(t)` of the product chain by `f=t>0` is compact. The same cancellation
of coordinate faces makes it a closed real four-cycle in the smooth local
Milnor fibre. Use phases `m` for `y1`, `n` for `y3`, and zero for `y2,y4`.

For `P=sum c_ab p_ab` and `Re(lambda)>0`, integrate the holomorphic top form
over the product difference chain:
\[
 L_{mn}(P;\lambda)=\int_{C_x\times C_m\times C_0\times C_n\times C_0}
       P(y)e^{-\lambda f}\,dx\,dy_1\cdots dy_4.
\]
The elementary substitution `u=lambda*r^d` gives
`int_0^infty r^(k-1)e^(-lambda*r^d)dr=Gamma(k/d)lambda^(-k/d)/d`.
Consequently, with
`k=(a+1,7-a,b+1,7-b)`, all `k_i` lie in `{1,...,7}` and
\[
 L_{mn}(P;\lambda)=\frac{\Gamma(1/2)}{8^4}\lambda^{-5/2}
 \sum_{a,b=0}^6 c_{ab}\,
 \prod_{i=1}^4\bigl((1-\zeta^{k_i})\Gamma(k_i/8)\bigr)
 \zeta^{m(a+1)+n(b+1)}.\tag{1}
\]
The factor two from `C_x` cancels the `1/2` in the square integral. Every
Gamma and difference-ray factor in (1) is nonzero. The total Laplace exponent
is `1/2+sum(k_i)/8=5/2`, independently of `a,b`.

Character orthogonality now gives an **exact inverse**. For each `a,b`,
\[
 \frac1{64}\sum_{m,n=0}^7
 \zeta^{-m(a+1)-n(b+1)}L_{mn}(P;1)
 =c_{ab}\frac{\Gamma(1/2)}{8^4}
   \prod_i(1-\zeta^{k_i})\Gamma(k_i/8).\tag{2}
\]
Thus the 64 addressed local periods separate all 49 coordinates of `U`.
Their unweighted phase average is **zero** on every `P in U`: the two
frequencies lie in `{1,...,7}`, so both character sums vanish. This is a
literal fold with rank-zero averaged observer and a rank-49 Fourier response
complement, not a rank-only analogy.

Slicing the product chain by `f=t` and using the Gelfand–Leray form gives
\[
 L_{mn}(P;\lambda)=\int_0^\infty e^{-\lambda t}
 J_{mn}(P;t)\,dt,
 \qquad
 J_{mn}(P;t)=\frac{L_{mn}(P;1)}{\Gamma(5/2)}t^{3/2}.\tag{3}
\]
Weighted radial scaling of the fibre independently yields the exponent
`1/2+16/8-1=3/2`. Analytic continuation around `t=0` multiplies (3) by
`-1`; after `t=s^2` it is odd in `s`, and after `t=r^8` it is `r^12`, on
which `r -> zeta*r` also acts by `-1`. This exactly matches the deck-sign
character of the selected collision packet at the level of the **local**
period observer.

Equation (1) is a Gamma-factor/Mellin packet, not a Fox H claim. No ordered
Mellin–Barnes contour, global octic period, relative regulator, rational
structure, or filtered `Q(2)` comparison follows merely from (1)–(3).
In particular, these collision periods do not compute Theory 241's
second-IVHS Hessian at a smooth split octic: a same-family Gauss–Manin
comparison would be needed. A source-scoped multivariate `V`-filtration
adapter may later transport this packet through the semistable model, with
proper-pushforward, branch, and Tate guards retained.

The exact finite character and exponent checks are in
[`theory242-mellin-fourier.json`](theory242-mellin-fourier.json) and
[`apoly/theory242_mellin_fourier.py`](apoly/theory242_mellin_fourier.py).

**Authority:** the product integral, character orthogonality, finite-fibre
slice cancellation, and scaling are local mathematical derivations. The
identification with the globally selected Chow/filtered family remains a
separate typed obligation. **Hostile controls:** averaging phases, dropping
one difference-ray closure, conflating the 49 and 301 eigenspaces, or naming
the Gamma packet Fox H without a contour all invalidate stronger conclusions.

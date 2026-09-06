# Curved coefficient transport and local-system boundary

Status: proved for linear category extensions and groupoid extensions. Date:
2026-09-06.

## Kernel ideals carry curved whiskering

For the extension \(q:\mathcal E\to\mathcal B\), normalized section \(s\),
and kernel ideal \(I\), define left and right whiskering by

\[
 L_g(\xi)=s(g)\xi,
 \qquad R_f(\xi)=\xi s(f).
\]

The types are inherited from composition in \(\mathcal E\).  They obey

\[
 L_hL_g(\xi)-L_{hg}(\xi)=\kappa_s(h,g)\xi,
\tag{CT.1}
\]

\[
 R_eR_f(\xi)-R_{fe}(\xi)=\xi\kappa_s(f,e),
\tag{CT.2}
\]

and the mixed square commutes exactly:

\[
 L_gR_f(\xi)=R_fL_g(\xi).
\tag{CT.3}
\]

Thus the coefficient transport of a general section is itself curved.  The
four-term identity of Work 1524 is precisely its compatibility law.

## Square-zero theorem

If \(I^2=0\), the right sides of (CT.1) and (CT.2) vanish.  Moreover replacing
\(s\) by \(s+a\) does not change either action, because \(a\xi=\xi a=0\).
The kernel therefore becomes a section-independent bimodule, equivalently a
natural system on the factorization category of \(\mathcal B\), and
\(\kappa_s\) is an ordinary two-cocycle in that system.

This is the exact entrance gate to additive cohomology.  Without
\(I^2=0\), neither strict transport nor section independence is automatic.

## Groupoid theorem

For a groupoid extension with kernel group bundle \(K\), let

\[
 \alpha(g,f)=s(g)s(f)s(gf)^{-1},
 \qquad T_g(k)=s(g)ks(g)^{-1}.
\]

Then

\[
 T_gT_f=\operatorname{Ad}_{\alpha(g,f)}T_{gf},
\tag{CT.4}
\]

and associativity gives the nonabelian factor identity

\[
 \alpha(h,g)\alpha(hg,f)
 =T_h(\alpha(g,f))\alpha(h,gf).
\tag{CT.5}
\]

Consequently a nonabelian kernel canonically gives only an outer action in
general.  If the kernel fibres are abelian, the inner correction vanishes;
the transports form a genuine local system and are independent of section.

The exact control \(S_3\times C_2\to C_2\), with
\(s(1)=((123),1)\), has
\(\alpha(1,1)=(132)\).  Its conjugation transports fail strict composition
by precisely this inner automorphism.  This separates a curved coefficient
system from a local system without appealing to terminology.

## Consequence

The unified complex must store the coefficient regime:

- a kernel ideal and curved left/right action in general;
- a natural system in the square-zero additive sector;
- a genuine local system only on invertible charts with the stated
  abelianity or strict-action guard; or
- an outer local system plus factor data for nonabelian kernels.

No common scalar coefficient object is inferred across receivers, ETP,
arithmetic presentations, EML covers, and analytic cokernels.

> **Freeze evidence, not ontology.**

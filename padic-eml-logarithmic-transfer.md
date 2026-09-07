# A typed p-adic EML and logarithmic-transfer adapter

Status: exact finite analytic shadow. Date: 2026-09-07.

## 1. Finite p-adic exponential and logarithm

Inside the ring `R` of Work 1847, put

\[
 L=3R,\qquad U=1+3R.
\]

Both have 81 elements.  Retaining division before reduction modulo 27 gives

\[
 \log(1+3r)=3r-\frac92r^2+9r^3,
 \qquad
 \exp(3r)=1+3r+\frac92r^2+\frac92r^3.                  \tag{1850.1}
\]

Exact enumeration proves mutually inverse group isomorphisms

\[
 (U,\cdot)\underset{\exp}{\stackrel{\log}{\rightleftarrows}}(L,+). \tag{1850.2}
\]

This is finite truncation of the formal `3`-adic series.  Reducing `t^3` to
zero before dividing it by three would give the wrong map, so the integral
lift in (1850.1) is part of the operation's provenance.

## 2. Norm becomes trace after logarithm

For every `u in U`, exhaustive calculation gives

\[
 \boxed{\log_{\mathbb Z/27}(\operatorname{Nm}(u))
       =\operatorname{Tr}(\log_R u).}                   \tag{1850.3}
\]

This is the finite ramified version of logarithmic transfer: multiplicative
factorization on principal units becomes additive finite-free trace.  It
connects norm and trace through a typed adapter without identifying them.

## 3. First jets

For square-zero tangent data, the independently differentiated truncated
series agree with

\[
 d\exp_x(\dot x)=\exp(x)\dot x,
 \qquad
 d\log_y(\dot y)=y^{-1}\dot y.                          \tag{1850.4}
\]

Thus a finite p-adic EML-shaped gate has the typed form

\[
 E_3:L\times U\to U,qquad E_3(x,y)=\exp(x)-\log(y),     \tag{1850.5}
\]

and jet response

\[
 \dot E_3=\exp(x)\dot x-y^{-1}\dot y.                  \tag{1850.6}
\]

Unlike the complex EML primitive, (1850.5) is not a freely self-composable
one-sorted gate: its output can feed its second port but not its first
without the explicit `log:U->L` adapter.  The sort obstruction is useful
evidence against treating all logarithms as one operation.

## 4. Boundary

These identities live in a finite ramified quotient.  They neither establish
EML functional completeness in the p-adic setting nor identify formal
p-adic logarithm with a branch of the complex logarithm.  Jets are algebraic
square-zero lifts, not analytic tangent bundles.

> **Freeze evidence, not ontology.**

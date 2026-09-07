# Stratified Jordan and product flow

Status: active notebook. Date: 2026-09-07.

## 1. The positive Jordan coordinate converges globally

Retain the Work 1576 one-loop model

\[
 T=rE_{12},\qquad \beta=r^2h_1/h_2>0,
 \qquad z=x+iy,\quad y>0.
\]

Its exact scalar source-flow equation is

\[
 \beta'=\beta\bigl(\arg(z+\beta)-\arg(z-\beta)\bigr).
\tag{SJF.1}
\]

### Theorem 1 (global convergence on the Jordan ray)

For every \(\beta(0)>0\), equation (SJF.1) has a unique solution for all
\(t\ge0\), remains positive at every finite time, is strictly decreasing,
and satisfies

\[
 \lim_{t\to\infty}\beta(t)=0,
 \qquad
 \lim_{t\to\infty}m(\beta(t))=2|z|.
\tag{SJF.2}
\]

Proof. Since

\[
 \arg(z+\beta)-\arg(z-\beta)
 =-\int_{x-\beta}^{x+\beta}\frac{y}{u^2+y^2}\,du<0,
\tag{SJF.3}
\]

the solution decreases and remains in the compact interval
\([0,\beta(0)]\). The bracket in (SJF.1) lies in \((-\pi,0)\), so
\(\beta(t)\ge\beta(0)e^{-\pi t}\); zero cannot be reached in finite time.
Smoothness on the compact interval gives forward completeness.

The decreasing positive function has a limit \(L\ge0\). If \(L>0\), the
right side of (SJF.1) is bounded above by a fixed negative number near
\(L\), contradicting convergence. Hence \(L=0\). The mass limit follows
from \(m(\beta)=|z-\beta|+|z+\beta|\). \(\square\)

This proves global convergence of the metric visibility coordinate, not
algebraic disappearance of \(T\). Since \(r\) is fixed,
\(h_1/h_2=\beta/r^2\to0\): the metric approaches a boundary ray in its
compactification while the loop remains nonzero.

> **Freeze evidence, not ontology.**

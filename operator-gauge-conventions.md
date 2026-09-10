# Operator gauge and moment conventions

Status: fixed for Theory 111. Date: 2026-09-10.

Write (H=\bigoplus_iH_i), and let a quiver arrow
(a:s\to t) be represented by (A:H_s\to H_t). A self-adjoint vertex
potential (h=(h_i)) acts by the positive complex gauge

\[
 A_h=e^{h_t/2}Ae^{-h_s/2}.                            \tag{GC.1}
\]

With standard adjoints, its moment contribution is (+A_hA_h^*) at the
target and (-A_h^*A_h) at the source. Thus

\[
 \mu_i(h)=\sum_{a:j\to i}A_hA_h^*
          -\sum_{a:i\to j}A_h^*A_h-\theta_iI.        \tag{GC.2}
\]

For a redundant generator (c=\lambda p), where (p) is an old path or
word, the augmented equation is

\[
 \mu_{\rm old}(h)+\lambda^2\delta_p(h)=0,\qquad
 \delta_p=(-p_h^*p_h\text{ at }s, +p_hp_h^*\text{ at }t). \tag{GC.3}
\]

The parameter (s=\lambda^2) is the natural response coordinate. Central
scalar gauges are removed by a trace-zero normalization on every stable
summand. `commutator` means (XX^*-X^*X), matching the source's global loop
convention. No numerical routine may silently change these signs.

> **Freeze evidence, not ontology.**

# Cross-ratio symmetry and the faithful \(A_3\) Coxeter lift

Status: active notebook. Date: 2026-09-07.

## 1. The anharmonic quotient is exactly \(S_4/V_4\)

Represent the ordered projective points \((\infty,0,1,\lambda)\) by

\[
 v_1=(1,0),\quad v_2=(0,1),\quad
 v_3=(1,1),\quad v_4=(\lambda,1),
\]

and use

\[
 [v_1,v_2;v_3,v_4]
 =\frac{\det(v_1,v_3)\det(v_2,v_4)}
 {\det(v_1,v_4)\det(v_2,v_3)}=\lambda.
\tag{A3C.1}
\]

### Proposition 1 (exact label quotient)

Permuting the four labels produces exactly the six rational functions

\[
 \lambda,\quad \lambda^{-1},\quad 1-\lambda,\quad
 (1-\lambda)^{-1},\quad
 \frac{\lambda}{\lambda-1},\quad
 \frac{\lambda-1}{\lambda}.
\tag{A3C.2}
\]

Each occurs for four label permutations. The kernel of the action on all
six values is the normal Klein four subgroup

\[
 V_4=\{1,(12)(34),(13)(24),(14)(23)\}.
\tag{A3C.3}
\]

Hence the effective anharmonic action is

\[
 S_4/V_4\cong S_3.
\tag{A3C.4}
\]

Proof. Substitution into (A3C.1) gives (A3C.2). Exact rational evaluation
at four generic values separates the six formulas and assigns all 24
permutations into six fibres of size four. Composing label permutations
gives six distinct permutations of those fibres; precisely the four
elements in (A3C.3) act trivially. Because this is a homomorphism with
image of order six, (A3C.4) follows. The finite enumeration certifies an
identity among rational functions, not a numerical approximation.
\(\square\)

The cross ratio is therefore an effective symmetry observer but not a
faithful label observer. The missing \(V_4\) information must be retained
as a residual or lifted to a richer carrier.

> **Freeze evidence, not ontology.**

# The de Rham--Morse--Floer secondary comparison cube

Status: curvature transfer exact; two geometric faces open. Date: 2026-09-06.

Let

$$
A_D\xrightarrow{P}A_M\xrightarrow{C_\varepsilon}A_F
$$

be the de Rham--Morse and Morse--Floer primary comparisons, and let
$K_D,K_M,K_F$ denote the degree-$-1$ operators carried by one translation
loop in the three models.  Define

$$
\begin{aligned}
\kappa_{DM}&=K_MP-PK_D,\\
\kappa_{MF}&=K_FC_\varepsilon-C_\varepsilon K_M,\\
\kappa_{DF}&=K_FC_\varepsilon P-C_\varepsilon PK_D.
\end{aligned}
\tag{1481.1}
$$

Direct expansion gives the exact curvature-transfer identity

$$
\boxed{\kappa_{DF}=\kappa_{MF}P+C_\varepsilon\kappa_{DM}.}
\tag{1481.2}
$$

Only two cube faces are independent.  If any two of the three defects
vanish, so does the third; if the intermediate Morse vertex is folded out,
its two residuals add rather than disappear.

On the selected four-generator sector,
$q_1^D=q_1^M=q_1^F=0$.  Therefore a degree-$-1$ discrepancy cannot be
absorbed as $dA+Ad$: vanishing in (1481.1) means literal equality on this
sector.

For a raw degree-$-1$ endomorphism write

$$
H(\alpha)=a,quad H(\beta)=b,quad
H(\omega)=c\alpha+d\beta.
$$

The graded derivation rule is exactly

$$
c=-b,qquad d=a.
\tag{1481.3}
$$

Thus multiplicativity reduces four visible ports to two Cartan coordinates.
The exact de Rham operators are

$$
K_x:(\alpha,\beta,\omega)\mapsto(1,0,\beta),qquad
K_y:(\alpha,\beta,\omega)\mapsto(0,1,-\alpha),
\tag{1481.4}
$$

with $K_x^2=K_y^2=K_xK_y+K_yK_x=0$.

The Morse higher filling exists by Mazuir's construction, but its coefficient
$K_M$ has not been identified with (1481.4).  The Floer loop coefficient
$K_F$ and the adiabatic naturality face are also uncounted.  These are the
two residuals SEC-DM and SEC-MF.  Each has a four-port witness, reduced to
two ports after (1481.3).

The integral adapter
$q_3^{\rm zero\ cubic}\cong\mathcal C\oplus\mathcal C$ remains valuable: it
gives the same Cartan coordinate type and equivariance tests.  It does not
identify either copy with $K_M$, $K_F$, or a painted analytic count.  The
fixed-positive mod-$2$ $J_3$ fill of Work 1480 likewise does not determine a
unary translation-loop operator.

Evidence:
[`evidence/secondary-comparison-cube-v1.json`](evidence/secondary-comparison-cube-v1.json).

> **Freeze evidence, not ontology.**

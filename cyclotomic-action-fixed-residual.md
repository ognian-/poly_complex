# Cyclotomic action and the ramified fixed-ring residual

Status: exact finite action theorem. Date: 2026-09-07.

On the rank-six ring `A2`, define

\[
 \gamma(u)=u^2,qquad \gamma(t)=t^2.                    \tag{1874.1}
\]

The coordinate calculation proves that `gamma` is an automorphism of exact
order six.  Its order-three subgroup fixes the displayed `A1`, its full
group fixes the displayed `A0`, and its order-two subgroup is the tame
conjugation direction.

The unexpected result is that “fixes” cannot be replaced by “has fixed ring
exactly.”  The modular fixed-set counts are

| modulus | `C2` fixed | `C3` fixed | `C6` fixed |
|---:|---:|---:|---:|
| 3 | 27 | 81 | 9 |
| 9 | 729 | 729 | 27 |
| 27 | 19,683 | 6,561 | 81 |

At modulus 27, the presented `A1` and `A0` have only 729 and 27 elements.
For example,

\[
 9u^2+18tu^2
\]

is `C3`-fixed but is not in the displayed `A1`; another explicit nilpotent
direction is fixed by all of `C6` but is not a base scalar.  Wild
ramification has enlarged the invariant ring.  The tame `C2` count retains
the expected rank-three size.

This creates two legitimate towers on one carrier:

\[
 \text{presented finite-free cyclotomic tower}
 \quad\text{and}\quad
 \text{full subgroup-fixed tower}.                      \tag{1874.2}
\]

Restriction and finite-free trace belong naturally to the first; group
orbit transfer belongs naturally to the second.  Later Works must compare
them rather than silently identify them.  Although subgroup conjugation is
trivial in the abelian group `C6`, its coefficient action is nontrivial.

Evidence: [action certificate](evidence/cyclotomic-action-fixed-residual-v1.json).

> **Freeze evidence, not ontology.**

# Theory313 — coupled spectral folds with integral reconstruction

This is a named positive integral three-state receiver, not a claimed CW
realization. Its purpose is to bring Theory312's nonsplit integral extension
into an actual coupled dynamic pencil and distinguish three operations:
rational elimination, integral state reconstruction, and integer minimization.

## 1. Coupled pencil and an actual integral port

Retain Lambda=Z^3 and the Theory312 matrices F,G with F^t G F=8I. Put

    S = [[3,1,1],[1,4,1],[1,1,5]],
    A = 16 F^(-t) S F^(-1)
      = [[48,-16,16],[-16,20,-10],[16,-10,25]],
    b = (4,-2,1)^t.

G and A are positive integral symmetric matrices; positivity follows from
that of S, whose leading minors are3,11,50. The mass-self-adjoint operator
G^(-1)A is conjugate under F to2S. The port b is an actual integral
**covector**, with F^t b=(4,0,0)^t. It is not identified with the raised
state G^(-1)b. In split coordinates q=F^(-1)x the pencil is
8(2S-zI). Its off-diagonal entries couple all three metric summands.

The exact port response, away from the full spectral poles, is

    R(z)=b^t(A-zG)^(-1)b
        =-2(z^2-18z+76)/(z^3-24z^2+176z-400).            (1)

The Krylov matrix [e1,S e1,S^2 e1] has determinant1, hence e1 is cyclic.
Since S is real symmetric, this implies three distinct visible eigenmodes.
Equivalently the numerator and cubic denominator in (1) are coprime.
Discarding coupling would instead yield2/(6-z) and hide two modes.
The poles and residues here belong to a positive finite spectral measure;
the response at a real nonspectral frequency need not be positive.

## 2. Staged Schur elimination has a domain, not just a formula

For a symmetric block pencil P with hidden invertible block D, the response
of a retained port uses P_00-P_0I D^(-1)P_I0. Eliminating the two hidden
coordinates in either order gives this same expression wherever the
intermediate inverses exist. This follows by solving the two hidden linear
equations and substituting, or by the block inverse formula. Thus the
expressions are the same rational function, but their directly executable
domains may differ.

Here eliminating W first requires10-z nonzero; eliminating V first requires
8-z nonzero. At z=10 the W-first pivot vanishes, while the hidden2x2 block
has determinant-4 and the full pencil determinant40. The one-shot response
is nevertheless R(10)=-1/5; V-first remains available. Cancelling a rational
expression does not authorize an inverse of the zero W pivot. A runtime
must change the elimination order or use the invertible block directly.
This is a genuine intermediate realization debt, not a spectral pole.

## 3. The same rational response does not identify integral folds

The actual split state lattice is

    F^(-1)Lambda = Z^3 + Z*(1/4,-1/4,1/2).              (2)

It retains the cyclic order-four glue of Theory312. Grouping U,V first gives
two successive index2 extensions. Grouping U,W first or V,W first instead
gives indices1 then4: the respective pairs of primitive columns have cross
products with gcd1, so already span their full plane-intersection lattices.
All groupings reconstruct the same embedded lattice (2) when their inclusion
maps are kept. Their abstract stage orders are different and cannot replace
the embedded data. In particular a split (Z/2)^2 cannot replace the first
flag's nonsplit Z/4.

Dynamic Schur associativity and this integral extension theorem coexist:
the former compares rational linear equations; the latter reconstructs the
allowed lattice states. Schur elimination does not by itself compute an
integer-constrained minimum, nor does it give an integer-valued hidden-state
reconstruction from arbitrary retained values.

## 4. Exact energy gap under an integral boundary condition

Fix b^t x=1 for x in Lambda, equivalently q1=1/4. Formula (2) imposes

    q2 = -1/4 mod Z,       q3 = 1/2 mod Z.

Conversely these conditions make Fq integral, so they describe the entire
fiber, not a selected subset. Continuous elimination minimizes16 q^t S q
at q=(1/4,-1/19,-3/76), with energy50/19. That state is not in (2).

The exact integral minimum is instead25, attained at precisely

    q=(1/4,-1/4,+1/2), x=(0,0,1),
    q=(1/4,-1/4,-1/2), x=(0,-1,-1).

Completeness of the finite check is elementary: the inequalities
2q_i q_j >= -q_i^2-q_j^2 give q^t S q >= ||q||^2. Any energy at most25
therefore has |q_i|<=5/4. Under the congruences there are only six possible
pairs, with exact energies129,97,25,25,49,81. All others are excluded by
the proved bound. This is an integer quadratic minimization certificate,
not a numerical search or an extrapolation from a small box.

Thus continuous metric reduction, finite-group gluing, and actual integer
energy optimization are mutually relevant but distinct observers. Keeping
the nonsplit lattice data turns a hidden realizability error into an exact
and constructive discrepancy.

## 5. Scope and executable handoff

`apoly/theory313_metric.py` constructs the complete exact packet and a guarded
rational-frequency response. `tests/test_theory313_metric.py` checks both
elimination orders, all three visible modes, intermediate pivot failure,
integral flags and the certified minimum. The default service is the named
receiver only, not arbitrary matrix input or a globally optimal port solver.
Non-rational input and undeclared receiver/coefficient data must reject.

No historical metric result is overwritten. A next step could transport the
integer fiber certificate across a larger coupled receiver or compare a
different integral port. It must retain both the lattice embedding and the
operator, not only the response denominator or abstract Smith factors.

# Presentation-Matrix and Resolution Atlas

Status: Work-551 synthesis. Date: 2026-08-31.

## Carrier panel

~~~text
u --f--> m --g--> r
 \--------------h---->
                    x loop

A : f g x g^-1 f^-1
B : g x g^-1
C : x

S1 = A - B
S2 = B - C
pi1 = <z>,  z = [g^-1 f^-1 h]
identity module = R S1 + R S2,  R=Z[z,z^-1]
~~~

Both based candidates survive the Peiffer quotient.  First and third
coordinates recover their Laurent coefficients.

## Typed-state panel

| Record | Meaning | Implied topology |
|---|---|---|
| no 3-cell | absent cell | none |
| null 3-cell | cell with zero vector | may add (H_3) |
| coefficient syzygy | kernel vector of matrix | none by itself |
| actual 4-cell | filler of a named syzygy | quotients cellular (H_3) |

## Forest-order panel

~~~text
f then g  ----\
g then f  -----+--> same rooted typed resolution
direct     ----/
~~~

Agreement includes (S_1,S_2), all matrix entries, the syzygy, the actual
(4)-cell, deck translates, basepoints, and (z\mapsto z^{-1}).  Path
letters are never commuted.

## Chain-convention panel

\[
d_1=(0,z-1),\qquad
d_2=\begin{pmatrix}1&1&1\\0&0&0\end{pmatrix},\qquad
B=\begin{pmatrix}1&0\\-1&1\\0&-1\end{pmatrix},
\]

\[
P:C_3\to RS_1\oplus RS_2,
\qquad d_3=BP.
\]

## Principal panel

\[
P_p=p\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix},
\qquad d_4(1)=(-1,-1,1).
\]

| Invariant | Result |
|---|---|
| (ker P_p) | (R(-1,-1,1)) for (p\ne0) |
| (operatorname{coker}P_p) | ((R/(p))^2) |
| (operatorname{Fitt}_0) | ((p^2)) |
| (operatorname{Fitt}_1) | ((p)) |
| support | (V(p)) |
| post-(d_4) (H_4,H_3) | (0,0) |

## Mixed Hilbert–Burch panel

Let (q=z-1).

\[
H=\begin{pmatrix}2&q&0\\0&2&q\end{pmatrix},
\qquad s=(q^2,-2q,4)^T.
\]

| Invariant | Result |
|---|---|
| (Hs) | (0) |
| (ker H) | (Rs) |
| (operatorname{Fitt}_1) | ((2,q)) |
| (operatorname{Fitt}_0) | ((4,2q,q^2)=(2,q)^2) |
| support | (V(2,z-1)) |
| residue field | (mathbb F_2) |

The gcd of (2) and (q) is (1), but their ideal is proper.  The atlas
therefore routes matrix factorization through Fitting ideals, not a PID
normal form.

## Specialization panel

For (z\mapsto T) and (A=p(T)):

\[
H_3=(\ker A)^2,qquad H_2=(\operatorname{coker}A)^2
\]

after the principal (4)-cell.

For mixed ordinary augmentation:

\[
(H_4,H_3,H_2)=\left(0,\mathbb Z/4,(\mathbb Z/2)^2\right).
\]

For the residue fiber (operatorname{char}2,z=1):

\[
(\dim H_4,\dim H_3,\dim H_2)=(1,3,2).
\]

Every other tested field fiber is exact in these degrees.

## Quadratic-boundary panel

\[
H_4(\widetilde X)\to\Gamma(\pi_2X)\to
\pi_3X\to H_3(\widetilde X)\to0.
\]

| Lane | (pi_2) | Linear (H_3) | (pi_3) consequence |
|---|---|---|---|
| principal unit | (0) | (0) | cover contractible |
| principal (p=2) | ((R/(2))^2) | (0) | nonzero via (Gamma(\mathbb Z/2)) retract |
| mixed | (operatorname{coker}H) | (0) | (Gamma(\operatorname{coker}H)), open computation |

## Lineage adapter panel

| Lineage | New strength | Retained boundary |
|---|---|---|
| poly | scalar attachments become matrices | not every matrix is a state sum |
| fold | semilinear resolution transport | only legal invertible forests promoted |
| ETP | coherence among higher identifications | proof objects are not Laurent scalars |
| EML/action | coupled matrix filters (H(T)) | chosen action does not recover integral data |
| factorization | Fitting ideals and support | gcd and radicals can forget structure |
| prime/valuation/root | joint arithmetic–spectral strata | separate shadows do not recover intersections |
| object-per-dimension | literal (2/3/4) resolution hierarchy | species and state remain essential |
| crossed complex | (pi_2\to\Gamma(\pi_2)) boundary | mixed (Gamma) is not yet computed |

## Nonreflection panel

~~~text
same matrix + syzygy     != same topology without/with a 4-cell
same H2                  != same H3 or Laurent support
same deck root           != same arithmetic characteristic
same cell counts         != same determinantal support
same generic exact fiber != same integral exceptional locus
~~~

## Constructive reopening panel

V4 accepts an isolated extra vertex.  The connected theorem remains valid,
but v5 should add:

1. explicit component declarations;
2. component-indexed identity bases;
3. componentwise forest contraction;
4. a typed rule for higher cells coupling components.

## Successor route

~~~text
localize/complete M=coker(H) at (2,z-1)
             |
             v
compute Gamma(M) and explicit Whitehead products
             |
             v
recover deck action and the integral 3-type
             |
             +--> arbitrary finite-forest transport
             +--> disconnected/componentwise v5 format
~~~

> **Freeze evidence, not ontology.**

# Higher-Degree Power-Map Atlas

Status: operational atlas for Works 299–312.

## Charged family

```text
q_n: A1_t -> A1_x,       x=t^n,       n>=1
branch stratum           t=0
punctured stratum        t!=0
ordered sheet action     P_n
symbolic base size       N=10^12
```

## Carrier table

| carrier | native object | exact signal | retained loss/control |
|---|---|---|---|
| relative cotangent | `[B --n t^(n-1)--> Bdt]` | punctured acyclicity; branch fiber; order `n-1` | branch fiber dimensions alone do not recover `n` |
| absolute graph | `t^n-x=0` | always smooth by `d/dx=-1` | projection may still ramify or be inseparable |
| ordered factors | `product_j(y-zeta^j r)` | cyclic factor motion; discriminant | unordered product forgets motion |
| cellular disk | cone on the `n`-gon | degree `n`; boundary cycle filled | not a de Rham carrier |
| nearby/branch stalk | `(k^n,k,P_n,eta,epsilon)` | exact four-term sequence | bounded data, not a general sheaf |
| dlog | Laurent one-form | pullback coefficient `n` | characteristic-zero period theorem |
| EML/root germ | `exp(Log(x)/n)` | winding modulo `n` | principal value forgets continuation |
| tower constraints | `(u-t^b,x-u^a)` | determinant and degree `ab` | scalar simplification alone loses intermediate data |
| AD/fold | copied product occurrences | sum of `n` derivative contributions | conditioning is not homology |
| jets | ordinary and Hasse coefficients | branch degree detection | ordinary jets fail for `p<=n` |
| symbolic local system | one seam on `Z/N` | rank `nN-1`, homology `(1,1)` | proper restrictions do not reflect holonomy |
| cyclotomic/Fourier | `Q[z]/(Phi_d)` sectors | unique invariant sector; determinant signed `n` | modular generalized blocks survive ordinary rank |
| ETP boundary | frozen proof signatures | exact signature rejection | spectral proof constructor remains missing |

## Degree panel

| `n` | relative multiplier | ramification order | discriminant | monodromy | augmentation determinant |
|---:|---|---:|---|---|---:|
| 1 | `1` | 0 | `1` | identity | 1 |
| 2 | `2t` | 1 | `4x` | 2-cycle | -2 |
| 3 | `3t^2` | 2 | `-27x^2` | 3-cycle | 3 |
| 4 | `4t^3` | 3 | `-256x^3` | 4-cycle | -4 |
| 5 | `5t^4` | 4 | `3125x^4` | 5-cycle | 5 |
| 6 | `6t^5` | 5 | `46656x^5` | 6-cycle | -6 |

The bounded panel is a regression fixture.  Generic formulas, rather than
interpolation from these six rows, carry the promoted theorem.

## Literal matrix adapter

With columns indexed by oriented boundary edges,

```text
partial e_j=p_(j+1)-p_j
             = column j of P_n-I.
```

The same matrix controls:

- cellular boundary incidence;
- nearby invariants and coinvariants;
- the seam normal form of the symbolic local system at `N=1`;
- the unique `Phi_1` Fourier sector.

The surrounding objects are still distinct.

## Branch attachment

```text
partial f_i=r_i+e_i-r_(i+1)
partial(sum_i f_i)=sum_i e_i
q_*(sum_i e_i)=n e
q_*(sum_i f_i)=n F
```

| object | homology |
|---|---|
| boundary `n`-gon | `(H0,H1)=(Z,Z)` |
| coned/filled disk | `(H0,H1,H2)=(Z,0,0)` |
| trivial `n`-sheet stalk control | `(ker,coker)=(k^n,k^n)` |
| regular cyclic stalk | `(ker,coker)=(k,k)` |
| permutation with `c` cycles | dimensions `(c,c)` |

## Period and continuation square

```text
q_n^*(dx/x)=n dt/t
q_(n,*)(gamma)=n e
<q_n^*dlog(x),gamma>=n=<dlog(x),q_(n,*)gamma>

Delta Log/(2pi i)=w
root and ordered-factor action=P_n^(w mod n)
source winding s -> base winding ns -> closed source sheet.
```

The discriminant has `x`-order `n-1`, so its value winds `(n-1)w` times.

## Composition atlas

```text
t --b--> u=t^b --a--> x=u^a

J = [[-b t^(b-1), 1],
     [0, -a u^(a-1)]]

det J=ab t^(ab-1)
degree=ab
ramification order=ab-1=(b-1)+b(a-1).
```

Mixed-radix labels use `m=j+a i`.  Incrementing `j` with carry produces the
single cycle `m -> m+1 mod ab`.  This is the composition-aware typing
certificate used during symbolic extraction.

## Differential and jet atlas

```text
forward tangent       n t^(n-1) dot_t
reverse cotangent     bar_t += n t^(n-1) bar_x
occurrence fold       sum_(i=1)^n t^(n-1)
relative condition    n on t!=0
inverse pole order    n-1
ordinary branch jet   order n, value n! in characteristic zero
Hasse branch jet      order n, value 1 in every characteristic.
```

Ordinary modular detection survives exactly when `p>n`.  Global first
derivative vanishing occurs only when `p|n`; these are different thresholds.

## Symbolic local-system laws

For a holonomy permutation with `c` cycles,

```text
delta_M ~ I_(n(N-1)) direct-sum(M-I)
rank(delta_M)=nN-c
(dim H0,dim H1)=(c,c).
```

At `N=10^12`, regular `P_n` has rank `nN-1`.  A 256-tiling has
3,906,250,000 tiles and exactly `N` total symbolic edges.

| transformation | status | guard |
|---|---|---|
| restriction | admitted | result typed as a path with exposed ports |
| tiling | admitted | tile divides `N`; seam retained |
| cyclic reindexing | admitted | seam transported to `(s-1,s)` |
| reversal | conditional | transition becomes `P_n^-1` |
| seam composition | conditional | multiply transitions in order |
| duplicate seam | unpointed equivalence only for odd `n` | `P_n^2` has `gcd(n,2)` cycles |
| ordered extraction | stricter | chosen deck generator must be preserved |
| tower extraction | admitted | Work 305 degree/monodromy adapter present |
| cost evaluation | last | coefficient and semantic typing pass first |

## Cyclotomic/modular atlas

```text
z^n-1=product_(d|n)Phi_d(z)
F^-1 P_n F=diag(zeta_n^j)
det((P_n-I)|Aug)=(-1)^(n-1)n.
```

For `n=p^s m`, `p` not dividing `m`:

```text
z^n-1=(z^m-1)^(p^s).
```

| regime | `P_n-I` rank | homology dimensions | splitting |
|---|---:|---:|---|
| characteristic zero | `n-1` | `(1,1)` | Fourier/cyclotomic semisimple |
| `p` not dividing `n` | `n-1` | `(1,1)` | semisimple over a splitting field |
| `p` dividing `n` | `n-1` | `(1,1)` | nonsemisimple; block length `p^s` |

## Adapter inventory

| adapter | map/pairing | status |
|---|---|---|
| derivative ↔ AD fold | identical multiplier `n t^(n-1)` | exact |
| derivative order ↔ discriminant order | both map to integer `n-1` | exact, not identity |
| polygon boundary ↔ monodromy | matrix `P_n-I` | exact |
| cellular ↔ dlog | normalized period pairing | exact in characteristic zero |
| log deck ↔ roots | quotient `Z -> Z/n` | exact on germs |
| roots ↔ factors | occurrence-ordered factor map | exact |
| stalk ↔ symbolic | seam elimination | exact |
| tower ↔ direct power | constraint elimination and determinant | exact |
| tower sheets ↔ direct sheets | mixed-radix flattening | exact |
| augmentation ↔ modular obstruction | determinant reduction | exact |
| ordinary ↔ Hasse jets | divided-power reopening | exact detection, carrier not identified |
| factor/Fourier ↔ ETP | signature screen | no admitted constructor |

## Frozen controls

- `n=1`: identity, no forced branch;
- tame and characteristic-dividing coefficients;
- identity and disconnected permutations;
- principal versus continued logarithms;
- ordered versus unordered factors;
- direct versus two-stage composition;
- ordinary versus Hasse jets;
- local paths versus the closed symbolic cycle;
- exact versus merely conjugate holonomy;
- factor equality versus proof-relevant ETP construction.

## Reopening targets

```text
missing/cyclotomic-spectral-proof-cell/v1
Hasse/divided-power cotangent adapter
general constructible/sheaf realization
metric-conditioning theorem beyond monomials
higher coherence for symbolic transformations
```

> **Freeze evidence, not ontology.**

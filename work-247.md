# Work 247 — Triple sign and obstruction calculus

Status: complete.

Date: 2026-08-28.

## 1. “No filler” splits into distinct exact cases

The edge boundary has rank two, so the cycle group of the triangular
1-skeleton is rank one, generated primitively by

```text
z = e01 + e12 - e02.
```

Attaching the face by `m*z` yields the following bounded calculus:

| attachment | `H1` | class of `z` | filler |
|---|---:|---:|---:|
| absent | `Z` | free generator | none |
| primitive (`m=1`) | `0` | zero | `H=1` |
| reversed (`m=-1`) | `0` | zero | `H=-1` |
| doubled (`m=2`) | `Z/2` | nonzero torsion | none |
| doubled, request `2z` | `Z/2` | zero | `H=1` |

This distinguishes lack of a degree-two group from a nontrivial class in the
presence of a nonprimitive attachment. It also creates a coefficient-sensitive
fixture for the next work.

## 2. The sign is forced relative to orientation and convention

For Čech `delta Q=z`, the primitive face has `H=1`. For
`Qdirect-Qpaste=-z`, the same oriented face has `H=-1`. Holding the latter
equation fixed while using `H=+1` leaves residual `-2z=(-2,-2,2)`.

Reversing the cell orientation is harmless only if its coordinate for `H` is
adjusted too. Thus no absolute face orientation is privileged; the compatible
incidence/sign package is the datum.

## 3. Two admission stages remain visible

An edge chain such as `e01` has nonzero vertex boundary, so it is rejected
before entering the secondary quotient. An anonymous degree-two generator can
formally kill `z`, but that does not give it Stokes, proof, or history meaning.
The supplied oriented face is separately admitted.

The general lesson is precise but bounded: triple filling is vanishing of a
typed integral cycle class, not automatic production of a meaningful cell.

> **Freeze evidence, not ontology.**

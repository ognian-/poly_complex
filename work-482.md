# Work 482 — actual history, choice, and weighted descent

Status: complete. Date: 2026-08-31.

## Outcome

The actual Work2 incidence has a canonical two-stage descent:

\[
900\ \text{presentations}
\xrightarrow{\text{compatible-choice contraction}}
464\ \text{choice classes}
\xrightarrow{\text{disjoint-history contraction}}
392\ \text{history components}.
\]

The direct 900-to-392 component projection equals this composite exactly.
This is a literal finite nested fold, not a reinterpretation of counts.

## Componentwise contractions

For an oriented star edge \(e:s\to c\), use

\[
\partial e=c-s,\qquad h(s)=-e,\qquad h(c)=0.
\]

Then \(\partial h=1-ip\) on vertices and \(h\partial=1\) on edges.
Applied componentwise, this proves three integral contractions:

| carrier | \(C_0\) | \(C_1\) | \(H_0\) | \(H_1\) |
|---|---:|---:|---:|---:|
| compatible-choice fibers | 900 | 436 | 464 | 0 |
| disjoint history quotient | 464 | 72 | 392 | 0 |
| full incidence | 900 | 508 | 392 | 0 |

The contractions are componentwise.  The compatible and full graphs have
global reduced \(H_0\) of dimensions 463 and 391 respectively, so neither
disconnected union is globally acyclic.  This closes a possible misuse of
the earlier rational-acyclic fiber theorem.

The compatible fiber size profile is

~~~text
1:261, 2:64, 3:45, 4:94.
~~~

Its selected-center generation profile is `0:19, 1:225, 2:220`.  After the
72 disjoint history edges are contracted it becomes `0:19, 1:216, 2:157`.
Those history edges have generation profile

~~~text
1 -> 0: 9,  2 -> 0: 9,  2 -> 1: 54.
~~~

## Universal port histories

Compatible edges compare presentations and are contracted first.  Disjoint
erasures remain as the history alphabet.  Every one of the 464 choice classes
then has one terminal history:

- 392 sink ports carry the empty word;
- 72 source ports carry one distinct disjoint-edge generator.

Thus the port-typed universal object has 464 rows.  Forgetting ports gives
the finite free polynomial

\[
392\,1+\sum_{e\in E_{\mathrm{disjoint}}}e,
\]

with 73 normalized terms and coefficient total 464.  Generation, family,
and raw-ratio observers identify distinct edge words in the actual archive,
so none reflects this universal object.

## Raw multiplicity has two different roles

Raw pair multiplicity is not a stable scalar weight on a choice fiber.  It
is nonconstant on all 203 nontrivial compatible fibers, and all 436 choice
edge boundaries are nonzero.  It therefore cannot be silently factored
through the ordinary augmentation.

It does have two valid uses.

First, it is a measure and pushes forward by summing over fibers.  Both
stages preserve the total

\[
182{,}604.
\]

The canonical choice- and full-component measure digests are respectively
`1fc5a125…` and `7769dbb1…`.

Second, multiplicity strictly increases toward the center on every one of
the 508 edges.  Hence

\[
a(e)=m(t(e))-m(s(e))>0
\]

is an exact additive coboundary, while

\[
T(e)=\frac{m(t(e))}{m(s(e))}\in\mathbb Q_{>0}^{\times}
\]

is an invertible multiplicative transport.  Only five ratios occur:

\[
\frac32\ (90),\quad 3\ (400),\quad
\frac{18}{5}\ (2),\quad9\ (6),\quad18\ (10).
\]

This unexpected intrinsic transport is the concrete input for the twisted
descent theorem.  It is not promoted to a universal meaning for raw
multiplicity outside Work2.

The 157 residual singletons survive as 157 genuine history classes; no
observer or quotient drops them.

~~~text
report  Coh_poly/work482-work2-history-choice-descent/v1
digest  1ac4ad31b9f044c70b30b4421bcba797abdfd91aa896c629aaf1df57e8aef875
~~~

> **Freeze evidence, not ontology.**

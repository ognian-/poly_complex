# Bing shrinkability source contract

Status: source theorem reconstructed and typed at Work 1730.

Date: 2026-09-07.

## 1. Native objects

A decomposition \(\mathcal D\) of \(X\) is a partition of \(X\) into closed
sets.  Its decomposition map is

\[
 q_{\mathcal D}:X\longrightarrow X/\mathcal D.
\]

The campaign uses the classical upper-semicontinuous, compact-fibre setting.
For every cover \(\mathcal V\) of \(X\) and every
\(\mathcal D\)-saturated cover \(\mathcal U\) controlling motion over the
quotient, the Bing condition requests a self-homeomorphism \(h:X\to X\)
such that

1. every \(h(D)\), \(D\in\mathcal D\), lies in one member of
   \(\mathcal V\); and
2. \(x\) and \(h(x)\) lie in one member of \(\mathcal U\) for every \(x\).

The first clause shrinks all fibres simultaneously.  The second keeps the
motion controlled over the quotient.  Neither clause may be dropped.

## 2. Sourced theorem

Marin and Visetti's complete-metric formulation gives the guarded
equivalence

\[
 \boxed{\text{Bing shrinkability}
 \quad\Longleftrightarrow\quad
 q_{\mathcal D}\text{ is a near-homeomorphism}}
 \tag{BS.1}
\]

for the proper compact upper-semicontinuous decomposition maps in its stated
complete-metric scope.  Their theorem also realizes a shrinkable compact
decomposition by a pseudo-isotopy.  `NearHomeomorphism` means approximation
arbitrarily closely by homeomorphisms in the specified strong/majorant
topology; it does not mean that the decomposition map itself is injective.

Source: A. Marin and Y. M. Visetti, *A general proof of Bing's
shrinkability criterion*, Proc. AMS 53 (1975), 501--507,
DOI `10.1090/S0002-9939-1975-0388319-X`.

The historical source line retained by the campaign is:

- R. H. Bing, *A homeomorphism between the 3-sphere and the sum of two
  solid horned spheres* (1952), DOI `10.2307/1969804`;
- R. H. Bing, *Upper semicontinuous decompositions of E3* (1957),
  DOI `10.2307/1969968`;
- R. H. Bing, *A decomposition of E3 into points and tame arcs ...*
  (1957), DOI `10.2307/1970058`;
- R. H. Bing, *The Cartesian product of a certain nonmanifold and a line is
  E4* (1959), DOI `10.2307/1970322`; and
- R. H. Bing, *Shrinking without lengthening* (1988),
  DOI `10.1016/0040-9383(88)90027-4`.

These papers have different conclusions.  The 1957 negative example, the
1959 stabilized product, and the 1988 length-controlled construction are not
restatements of (BS.1).

## 3. Typed interface

The imported production has the form

```text
CompactUSCDecomposition
× CompleteMetricSource
× ProperQuotientMap
× AllSaturatedCoverShrinkWitnesses
    -> NearHomeomorphism
```

and a separate output records the pseudo-isotopy realization.  Its residual
packet records every absent hypothesis.  In particular, the following do not
instantiate the production:

```text
small observed fibres
contractible fibres
cell-like fibres with no ambient theorem
homology-equivalent quotient
one finite shrinking stage
one nonexpanding quotient metric.
```

## 4. Metric versus cover control

On a compact metric scope, Lebesgue-number refinements translate open-cover
smallness into epsilon diameter bounds and uniform quotient control.  The
campaign will use this as a derived finite interface only after compactness
and the chosen metrics have been supplied.  The cover formulation remains
primary because it is topological and does not freeze one presentation
metric.

## 5. Extension questions, not imported conclusions

The following are live framework questions:

1. Can relative shrink packets compose while retaining boundary support?
2. Can metric distortion and length inflation be transported along the
   shrinking pseudo-isotopy?
3. Which response-fibration strata are shrinkable, merely cell-like,
   stably harmless, or genuinely nonshrinkable?
4. Can the proof grammar compress a semantic fibre without erasing its
   derivation topology?

None is answered merely by citing the classical criterion.

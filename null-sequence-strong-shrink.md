# Countable null fibres reduce to finite controlled shrinking

Status: exact countable construction. Date: 2026-09-07.

Inside ([0,1]), take the pairwise-disjoint intervals

\[
 D_n=\left[\frac78,2^{-n},\frac98,2^{-n}\right],\qquad n\ge1,             \tag{NSS.1}
\]

and singleton points elsewhere.  Their diameters are (2^{-n-2}), so they
form a null sequence accumulating only at the fixed singleton (0).  Choose
pairwise-disjoint collars

\[
 W_n=\left(\frac34,2^{-n},\frac54,2^{-n}\right).                         \tag{NSS.2}
\]

Given an image tolerance (arepsilon>0), only finitely many (D_n) have
diameter at least (arepsilon).  In each of those finitely many collars,
apply the Work 1737 PL shrink with target diameter below (arepsilon); leave
all later fibres fixed.  Because the collars are disjoint, the local maps
commute and their finite union is a self-homeomorphism.  Every untouched tail
fibre was already small.

For a saturated quotient-control cover and an arbitrary neighbourhood of the
nondegenerate set, the collars may first be narrowed independently inside
appropriate saturated members and that neighbourhood.  Hence the same
construction is strongly shrinkable.  It uses no dubious infinite
composition at a fixed tolerance.

There is nevertheless a useful inverse-limit reading.  The finite
truncations stabilize every earlier local map, while both fibre diameter and
the possible motion in the tail tend to zero at the accumulation point.  The
limit retains the countable decomposition, but every requested shrink is
already witnessed at a finite stage:

\[
 \boxed{\text{null tail}+\text{finite controlled head}
        \Longrightarrow\text{all-scale shrinking}.}        \tag{NSS.3}
\]

The executable artifact checks exact rational disjointness, containment,
tail bounds, and four tolerances.  This is the first composable countable
positive model of the campaign.

> **Freeze evidence, not ontology.**

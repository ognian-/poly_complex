# Trace descends exactly as a relation before it descends as a function

Status: exact finite quotient theorem. Date: 2026-09-07.

Let `B=Z[t]/(t^2-2)` and quotient its additive set by the action
`x -> -x`.  Retain the target integers without quotienting.  For a source
orbit `[x]`, define

\[
 z\in\overline{\operatorname{Tr}}([x])
 \quad\Longleftrightarrow\quad
 \exists x'\in[x]:\operatorname{Tr}(x')=z.                \tag{1836.1}
\]

This is the exact direct image of the trace graph.  It is generally not a
function:

\[
 \overline{\operatorname{Tr}}([(1,0)])=\{-2,2\}.          \tag{1836.2}
\]

The witness fibre records the chosen sign representative.  If the target is
also quotiented by sign, `r(z)=|z|`, then trace becomes functional:

\[
 [a+bt]\longmapsto 2|a|.                                 \tag{1836.3}
\]

Hence functional descent is a property of the entire source/target
coefficient square, not of trace alone.  Coarsening the target can hide the
representative ambiguity; it does not reconstruct it.  The lossless packet
is

\[
 ([x],\,r(\operatorname{Tr}x),\,x,\operatorname{Tr}x).    \tag{1836.4}
\]


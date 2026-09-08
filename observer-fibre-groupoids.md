# Observer fibres are groupoids

Status: theorem on ordinary groupoids; exact finite witness at Work 2119.

Let `Z:C -> D` be a functor between groupoids and let `z` be an object of
`D`.  The framed observer fibre is the iso-comma groupoid

\[
 \operatorname{Fib}_Z(z)=(Z\downarrow z)_{\cong}.
\]

Its objects are pairs `(x,alpha)` with `alpha:Zx ~= z`; an arrow
`f:(x,alpha)->(y,beta)` is an arrow `f:x->y` satisfying
`beta Z(f)=alpha`.  In particular, at `(x,id_Zx)`,

\[
 \operatorname{Aut}_{\operatorname{Fib}_Z(Zx)}(x,id)
 \cong \ker\bigl(\operatorname{Aut}_C(x)\to
                    \operatorname{Aut}_D(Zx)\bigr).                 \tag{2119.1}
\]

This follows directly in both directions from the arrow condition.  It is
the precise groupoid carrier behind Theory 99's totalizer kernel.

## Exact finite witness

Let `S3` permute three addressed positions and let the observer retain only
the colouring `(A,A,B)`.  Exactly two permutations preserve the observation:
the identity and the swap of the two `A` positions.  The observer fibre has
isotropy `S2`, while its set of isomorphism classes is a singleton.

Thus

\[
 \pi_0\operatorname{Fib}_Z(z)=\{*\}
 \quad\not\Rightarrow\quad
 \operatorname{Fib}_Z(z)\simeq * .                                \tag{2119.2}
\]

The coarse fibre answers whether a presentation exists.  The groupoid fibre
also records how many observationally invisible symmetries remain.  Those
symmetries are later allowed to act on Kan witnesses, toric stabilizer data,
branch lifts, and filler choices.

## Boundary

Equation (2119.1) is an ordinary groupoid theorem.  For general categories
the comma object need not be a groupoid; for higher categories it should be
replaced by a homotopy fibre.  Neither enlargement is asserted here.

> **Freeze evidence, not ontology.**  The coarse shadow is retained as a
> useful quotient, but never substituted for its fibre groupoid.


# Finite trace is a witness-preserving pull--push calculus

Status: general finite theorem established at Work 2099.

For a finite map `p:X->S` and weights in a commutative additive object,
define

\[
 (p_!\varphi)(s)=\sum_{p(x)=s}\varphi(x).                \tag{BC.1}
\]

Given `g:T->S`, form the literal pullback

\[
\begin{array}{ccc}
P=T\times_SX&\xrightarrow{h}&X\\
\downarrow q&&\downarrow p\\
T&\xrightarrow{g}&S.
\end{array}
\]

Then

\[
 \boxed{g^*p_!\varphi=q_!h^*\varphi.}                  \tag{BC.2}
\]

The theorem is stronger than equality of values.  For every `t`, projection
gives the summand-address bijection

\[
 q^{-1}(t)\longrightarrow p^{-1}(g(t)),\qquad(t,x)\mapsto x. \tag{BC.3}
\]

Thus empty fibres, multiplicities, and individual witnesses are preserved.
The exhaustive audit checks every map in the declared size-three envelope
with weights in `{-1,0,1}`.

A frozen hostile square commutes but omits one of two pullback witnesses.
For weights `(1,0)` its two sums accidentally agree; for `(1,1)` they do
not.  Even the lucky equality fails (BC.3).  Consequently a commutative
value square is not the same object as a Beck--Chevalley cell.

This supplies the missing native carrier for finite trace: pullback gives
the incidence, pushforward gives the fold, and (BC.3) is the residual witness
fibre.

Evidence: [pull--push certificate](evidence/Finite-pull-push-Beck-Chevalley-v1.json).


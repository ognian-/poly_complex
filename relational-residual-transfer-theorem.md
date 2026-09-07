# Relational residual-transfer theorem

Status: promoted finite/general algebraic theorem at Work 1778.

Let `q:X->Y` be a surjection and `m:X x X->X` a binary operation.  Define a
relation `m_q:Y x Y rel Y` by

\[
 m_q(y_1,y_2;y)
 \iff
 \exists x_1,x_2,
 q(x_i)=y_i\ \text{and}\ q(m(x_1,x_2))=y.                \tag{RT.1}
\]

Then the graph of `m_q` is exactly the relational direct image of the graph
of `m` along `q x q x q`.  This follows by unfolding the two membership
conditions.  Unlike ordinary quotient descent, no congruence hypothesis is
needed.

For a field `F`, multiplicative subgroup `G`, and `m=+`, (RT.1) is precisely
Krasner hyperaddition:

\[
 \bar a\boxplus\bar b
 =\{q(a'+b'):q(a')=\bar a,\ q(b')=\bar b\}.              \tag{RT.2}
\]

Consequently the square commutes in `Rel` or in the Kleisli category of the
nonempty powerset monad even when there is no operation `F/G x F/G -> F/G`
making it commute in `Set`.

For every input pair, the witness fibres

\[
 W^z_{y_1,y_2}
 =\{(x_1,x_2):q(x_i)=y_i,\ q(m(x_1,x_2))=z\}             \tag{RT.3}
\]

partition `q^-1(y_1) x q^-1(y_2)`.  Thus the complete relation plus its
witness fibres retains the exact source representative-pair inventory.
The output set alone generally does not.

The three finite quotient models from Work 1777 exhaustively instantiate the
theorem.  Both `K` and `F_7/{+-1}` have non-singleton output sets, establishing
that the relational codomain is load-bearing.

This is the campaign's first general controlled residual statement.  It is
observer-relative: it preserves possible quotient outputs, not the original
representatives.  It says nothing by itself about near-homeomorphisms,
cell-likeness, or Bing shrinking.


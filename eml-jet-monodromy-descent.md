# EML jets and monodromy descent

Status: established at Work 2206.

The first two jets of the EML cell are

`dE = exp(x) dx - dy/y`,

`Hess(E)=diag(exp(x),1/y^2)`.

A logarithm deck transformation adds the constant `-2*pi*i*k` to `E` and
therefore fixes every positive-order derivative.  The value is an affine
local-system section, while its derivative and Hessian descend as ordinary
coefficient sections.  This is a concrete case where object-per-dimension
separates value in degree zero from response in higher degree.

For `F=exp(E)=exp(exp(x))/y`, the deck action is killed already on values.
At `(x,y)=(0,1)`, after factoring out `F=e`, its gradient is `(1,-1)` and its
Hessian is `[[2,-1],[-1,2]]`.  The off-diagonal entries record the two-input
interaction that a diagonal occurrence observer would lose.

Jet descent does not reconstruct the missing constant branch: all sheets
have identical positive jets.  Nor does this finite calculation prove
monodromy coherence for every nested EML DAG.

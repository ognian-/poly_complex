# Complex and p-adic rectangular response

Status: established at Work 2174.

## 1. Shared integral spine

For `B=[[2,0,2],[0,3,3]]`, the Smith spine is `(1,6)`.  It has two typed
analytic readings.

- Over the complex torus, the kernel has identity component `C*` and
  component group `mu_6`.
- On a safe p-adic principal-logarithm chart, the derivative is the same
  matrix over `Z_p`; its cokernel is `Z_p/6 Z_p`, while its kernel has free
  rank one.

The p-adic response is surjective for `p` not dividing six.  At `p=2` its
cokernel has order two, and at `p=3` order three.  These are the p-primary
shadows of the integral Smith component group.

## 2. Finite exact observers

Modulo `8`, the map has image index two and kernel size sixteen.  Modulo
`27`, it has image index three and kernel size eighty-one.  Modulo `25`, it
is surjective and has kernel size twenty-five.  In each case

`|domain|=|kernel| |image|`

and the excess kernel factor beyond the free rank-one direction equals the
local Smith index.

The primitive comparison matrix `A=[[1,0,1],[0,1,1]]` is surjective modulo
all three prime powers and has only the free rank-one kernel.

## 3. Compatibility boundary

The compatibility is arithmetic: both observers factor through the same
integral matrix and its Smith factors.  It is not a canonical identification
of complex roots of unity with p-adic cokernel elements.  Complex logarithms
require a chosen local branch; p-adic logarithms use their own principal-unit
domains (and the smaller standard domain at `p=2`).  Boundary ramification
and ordinary Jacobian rank remain the Fitting-strata observer of Work 2173.


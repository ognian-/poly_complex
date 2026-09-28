# Native supplied-input services

Two new services extend the inherited engine without source-record casting.

`marked-octic-lattice-exact` accepts four exact bounded rational coordinates
in the specified Theory293 ABCD Betti marking of the Fermat octic. It returns
membership in the saturated integral8-span and the basis coordinates. A
constructed certificate may say integral=false. The caller's geometric
marking is a premise; the parser cannot authenticate arbitrary de Rham input.
The result does not construct an integral Chow representative.

`integral-unit-cancellation-exact` accepts a literal integral matrix,2..8 rows
and columns, with top-left pivot+1 or-1 and the finite-free-chain receiver.
It returns the reduced matrix and integral deformation-retraction maps.
Other pivots, rationalized coefficients and directed-filler casts are rejected.
Spectral metric cross blocks and the cancelled pair remain necessary for
lossless spectral reconstruction; this service does not discard them by fiat.

The new total is122 native rules,128 interfaces and the unchanged54 literal
catalogue objects. These supplied services are not automatic bindings of the
whole atlas. The geometric, completion and regulator proof schemas remain
non-executable. Full probe plans, exact outputs and hostile controls are
frozen separately. automatic_promotions=0.

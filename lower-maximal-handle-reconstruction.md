# Independent reconstruction of the lower-maximal handle

Status: promoted bounded theorem at Work 2390. Date: 2026-09-09.

Without importing the search allocator or its scores, a second construction
finds the unique maximal edge in `SM(P4 rel {0})`, removes its open cell, and
collapses the remaining core to one vertex in thirteen elementary pairs.  The
quotient is therefore a one-cell circle.

For a rank-one local system with loop transport `h`, its cellular boundary is
`h-1`.  At `h=-1` this is `-2`, so the kernel vanishes and the cokernel is
`Z/2`.  The factor two in the finite strategy transgression is thus forced by
the retained lower-maximal handle and its sign transport in this carrier; it
is not visible in the pure strategy tetrahedron.

Evidence: [certificate](evidence/Lower-maximal-handle-reconstruction-v1.json).

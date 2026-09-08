# `SH003` is a guarded incidence cell on a filtered trajectory carrier

Status: explicit same-carrier reconstruction at Work 2087.

The two old paths are not parallel semantic maps:

\[
P165\to P168\to P183:3,
\qquad
P165\to P177\to P183:6.
\]

They enter different input slots of the seven-ary synthesis.  `P168` observes
the ordered determinant filtration of a trajectory excess; `P177` observes
its endpoint and excess ranks.  Equating those outputs would be ill typed.

They do share a literal carrier when the missing provenance guard is added:

\[
0\longrightarrow E\longrightarrow T\longrightarrow R_B
\longrightarrow0
\tag{SH3.87.1}
\]

with a chosen flag of `E`.  The flag observer records the ordered graded
pieces and determinant line.  The relative-dimension observer records

\[
(\dim R_B,\dim E,\dim T).
\]

Their compatibility is

\[
\deg(\det E)=\dim E,
\tag{SH3.87.2}
\]

and applying the two observers in either order gives the same joint packet.
The exact sequence itself, with one carrier identifier, is the joint witness
restricting to both dependency spokes.

All 64 canonical filtered carriers pass.  Hostile controls show that relative
ranks do not recover an ordered flag and a flag does not recover endpoint
rank.  Thus the new cell is a rank-skipping **incidence/coherence cell**, not
an equality between the intermediate objects.

This resolves the guarded same-parent instance of `SH003`.  The old `P183`
production did not require its two inputs to arise from the same parented
trajectory carrier, so its unrestricted parent rule is not promoted.

Evidence: [same-carrier certificate](evidence/SH003-filtered-trajectory-same-carrier-v1.json).

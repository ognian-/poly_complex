# `SH004/005` close on one guarded formal pro-carrier

Status: explicit comparison cells at Work 2088.

Both shells connect two different inputs of `P211`:

\[
\text{FormalFold}\xrightarrow{P201}\text{FormalRelation}
\to P211:2,
\]

\[
\text{FormalFold}\xrightarrow{P203}\text{CompletedFold}
\to P211:3.
\]

`SH005` applies the same pair after the ramified base change `P202`.  These
outputs are not definitionally equal.  They acquire a canonical comparison
when both retain one pro-graph carrier

\[
\{\operatorname{Graph}(L_N),\rho_N\}_N
\tag{FC.88.1}
\]

over a complete separated adic ring, with surjective bonding maps.  Then

\[
\operatorname{Graph}(\varprojlim L_N)
\cong
H^0\!\left(\mathbf R\varprojlim
\operatorname{Graph}(L_N)\right),
\qquad \varprojlim{}^1=0.
\tag{FC.88.2}

For `t=s^e`, coefficient reindexing transports (FC.88.2), giving the
ramified `SH005` cell.  Twenty-seven base and 81 ramified scalar towers pass.
The common pro-carrier identifier is the joint witness restricting to the
two `P211` dependency slots.

The guards are sharp.  A fixed finite jet is not faithful; a compatible
tower over the noncomplete ring `Q[t]` can converge only in `Q[[t]]`; and the
tower `Z <-2- Z <-2- ...` retains a nonzero `lim^1` class.  Consequently the
new cells specialize `SH004/005`.  They do not promote the unrestricted
`P211` grammar, which does not require its two inputs to have the same
provenance carrier.

Evidence: [comparison certificate](evidence/SH004-SH005-formal-completion-same-carrier-v1.json).

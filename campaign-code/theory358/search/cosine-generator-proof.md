# Principal-real cosine syntax: a second completeness invariant

The original generator/classification question and two-constant request were
frozen before the new source inspection. The actual `EML-diversity.tex`,
lines318–349, specifies `S(x,y)=cos(x)-arccos(y)` and the constants `1` and
`a=arccos(1/4)`. It reports multiplication by prosthaphaeresis but prints no
literal multiplication expression there; it says reciprocal/division remain
unreachable. That is a source-scoped bounded report, not a nonexistence proof.

The native receiver here is a literal finite DAG with leaves `1,a` and real
variables, and binary gates `S`. Every right child is checked in `[-1,1]`, with
principal-real `arccos` in `[0,pi]`; every left child is real. On these actual
domains, each primitive value lies in `[-1-pi,1]`. Thus every non-leaf term
in the entire syntax has that bound: its root gate alone proves the invariant,
independently of depth, sharing, which constants are supplied, or how many
other gates occur. Leaves remain their actual variables/constants. This is a
new invariant distinct from the earlier identity/subtraction integer-linear
invariant. Neither invariant says that transported difference-law agreement
implies elementary generating completeness.

In particular, no such term can equal `1/x` on a nonempty open interval
`I subset (0,1)`: non-leaf terms have value at most1, while `1/x>1`; the leaf
`x` also cannot agree, and any constant leaf is constant. In a multivariable
receiver, equality to `1/x` on an open product cannot be a different variable
leaf either. Likewise no non-leaf term represents reciprocal on any domain
approaching zero, or unrestricted real multiplication on all `R^2`, because
these targets are unbounded outside the primitive root range; variable and
constant leaves are excluded by varying the other arguments. This is a proved
obstruction for the specified principal-real syntax and domains. It does not
exclude a reciprocal construction on an interval above1, bounded-domain
multiplication, a changed output-decoding chart, complex multivalued arccos,
or a genuinely extended syntax. Those are explicit reopening conditions.

The two constants do give an actual native constant-zero term. Write
`C(x)=S(x,1)=cos(x)`, `k=C(a)=1/4`. Then
`z=S(a,C(k))=k-arccos(cos(k))=0`, since `k` is in the principal inverse chart.
This finite literal DAG is executed gate by gate by `cosine_constructor.py`.
It produces `k=1/4,z=0` with every real inverse guard checked. This is not a
substitute for the missing pure-S multiplication expression. For retained
chart arithmetic, `R(t)=S(z,C(t))=1-t` only when `0<=t<=pi`; outside that chart
it becomes `1-arccos(cos(t))` and may reflect instead. Similarly
`A(y)=S(z,C(S(z,y)))=arccos(y)` only when `cos(1)<=y<=1`, because the inner
`1-arccos(y)` must remain nonnegative. The guarded partial inverse makes the
chart dependence visible; it does not provide a global inverse of cosine.

The preserved source claim can be pursued by extracting the cited Stachowiak
construction or finding an actual pure-S term. No unsupported generic
constructor, full classification or original Hodge/RDIC comparison is promoted.

# Work 292 — Branch AD, Conditioning, and Fold Provenance

Status: complete.

Date: 2026-08-28.

On the positive root chart `x=t^2, y=t>0`, the implicit tangent law is
`2y dy-dx=0`.  The root derivative is `1/(2t)`, exactly the derivative of the
EML-compatible macro `exp(log(x)/2)`.  Forward and reverse differentiation of
the square map and its chosen inverse compose to one on four rational points,
and every transpose pairing is exact.

As `t` halves, inverse sensitivity doubles, while relative cotangent homology
stays zero at every punctured point.  At `t=0` the relative differential is
zero, `(H1,H0)=(1,1)`, and inverse AD is undefined.  Cotangent homology thus
detects exact rank loss but not the magnitude of conditioning nearby.

Representing `t^2` as two multiplication occurrences records contributions
`(t,t)` and folds them to `2t`.  At zero both numerical contributions vanish,
but the two occurrence identifiers remain.  Fold provenance explains the
derivative sum; it does not explain branch monodromy.  Conversely, monodromy
is constant across punctured radii and does not explain the changing
condition number.

The cusp and inverse controls further separate total singularity and retained
domain from sensitivity.

```text
report identifier  Coh_poly/work292-branch-ad-fold-sensitivity/v1
report digest      f4d7f47f0f49a18b8e7d78c53ccd224907f5bb054ca75dcbfeb056e35c54a961
source             c25268749dcef481337362bc3e111c7a1974d5246670c3a0c803c6fadd7bbcc7
```

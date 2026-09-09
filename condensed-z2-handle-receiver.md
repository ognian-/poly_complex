# Condensed `Z_2` Handle Receiver

Status: proved on finite extremally disconnected tests. Date: 2026-09-09.

The topological abelian group `Z_2` defines the condensed group

```text
underline(Z_2)(S) = Cont(S,Z_2).
```

For finite extremally disconnected `S`, this is `Z_2^S` and is canonically the
inverse limit of `(Z/2^n)^S`.  Finite jointly-surjective cover descent is the
ordinary equalizer statement that a function upstairs descends precisely when
it is constant on each fibre.

The sign handle acts by `-2`.  On `Z_2^S` its kernel is zero and its cokernel is
`(Z/2)^S`.  At every finite residue level both kernel and cokernel have size
`2^|S|`; the kernel transition maps eventually send each nonzero element to
zero, giving zero inverse-limit kernel.

This is an honest condensed receiver, but deliberately a small one.  Ordinary
free abelian point-linearization does not commute with the same profinite
limit, as the unbounded-support `mu_n` witness proves.  No solidification,
completed tensor product, derived condensed module, or perfectoid untilt is
claimed.


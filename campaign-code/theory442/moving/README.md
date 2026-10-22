# Moving-family companion

Read [the note](manuscript-v1.md) and [its mathematical appendices](appendices-v1.md).
The note prints all parameter functions, the chosen branch, the degree-six map,
the native curve quotient and every graph-ideal operation. The appendices supply
the central character exhaustion, regular connection, marked-branch identification,
cylinder argument and calibrated contraction. This is a companion application and
dependency treatment, not a third novelty-certified paper.

From a copied `moving` directory, run:

```sh
python verify_v1.py
```

Here `python` denotes a Python interpreter in which `import sage.all` succeeds.
On a standard SageMath distribution, `sage -python` supplies that interpreter.
Some environment wrappers named `sage` already invoke Python and instead accept
`sage verify_v1.py`; inspect the installed wrapper rather than adding `-python`
to such a wrapper. These files themselves use no launcher-specific paths.

The verifier has no repository imports or network dependencies. It reconstructs
the compact elliptic map, checks its derivative and target identity, verifies the
root rigidification and expanded graph coefficients, the native quotient identity,
all128 support-stabilizer substitutions and the mismatched-sign control. It also
checks every288-character coefficient in the central integral witnesses and their
actual26/28 sparse terms. No certificate is overwritten.

The topological and relative-family conclusions require the supplied written
proofs. The verifier does not prove the analytic identities or flat continuation
by testing a sample. The sharp central denominator8 and the moving upper bound128
remain different statements. Optimal moving denominators, deformation of the
central integral residual cycles, singular-fibre continuation and broader integral
arithmetic descent remain open.

Historical producers and certificates are included as pinned provenance. Their
old task-status fields do not override the companion's later, explicitly stated
results and open obligations. The published entry point is the verifier above.

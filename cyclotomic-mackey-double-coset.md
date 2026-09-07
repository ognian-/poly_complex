# The finite cyclotomic Mackey cell has witness-level incidence

Status: exhaustive additive special-fibre theorem. Date: 2026-09-07.

Let `H,K <= C6`, and let `x` be `H`-fixed.  On the full fixed-object tower,
the campaign verifies

\[
 \operatorname{res}_{K}^{C_6}\operatorname{tr}_{H}^{C_6}(x)
 =\sum_{[g]\in K\backslash C_6/H}
 \operatorname{tr}_{K\cap H}^{K}(g x),                 \tag{1878.1}
\]

where the formula is simplified by the abelian subgroup geometry.  Six
panels include nested, equal, free, and transverse subgroup pairs.  Every
value comparison is exhaustive on the 729-element special fibre.

The higher cell is not just equation (1878.1).  For each double-coset
representative, the implementation retains the cosets of `K cap H` in `K`
and proves that their translated `H`-cosets biject with the full `C6/H`
transfer witnesses.  This is the proof-relevant incidence behind the sum.

For the transverse pair `C2,C3`, there is one double coset and trivial
intersection.  For `H=K=C3` there are two double cosets; for `C2` there are
three.  These counts are structural and not products of subgroup indices.

The tempting scalarization

\[
 \operatorname{res}_{K}^{C_6}\operatorname{tr}_{H}^{C_6}(x)
 =[C_6:H]x                                               \tag{1878.2}
\]

fails on an explicit `C3`-fixed ramified element.  The missing datum is
coefficient conjugation: subgroup conjugation is trivial because `C6` is
abelian, but `gamma` still acts nontrivially on `x`.

This is a genuine finite Mackey-shaped cell.  It does not settle nonabelian
conjugation or provide spectral transfer coherence.

Evidence: [Mackey certificate](evidence/cyclotomic-Mackey-double-coset-v1.json).

> **Freeze evidence, not ontology.**

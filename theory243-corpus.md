# Theory 243 read-only mirrored-source intake

The blind four-client packet was frozen before this intake. Sources below were
read from `../poly-assist/sources/arxiv` without modifying that mirror.

| Primary source and pinned archive SHA-256 | Applicable statement | Exact boundary here |
| --- | --- | --- |
| Saito, [arXiv:2306.13038v2](https://arxiv.org/abs/2306.13038), `9b7876394b320a03e25a938a6c2b17424c8371cc0e498ba12db21bdd805be8cb` | `source/main.tex:234–256`, formula (2.3.3): filtered nearby cycles commute with proper direct image in the stated Hodge-module setting; §§1–2 require the proper Kähler family, reduced/SNC and filtration hypotheses. The Theory 240 proper regular reduced-SNC semistable model after `t=r^8` appears to meet this one-parameter geometric setup. | This gives a **structural same-family proper Gauss–Manin/nearby bridge**, with standard D-module degree shifts. It does not identify the 64 local rays with the 49 exceptional Chow classes or establish a rational period matrix. Saito's `:258–266` warns that a local logarithmic D-module need not glue globally to the nearby D-module from a cohomology-sheaf match. |
| Blanco, [arXiv:2506.20280v1](https://arxiv.org/abs/2506.20280), `28e451c80fe2c0456dc5c75035ff3c82f5d89216833b2473c90c2e2aa0c045aa` | `source/GM_ICIS.tex:83–104,832–850`: Brieskorn-lattice Gauss–Manin description and nondegenerate Gelfand–Leray/vanishing-cycle pairing. The hypersurface local germ is a special case. | Licenses the 64 local integrals as **local** Gauss–Manin solutions, not as global proper-family periods or rational Chow coordinates. |
| Davis–Yang, [arXiv:2605.25314v3](https://arxiv.org/abs/2605.25314), `4745695b3d66e3dbf45141019387e1bb058c07ce7527553a6c445ff9e50fe214` | `source/severalvariable.tex:345–405,417–441,454–496`: multi-`V` and monomial specialization with SNC, global functions, MHM and product-proper-map guards. | The vertical `D1,D2` are not two pulled-back base-coordinate divisors, and four `y_i^8` summands are not four SNC divisors. Chartwise method only; no direct global multi-`V` comparison. |
| Karpishpan, alg-geom/9405005v1, `f854a34db85b3e0a06c8fcd16e95f380a3a2986c7afae5fb04f8f4439a7261eb` | `source/main.tex:52–145,896–1009`: second period differential on smooth deformations. | A method for the selected mixed IVHS calculation, not its receiver-local matrix or vanishing. |
| 2026 false friend, [arXiv:2609.23469v1](https://arxiv.org/abs/2609.23469), `e4dfa6cbeb5f0b1730b44140c649faa68ed4c25a1b2d43552903953795691050` | `source/0920.tex:260–303`: filtered derived blow-up formula for an **ordinary** smooth-center blow-up. | Theory 240 uses a weighted modification. No direct filtered nearby/Chow shortcut follows. |

Euler reflection reduces the local period coefficient to a common `π²`
multiple with entries in `Q(ζ16)` after Tate normalization; that
cyclotomicity is not a rational Betti/Chow identification. A native coordinate
comparison still requires the branch- and orientation-fixed local-to-global
vanishing-cycle map, kernel/image on 64 rays, explicit comparison with
`Q_+−Q_-` exceptional prelog classes, double-locus boundary and 2-primary
saturation, and transverse-moduli Gauss–Manin transport to the smooth IVHS.
The cheapest falsifier is one computed local-period/exceptional-cycle pairing
or one local ray killed by the local-to-global map. Source proximity has no
promotion authority; `automatic_promotions=0`.

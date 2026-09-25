# Theory270 solid source boundary

Advisory exact-source/atlas-adapter packet, `automatic_promotions=0`.
The main agent authorized corpus intake only after freezing the blind packet.
At read time its SHA256 digests were
`09e0121c29371974b62f006dcc68441cf4e7beb84875e7c8f1863a59f94c27b6`
(`theory270-blind-halo.md`) and
`9493e3ba5cd27201941ce42d131f43796db7189e17f7807b6ebba2974c89afaf`
(`theory270-blind-halo.json`). The entire 163-line source was then read,
without modification:

`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`,
SHA256 `ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.

Source: Brav–Konovalov, *Beilinson–Parshin adeles via solid algebraic
geometry*, arXiv:2403.08472v3.

| Anchor | Exact imported scope | Theory270 use |
| --- | --- | --- |
| 15–26 | Static finite-type base A; fully faithful continuous symmetric-monoidal embedding of ordinary derived A-modules; explicitly not general product-preserving | B remains fixed; continuous means colimit-preserving here, hence exact between stable categories. Ordinary free/projective modules map to sums/retracts of the heart object B. No general iota/product exchange is used. |
| 27–34 | Solid products of B are compact generators, with tensor formula on products of units | Inherited compactness and finite Roos model of E only |
| 117–125, `lem-tensor-vs-prods` | Compact tensor coefficient C; any index set J of factors with one common cohomological upper bound | Set C=E and apply only to the degree-zero family iota(P_i^q), with q fixed. Arbitrary ranks and arbitrary index sets are allowed. |
| 137–138 | Complete standard t-structure; exact products and filtered colimits | Cohomology commutes with products and coproducts; finite-overlap comparisons and the finite E bound |
| 140–163 | Source proof retains the uniform upper bound | No attribution of the unrestricted ordinary-input theorem to this source proof |

The ordinary global-dimension bound is **not a source quote**. Section 2
of `theory270-solid.md` supplies the full induced-module sequence over
Z[t], its polynomial remainder formula, the length-two projective
resolution argument, and localization to B. The sole elementary PID input
is that subgroups of free abelian groups are free. Section 4 separately
proves that every unbounded ordinary complex is built in two actual
fiber triangles from formal projective complexes. This is not the false
assertion that every complex over a ring of global dimension two is formal.
The nonsplit Koszul example checks that distinction.

The new finite-overlap proof uses a uniform amplitude bound only after
tensoring **ordinary projective modules** with E: these are retracts of
coproducts of E. It does not deduce finite Tor-amplitude on all solid heart
objects from E's own finite amplitude. The subsequent proof uses exact
products, natural finite cofiber diagrams and a uniform finite presentation
depth; no completeness convergence or uncontrolled unbounded totalization
is inserted there.

The compact source lemma, embedding, and t-structure inputs support the
new local argument under their precise hypotheses. They do not supply
an arbitrary-solid product theorem, native perfectoid descent, or a
nonzero outer obstruction. Source proximity is not an authority upgrade;
the parent's independent reconstruction remains required.

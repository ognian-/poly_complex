# Theory440 moving lane

The primary candidate result computes zero in all 80 surface cohomology blocks
and all 1024 Tate coefficients of the resolved degree-64 inverse on the actual
selected smooth sector. This gives an integral graph norm identity for integral
marked classes. It does not construct their integral algebraic source preimages.

The exact source-line subgroup has basis `16D0,16D1`, represented by actual
integer line combinations. Together with integral Lefschetz `(1,1)` and the
new graph norm, this gives a pointwise integral-algebraic multiple `4096δ`
for integral Hodge classes in the full rank-24 sector. Existing named moving
denominator bounds remain stronger on their narrower receiver.

The additional singular probe finds a four-dimensional local selected Milnor
sector at each of four simple-boundary points. Its order-four monodromy is
killed by the native fourth-order ramification. A regular model and marked
cycle specialization remain missing.

Read `exceptional-vanishing-proof-v1.md` and
`singular-and-arithmetic-proof-v1.md` for the full arguments and guards.
`facet-handoff-v1.json` retains all six moving facets. All results are advisory
until independently reviewed and admitted by root. No native constructor,
parent closure, integral Chow descent or global optimality is claimed.

Exact new mechanisms and changed-receiver checks:

```sh
bash campaign-code/theory361/run-python.sh campaign-code/theory440/moving/exceptional_coefficients_v1.py
bash campaign-code/theory361/run-python.sh campaign-code/theory440/moving/source_line_lattice_v1.py
bash campaign-code/theory361/run-python.sh campaign-code/theory440/moving/singular_eigenprobe_v1.py
bash campaign-code/theory361/run-python.sh campaign-code/theory440/moving/source_arithmetic_v1.py
```

The separately callable finite checker specializes the proven-candidate
cohomological inverse to a rational target and one of the eight actual
markings. It returns whole-block zeros, the original ABCD target and the
precise integrality/denominator guards. It supplies no cycle equations.

```sh
python3 -B campaign-code/theory440/moving/marked_inverse_checker_v1.py --input campaign-code/theory440/moving/requests/positive.json
python3 -B campaign-code/theory440/moving/marked_inverse_checker_v1.py --input campaign-code/theory440/moving/requests/changed.json
python3 -B campaign-code/theory440/moving/marked_inverse_checker_v1.py --input campaign-code/theory440/moving/requests/wrong-domain.json
```

The last invocation rejects. The service validation receipt records 12 valid
and 12 hostile invocations, including exact schema, numeric type, domain,
authority, duplicate-member, nonfinite and bounded-input controls.

Source pins include Nie's integral blowup formula, Stacks' regular blowup
restriction and Dimca's equivariant weighted Milnor mechanism. Fresh current
atlas search and proposals precede constructor execution. No corpus mirror
file was changed. Estimated actual source implementation is 6.5 of 12
substantive units; administrative and manuscript work is excluded.

`automatic_promotions = 0`.

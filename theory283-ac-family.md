# Theory283 AC: an exact all-word alternate-helper family

This is a post-panel mathematical generalization of `fresh-5-5`, not a new
prospective success sample. Its motivation is explicitly outcome-informed.
No main design, code, source panel or historical evidence is changed.
`automatic_promotions=0`; root adjudication remains required.

For every integer `n>=0`, take the literal freely reduced source

`S_n = (y x y x^-1 y^-1, y^(n+1) x y^-n)`.

Its exponent determinant is `-1`, but that alone is not its realization.
For the witnessed coordinate word `Q=(4,3)`,

`beta(x)=y^-1`, `beta(y)=yx`,
`gamma(x)=xy`, `gamma(y)=x^-1`.

The two compositions are the identity on both free generators. Direct
substitution and free cancellation give

`gamma(S_n) = (y x^-1 y^-1, x^-n y x^n)`.

Choose the SECOND row with unique-core generator `y`, rather than the
first-return helper in row zero. Exposing its cyclic conjugator uses `n`
coordinate conjugations by `x`, which lift to native conjugations of row
one by `y^-1` (ID 13). The coordinate helper is then literally `y`. Streaming
the other row uses right multiplication by that helper, conjugation by
`x^-1`, right multiplication by its inverse, and inversion. After transport,
these are native IDs `(2,8,3,0)`. The terminal inverse-basis correction is
`(2,5)`, the reversed inverse of `Q`. Thus the fully paid literal path is

`P_n = (13 repeated n times, 2,8,3,0,2,5)`.

Here is a direct native derivation independent of trusting the transport
compiler. After `j` of the initial conjugations, `0<=j<=n`, the state is

`(y x y x^-1 y^-1, y^(n+1-j) x y^-(n-j))`.

After these `n` atoms the second row is `yx`. The following six states are

`(yxy,yx)`, `(y^2 x,yx)`, `(y,yx)`, `(y^-1,yx)`, `(x,yx)`, `(x,y)`.

Every transition is exactly its displayed literal14 atom. In particular,
the last two atoms are paid; the intermediate basis is not treated as the
target. The source and intermediate state lengths are

`2n+7, 2n+5, ..., 7, 5,5,3,3,3,2`.

Therefore the exact resources, including source, endpoint and every no-op,
are

`A=n+6`, `B=2n+7`,
`W=(n+1)(n+7)+21=n^2+8n+28`.

This is a written all-`n` proof, not interpolation from finitely many traces.
The frozen check in `theory283-ac-family-design.json` independently expands
the specified cases `0<=n<=20`; it checks all literal states, exact endpoint,
length sequence and resource formula. This finite validation is a separate
authority class from the proof and from an actual author-paid experiment.

At `n=2` this is precisely the prospectively drawn `fresh-5-5`. Its full
finite inherited-family archive has selected vector `(11,11,63)`; the new
helper path has `(8,11,48)`. This establishes an actual strict improvement
for that frozen finite producer and source. It does NOT assert that `P_n`
is globally shortest, that it improves the old selector for every `n`, or
that all-helper enumeration improves generic success. The 48-source panel
showed no success-rate gain and materially more calls for the deeper arms.

# Theory279 — supplied character-kernel constructor

`character-kernel-exact` consumes one literal `CharacterKernelInput`, with
exact fields weights (three integer1..6), N (integer2..32), matrix (2x2
integer entries-32..32, nonzero determinant), coefficient `Z`.

It computes Smith factors only to count the common kernel, then retains the
three addressed row-character kernels separately. Their orders and relative
kernel sizes produce rank, nullity and exact integer factor products and
pseudodeterminant by the reviewed Theory279 formula. It does not build the
large Gram matrix; separate small exact Gram reconstructions test that formula.
Same Smith factors do not imply the same ordered character-kernel packet.

The constructor rejects real weights even though the written analytic theorem
allows them; it rejects booleans as integers, malformed/extra fields, singular
matrices and out-of-bound inputs. No arbitrary atlas record supplies an input.
No runtime theorem about an infinite cover, Hodge cycle, or native solid object
is inferred. The parent torus-fold constructor remains available with its
older bounds and explicit Gram output. This adds one supplied rule/interface,
not an atlas-wide binding or default ranking change.

The example uses N7, weights(1,2,1), matrix((1,0),(2,7)). Its rank is42
and pdet is7^56, although its dynamic family has a non-Haar limiting law.
Manual/main first origin is retained. Native execution and hostile receipts
are issued only after explicit reviewed input and goal agreement.

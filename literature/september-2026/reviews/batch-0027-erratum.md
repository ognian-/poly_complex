# Frozen Batch 0027: logarithm-argument correction

The original unissued mechanism shard is preserved byte-for-byte at
`mechanisms/batch-0027.jsonl`, SHA256
`8354da15f1fca887e84b0f64efb5a2a58c6abfc65fb955042f404441adfb4361`.

The corrected shard has SHA256
`47b3c25c6cc591384bd870b2f664909f85921bd41cb375ba4b32433a2ddd98de`.

The publication uses `mechanisms/batch-0027-v2.jsonl`. Its only semantic edit
is the guard on `sep26:2609.14909:v1:m2`: “all supported logarithms are
positive” becomes “all supported logarithm arguments are strictly positive;
no positivity of logarithm values is assumed.” Coefficient and incidence
probabilities lie in (0,1] on their support, so their logarithms need not be
positive. The separately used `log(alpha_i)>=0` remains a different fact,
since a supported incidence has a positive integer exponent.

The skeptical reader checked the pinned polynomial source at lines1649-1655
and1771-1772. They also checked the charged-graph fixed-lattice argument,
signed Laplace endpoint and cumulative identities, and integral cubic
norm/projector descent. Those are bounded source-fidelity checks, not
independent verification of the papers or their imported theorems.

Original readings are unchanged. No atlas promotion, constructor execution
or production search change follows from this correction.

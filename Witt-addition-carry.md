# Witt addition is a ranked carry process

Status: exhaustive `W_4(F_2)` result. Date: 2026-09-09.

All 256 pairs reconstruct addition modulo 16 from four output digits and one
carry receipt per digit.  The pair `1+1` is the decisive hostile control:
componentwise XOR gives zero while Witt addition gives `2`.  Teichmuller
multiplication still gives `1*1=1`, so multiplicative and additive lifts stay
separate.

Evidence: [certificate](evidence/Witt-addition-carry-v1.json).


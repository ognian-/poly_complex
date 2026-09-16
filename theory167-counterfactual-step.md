# Phase-index-free counterfactual search step

Claim 167.133.  The native occurrence, Chow-degree, and Chow-branch clients
admit a pure partial transition

\[
\delta:S\times\Sigma\rightharpoonup S
\]

implemented in `apoly/theory167_counterfactual_search.py`.  Its state contains
the episode type, revealed typed features, verified observation digests,
remaining budget, guard debt, and outcome.  It contains no round number or
ordered replay, but its sufficient statistics necessarily summarize prior
actions.  Every transition recomputes a client on a fresh content-addressed
cache and mutates neither atlas nor source state.

This is the missing action-system adapter in Wave 25 Track A.  It is a designed
native-client benchmark, not an empirical model of the entire atlas search.

> **Freeze evidence, not ontology.**

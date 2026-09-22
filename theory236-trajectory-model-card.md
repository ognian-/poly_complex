# Theory 236 trajectory policy model card

- External artifact: `/home/ogi-agent/poly-ml/theory236/trajectory-policy-v1.json`
- SHA-256: `27717ab2f645fef4dd9ef965e378c51bc0795230f7e6812660532e7824d6c2ca`
- Train: Theories 228–234 (646 eligible steps).
- Temporal holdout: Theory 235 (208 eligible steps).
- Headline features are anonymous structural quantities; candidate IDs, paths, verdicts, checker outcomes, and benchmark labels are excluded.
- A separately reported semantic-name/authority ablation is not the headline result.
- An unpruned exact oracle covers eight small frozen decoders: seven have zero regret and one learned route has cost regret 2.
- The model orders typed grammar actions; it neither expands the grammar nor certifies mathematics.
- Exact types, guards, residuals, authority, and manual adjudication remain hard boundaries.
- RL readiness gate: `True`.

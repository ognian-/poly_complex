# Independent Theory398 integral/root review

Run from the repository root. All output stays in this review directory.

- `./campaign-code/theory361/run-python.sh campaign-code/theory398/review-integral-root/reconstruct_exact_v1.py`
- `./campaign-code/theory361/run-python.sh campaign-code/theory398/review-integral-root/reconstruct_linking_flow_v1.py`
- `./campaign-code/theory361/run-python.sh campaign-code/theory398/review-integral-root/reconstruct_wall_v1.py`
- `python3 campaign-code/theory398/review-integral-root/check_counter_v1.py`
- `./campaign-code/theory361/run-python.sh campaign-code/theory398/review-integral-root/reconstruct_q8_signed_v1.py`

These scripts rebuild mathematics from saved literal operands, without importing author construction functions. The counter script compiles the inherited exact algorithm into a temporary binary in this directory, compares sixteen restrictions with independent brute force, and deletes the binary. This is not a third full central-fiber recount.

The first two exact-reconstruction attempts failed due to a Sage row/vector API mismatch and then JSON serialization of Sage integers. Their logs remain historical failures. The final five scripts all completed with exit zero. Written analytic/geometric arguments and review limits are in mathematical-review-v1.md; per-family authority is in family-assessments-v1.json. The review makes no original-predicate closure or automatic promotion. After seal, any changes require additive evidence rather than silently rewriting this packet.

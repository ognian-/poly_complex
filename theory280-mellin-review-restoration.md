# Theory280 Mellin review — operational ownership restoration

During parallel review, another agent accidentally used Add File on the
already-authored, untracked primary review Markdown and helper. The original
`theory280-mellin-review.json` was not changed. Publication was paused while
the collision was resolved. This was a file-ownership error, not a failed
mathematical check or a new analytic defect.

The other agent preserved its accidental duplicate versions separately as
`theory280-mellin-secondary-readthrough.md` and
`apoly/theory280_mellin_secondary_unrun.py`, explicitly unrun. The owning
reviewer restored the original primary Markdown and helper verbatim from
its prior apply_patch history. No experiment or numerical diagnostic was
rerun and the original JSON was not regenerated.

Restored file SHA256 values:

- `apoly/theory280_mellin_review.py`:
  `bc3c8af6444d9d021e29662c3c953ebd1048be81fc008a75704af738c56852fd`
- `theory280-mellin-review.md`:
  `e019160940fe79202009783b8745f15840248ea9b69f96c95184fa42c1f45d29`
- Unchanged `theory280-mellin-review.json`:
  `052953b2ee9ede44b7b6956aee3511b3a5e8c80cc0ec42b12fb350e6d01b1d6b`

The helper hash exactly matches the pre-collision JSON pin. Every file pin
in the Mellin, AC and native independent-review JSON receipts was checked
read-only and matches its current bytes. The Markdown is restored from
the owner's complete prior patch, not reconstructed from the other agent's
summary. Primary review ownership remains with the original reviewer.

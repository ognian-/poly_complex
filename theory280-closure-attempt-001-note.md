# Closure archive correction

The first closure receipt was generated while moving three failed Lean
drafts out of the library tree. The move helper normalized their final
blank line. The subsequent explicit digest check detected this; the blank
line was restored to preserve the original hashes exactly. No theorem,
successful Lean core, test result, atlas or review changed. The first receipt
is retained as `theory280-closure-attempt-001.json`; the final
`theory280-closure.json` pins the restored byte-exact archive and supersedes
that intermediate artifact inventory. The goal was not marked complete then.

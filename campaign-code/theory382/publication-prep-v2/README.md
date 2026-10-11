# Theory382 versioned publication input migration

Use the commands from `../publication-prep/README.md` with directory
`publication-prep-v2`. No old helper or frozen root input is modified.

The root creates `root/input-versions-v1.json`, pinning seven adopted inputs:
selected records, residual decisions, residual handoff, mathematics freeze,
local lifecycle and successor portfolio use v2; record assembly uses v3.
Every other root input retains its declared v1. Preflight checks the complete
role set, exact file names, hashes and root authority. Publication, search,
successor and closure pin this version map. Mathematical authority remains
root-only, and all other serializer guards are retained.

The successor capture framework already follows the published pointer and
scope references for lifecycle, precise residuals, handoff and portfolio.
It needs no path rewrite. Predecessor381 evidence still uses its original v1.

Only root runs publication or activation. A dry run creates no mathematical
artifact, ledger event or alias replacement. This migration adds no mathematical
result, native port, closure, service, trajectory training or completed goal.

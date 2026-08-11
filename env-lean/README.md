# Lean + Mathlib project (Environment C, §25.13)

Trusted formal-verification layer for `theory-1.md`.

## Toolchain

- **Lean 4.33.0** + **Lake 5.0.0** via `elan` (`~/.elan`).
- **Mathlib** pinned to tag **`v4.33.0`** in `lakefile.toml`; prebuilt `.olean`
  artifacts are fetched automatically by Mathlib's post-update hook (no
  from-source build required).

## Use

```bash
cd /home/ogi/github/poly_complex
./lean-env.sh status        # versions + pinned Mathlib
./lean-env.sh build         # lake build
./lean-env.sh lake build EnvLean
```

Or directly:

```bash
export PATH="$HOME/.elan/bin:$PATH"
cd env-lean
lake build
```

## Verified (see `EnvLean/Basic.lean`)

- `Polynomial ℤ` carries `Semiring` and `CommRing` instances → `ℤ[X]` of §1.1.
- Distributivity `a * (b + c) = a * b + a * c` proved by `ring` → §8.
- `Decidable (p = q)` for polynomials → Prop 2.1 (coefficient comparison).

## Note

`lake update` exits cleanly but, due to a known Lake 5.0.0 / Mathlib post-update
interaction, does **not** write `.lake/manifest.toml`. Reproducibility is still
guaranteed by the pinned `rev = "v4.33.0"` plus the pinned `lean-toolchain`; the
build is fully functional (8708 jobs succeed using the prebuilt Mathlib oleans).

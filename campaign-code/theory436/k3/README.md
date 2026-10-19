# Actual K3 model comparison

`quotient-discriminator-v1.md` contains the geometric derivation and exact source
comparison. `manifest-v1.json` is the advisory handoff. Root and an independent
reviewer must adjudicate the mathematical claims before atlas publication.

The actual surface has a cyclic symplectic order-four quotient with equation
`y^2=x^3-r^4(r-1)^2(r-a^2)^2`. That quotient is identified with a known rational
elliptic quadratic-base-change family. On the nonisogenous locus an integral
discriminant argument excludes the original surface from the standard product
`F^(n)` models, including product Kummer/Inose. The full two-primary lattice and
non-product Kummer alternatives remain open.

Run the separately callable exact algebra checker:

```sh
bash campaign-code/theory361/run-python.sh campaign-code/theory436/k3/quotient_model_checker_v1.py --input campaign-code/theory436/k3/requests/a5_2.json
```

Optional `--output PATH` writes the same JSON, including rejected requests.
Exit codes are zero for acceptance and two for rejection. The checker executes
the quotient/base-change identities, local valuations, root-lattice determinant
and finite arithmetic. Its geometric outputs are explicitly conditioned on the
written proof and inherited Picard-rank result; a PASS is not an independent
geometric proof or a native constructor. `validation-v1.json` records four valid
inputs and six hostile inputs. Integer-j parameters require another nonisogeny
certificate and are refused in discriminator mode; the coordinate mode remains
available for smooth CM parameters.

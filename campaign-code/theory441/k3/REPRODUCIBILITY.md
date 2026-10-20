# Reproducing the K3 calculations

The manuscript contains the mathematical arguments. The accompanying programs
check polynomial identities, finite integral matrices and the stated finite
point counts. They do not prove the analytic or geometric source theorems,
good reduction, Torelli, or novelty.

## Exact paper calculations

The checks were run with SageMath 10.9. With Sage's Python available, run:

```sh
sage -python reproduce_v1.py
```

From this repository the equivalent invocation is:

```sh
bash campaign-code/theory361/run-python.sh campaign-code/theory441/k3/reproduce_v1.py
```

The output checks the universal six-pairing resolvent, the actual twist map,
the depressed division polynomial and the norm-three dihedral identity.
Wrong signs in the resolvent and twist fail. The finite calculation returns
56 points for the specified Kummer and 96 for each of the two elliptic K3
models at \(a=2,p=5\). The fibre classification and resolution proof remain
essential inputs to those last counts.

The frozen output is `reproduction-output-v1.json`. Reproduction writes only
to standard output, so it does not replace historical evidence.

## Source-model comparison

The source adapter in the companion `k3-source` directory uses only Python's
standard library:

```sh
python3 ../k3-source/polarization_theta_adapter_v1.py
```

It checks the quotient period lattice, natural polarization and finite theta
representation in the Hulek–Nieto–Sankaran convention. Its generic smooth
quartic conclusion requires the written nonisogeny argument; the code does
not decide whether two arbitrary elliptic curves are isogenous. It does not
evaluate periods or eliminate theta constants to algebraic coordinates.

## Proof and claim boundaries

| Claim | Evidence |
|---|---|
| Actual quotient field | Universal identity plus the stabilizer and generation proof |
| Integral comparison | Geometric trace maps, monodromy-selected extension and integral lattice calculation |
| Complex Kummer identification | Integral Hodge comparison and the cited high-Picard Torelli theorem |
| Arithmetic nonisomorphism | Resolved counts plus good reduction and the smooth-family argument |
| Known \((1,3)\) model class | Actual polarization, source hypotheses and marked period adapter |
| Novelty | A bounded literature comparison; no priority certificate |

An agreement of finite point counts would not prove isomorphism. An integral
transcendental operator does not turn rational coefficients into integral Chow
coefficients. The computation at the CM parameter in the polarization adapter
does not apply the generic Néron–Severi formula there.

Independent reviews and the final claim crosswalk are part of the review
package. The campaign's internal reviews are not external peer review.

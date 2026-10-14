# Exact rational reconstruction on the literal K3 product

Run `python3 campaign-code/theory403/geometry/reconstruction_service_v1.py` with one JSON object on standard input. The function `run(input)` is separately importable. No Sage or third-party package is needed.

The exact keys are `schema`, `marking`, `coordinates`. Their values are `Theory403MarkedHodgeInput-v1`, `rho18-S-times-Eplus-Eomega-Ctransport-rational-v1`, and a list of 134 exact rational strings or integers. Floats, booleans, omitted coordinates, and other marking identifiers are rejected. Each rational string has at most 160 characters.

The receiver is the literal rho18 K3 S and A=Eplus×Eomega. The marking consists of actual elliptic symplectic Betti bases, the ordered ten invariant and eight anti-invariant divisor classes, and the T(S) marking C^t(w)/12. The CM action is diag(J,J), J=[[0,-1],[1,-1]]. These coordinates must be supplied with an independently certified geometric comparison. A label does not establish that comparison. The service does not compute an original Pham or de Rham adapter.

The coordinate order is: two factor classes; 18×2 divisor products, with the A index varying fastest; 18×4 NS(S)⊗W coordinates; 4×2 T(S)⊗NS(A) coordinates; the 4×4 transcendental correspondence matrix in row-major order. The final block uses the polarization correspondence identification. The first 38 and final two reconstructed coefficients are the complete rational 40-class portfolio. The 80 middle coordinates and every entry of the transcendental residual are checked.

A checked result contains signed rational cycle coefficients and ideal recipe identifiers. `equation-portfolio-v1.json` is the required sidecar. Recipe `pointS_times_A` means its `ambient_ideal` plus `pointS_ideal`; `S_times_pointA` means ambient plus `pointA_ideal`; `Dk_times_Fj` means ambient plus the selected divisor and factor ideals; `W0` and `sigma_W0` are the two complete saturated ideal lists. All are interpreted in the specified product of weighted projective spaces. The listed irrelevant-ideal saturation gives the corresponding projective subschemes. Generic reduced cycle multiplicity is one. Rational coefficients retain every subtraction in the raw graph-to-class conversion.

The equation domain has dimension 24. A checked class with nonzero D10–D17 product coefficients is reported as an incomplete ideal output, with the exact pending indices. Its rational class coordinates are solved, but those sixteen divisor-product eliminations remain pending. Integral generation, a canonical representative, arbitrary varieties, approximate period recognition, and automatic promotion are outside this service.

`reconstruction-service-validation-v1.json` contains three changed valid inputs and five hostile inputs. The full derivation, degree data, field guards, and completeness distinction are in `geometry-derivations-v1.md`, sections 1–3.

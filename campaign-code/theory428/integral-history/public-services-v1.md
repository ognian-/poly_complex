# Separately callable integral-history services

Run the twenty recorded changed-input and hostile controls with:

```sh
python3 -B campaign-code/theory428/integral-history/check_services_v1.py
```

Four services are available. The affine full84 action and retained moving-profile
coupling use ordinary Python. The actual metric principal-minor bound and
energy-adapted full-cable trial use the repository Sage launcher.

```sh
python3 -B campaign-code/theory428/integral-history/affine_q8_service_v1.py campaign-code/theory428/integral-history/requests/affine-valid.json
python3 -B campaign-code/theory428/integral-history/moving_profile_service_v1.py campaign-code/theory428/integral-history/requests/choice-changed.json
bash campaign-code/theory361/run-python.sh campaign-code/theory428/integral-history/metric_minor_v1.py campaign-code/theory428/integral-history/requests/metric-valid.json
bash campaign-code/theory361/run-python.sh campaign-code/theory428/integral-history/cable_energy_service_v1.py campaign-code/theory428/integral-history/requests/cable-changed.json
```

Every request names its actual receiver and scoped claim. Unknown receivers,
unsupported claims and malformed or hostile coefficients are refused. These
services are not native atlas constructors. The full signed higher-homotopy
calculation is a separately rerunnable research checker, without a public
request service claim. Its sparse matrices preserve the exact entries used in
the earlier dense attempt; failed conversion and interrupted dense runs remain
in the logs.

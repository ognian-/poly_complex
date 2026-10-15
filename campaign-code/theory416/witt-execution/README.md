# Finite Witt F,V,R checker

Run a saved mixed-coefficient example:

```sh
python campaign-code/theory416/witt-execution/witt_service_v1.py --input campaign-code/theory416/witt-execution/mixed-return-FV-request-v1.json
```

Or send one JSON request on standard input. The exact request shape is:

```json
{"schema":"Theory416WittFVRRequest-v1","source_ring":"F3[t,e]/(e^10)","target_ring":"F3[t,d]/(d^27)","start_level":4,"coefficients":[17,-8,4,2,-3,7,5,-6,1],"word":"FV"}
```

Coefficients follow `D1,1; D2,1,D2,2; D3,1,D3,2,D3,4,D3,5,D3,7,D3,8`.
They must be integers with absolute value at most1000000. Initialization
restricts these original length-four forms to `start_level`; words are read
left to right and have at most64 letters. Every intermediate length must
stay in1..4. Success exits0; a typed rejection exits2.

Rebuild the matrices and run all exact/CLI controls:

```sh
python campaign-code/theory416/witt-execution/build_and_check_v1.py
```

This separately callable service computes the finite t-freeq1 system of the
specified ring map. It does not compute the full deRham-Witt complex, dt,
polynomial multiplication, derived/PD/Nygaard or solid comparison.

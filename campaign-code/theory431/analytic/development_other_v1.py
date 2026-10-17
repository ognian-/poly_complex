from pathlib import Path
import json
D=Path(__file__).parent
cases=[
('npt_stationary_v1',dict(schema='Theory431NPTStationaryRequest-v1',receiver='actual-M27-plus-M27-q2over5-dephase17over10-reset1-product-boundary',delta='1/1000000',corner_weight='499862471/1000000000')),
('entropy_support_v1',dict(schema='Theory431EntropySupportRequest-v1',receiver='actual81-head-Gamma-DX-kernel-leakage-fixed-reference',head_indices=[0,40,41],regularization='1/1000000')),
('cable_rate_v1',dict(schema='Theory431CableRateRequest-v1',receiver='actual324-ddstar-plus-W-endpoint-flux-full-data',level=10,time='1',euler_steps=256,spectral_cutoff='4')),
('witt_lift_v1',dict(schema='Theory431WittLiftRequest-v1',receiver='actual-root-weight1-Z81-detector-horizontal-lift',thickness=28,multiplicities=[2,2],nonroot_power=1)),
('physical_radial_v1',dict(schema='Theory431PhysicalRadialRequest-v1',receiver='actual12-common-time-endpoints-stationary-stream-B(r)y+C(r)',pair=[0,2])),
('period_complex_v1',dict(schema='Theory431PeriodComplexRequest-v1',receiver='actual-octic-beta-scalar-principal-complex-continuation',sector=1,center='1',displacement=['1/8','1/8'],terms=16,inverse_radius='1/16')),
('inverse_gamma_v1',dict(schema='Theory431InverseGammaRequest-v1',receiver='positive-Gamma-Beta-inverse-unread-prefixes',mode='Beta',shapes=['3/2','2/3'],prefixes=['0110101011010101100100101010110101011010010011011010101010101010','1010010110010101011010010010101011010010101010101010101010101010'],source_ids=['gamma-left','gamma-right'],dyadic_bits=10,fresh_independent_streams=True))]
for name,z in cases:
 try:
  mod=__import__(name);o=mod.evaluate(z);(D/(name+'-development-output-v1.json')).write_text(json.dumps(o,indent=2)+'\n');print(name,'PASS',o.get('result_status',''),flush=True)
 except Exception as e:
  print(name,type(e).__name__,str(e),flush=True);raise

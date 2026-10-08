"""Retain actually executed literal ports and separately classified proof receipts."""
from pathlib import Path
from hashlib import sha256
import json
import theory356_geometry as geometry
import theory356_computation as computation
ROOT=Path(__file__).resolve().parents[2]
def pin(p):
 p=Path(p);return {'path':str(p.relative_to(ROOT)),'sha256':sha256(p.read_bytes()).hexdigest()}
def save(p,d): (ROOT/p).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def main():
 for family,module,modes in [('geometry',geometry,('residual-scroll','affine-cube-cover')),('computation',computation,computation.MODES)]:
  runs=[{'input':module.fixture(m),'output':module.construct(module.fixture(m))} for m in modes]
  save('theory356-'+family+'-evidence.json',dict(schema='Theory356LiteralEvidence-v1',authority='actual exact finite component execution; written proofs separate',automatic_promotions=0,producer=pin(ROOT/('apoly/theory356_'+family+'.py')),runs=runs))
 raw=ROOT/'evidence/theory356-advisory/computation-skeptic/current-eml-check.json'
 save('theory356-lean-receipt.json',dict(schema='Theory356LeanReceipt-v1',toolchain='Lean4.33.0',command='./lean-env.sh lake env lean EnvLean/Theory356.lean',actual_exit_code=0,source=pin(ROOT/'env-lean/EnvLean/Theory356.lean'),independent_actual_receipt=pin(raw),axioms=['propext','Classical.choice','Quot.sound'],formalized='strict-domain EML affine scalar kernels and full-tail prefix inverse',full_source_376_build=False,source376_toolchain='Lean4.34.1',raw_E_gate_jet_execution_complete=False,automatic_promotions=0))
 save('theory356-eml-interrupted-probe.json',dict(schema='Theory356FailedProbe-v1',mode='inherited raw SymPy E-node Hessian exact_jet expansion',status='interrupted; no pass',observed_exit_code=130,observed_run='over three minutes; stopped after costly exp/log expansion',reopening='different exact jet representation or budget justified by receiver need',current234node_DAG_is_different=True,automatic_promotions=0))
if __name__=='__main__':main()

"""Seal this bounded advisory packet, never publish atlas authority."""
from pathlib import Path
import hashlib, json
D=Path(__file__).parent
root=Path.cwd()
def pin(p):
    p=Path(p); b=p.read_bytes()
    return {'path':str(p.relative_to(root)) if p.is_absolute() else str(p), 'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
inputs=[
 'campaign-code/theory403/analytic/advisory-packet-v1.json',
 'campaign-code/theory403/analytic/primary-proofs-v1.md',
 'campaign-code/theory403/analytic/geometric-period-output-v1.json',
 'campaign-code/theory403/analytic/mellin-objective-output-v1.json',
 'campaign-code/theory403/analytic/entropy-domain-output-v1.json',
 'campaign-code/theory403/analytic/spin-connection-output-v1.json',
 'campaign-code/theory403/analytic/actual-h-transform-output-v1.json',
 'campaign-code/theory403/analytic/native-event-output-v1.json',
 'campaign-code/theory403/analytic/positive-spectral-channel-output-v1.json',
 'campaign-code/theory403/analytic/sources/ammann-baer-1998.pdf',
 'campaign-code/theory403/analytic/sources/dlmf-15.6.E1.tex',
 'campaign-code/theory403/analytic/sources/dlmf-15.10.E1.tex',
 'campaign-code/theory403/root-cantor/derivations-v1.md',
 'campaign-code/theory403/root-cantor/af-intertwining-v1.json',
 'campaign-code/theory403/root-cantor/af-heat-adapter-v1.json',
 'campaign-code/theory403/root-cantor/minimal-state-preserving-ancilla-v1.json',
 'campaign-code/theory403/root-cantor/genuine-period-haar-adapter-v1.json',
 'campaign-code/theory399/geometry/geometry-derivations-v1.md',
 'campaign-code/theory397/root/sources/gardella-tracial-amenability-2024.html',
]
packet={
 'schema':'Theory403IndependentAnalyticRootReview-v1',
 'role':'fresh skeptical receiver-local mathematical reviewer',
 'result':'PASS_WITH_QUALIFICATIONS',
 'root_adjudicated':False,'automatic_promotions':0,'native_ports':0,'new_Lean_proofs':0,
 'execution':{'command':'./campaign-code/theory361/run-python.sh campaign-code/theory403/review-analytic/reconstruct_v1.py','exit_code':0},
 'inputs':[pin(p) for p in inputs],
 'evidence':[pin(D/'reconstruct_v1.py'),pin(D/'reconstruction-v1.json'),pin(D/'review-v1.md')],
 'qualifications':[
  {'id':'nonzero-central-charge-only','tests':[10,59], 'severity':'required publication scope correction',
   'historical_field':'analytic/spin-connection-output-v1.json actual_spectrum',
   'correction':'The oscillator formula requires n != 0. For the standard lattice with trivial spin structure, the zero-central-charge sector is -1/4 +/- 2*pi*sqrt(p^2+q^2), (p,q) in Z^2, with two constant spinors at -1/4. A full heat trace must include this torus sector.'},
  {'id':'D-period-square-root-branch','tests':[85], 'severity':'required wording correction',
   'historical_field':'root-cantor/genuine-period-haar-adapter-v1.json closed_marked_cycle',
   'correction':'The retained branch is the positive square root v=+sqrt(1-r^6), not a fourth root. The factor four in 4J comes from (1-tau_v)gamma_D, with gamma_D going from -1 to 1.'},
 ],
 'families':[
  {'name':'actual-K3-Euler-period-and-Fisher','verdict':'PASS','tests':[52,84],'independent_new_inputs':['2/7','5/8','7/9'],'authority':'exact rational chain-rule and certified changed interval reconstruction'},
  {'name':'whole-perpetuity-Mellin-and-objective','verdict':'PASS','tests':[13,41],'independent_new_inputs':['alpha=7/3,k=11,r=1,b=5/7'],'authority':'exact moments from cumulants and direct functional derivation'},
  {'name':'original-rate-production-domain','verdict':'PASS','tests':[34,35],'authority':'all-j sparse-state argument and changed finite weighted spectral identity'},
  {'name':'actual-Heisenberg-geometric-Dirac','verdict':'QUALIFY','tests':[10,59],'authority':'independent Koszul calculation, changed oscillator blocks, primary source inspection'},
  {'name':'killed-Q-ground-state','verdict':'PASS','tests':[70],'authority':'independent Perron eigenvector normalization and exact weighted expectation square'},
  {'name':'Beta-finite-machine','verdict':'PASS_BOUNDED','tests':[8,14,30,49,65],'authority':'exact independent polynomial identity and changed events; no new transition-table replay'},
  {'name':'chosen-AF-embedding-and-heat','verdict':'PASS','tests':[62,71,74],'authority':'all-depth proof review and exact changed levels 5 and 6'},
  {'name':'minimal-ancilla-and-forgetting','verdict':'PASS','tests':[66],'authority':'Schwarz proof and new addressed matrix-unit reconstruction'},
  {'name':'genuine-D-period-Haar','verdict':'QUALIFY','tests':[85],'authority':'independent 257-interval outward quadrature and branch-source verification'},
  {'name':'cup-obstruction','verdict':'PASS','tests':[61,72],'authority':'topological argument independent of metric'},
  {'name':'vector-seam-derived-defect-positive-band','verdict':'PASS_WRITTEN_BOUNDED','tests':[12,26,27,64],'authority':'written formula and guard review; no broad receiver identification'},
 ],
 'primary_web_verification':[
  {'url':'https://arxiv.org/html/math/9801091','locations':['equation 3.2','Theorem 3.1'],'finding':'Connection shift and nonzero-charge branches agree; zero-charge torus sector is separate.'},
  {'url':'https://dlmf.nist.gov/15.6.E1','finding':'Euler normalization agrees for c=1.'},
  {'url':'https://dlmf.nist.gov/15.10.E1','finding':'Parameters a=b=1/3,c=1 give the claimed differential equation.'},
 ],
 'limits':[
  'Selected mathematical families only; not an independent audit of all 934 analytic bindings or source-consumer assignments.',
  'Six NPT continuation steps and full native tape histories were not replayed.',
  'No new geometric marking, class comparison, original AF heat identification, full Hodge algebraicity claim or broad parent closure.',
  'The primary square-root branch wording and missing nonzero-charge condition must be corrected in root publication while preserving historical evidence.',
 ],
 'effort':{'unit':'relative substantive effort estimate','total':19,'paper_to_changed_reconstruction':11,'other_receiver_proof_review':8,'packaging_excluded':True,'consumer_duplicates_counted_as_independent':False}
}
(D/'review-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
seal={'schema':'Theory403IndependentAnalyticReviewSeal-v1','automatic_promotions':0,'files':[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v1.json']}
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
print(json.dumps({'status':'sealed','review':str(D/'review-v1.json'),'sha256':pin(D/'review-v1.json')['sha256']}))

"""Freeze advisory service contracts; this never admits or invokes a service."""
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent

def pin(path):
    p=ROOT/path;b=p.read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def main():
    prefix=HERE.relative_to(ROOT).as_posix()+'/'
    specs=[('t386-cm11-signed-curve','CM11-integral-signed-curve-projector','cm11_cycles_v1.py',
            'CM11SignedCurveProjectorInput-v1','CM11SignedCurveProjectorOutput-v1','cm11',
            'cm11-new-cycles-proof-v1.md',[
                'Fixed actual CM11 curve, canonical theta and specified zeta field; signed cycles, no effectivity.',
                'Retained exact exterior lattice model; not an inferred global integral crystalline marking.',
                'No H1 map, exceptional Hodge class, F3 descent or native composition.'],[
                'Actual Abel-Jacobi curve and CM polarization trace pairing',
                '2610.06518 Proposition degreeBound, actual degree-one endomorphism with squared Weil norm18']),
           ('t386-cm-witt2','CM-actual-Witt2-ideal-and-twist','witt2_receiver_v1.py',
            'CMWitt2SourceInput-v1','CMWitt2SourceOutput-v1','witt2',
            'solid-witt-and-galois-proof-v1.md',[
                'Standard p=3 Witt coordinates, depth1..6, r1..3 and declared prime-to3 cyclotomic powers.',
                'Exact finite polynomial source formulas; no numerical period or arbitrary Galois element is constructed.',
                'Infinite solid comparison and analytic-ring realization are not certified by this finite service.',
                'Enriched semiperfect omega_n source coordinates use a different reduction rule.'],[
                '2609.15376 enriched-Witt interpretation guard and standard-Witt source adapter',
                'Actual cyclotomic CM Nygaard products, finite Witt carry and transported divided-map target'])]
    rows=[]
    for sid,name,code,ins,outs,stem,proof,guards,sources in specs:
        rows.append(dict(id=sid,name=name,capability='checked-instance',native_source_port=False,
            automatic_promotions=0,authority='Proposed separately callable exact checker; independent review and root admission pending.',
            implementation=pin(prefix+code),environment='sage',arguments=['--input','{input}'],
            input_schema=ins,output_schema=outs,max_input_bytes=10000,timeout_seconds=60,
            dependencies=[pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')],
            evidence=[pin(prefix+proof),pin(prefix+'source-read-manifest-v1.json')],
            positive_example=pin(prefix+stem+'-positive-input-v1.json'),
            changed_example=pin(prefix+stem+'-changed-input-v1.json'),
            hostile_example=pin(prefix+stem+'-hostile-input-v1.json'),
            source_mechanisms=sources,guards=guards,
            command=f'python3 apoly/checked_source_service.py execute {sid} --input PATH.json'))
    path=HERE/'candidate-services-v1.json';assert not path.exists()
    path.write_text(json.dumps(dict(schema='Theory386RootCandidateServices-v1',automatic_promotions=0,
        root_adjudicated=False,services=rows),indent=2)+'\n')

if __name__=='__main__':main()

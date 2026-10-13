"""Freeze receiver questions before actual reviewed/corpus proposal searches."""
from pathlib import Path
from hashlib import sha256
import json, subprocess, time

R=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
    b=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode()
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():
        assert p.read_bytes()==b, 'Refuse changed frozen output: '+str(p)
    else:p.write_bytes(b)

queries=[
 ('cellular-transfer','integral cellular graph edge collapse nonproduct attachment homological perturbation cup homotopy'),
 ('refinement-metric','binary subdivision translation invariant metric prism isometry Fourier aliasing'),
 ('higher-coherence','strong deformation retraction higher multiplicativity Stasheff tensor coalgebra transfer'),
 ('modular-generator','AF algebra conditional expectation nontracial state modular symmetric quantum Markov generator'),
 ('orthogonal-reopening','integral polarization idempotent weight one correspondence conditional expectation retained choice')
]
def main():
    freeze=dict(schema='Theory395RootProspectiveQuestions-v1',automatic_promotions=0,
      qualification='Root knows inherited394 mathematics; these are frozen before395 proposal outcomes, not blind benchmark evidence.',
      blind_seal=pin('campaign-code/theory395/blind/seal-v1.json'),
      configuration=pin('theory394-search-current-v1.json'),
      questions=[dict(id=i,query=q,limit=4,seconds_per_command=60)for i,q in queries],
      authority='Proposal exposure only. Select a source mechanism after reading actual results and check it on a literal receiver.',
      ordinary_source_route='Not repeated: prior direct AGENTS rejection and wrapped-route budget stops are separate source23 work.')
    write(D/'questions-v1.json',freeze)
    rows=[]
    for name,q in queries:
        commands=[('reviewed',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory394-search-current-v1.json','query',q,'--reviewed-only','--limit','4']),
          ('corpus',['python3','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','4'])]
        for mode,cmd in commands:
            stem=D/'search'/f'{name}-{mode}-v1';stem.parent.mkdir(parents=True,exist_ok=True)
            assert not stem.with_suffix('.receipt.json').exists()
            start=time.monotonic();stop=False
            try:
                p=subprocess.run(cmd,cwd=R,capture_output=True,timeout=60)
                out,err,code=p.stdout,p.stderr,p.returncode
            except subprocess.TimeoutExpired as e:
                out,err,code=e.stdout or b'',e.stderr or b'',None;stop=True
            op=stem.with_suffix('.stdout');ep=stem.with_suffix('.stderr');op.write_bytes(out);ep.write_bytes(err)
            row=dict(query=name,mode=mode,command=cmd,returncode=code,budget_stop=stop,elapsed_seconds=time.monotonic()-start,stdout=pin(str(op.relative_to(R))),stderr=pin(str(ep.relative_to(R))),automatic_promotions=0)
            write(stem.with_suffix('.receipt.json'),row);rows.append(row)
            print(name,mode,code,'budget-stop'if stop else 'completed',flush=True)
    write(D/'search-execution-v1.json',dict(schema='Theory395RootProposalExecution-v1',freeze=pin(str((D/'questions-v1.json').relative_to(R))),queries=rows,automatic_promotions=0,mathematical_promotions=0))

if __name__=='__main__':main()

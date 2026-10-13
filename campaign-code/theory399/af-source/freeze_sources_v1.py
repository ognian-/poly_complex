"""Freeze fresh source windows read in this bounded source-adapter lane."""
from pathlib import Path
from hashlib import sha256
from html.parser import HTMLParser
import json
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def pin(path):
    b = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=sha256(b).hexdigest())


class Plain(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]
    def handle_data(self, data):
        self.parts.append(data)


def main():
    specs = [
        ('cantor-af-2610.01460','../poly-assist/sources/arxiv/2610.01460/source/Amenable_AF.tex',[(185,229),(377,402)]),
        ('chambers-2010-relative-gauge','campaign-code/theory392/root/sources/chambers-2010.txt',[(93,155),(309,346)]),
        ('oai290-modular-spectral-localization','../openai/math/preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/03-modular-averaging.tex',[(1,117),(119,165)]),
        ('oai-conditional-coordinate-memory-2026-09-26','../openai/math/preprints/Conditional-information-under-deterministic-coordinate-sweeps-September-26-2026/build/sections/02-first-route.tex',[(1,115)])]
    rows=[]
    for source, path, ranges in specs:
        lines=(ROOT/path).read_text().splitlines()
        rows.append(dict(id=source,source=pin(path),fresh_read=True,windows=[dict(first_line=a,last_line=min(b,len(lines)),text='\n'.join(lines[a-1:b])) for a,b in ranges]))
    path='campaign-code/theory397/root/sources/gardella-tracial-amenability-2024.html'
    parser=Plain();parser.feed((ROOT/path).read_text());plain=' '.join(' '.join(parser.parts).split())
    windows=[]
    for needle,start,length in [('Theorem 2.4',70000,1600),('Remark 2.8',95000,1600),('invariant state',90000,1450)]:
        offset=plain.find(needle,start)
        assert offset>=0
        windows.append(dict(plain_text_offset=offset,needle=needle,text=plain[offset:offset+length]))
    rows.append(dict(id='gardella-tracial-amenability-2024',source=pin(path),fresh_read=True,
                     extraction='HTMLParser.handle_data joined and whitespace-normalized',windows=windows))
    result=dict(schema='Theory399AFSourceWindows-v1', automatic_promotions=0, source_mirror_read_only=True,
                execution_observed_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
                campaign_baseline='84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd', rows=rows,
                inputs=[pin(x)for x in ['AGENTS.md','campaign-code/theory399/root/mathematical-scope-v1.md','campaign-code/theory399/root/assignment-root-cantor-v1.json','campaign-code/theory399/root/search-af-v1.json','campaign-code/theory398/root/af-block-and-amenable-carrier-v1.md','campaign-code/theory398/root/af_block_form_v1.py','campaign-code/theory398/root/af-block-form-v1.json','campaign-code/theory396/root/shifted-af-zeta-derivation-v1.md','campaign-code/theory397/root/faithful-af-action-v1.json']])
    (HERE/'source-windows-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    proposal=dict(schema='Theory399AFSourceQuestionProposal-v1',automatic_promotions=0,root_adjudication_required=True,
        test_ordinals=[71,74],sources=pin('campaign-code/theory399/af-source/source-windows-v1.json'),
        questions=[
          dict(question='Can an explicit unital changed AF receiver realize source boundary amenability while retaining actual PF algebra and block operator?',proposal='Boundary C(partial F2) tensor actual A, prefix probabilities and uniform Markov cylinder state.',falsifiers=['incorrect cancellation orientation','incorrect RN pushforward convention','equivariant positive retraction/invariant probability','GNS and algebra inclusion conflation','finite heat trace after boundary amplification']),
          dict(question='Can actual congruence block heat and zeta tails be certified and the phase hierarchy sharpened?',proposal='Use exact block dimensions/eigenvalues, diverging spectral gaps, geometric tail envelopes and peak phase t=2/mu_j.',falsifiers=['finite peaks mistaken for asymptotic supremum','assuming periodic phase after unbounded grouping','invalid real-zeta convergence domain','normalized PF trace substituted for Hilbert trace'])],
        preparation_status='Source and inherited-input reads completed; independent proof review commissioned; new executable probes not yet run.',
        implementation_boundary='New separately callable strict services; no native original-clock/core adapter and no generic simple AF theorem import.')
    (HERE/'question-proposal-v1.json').write_text(json.dumps(proposal,indent=2,sort_keys=True)+'\n')
    print('Frozen five fresh source windows and two receiver questions')


if __name__=='__main__':main()

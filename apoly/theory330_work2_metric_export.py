"""Regenerate only the bounded Work2/metric advisory evidence receipts."""
import hashlib
import json
from pathlib import Path

import theory330_metric
import theory330_work2

ROOT = Path(__file__).resolve().parent.parent
MIRROR = ROOT.parent/'poly-assist'


def pin(path):
    return {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def build():
    for stem, module in [('work2', theory330_work2), ('metric', theory330_metric)]:
        receipt = module.certificate()
        receipt['proof'] = pin(ROOT/('theory330-'+stem+'.md'))
        receipt['implementation'] = pin(ROOT/'apoly'/('theory330_'+stem+'.py'))
        receipt['tests'] = pin(ROOT/'tests'/('test_theory330_'+stem+'.py'))
        receipt['generator'] = pin(Path(__file__).resolve())
        (ROOT/('theory330-'+stem+'-evidence.json')).write_text(
            json.dumps(receipt, sort_keys=True, indent=2)+'\n')
    sources = [
        ('2609.36040v1', 'template.tex', ['704-778', '2004-2134', '2294-2358', '2423-2475', '2732-3132']),
        ('2609.37665v1', 'Li-Newell-V1-20260929-stretching_plus_bending.tex', ['444-457', '483-511', '519-626']),
        ('2609.36163v1', 'new_proof.tex', ['59-75', '79-123'])]
    packet = {'schema': 'Theory330Work2MetricCorpus-v1',
              'reader_role': 'implementation-adapter reusing disclosed preceding read-only exact-source reviewer',
              'fresh_blind_reader_claimed': False, 'mirror_modified': False,
              'sources': [{'paper': paper, 'tex': pin(MIRROR/'sources'/'arxiv'/paper/'source'/name),
                           'anchors': anchors} for paper, name, anchors in sources],
              'receiver_sources': [pin(ROOT/'theory329-work2.md'), pin(ROOT/'theory329-metric.md')],
              'contracts': [
                  {'operation': 'lifted-cap-cover-full-Fitting-support',
                   'native': 'actual B_gamma map and integral Koszul complex',
                   'guards': ['same marked torus map', 'integral coefficients', 'full ideal before order', 'nonflat specialization retained']},
                  {'operation': 'A1-weak-Dirichlet-supplied-forcing',
                   'native': 'actual density-weighted form on fixed Omega',
                   'guards': ['H0^1 zero trace', 'supplied L2 forcing', 'no global mean replacement', 'conormal flux debt']},
                  {'operation': 'finite-overlap-observability',
                   'guards': ['positive definite Gram', 'overlap geometry', 'no graph-only descent']},
                  {'operation': 'symmetric-flip-local-max-witness',
                   'guards': ['symmetric matrix', 'positive diagonal', 'all flip inequalities', 'missing arbitrary-basis producer']}],
              'automatic_promotions': 0}
    (ROOT/'theory330-work2-metric-corpus.json').write_text(json.dumps(packet, sort_keys=True, indent=2)+'\n')
    print('PASS Theory330 Work2/metric evidence and read-only corpus receipts')


if __name__ == '__main__':
    build()

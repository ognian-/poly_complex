"""Inspect actual public historical-record projections after436 qualification."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
    overlay=json.loads((ROOT/'campaign-code/theory436/root/receiver-overlay-v1.json').read_bytes())
    ids=overlay['replaces_record_ids']
    byid={r['record_id']:r for r in overlay['qualifications']}
    def call(ident):
        cmd=[sys.executable,'-B','apoly/reviewed_frontier_qualified_435.py','--config',
             'theory436-search-current-v1.json','get',ident]
        proc=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=180)
        assert proc.returncode==0,(ident,proc.stderr.decode())
        value=json.loads(proc.stdout)
        encoded=json.dumps(value,ensure_ascii=False)
        assert byid[ident]['current_statement'] in encoded
        assert byid[ident]['current_remaining_operand'] in encoded
        name='campaign-code/theory436/review-runtime/historical-'+ident+'-v1.json'
        (ROOT/name).write_bytes(proc.stdout)
        return dict(id=ident,response=pin(name),current_statement_present=True,current_residual_present=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        rows=list(pool.map(call,ids))
    report=dict(schema='Theory436IndependentQualificationReview-v1',status='PASS-WITH-EDITORIAL-NOTES',
        configuration=pin('theory436-search-current-v1.json'),
        overlay=pin('campaign-code/theory436/root/receiver-overlay-v1.json'),
        selected_records=pin('campaign-code/theory436/root/selected-records-v1.json'),
        calls=rows,scoped_conclusions=[
            'Eight new statements match the separately reviewed mathematical scope and retain full-parent/non-native boundaries.',
            'The S orbit is primitive only inside the explicit residual lattice. Ambient integral H4 saturation remains open.',
            'The exact4A marking belongs to the permuted/projected S receiver; unpermuted S and moving Xi remain separate.',
            'The K3 F(n) exclusion is nonisogenous and integral; it preserves the donor comparison and rational Chow summand and does not exclude nonproduct Kummer surfaces.',
            'The moving cycles span the old rational V1 plane, while their individual marked coefficients and original24 columns remain uncalibrated.',
            'All three historical current views retain old proof evidence and return the new current statement and residual through actual public get.'],
        editorial_notes=[
            'Three historical residual strings concatenate words; clear new436 records provide the corresponding readable remaining operands.',
            'The inherited octic guard denying an old marking comparison applies to the unpermuted receiver; the separate permuted/projected comparison is explicitly admitted by the current statement.'],
        blocking_findings=[],new_geometric_admission=False,automatic_promotions=0)
    (HERE/'qualification-review-v1.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(dict(status=report['status'],historical_views=len(rows))))

if __name__=='__main__':main()

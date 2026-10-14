"""Observed and unobserved mutation restoration in a copied dependency only."""
from support_v1 import *
import tempfile

def main():
    baseline=b'fixed code and receiver dependency\n';changed=b'changed receiver dependency\n'
    expected=sha256(baseline).hexdigest();events=[]
    with tempfile.TemporaryDirectory(dir=D,prefix='snapshot-control-')as td:
      p=Path(td)/'dependency.txt';p.write_bytes(baseline);tainted=False
      def check(label,latch=False):
        nonlocal tainted
        actual=sha256(p.read_bytes()).hexdigest();match=actual==expected
        if latch and not match:tainted=True
        accepted=match and not(latch and tainted)
        events.append(dict(label=label,observed_sha256=actual,expected_sha256=expected,latching=latch,observed_failure_latched=tainted,accepted=accepted));return accepted
      need(check('clean-snapshot'),'initial')
      p.write_bytes(changed);need(not check('observed-mutation-snapshot'),'changed')
      p.write_bytes(baseline);need(check('restored-snapshot'),'restored snapshot must be byte-identical')
      need(check('clean-latching',True),'initial latch')
      p.write_bytes(changed);need(not check('observed-mutation-latching',True),'latching changed')
      p.write_bytes(baseline);need(not check('restored-after-observed-failure',True),'latching rejection persists')
      tainted=False;need(check('new-session-clean',True),'fresh session')
      p.write_bytes(changed);p.write_bytes(baseline)
      need(check('unobserved-mutate-restore',True),'unobserved restoration indistinguishable')
    save('snapshot-reuse-probe-v1.json',dict(schema='Theory404SnapshotReuseProbe-v1',status='PASS',automatic_promotions=0,implementation=pin(__file__),events=events,actual_live_dependencies_mutated=False,mathematical_conclusion='A verifier whose observation consists solely of current dependency bytes cannot distinguish an unobserved mutate-then-restore history from no mutation. Hence snapshot equivalence and permanent historical rejection are different contracts.',proof='The two histories terminate at the same dependency byte vector, so every deterministic function of that vector returns the same value. A failure latch only adds information when a failing observation actually occurs.',usable_partial='A per-session latch can permanently reject after an observed digest mismatch; the copied-file experiment checks this exact boundary.',remaining_operand='To require rejection of every mutation history, use enforced immutable snapshots or an independently trusted complete mutation log. Race-safe atomic observations across the whole dependency closure remain separate. No fast verifier cache or source callable equivalence is implemented.',reopening='Specify whether byte-equivalent restoration is admissible; otherwise supply immutable storage or complete trusted mutation observation before optimizing the verifier.',no_speedup_claim=True))
    print('PASS copied dependency;8 observed states; live evidence unchanged')

if __name__=='__main__':main()

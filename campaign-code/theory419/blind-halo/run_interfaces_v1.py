"""Additional prospective blind native-interface availability probes."""
from concurrent.futures import ThreadPoolExecutor
from run_blind_v1 import OUT, ROOT, VIEW, WRAPPER, CLIENTS, SORTS, execute, now, pin, write

given = OUT / 'empty-explicit-inputs-v1.json'
given.write_text('[]\n')
prefix = ['python3', '-B', WRAPPER, 'run', '--directory', str(VIEW), '--']
commands = [(c+'-interfaces', prefix+['interfaces', '--output-sort', SORTS[c], '--given', str(given), '--catalogue', '--limit', '4']) for c in CLIENTS]
write(OUT/'interface-prospective-ledger-v1.json', dict(schema='Theory419BlindInterfaceProspectiveLedger-v1', frozen_utc=now(),
      reason='Historical declarations do not establish currently registered object-bound native interfaces.',
      commands=commands, given=pin(given.relative_to(ROOT)), catalogue='explicit opt-in to the inherited pinned small native input catalogue',
      bound='Current exact output sorts and frozen native catalogue only; no global no-path claim.',
      automatic_promotions=0))
with ThreadPoolExecutor(max_workers=2) as pool:
    receipts=list(pool.map(lambda item:execute(*item), commands))
write(OUT/'interface-execution-index-v1.json',dict(schema='Theory419BlindInterfaceExecutionIndex-v1', completed_utc=now(),
      receipts=receipts, all_passed=all(x['returncode']==0 for x in receipts), automatic_promotions=0))

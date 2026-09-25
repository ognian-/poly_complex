"""Pin the baseline and asynchronous Wave35 report without promoting its claims."""
from datetime import datetime,timezone
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
      'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'atlas-deltas/theory262/atlas/manifest-v2.json','atlas-deltas/theory262/grammar-manifest-v2.json',
      'theory262-coordinate-delta-v2.json','benchmark-clients/manifest-v31.json',
      'halo-deltas/theory262/manifest.json','adjudication/theory262/coverage-v1.json',
      'adjudication/theory262/operational-records-v1.jsonl.gz','theory262.md',
      'theory262-filtered.md','theory262-completed-roos.md','theory262-equipment.md',
      'theory262-semistable.md','theory263-plan.md',
      '../poly-assist/wave-35.md','../poly-assist/wave-35-track3-near.md',
      '../poly-assist/wave-35-track4-distant.md','../poly-assist/wave-35-track5-assembly.md']
    d={'schema':'Theory263Baseline-v1','baseline':'c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9',
      'started_utc':datetime.now(timezone.utc).isoformat(),'works':[38531,38578],
      'historical_population':279845,'previous_source_role_coverage':139959,
      'bulk_target':27985,'automatic_promotions':0,
      'pins':{p:file_sha(ROOT/p) for p in paths},
      'inherited_open':['global septic E11 chain and Atiyah map','resolved octic join specialization and singular regulator',
        'two-order filtered/completed comparison','native pre-enumeration ETP grade',
        'prescribed comparison/equivalence construction','solid/perfectoid native realization',
        'remaining139886 historical source-role interpretations'],
      'source_authority':'Wave35 is a proposal inventory; source reading and main mathematics decide admission'}
    install('theory263-baseline.json',json_data(d))

if __name__=='__main__':build()

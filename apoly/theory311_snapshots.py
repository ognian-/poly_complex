"""Freeze the maintained routing/manual and record a prepublication correction."""
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
    for src,dst in [('search-current.json','theory311-current-config.json'),('search-manual.md','theory311-search-manual-snapshot-v2.md')]:
        install(dst,(ROOT/src).read_bytes())
    install('theory311-receipt-correction.json',json_data({'schema':'Theory311ReceiptCorrection-v1',
      'preserved_early_receipts':['theory311-native-probes.json','theory311-tests.json'],
      'current_receipts':['theory311-native-probes-v2.json','theory311-tests-v2.json'],
      'reason':'service review required explicit normalized/native quartic scaling and normalization maps; two additional integration tests',
      'old_evidence_unchanged':True,'mathematical_packet_changes':False,'automatic_promotions':0}))
if __name__=='__main__':build()

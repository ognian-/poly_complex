"""Run the immutable content audit against the lossless full capture.

The public compact validation receipt remains the file addressed by its hash.
Only reading its CLI payload is redirected to the verified decoded capture.
"""
import argparse, gzip, json
import autonomous_campaign_content_audit as old
from autonomous_sequence_validation import verify
from theory257_adjudication import ROOT

def audit(n):
    verify(n)
    path=f'theory{n}-validation.json'
    summary=json.loads((ROOT/path).read_text())
    full=json.loads(gzip.decompress((ROOT/summary['full_capture']['path']).read_bytes()))
    original=old.read
    old.read=lambda p: full if p==path else original(p)
    try:old.audit(n)
    finally:old.read=original

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int)
    audit(p.parse_args().theory)

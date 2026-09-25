"""Main-authored approval following the explicit mathematical scope review."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def main():
    proposal=json.loads((ROOT/'adjudication/theory260/bulk-proposed-reviewed-inputs-v1.json').read_text())
    assert proposal['main_source_review_complete'] is False
    value={k:proposal[k] for k in ('inputs','strict_native_memory_audit','automatic_promotions')}
    value.update(schema='Theory260MainReviewedInputs-v1',main_source_review_complete=True,
      main_review={'path':'theory260-main-bulk-review.md','sha256':file_sha(ROOT/'theory260-main-bulk-review.md')},
      authority='main-admitted source-role interpretation, not mathematical reproof or constructor binding')
    for row in value['inputs']:
        assert file_sha(ROOT/row['path'])==row['sha256']
        assert file_sha(ROOT/row['main_review_argument'])==row['argument_sha256']
    install('theory260-reviewed-inputs.json',json_data(value))

if __name__=='__main__':main()

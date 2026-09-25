"""Explicit main admission, separated from all advisory emitters."""
from theory257_adjudication import ROOT,file_sha,install,json_data

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    pairs=[('bulk-role-review-v1.jsonl.gz','theory261-bulk-review.md'),
      ('bulk-tail-review-v1.jsonl.gz','theory261-bulk-tail.md'),
      ('bulk-residual-review-v1.jsonl.gz','theory261-bulk-residuals.md'),
      ('bulk-residual-tail-v1.jsonl.gz','theory261-bulk-residual-tail.md'),
      ('bulk-coordinate-review-v1.jsonl.gz','theory261-bulk-coordinates.md')]
    d={'schema':'Theory261MainReviewedInputs-v1','main_source_review_complete':True,
      'main_review':pin('theory261-main-bulk-review.md'),
      'strict_native_memory_audit':pin('adjudication/theory261/bulk-native-strict-audit-with-coordinates-v1.json'),
      'rejection_classification':pin('adjudication/theory261/bulk-rejection-classification-v1.json'),
      'inputs':[{**pin('adjudication/theory261/'+p),'main_review_argument':doc,'argument_sha256':file_sha(ROOT/doc)} for p,doc in pairs],
      'automatic_promotions':0,'mathematical_reproofs_in_bulk':0}
    install('theory261-reviewed-inputs.json',json_data(d))

if __name__=='__main__':build()

"""Disjoint residual declaration applicability; no theorem or port promotion."""
import gzip,json
from collections import Counter
from theory263_bulk_selection import selected,BASELINE,MANIFEST
from theory261_bulk_residuals import ResidualReview
from theory260_bulk_review import ERRORS
from theory257_adjudication import ROOT,file_sha,install,json_data,canonical

def residuals():
    rows=[r for r in selected() if r['collection']=='residual_signatures']
    reader=ResidualReview(rows);out=[];errors=[]
    for row in rows:
        try:
            r=reader.adjudicate(row)
            r.update(schema='Theory263ResidualRole-v1',baseline_commit=BASELINE,
              semantic_review_complete=False,individually_manually_reviewed=False,main_adjudication_status='pending')
            r.pop('theory261_review_stage',None);r['theory263_review_stage']='ResidualReview'
            out.append(r)
        except ERRORS as error:errors.append({'record_id':row['record_id'],'reason':str(error)})
    assert all(reader.s.verify_unchanged().values())
    install('adjudication/theory263/residual-rule-checks-v1.jsonl.gz',gzip.compress(''.join(canonical(r)+'\n' for r in out).encode(),mtime=0))
    install('adjudication/theory263/residual-rule-summary-v1.json',json_data({
      'allocated':len(rows),'checked':len(out),'exceptions':errors,'by_kernel':dict(Counter(r['kernel_id'] for r in out)),
      'source_pins':reader.s.pins,'frame_sha256':file_sha(ROOT/MANIFEST),'automatic_promotions':0,
      'meaning':'source declaration only; main admission separate'}))
    print({'checked':len(out),'exceptions':errors})

def residual_tail():
    from theory258_bulk_tail import Tail
    from theory257_role_kernels import SnapshotSources
    s=SnapshotSources();tail=Tail([]);out=[]
    choices={
      'T157-SCOPE-04':('Unitary relative dagger is not categorical Kahler5.8.','Negative promotion boundary; not a new counterexample to the conjecture.'),
      'T221-RESIDUAL-BENCHMARK-2':('Spectral L2 receiver requires closed Hilbert-chain differential and determinant class in every degree.','Finite rotation spectra do not repair the non-square-zero signed cap totalizer.'),
      'T221-RESIDUAL-BENCHMARK-6':('Discrete-Lie receiver requires measurable boundary map, apartment globalization and ambient extension.','Finite cyclic or dihedral action does not supply any of these three maps.')}
    for row in selected():
        rid=row['record_id']
        if rid not in choices:continue
        p,occ=s.selected_occurrence(row)
        if rid=='T157-SCOPE-04':
            path='apoly/theory157_atlas.py';source='theory157-interactions-panel.json'
            operand=s.data(source)['scope_stops'][3]
            assert operand=='unitary relative dagger is not categorical Kahler 5.8'
            ref=tail.exact_dict(path,p,tail.env(path,i=3,stop=operand))
        else:
            index=int(rid.rsplit('-',1)[1]);path='apoly/theory221_publication.py';source='theory221-benchmarks.json'
            operand=s.data(source)['lanes'][index-1]
            assert p['kernel']==operand['native_missing']
            ref=tail.exact_dict(path,p,tail.env(path,row=operand,index=index))
        claim,debt=choices[rid]
        out.append({'record_id':rid,'collection':row['collection'],'payload_sha256':row['payload_sha256'],
          'selected_payload':p,'kernel_id':'individually-reviewed-residual-source-projection',
          'source_ref':occ,'support_sources':[s.ref(source),ref],'native_operand':operand,
          'record_role_verified':True,'review_complete':True,'main_adjudication_status':'pending',
          'operative_claim':claim,'retained_claim':claim,'retained_debt':[debt],
          'individually_manually_reviewed':True,'mathematical_claim_verified':False,'automatic_promotions':0})
    assert len(out)==3 and all(s.verify_unchanged().values()) and all(tail.s.verify_unchanged().values())
    install('adjudication/theory263/residual-tail-v1.json',json_data({'records':out,
      'source_pins':s.pins,'projection_pins':tail.s.pins,'automatic_promotions':0}))
    print('Three individually reviewed residual projections passed')

if __name__=='__main__':
    import sys
    {'residuals':residuals,'tail':residual_tail}[sys.argv[1] if len(sys.argv)>1 else 'residuals']()

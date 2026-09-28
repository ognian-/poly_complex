"""Main adjudication of the frozen24 source contacts, with exact record checks."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha

VERDICTS={
 'P45045':('known-input','Actual predecessor degree-two constructor; does not check arbitrary supplied maps or degree3.'),
 'T120-OPEN-RATIONAL-INTEGRAL':('missing-input','Rational/integral cycle debt remains; no map certificate supplied.'),
 't194-work-16298':('useful-partial','Actual earlier cycle-product-map address; useful construction history, not native degree3 transport.'),
 'coord-t248-db-two-cell':('irrelevant','Tate companion degree is not elliptic map degree.'),
 'RagcMorseShadow':('useful-partial','Chain-map/homotopy requirement fits the correction shape; actual corner-supported homotopy still must be constructed.'),
 't261-cell-relative-boundary':('useful-partial','Relative-boundary mechanism is relevant; supplies no integral cup-one data.'),
 'T243-SUCCESSOR-01':('missing-input','Open algebraic/Borel-Moore producer; local graph comparison is not its unexamined global discharge.'),
 'coord-t229-relative-chain':('irrelevant','Cyclic algebra relative-chain dimension is not the Thom simplicial receiver.'),
 'eag-P795':('useful-partial','Contraction curvature is a relevant residual shape, not the varying-f1 polynomial equations.'),
 'cnl-p1061':('useful-partial','Higher contraction cells suggest retaining comparisons; no native S,T map instantiated.'),
 'T232-RESIDUAL-DB-GEOMETRIC':('missing-input','Same-object filtered coefficient pilot narrows prerequisites but does not provide geometric mixed-Hodge diagram.'),
 'coord-k7-choice-groupoid':('irrelevant','Five sampled contractions do not parameterize all Hom lower choices.'),
 'P321':('irrelevant','Saturated Hochschild boundary is not a primitive covector lattice fibre.'),
 'ccp-Hochschild':('irrelevant','Same saturation vocabulary; different carrier and no supplied lattice binding.'),
 'ccpA045':('useful-partial','Sparse integral section/kernel mechanism is relevant in shape, but not a native primitive-port constructor.'),
 't152-work-7169':('useful-partial','Spectral-measure loss warns against discarding channels; not the continuous cylinder operator.'),
 'RCLI-EML-macro':('irrelevant','Branch/domain operator guard alone does not supply a Friedrichs extension.'),
 'P19497':('irrelevant','Heisenberg fundamental-domain evidence address, not a Grushin spectral theorem.'),
 't192-work-15795':('irrelevant','Same source as P19497; no new independent spectral mechanism.'),
 'Rcup':('useful-partial','Multiplication tensor must survive; does not establish octonionic alternativity or balanced module tensor.'),
 'ctr-P706':('useful-partial','Finite trace projection mechanism; actual octonionic law operator still absent.'),
 'coord-t202-two-color-spectrum':('useful-partial','Trace-weighted spectrum is the right observer type; different pointed tube carrier, no subfactor cast.'),
 't195-e-work-16702':('irrelevant','Solid tensor associator bookkeeping is not the octonionic graded associator.')}

def find(value,rid):
    if isinstance(value,dict):
        if value.get('id')==rid:yield value
        for v in value.values():yield from find(v,rid)
    elif isinstance(value,list):
        for v in value:yield from find(v,rid)

def build():
    deck=json.loads((ROOT/'theory315-source-probes.json').read_text());cache={};rows=[]
    for q in deck['questions']:
        for arm in ('metadata','reviewed_roles'):
            for r in q['result'][arm]['portfolio']:
                src=r['source'];path=src['path'];assert file_sha(ROOT/path)==src['sha256']
                if path not in cache:
                    raw=(ROOT/path).read_text()
                    cache[path]=[json.loads(x) for x in raw.splitlines()] if path.endswith('.jsonl') else json.loads(raw)
                matches=list(find(cache[path],r['id']));assert matches,(path,r['id'])
                verdict,reason=VERDICTS[r['id']]
                rows.append({'question':q['id'],'arm':arm,'id':r['id'],'source':src,
                  'exact_record':matches[0],'verdict':verdict,'reason':reason,
                  'authority_change':False,'native_binding_verified':False})
    assert len(rows)==24
    install('theory315-source-adjudication.json',json_data({'schema':'Theory315SourceAdjudication-v1',
      'contacts':rows,'counts':dict(Counter(r['verdict'] for r in rows)),
      'unique_records':len({r['id'] for r in rows}),'all_source_records_checked':True,
      'first_origin':'manual frontier; bounded source retrieval supports guards/history, not autonomous discovery',
      'automatic_promotions':0}))
    print('PASS24 source occurrences',dict(Counter(r['verdict'] for r in rows)))
if __name__=='__main__':build()

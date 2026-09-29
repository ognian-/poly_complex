"""Root relevance adjudication of the 48 frozen passages, not historical proof recertification."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
USEFUL={
 'Q1':['P6462','P44178','P2378','T233-RESIDUAL-SUCCESSOR-02','P11457','T239-RESIDUAL-HIGHER-CHOW-REGULATOR'],
 'Q2':['t194-cell-03','t194-e-work-16288','P20115','P20118','P45215'],
 'Q3':['ctr-P728','P5901','t148-work-6323','t176-work-11391','REAG-003','RCTR-029'],
 'Q4':['P45182','t150-work-6863','t151-work-7009','P15080','T178-ROUTE-WORK-11979','t178-e-work-11979'],
 'Q5':['P45208','P44493','T200-ROUTE-CANDIDATE-03','coord-t200-circle-limit','eag-P824'],
 'Q6':['t145-work-5841','t145-e-result-35','t145-result-35','P30593','T178-ROUTE-WORK-11778','t178-work-11778'],
 'Q7':['P45202','T281-ROUTE-corpus','T124-OPEN-05'],
 'Q8':['P44542','P44552','P29496','t218-cell-feedback','T228-RESIDUAL-CLASSICAL-CHOW']}
REASONS={
 'Q1':'Higher-cycle and regulator debts are relevant; nearby-divisor projection and effective remainder remain receiver-local tasks, not numeric period oracles.',
 'Q2':'Existing nonTate product history is relevant; Euler-product vocabulary is not a projective correspondence. Marked/invariant comparison is supplied manually on the actual K3 times quadric.',
 'Q3':'Relative deRham and residue antecedents help distinguish chain equivalence from filtered equivalence; flux and rational weight must be checked on actual pairs.',
 'Q4':'Normal crossing closure is a necessary actual geometric input; representation history alone does not construct a finite transverse slice.',
 'Q5':'Uniform log integrability is already an atlas mechanism, not newly invented here. Its all-rank finite-flat collision and uniform metric transport are new receiver-local applications.',
 'Q6':'Heat and trace antecedents are partial leads; infinite-dimensional actual domains and Temple certificates require the new proof.',
 'Q7':'Compact higher-cycle and old open-cycle obstruction are relevant; number-divisor compact resolvent is a lexical noncontact.',
 'Q8':'Typed sketches/feedback guide explicit missing-input reporting; no requested port or old residual becomes an executable producer automatically.'}
def build():
 source=json.loads((ROOT/'theory324-source-probes.json').read_text());rows=[];pins={}
 for q in source['questions']:
  for arm in ('metadata','reviewed_roles'):
   for c in q['result'][arm]['portfolio']:
    p=c['source']['path'];pins.setdefault(p,file_sha(ROOT/p));assert pins[p]==c['source']['sha256']
    rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':c['source'],'visible_passage':c['text'],
      'verdict':'scoped antecedent or obligation' if c['id'] in USEFUL[q['id']] else 'partial guard or nonresponsive contact; no construction',
      'reason':REASONS[q['id']],'native_record_binding':False,'proof_authority_recertified':False,'automatic_promotions':0})
 assert len(rows)==48
 install('theory324-source-adjudication.json',json_data({'schema':'Theory324SourceAdjudication-v1','contacts':rows,'source_pins':pins,
   'counts':dict(Counter(r['verdict'] for r in rows)),'source_probe_pin':file_sha(ROOT/'theory324-source-probes.json'),
   'scope':'root reviewed every returned declaration passage for receiver relevance, not all underlying historical proofs',
   'mathematical_first_origin':'manual and blind-independent proofs, source-conditioned construction; no source-retrieval first-origin theorem','automatic_promotions':0}))
 print('PASS 48 source contacts, no record-to-port bindings')
if __name__=='__main__':build()

"""Root declaration triage and immutable exact-source intake pins."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
RELEVANT={
 'Q1':['P45243','T135-OPEN-06','T261-RESIDUAL-normal-function-separator','t137-work-4708','T122-OPEN-07'],
 'Q2':['P45242','t129-h-phase-motivic-externality'],
 'Q3':['ncd-p1097','P1098'],'Q4':['P45237','P27161'],'Q5':['P45235','P45234','coord-t200-circle-limit'],
 'Q6':['t140-h-phase-tropical-period','P12021'],'Q7':['t145-e-result-24','T239-RESIDUAL-SUCCESSOR-06'],
 'Q8':['P1920','P8758'],'Q9':['CTR-ATTACK-21'],'Q10':['P3874'],
 'Q11':[],'Q12':['P4304','T226-RESIDUAL-BENCHMARK-HODGE-GLOBAL-CYCLE-SPAN','T133-OPEN-08']}
REASONS={
 'Q1':'Fixed extension obligations recovered; no native regular remainder or normalized jet producer retrieved.',
 'Q2':'Primitive lattice antecedent useful; generic root/winding and braid labels do not supply two-fibre geometry.',
 'Q3':'Multiplicative homotopy precedent useful; octonionic, nilHecke and pipe-dream weight receivers differ.',
 'Q4':'Actual parent cluster proof is direct antecedent; finite trace/isotropy observations do not certify actual-domain gaps.',
 'Q5':'Actual Haar and circle logarithmic controls useful; changed cover needs a new coupled-scale argument.',
 'Q6':'Incidence and tropical marking precedents useful; no complete endpoint moment producer retrieved.',
 'Q7':'Marked-root/boundary questions relevant; old root cover needs actual native comparison, not word coincidence.',
 'Q8':'Stack inertia and toric filtration antecedents useful; no actual bundle supplied by declaration.',
 'Q9':'Finite Artin-stage hostile relevant; new geometric cover maps retain distinct variance and do not prove perfectoidness.',
 'Q10':'Schur bound is at most a mechanism contact; native inverse and nonlinear constants still must be constructed.',
 'Q11':'Finite shells, Cayley diameter and current rigidity have different carriers; no native positive-current producer.',
 'Q12':'Global algebraic-cycle reverse pass remains a named obligation, not a theorem from a rule name.'}
SOURCES={
 '2609.32599':'0CycleRRv9.tex','2609.34437':'Higher_CFT.tex','2609.35157':'main.tex',
 '2609.32065':'zarhin.tex','2609.33537':'main.tex','2609.33808':'main.tex',
 '2609.32655':'MASTER/PERTURB.tex','2609.35404':'main.tex',
 '2609.33491':'sections/marked-root.tex','2609.33488':'main.tex','2609.33632':'rigidity_gh_k3_draft.tex'}
if __name__=='__main__':
 rows=[];pins={}
 for q in json.loads((ROOT/'theory326-source-probes.json').read_text())['questions']:
  for arm in ('metadata','reviewed_roles'):
   for c in q['result'][arm]['portfolio']:
    p=c['source']['path'];pins.setdefault(p,file_sha(ROOT/p));assert pins[p]==c['source']['sha256']
    rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':c['source'],'visible_passage':c['text'],
      'verdict':'scoped antecedent or open obligation' if c['id'] in RELEVANT[q['id']] else 'partial thematic or nonresponsive declaration',
      'reason':REASONS[q['id']],'underlying_proof_recertified':False,'native_record_binding':False,'automatic_promotions':0})
 assert len(rows)==72
 install('theory326-source-adjudication.json',json_data({'schema':'Theory326SourceAdjudication-v1','contacts':rows,
  'counts':dict(Counter(r['verdict'] for r in rows)),'source_pins':pins,
  'scope':'declaration-level relevance triage, not72 independent historical proof reviews','automatic_promotions':0}))
 sources=[]
 for paper,path in SOURCES.items():
  base=ROOT.parent/'poly-assist'/'sources'/'arxiv'/paper
  sources.append({'paper':paper,'version':'mirrored-v1','file':str(base/'source'/path),'sha256':file_sha(base/'source'/path),
    'archive_sha256':file_sha(base/'source.tar'),'authority':'selected mechanisms reviewed; global source theorem not automatically promoted'})
 wave=ROOT.parent/'poly-assist'/'wave-41.md'
 install('theory326-corpus.json',json_data({'schema':'Theory326Corpus-v1','wave':{'path':str(wave),'sha256':file_sha(wave)},
  'source_mechanisms':sources,'review':{'path':'theory326-corpus.md','sha256':file_sha(ROOT/'theory326-corpus.md')},
  'tropical':{'url':'https://jihaoliu.org/ai-results/tropical-hodge-conjecture-for-tropical-abelian-varieties-2026-09-22.pdf',
    'sha256':'c4889abd05d577438c400546184e97f99e99e6a707519c7be4c952413c8201fa','pages':41,
    'authority':'general source theorem scoped; independently reconstructed moment/Koszul algebra and explicit cycles'},
  'mirror_read_only':True,'mirror_downloads_or_changes':0,'blind_before_conditioned':True,'automatic_promotions':0}))
 print('PASS72 declaration contacts and11 primary source pins plus tropical PDF')

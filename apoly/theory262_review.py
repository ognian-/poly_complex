"""Publish main-reviewed source interpretations, not automatic claim admission."""
import gzip,json
from theory257_adjudication import ROOT,install,json_data,file_sha,digest,SourceReader,canonical

DECISIONS={
'P1329':('scoped-rank-adapter','Five unit-derivative Hensel towers share coefficient-rank addresses with strategy periods; values are not identified.','No general filtered compiler or value transport.'),
'P1330':('scoped-incidence-receiver','Partial fan has C4 overlap nerve, exact one-period and no triple overlaps.','Same incidence is not same carrier; no native two-fill.'),
'P44275':('historical-native-prerequisite','T249 semistable curve-factor model, D_t elliptic boundary and reciprocal component limits.','Credit inherited model; no fourfold semistability or Chow lift.'),
'P44276':('false-filtered-contact','Presented two-class octic Gram matrix has Smith factors8,24.','Not saturation or FilteredSPC; shared guard caused lexical hit.'),
'P44278':('missing-input-residual','Unsolved horizontal block retains resonant obstruction.','Not a filler or executable compiler.'),
'P44279':('missing-input-residual','Native ETP additive grade/effective quotient/uniform gain remain open.','Finite traversal savings are not a native filtration.'),
'Rcone-BC':('underspecified-defect-address','A named Beck-Chevalley cone comparison defect.','No supplied maps or sufficient receiver contract for a universal cartesian test.'),
'T196-RESIDUAL-02':('missing-input-residual','Coordinate Kan extension needs proved observer transport adapters.','Finite Set Kan construction does not provide arbitrary coordinate transport.'),
'P10561':('provenance-not-construction','T162Work8983 addresses cotangent/shifted Work2 mapping data; its scope rejects an actual higher-Chow cycle.','No canonical nonzero section, integral lattice or Hodge solution.'),
'P11457':('provenance-to-open-guard','T164Work9357 addresses the higher-Chow nearby comparison guard.','Specialization, nearby functoriality, monodromy and mixed-Hodge compatibility missing.'),
'P11656':('provenance-to-precycle','Gersten divisor z on normalization P1 gives [a]-[b], retained as a nonclosed precycle.','Not a closed higher-Chow class or geometric period comparison.'),
'P11660':('alternate-provenance-to-open-guard','Alternate retained route to T164Work9357 nearby comparison guard.','Same obligation, not independent corroboration.'),
'P12369':('provenance-to-scoped-normalization','Two-node formal curve normalization has one branch-difference line per node.','Formal plumbing not an algebraized fourfold model.'),
'P12373':('provenance-to-scoped-genus','Normalization genus zero plus two conductor differences yields arithmetic genus two.','Not the genus or degeneration of a substituted family.'),
'P10000':('provenance-not-completion','Finite Weil-Deligne fixture retains invertible Frobenius, nilpotent N and Phi N Phi^-1=qN.','Completion word is a guard, not a Roos receiver.'),
'P10002':('provenance-not-completion','Weil-Deligne tensor uses tensor Frobenius and N tensor1+1 tensor N.','Finite tensor identity is not completed product exactness.'),
'P10003':('provenance-not-completion','Finite WD quotient intertwines both Frobenius and monodromy.','No infinite or solid realization.'),
'P10007':('provenance-not-completion','Parabolic and WD invariant-subspace flags have distinct legality predicates.','Interface shape does not identify predicates.'),
'P10008':('provenance-not-completion','Equitable distance-shell fold preserves radial adjacency action.','Does not recover all eigenvectors or supply complete Roos maps.'),
'P10009':('provenance-to-frontier','Finite buildings, Tits quotients, flags and WD fibres retain separate adapters.','Lattice rigidity and local Langlands remain outside this receipt.')}
for t in (224,225,226,228):
    DECISIONS[f'T{t}-RESIDUAL-BENCHMARK-HODGE-FILTERED-PERIOD']=('standing-obligation-address',
      'HODGE-FILTERED-PERIOD asks for same-object coefficient/filtration commuting comparison.',
      'Repeated obligation provenance, not an extra theorem or discharged input.')

def build():
    path='adjudication/theory262/targeted-frame.json';frame=json.loads((ROOT/path).read_text())
    reader=SourceReader();new=[];doc='theory262-source-review.md'
    assert set(DECISIONS)=={r['record_id'] for r in frame['records']}
    for r in frame['records']:
        p,loc=reader.hydrate(r);assert p==r['payload']
        role,claim,debt=DECISIONS[r['record_id']]
        new.append({'id':r['record_id'],'record_id':r['record_id'],'collection':r['collection'],
          'operative_claim':claim,'relation_role':role,'retained_debt':[debt],
          'authority':'main source-role adjudication only','mathematical_claim_verified':False,
          'semantic_review_complete':True,'executable':False,'automatic_promotions':0,
          'source_ref':{**loc,'record_id':r['record_id'],'path':r['source_address']['path'],'sha256':r['source_address']['sha256']},
          'payload_sha256':digest(p),'evidence':[{'path':doc,'sha256':file_sha(ROOT/doc)}],
          'reviewed_by':'Theory262 main integrator; individually stated source argument'})
    oldpath=frame['prior_registry']['path'];assert file_sha(ROOT/oldpath)==frame['prior_registry']['sha256']
    old=[json.loads(x) for x in gzip.open(ROOT/oldpath,'rt')]
    assert not {r['id'] for r in old}&set(DECISIONS)
    for name,rows in [('source-role-delta',new),('operational-records-v1',old+new)]:
        install('adjudication/theory262/'+name+'.jsonl.gz',gzip.compress((''.join(canonical(r)+'\n' for r in rows)).encode(),mtime=0))
    reg='adjudication/theory262/operational-records-v1.jsonl.gz'
    install('adjudication/theory262/coverage-v1.json',json_data({'schema':'Theory262Coverage-v1',
      'historical_population':279845,'previously_reviewed':len(old),'new_reviewed':len(new),
      'combined_reviewed':len(old)+len(new),'remaining':279845-len(old)-len(new),
      'combined_registry':{'path':reg,'sha256':file_sha(ROOT/reg)},'disjoint':True,
      'automatic_promotions':0,'generic_bindings_added':0,'frame_sha256':file_sha(ROOT/path),
      'review_argument_sha256':file_sha(ROOT/doc)}))

if __name__=='__main__':build()

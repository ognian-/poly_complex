"""INACTIVE DRAFT: complete scored metadata pool with exact root-reviewed display families.

Exposure grouping never identifies the mathematical guards or proofs of siblings.
The unchanged inherited Source result remains independently recoverable.
"""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
import math

from theory257_adjudication import ROOT, file_sha
from theory258_lowering import tokens

FAMILY_PATH='theory368-metadata-family-map-v1.json'
FAMILY_SHA='5508ad6bed470678c0cb084ac85d77934df5b9fd30347147492c62a6b6121ecf'
POLICY = dict(name='first-original-full-rank-per-exact-reviewed-family-v1',
              preserve_top1=True, lineage_quota=False, no_regex_grouping=True,
              automatic_promotions=0, native_checker_calls=0)


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def _index_identity(index):
    return digest(dict(rows=index.rows,
                       features={key:sorted(value) for key,value in index.features.items()},
                       postings={key:sorted(value) for key,value in index.postings.items()},
                       concepts=index.concepts))


class FamilyPortfolio:
    def __init__(self, index):
        if FAMILY_SHA == 'PENDING' or file_sha(ROOT/FAMILY_PATH) != FAMILY_SHA:
            raise ValueError('unreviewed or changed exact metadata family map')
        data=json.loads((ROOT/FAMILY_PATH).read_text())
        if (data.get('adjudicated_by') != 'root' or type(data.get('automatic_promotions')) is not int
                or data['automatic_promotions'] != 0 or type(data.get('families')) is not list):
            raise ValueError('root-reviewed literal display families required')
        self.index=index
        self.map=data
        self._map_digest=digest(data)
        self._activation=(FAMILY_PATH,FAMILY_SHA)
        self._policy_digest=digest(POLICY)
        self._helpers={name:(globals()[name],getattr(globals()[name],'__code__',None))
                       for name in ('tokens','digest','_index_identity')}
        self.lookup={}
        for family in data['families']:
            if (type(family.get('family')) is not str or not family['family']
                    or type(family.get('exact_metadata_ids')) is not list):
                raise ValueError('literal exact occurrence family required')
            for ident in family['exact_metadata_ids']:
                if type(ident) is not str or ident in self.lookup:
                    raise ValueError('unique exact occurrence ID required; no inferred grouping')
                # Potential registered aliases absent from the actual index do not match.
                if ident in index.rows: self.lookup[ident]=deepcopy(family)
        self._lookup_digest=digest(self.lookup)
        self._index_digest=_index_identity(index)
        self._operations=tuple((fn,getattr(getattr(fn,'__func__',fn),'__code__',None)) for fn in
                               (index.search,self.full_pool,self.query,self.verify))

    def verify(self):
        # Check admitted helper identities before using them to check data.
        if ((FAMILY_PATH,FAMILY_SHA) != self._activation
                or any(globals().get(name) is not fn
                       or getattr(fn,'__code__',None) is not code
                       for name,(fn,code) in self._helpers.items())
                or tuple((fn,getattr(getattr(fn,'__func__',fn),'__code__',None)) for fn in
                         (self.index.search,self.full_pool,self.query,self.verify)) != self._operations):
            raise ValueError('metadata family activation, helper or callable code identity changed')
        if (file_sha(ROOT/FAMILY_PATH) != FAMILY_SHA or digest(POLICY) != self._policy_digest
                or digest(self.map) != self._map_digest or digest(self.lookup) != self._lookup_digest
                or _index_identity(self.index) != self._index_digest):
            raise ValueError('metadata pool, reviewed grouping or declared policy changed')

    def full_pool(self, question):
        self.verify()
        if type(question) is not str or not question or len(question)>100000:
            raise ValueError('bounded literal source question required')
        qt=tokens(question, concepts=self.index.concepts)
        counts=Counter(); scores=Counter()
        for term in sorted(qt):
            ids=self.index.postings.get(term, ())
            weight=math.log(1+len(self.index.rows)/(1+len(ids)))
            for ident in ids:
                counts[ident]+=1; scores[ident]+=weight
        ranked=sorted((ident for ident in counts if counts[ident]>=2),
                      key=lambda ident:(-scores[ident]/math.sqrt(max(1,len(self.index.features[ident]))),ident))
        rows=[]
        for rank,ident in enumerate(ranked,1):
            family=self.lookup.get(ident)
            rows.append(dict(source_record=deepcopy(self.index.rows[ident]),
                lexical=dict(raw_rank=rank, score_sum=scores[ident],
                    norm=math.sqrt(max(1,len(self.index.features[ident]))),
                    normalized_score=scores[ident]/math.sqrt(max(1,len(self.index.features[ident]))),
                    shared_terms=sorted(qt&self.index.features[ident]),shared_count=counts[ident]),
                display_family_id=family['family'] if family else 'occurrence:'+ident,
                reviewed_family_reference=deepcopy(family),
                family_is_mathematical_equivalence=False, automatic_promotions=0))
        self.verify()
        return rows

    def query(self, question, limit):
        if type(limit) is not int or not 1<=limit<=128: raise ValueError('literal bounded source review cap required')
        rows=self.full_pool(question)
        groups={}; selected=[]; trace=[]
        for row in rows:
            ident=row['source_record']['id']; family=row['display_family_id']
            siblings=groups.setdefault(family, [])
            first=not siblings
            siblings.append(ident)
            choose=first and len(selected)<limit
            if choose: selected.append(deepcopy(row))
            trace.append(dict(id=ident,family=family,raw_rank=row['lexical']['raw_rank'],selected=choose,
                              reason='first family representative' if choose else 'retained sibling' if not first else 'review cap exhausted'))
        return dict(schema='Theory368FullScoredMetadataFamilies-v1',
            authority='retrieval only; exact display grouping transports no mathematical guard or proof',
            policy=deepcopy(POLICY),policy_digest=digest(POLICY),family_map=dict(path=FAMILY_PATH,sha256=FAMILY_SHA),
            source_index_digest=self._index_digest,query_digest=digest(question),pool_digest=digest(rows),
            full_scored_metadata=rows,discovery_portfolio=selected,display_groups=groups,selection_trace=trace,
            visibility=dict(eligible_raw_count=len(rows),independent_display_families=len(groups),
                reviewed_families=len({row['display_family_id'] for row in rows if row['reviewed_family_reference'] is not None}),
                unknown_occurrence_groups=len({row['display_family_id'] for row in rows if row['reviewed_family_reference'] is None}),
                displayed_groups=len(selected),alias_suppression=len(rows)-len(groups),cap_loss=max(0,len(groups)-limit)),
            export_scope='complete eligible metadata arm only; other inherited arms retain their original export scopes',
            automatic_promotions=0,native_checker_calls=0)

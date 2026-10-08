"""Construct, rather than guess, a coarsest lossless statistical coinput."""
from theory264_search import support
from theory264_fisher import fold_information,pullback,rational


def bound(measure,chart):
    m=support(measure,('carrier_id','support_ids','masses','features'))
    c=support(chart,('carrier_id','support_ids','columns'))
    if m!=c:raise ValueError('parameter chart carrier or support order differs')
    n=len(m[1])
    if type(measure['masses']) is not list or len(measure['masses'])!=n:
        raise ValueError('measure support and masses differ')
    data=fold_information(measure['masses'],measure['features'],list(range(n)))
    pullback(data['full'],chart['columns'])  # validates all exact tangent data
    return data


def make_sufficient_statistic(measure,chart):
    bound(measure,chart)
    features=[[rational(x) for x in row] for row in measure['features']]
    columns=[[rational(x) for x in row] for row in chart['columns']]
    projected=[tuple(sum(x*y for x,y in zip(row,column)) for column in columns) for row in features]
    keys={};labels=[]
    for row in projected:
        if row not in keys:keys[row]='feature-class:'+str(len(keys))
        labels.append(keys[row])
    statistic={'carrier_id':measure['carrier_id'],'support_ids':list(measure['support_ids']),'labels':labels}
    data=fold_information(measure['masses'],measure['features'],labels)
    loss=pullback(data['loss'],chart['columns'])
    assert not any(any(r) for r in loss)
    return {'statistic':statistic,'projected_features':[[str(x) for x in row] for row in projected],
            'class_count':len(keys),'restricted_loss':[[str(x) for x in r] for r in loss],
            'minimality':'coarsest deterministic statistic sufficient for the full supplied tangent exponential family, up to label renaming',
            'retained_conditionals':data['fibres'],'automatic_promotions':0}


def check_restricted_fold(measure,statistic,chart):
    data=bound(measure,chart)
    s=support(statistic,('carrier_id','support_ids','labels'))
    if s!=support(measure,('carrier_id','support_ids','masses','features')):
        raise ValueError('statistic carrier/order differs')
    folded=fold_information(measure['masses'],measure['features'],statistic['labels'])
    loss=pullback(folded['loss'],chart['columns'])
    return {'full_restricted':pullback(data['full'],chart['columns']),
            'coarse_restricted':pullback(folded['coarse'],chart['columns']),
            'loss_restricted':loss,'lossless':not any(any(r) for r in loss),
            'ambient_loss_rank':folded['loss_rank'],
            'scope':'positive finite exponential family along the actual supplied parameter map',
            'automatic_promotions':0}

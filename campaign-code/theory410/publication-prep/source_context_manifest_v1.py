"""Preserve root source authority while appending exact publication metadata."""
def need(ok,message):
 if not ok:raise ValueError(message)
def merge_source_context(source,metadata):
 need(type(source)is dict and type(metadata)is dict,'Source and publication metadata must be objects')
 need(type(source.get('authority'))is str and source['authority'].strip(),'Root source authority must be explicit')
 need(source.get('mirrors_read_only')is True,'Source mirror is read-only')
 required={'schema','phase_separated_lane_advisories','fresh_reviews','mathematical_adjudication','mirrors_read_only','publication_authority','automatic_promotions'}
 need(set(metadata)==required,'Unexpected source publication metadata field')
 need(metadata['schema']=='Theory410SourceContext-v1' and metadata['mirrors_read_only']is True and type(metadata['automatic_promotions'])is int and metadata['automatic_promotions']==0,'Source metadata schema/authority differs')
 need(all(source[k]==metadata[k]for k in source.keys()&metadata.keys()),'Conflicting root source publication field')
 result=dict(source);result.update(metadata)
 need(result['authority']==source['authority'] and all(result[k]==v for k,v in source.items()),'Root source context was altered')
 return result

"""Pure batch authorization; a campaign receipt never closes the whole goal."""
CAMPAIGN = 420
AUTHORIZED = [418, 419, 420, 421, 422]
INDEX = 3


def validate_batch_authorization(scope, capture, baseline):
    for value, label in ((scope, 'scope'), (capture, 'capture'), (baseline, 'baseline')):
        if value.get('authorized_campaigns') != AUTHORIZED:
            raise ValueError('Wrong enclosing authorization: ' + label)
        if type(value.get('requested_campaign_count')) is not int or value['requested_campaign_count'] != len(AUTHORIZED):
            raise ValueError('Wrong enclosing campaign count: ' + label)
        if type(value.get('campaign_index')) is not int or value['campaign_index'] != INDEX:
            raise ValueError('Wrong current batch index: ' + label)
    if AUTHORIZED[INDEX-1] != CAMPAIGN:
        raise ValueError('Current campaign is not the indexed authorized campaign')
    return dict(campaign=CAMPAIGN, authorized_campaigns=AUTHORIZED[:], campaign_index=INDEX,
                requested_campaign_count=len(AUTHORIZED), eligible_for_tool_goal_completion=False,
                aggregate_review_required=True, automatic_promotions=0)

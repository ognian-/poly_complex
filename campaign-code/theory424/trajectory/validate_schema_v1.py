"""Strict finite trajectory syntax. It supplies no mathematical proof authority."""

def validate_ast(ast,budget):
    if type(budget)is not int or not 1<=budget<=3 or type(ast)is not list or len(ast)>budget:
        raise ValueError('Exact bounded checker budget required')
    seen=set()
    for action in ast:
        if type(action)is not dict or set(action)!={'id','op','depends','candidate'}:
            raise ValueError('Exact action fields required')
        if action['op']!='check-reviewed-contract' or type(action['id'])is not str or action['id']in seen or type(action['candidate'])is not str or not action['candidate']:
            raise ValueError('Only distinct reviewed-contract checking actions are legal')
        if type(action['depends'])is not list or any(type(x)is not str or x not in seen for x in action['depends']) or len(set(action['depends']))!=len(action['depends']):
            raise ValueError('Dependencies must refer uniquely to prior actions')
        seen.add(action['id'])
    return True

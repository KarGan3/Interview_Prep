def authorize(action, scopes, approved=False):
    if action not in scopes: return 'denied: scope'
    if action == 'write' and not approved: return 'denied: approval'
    return 'allowed'
for action,approved in [('read',False),('write',False),('write',True)]:
    print(action, authorize(action, {'read','write'}, approved))

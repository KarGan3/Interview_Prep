import json
request = {'jsonrpc':'2.0','id':1,'method':'tools/list','params':{}}
print(json.dumps(request))
# Simulated response after initialization; not a live MCP server.
response = {'jsonrpc':'2.0','id':1,'result':{'tools':[]}}
assert response['id']==request['id']
print(json.dumps(response))

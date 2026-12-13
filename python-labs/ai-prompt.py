import json
text = 'Great battery life'
prompt = 'Classify the following review as positive or negative. Data: '+json.dumps(text)
print(prompt)
response = '{"label":"positive"}' # simulated model output
obj = json.loads(response)
assert set(obj)=={'label'} and obj['label'] in {'positive','negative'}
print(obj['label'])

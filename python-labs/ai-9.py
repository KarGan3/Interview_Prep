def gate(accuracy, p95):
    return accuracy >= .90 and p95 <= 500
for name,acc,lat in [('v1',.93,420),('v2',.95,620)]:
    print(name, 'release' if gate(acc,lat) else 'block')

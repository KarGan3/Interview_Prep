def add(a,b): return a+b
tools = {'add': add}
plan = [('add', [2,3]), ('add', [5,4])]
for name,args in plan[:3]:
    if name not in tools or not all(type(x) is int for x in args): break
    print(name, tools[name](*args))
print('Stopped')

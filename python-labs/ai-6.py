def route(tokens, complex_task):
    tier = 'large' if complex_task else 'small'
    rate = {'small': 0.5, 'large': 5}[tier] # illustrative dollars per million tokens
    return tier, tokens*rate/1_000_000
for task in [(1000,False),(2000,True)]: print(route(*task))

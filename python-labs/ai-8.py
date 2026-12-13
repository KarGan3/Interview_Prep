results = {}
def create(key, amount):
    if key in results:
        old_amount, result = results[key]
        if old_amount != amount: raise ValueError('key conflict')
        return result
    result = f'order-{len(results)+1}'
    results[key] = (amount,result)
    return result
print(create('abc',100)); print(create('abc',100))

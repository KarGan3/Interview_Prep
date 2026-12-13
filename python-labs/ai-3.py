docs = {'A':'Redis caches data', 'B':'Python runs code', 'C':'Redis supports TTL'}
query = set('Redis TTL'.lower().split())
ranked = sorted(docs, key=lambda k: len(query & set(docs[k].lower().split())), reverse=True)
for k in ranked[:2]: print(f'[{k}] {docs[k]}')

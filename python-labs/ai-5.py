relevant = {'A','C','D'}
ranked = ['B','C','A']
print('Recall@3:', len(set(ranked)&relevant)/len(relevant))
print('Precision@3:', len(set(ranked)&relevant)/len(ranked))
print('Reciprocal rank:', next((1/i for i,x in enumerate(ranked,1) if x in relevant),0))

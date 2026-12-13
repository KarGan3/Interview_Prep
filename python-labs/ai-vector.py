import math
def cosine(a,b):
    return sum(x*y for x,y in zip(a,b))/(math.sqrt(sum(x*x for x in a))*math.sqrt(sum(y*y for y in b)))
items = {'A':[1,0], 'B':[1,1], 'C':[0,1]}
q = [1,0]
print(sorted([(k,round(cosine(q,v),3)) for k,v in items.items()], key=lambda x:-x[1]))

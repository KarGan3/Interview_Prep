import math
logits = [3, 2, 1]
for t in [0.5, 1, 2]:
    weights = [math.exp((x-max(logits))/t) for x in logits]
    print(t, [round(w/sum(weights), 3) for w in weights])

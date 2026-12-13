from collections import defaultdict, Counter
import random
random.seed(7)
words = 'AI learns patterns AI learns language AI generates text'.split()
counts = defaultdict(Counter)
for a,b in zip(words, words[1:]): counts[a][b] += 1
out = ['AI']
for _ in range(5):
    options = counts[out[-1]]
    if not options: break
    out.append(random.choices(list(options), weights=list(options.values()))[0])
print(' '.join(out))

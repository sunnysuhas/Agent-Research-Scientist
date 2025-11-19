import re, math
from collections import Counter
def tokenize(text):
    return [w.lower() for w in re.findall(r"\\w+", text) if len(w)>2]

def cosine_sim(a,b):
    # a,b are Counters (term frequencies)
    terms=set(a.keys())|set(b.keys())
    num=sum(a[t]*b[t] for t in terms)
    import math
    denom=math.sqrt(sum((a[t])**2 for t in terms))*math.sqrt(sum((b[t])**2 for t in terms))
    if denom==0: return 0.0
    return num/denom
from collections import Counter, defaultdict, deque
from math import ceil
toy=[set('ABC'),set('AB'),set('AC'),set('BC'),set('ABC')]
def apriori_small(transactions,min_count):
    items=sorted(set().union(*transactions))
    level={frozenset([i]):sum(i in t for t in transactions) for i in items}
    level={s:c for s,c in level.items() if c>=min_count}
    result={};trace=[];k=1
    while level:
        result.update(level);trace.append((k,len(level)));k+=1
        prev=set(level)
        candidates={a|b for a in prev for b in prev if len(a|b)==k}
        candidates={s for s in candidates if all(frozenset(x) in prev for x in combinations(s,k-1))}
        level={s:sum(s<=t for t in transactions) for s in candidates}
        level={s:c for s,c in level.items() if c>=min_count}
    return result,trace
freq,trace=apriori_small(toy,2)
assert freq[frozenset('AB')]==3 and freq[frozenset('ABC')]==2
closed=[s for s,c in freq.items() if not any(s<t and c==v for t,v in freq.items())]
maximal=[s for s in freq if not any(s<t for t in freq)]
print('Frequent',freq,'levels',trace,'closed',closed,'maximal',maximal)
support=3/5;confidence=(3/5)/(4/5);lift=confidence/(4/5)
assert np.isclose(lift,.9375)
print('A -> B:',support,confidence,lift)

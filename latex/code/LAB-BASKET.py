from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori,fpgrowth,association_rules
bakery=load('09 Frequent Patterns/bakery_data.csv',['TransactionId','Transaction'])
assert bakery.TransactionId.is_unique
baskets=[set(x.strip() for x in str(v).split(',') if x.strip()) for v in bakery.Transaction.fillna('')]
encoder=TransactionEncoder();encoded=pd.DataFrame(encoder.fit_transform(baskets),columns=encoder.columns_)
times={};results={}
for name,func in [('Apriori',apriori),('FP-growth',fpgrowth)]:
    t=time.perf_counter();results[name]=func(encoded,min_support=.04,use_colnames=True)
    times[name]=time.perf_counter()-t
maps=[dict(zip(v.itemsets,v.support)) for v in results.values()]
assert maps[0].keys()==maps[1].keys()
assert all(np.isclose(maps[0][k],maps[1][k]) for k in maps[0])
rules=association_rules(results['FP-growth'],metric='confidence',min_threshold=.2,num_itemsets=len(encoded))
rules=rules.sort_values(['lift','support'],ascending=False)
readable=rules[['antecedents','consequents','support','confidence','lift','leverage']].copy()
for c in ['antecedents','consequents']:readable[c]=readable[c].map(lambda x:', '.join(sorted(x)))
table(readable.head(15),'basket_rules')
table(pd.DataFrame([{'algorithm':k,'seconds':v,'patterns':len(results[k])} for k,v in times.items()]),'basket_runtime')
if len(rules):
    rule=rules.iloc[0];A=rule.antecedents;B=rule.consequents
    nAB=sum((A|B)<=t for t in baskets);nA=sum(A<=t for t in baskets)
    assert np.isclose(nAB/len(baskets),rule.support) and np.isclose(nAB/nA,rule.confidence)
print('Các luật là liên hệ mô tả; đề xuất combo cần kiểm nghiệm riêng.')

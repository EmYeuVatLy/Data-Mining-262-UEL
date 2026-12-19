ruleX=[set('AB'),set('AB'),set('A'),set('C'),set('BC'),set('C')]
ruleY=np.array([1,1,1,0,0,0]);mined=[]
all_items=sorted(set().union(*ruleX))
for k in [1,2]:
    for subset in combinations(all_items,k):
        cond=set(subset);mask=np.array([cond<=t for t in ruleX])
        if mask.sum()<2:continue
        for label in [0,1]:
            conf=np.mean(ruleY[mask]==label)
            if conf>=.8:mined.append((conf,int(mask.sum()),cond,label))
mined.sort(key=lambda x:(-x[0],-x[1],sorted(x[2])))
def rule_predict(t):
    for conf,support,cond,label in mined:
        if cond<=set(t):return label
    return int(np.bincount(ruleY).argmax())
print('Rules',mined,'AB ->',rule_predict('AB'),'C ->',rule_predict('C'))
assert rule_predict('AB')==1 and rule_predict('C')==0

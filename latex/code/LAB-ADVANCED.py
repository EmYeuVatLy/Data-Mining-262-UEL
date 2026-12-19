# Iceberg: duyệt các lựa chọn ALL/giá trị của từng chiều.
def iceberg_small(frame,dims,min_count):
    result={}
    def visit(part,level,key):
        if len(part)<min_count:return
        if level==len(dims):result[tuple(key)]=len(part);return
        visit(part,level+1,key+['ALL'])
        for value,sub in part.groupby(dims[level],dropna=False):
            visit(sub,level+1,key+[str(value)])
    visit(frame,0,[]);return result
cube_toy=pd.DataFrame({'region':['N','N','S'],'product':['A','A','B']})
ice=iceberg_small(cube_toy,['region','product'],2)
assert ice=={('ALL','ALL'):3,('ALL','A'):2,('N','ALL'):2,('N','A'):2}
print('Iceberg',ice)
def eclat_small(transactions,minimum):
    vertical={i:{j for j,t in enumerate(transactions) if i in t} for i in sorted(set().union(*transactions))}
    found={}
    def dfs(prefix,extensions):
        for pos,(item,tids) in enumerate(extensions):
            if len(tids)<minimum:continue
            pattern=prefix|{item};found[frozenset(pattern)]=len(tids)
            dfs(pattern,[(q,tids&qt) for q,qt in extensions[pos+1:] if len(tids&qt)>=minimum])
    dfs(set(),list(vertical.items()));return found
assert eclat_small(toy,2)==freq
# EM cho GMM 1D: responsibility -> N_k -> mean/variance/weight.
emx=np.array([-2.,-1.,1.,2.]);mu=np.array([-1.,1.]);var=np.ones(2);weight=np.array([.5,.5])
likelihood=weight[None,:]*np.exp(-.5*(emx[:,None]-mu)**2/var)/np.sqrt(2*np.pi*var)
responsibility=likelihood/likelihood.sum(axis=1,keepdims=True)
Nk=responsibility.sum(axis=0);newmu=(responsibility*emx[:,None]).sum(axis=0)/Nk
newvar=(responsibility*(emx[:,None]-newmu)**2).sum(axis=0)/Nk
assert np.allclose(responsibility.sum(axis=1),1)
print('EM updated',newmu,newvar,Nk/len(emx))
# Fuzzy c-means m=2; xử lý điểm trùng tâm bằng quy tắc tường minh.
cent=initial.copy();fuzzy_loss=[]
for iteration in range(30):
    distances=np.maximum(cdist(tiny,cent),1e-12)
    inv=distances**(-2);membership=inv/inv.sum(axis=1,keepdims=True)
    weights=membership**2
    cent=(weights.T@tiny)/weights.sum(axis=0)[:,None]
    fuzzy_loss.append(np.sum(weights*cdist(tiny,cent)**2))
assert np.allclose(membership.sum(axis=1),1) and np.all(np.diff(fuzzy_loss)<=1e-7)
print('Fuzzy centers',cent)
from sklearn.semi_supervised import SelfTrainingClassifier
semi_y=yw.iloc[iw].to_numpy().copy();keep=np.random.default_rng(SEED).random(len(semi_y))<.35
semi_y[~keep]=-1
semi=SelfTrainingClassifier(make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)),threshold=.9,max_iter=10)
semi.fit(Xw.iloc[iw],semi_y)
print('Self-training illustrative wine holdout macro F1',f1_score(yw.iloc[jw],semi.predict(Xw.iloc[jw]),average='macro'))

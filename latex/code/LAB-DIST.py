sim=pd.DataFrame([['A','easy',81,87],['A','hard',192,263],
 ['B','easy',234,270],['B','hard',55,80]],columns=['treatment','group','success','n'])
sim['rate']=sim.success/sim.n
table(sim,'simpson_strata')
agg=sim.groupby('treatment')[['success','n']].sum();agg['rate']=agg.success/agg.n
table(agg.reset_index(),'simpson_aggregate')
u=np.array([1,0,1,0]);v=np.array([1,1,0,0])
print('Jaccard',np.logical_and(u,v).sum()/np.logical_or(u,v).sum())
# Hai thuộc tính: tuổi range=40, vùng; A=(20,N), B=(40,S).
gower=(abs(20-40)/40+1)/2
assert np.isclose(gower,.75)
print('Gower',gower)

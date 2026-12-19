from scipy.spatial.distance import pdist, squareform
from scipy import stats
A=np.arange(12.,dtype=float).reshape(4,3)
centered=A-A.mean(axis=0,keepdims=True)
assert np.allclose(centered.mean(axis=0),0)
copy=A[:2].copy();copy[0,0]=-100
assert A[0,0]==0
salaries=load('02 Data Manipulation/ds_salaries.csv')
g=salaries.groupby('experience_level')['salary_in_usd'].agg(['count','mean','median'])
table(g.reset_index(),'salary_groups')
v=np.array([1.,2.,3.,8.]);print('mean',v.mean(),'median',np.median(v),
 'sample variance',v.var(ddof=1),'IQR',stats.iqr(v))
points=np.array([[0,1],[1,1],[2,0.]])
print('Euclidean',squareform(pdist(points)))
fig,ax=plt.subplots(1,2,figsize=(10,3))
sns.histplot(salaries['salary_in_usd'],bins=30,ax=ax[0]);ax[0].set_title('Salary distribution (USD)')
sns.boxplot(data=salaries,x='experience_level',y='salary_in_usd',ax=ax[1])
figure('salary_eda')

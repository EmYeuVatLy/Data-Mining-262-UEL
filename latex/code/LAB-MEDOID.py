from scipy.spatial.distance import cdist
def pam_small(X,k,max_iter=100):
    D=cdist(X,X);medoids=list(range(k));cost=D[:,medoids].min(axis=1).sum();trace=[cost]
    for step in range(max_iter):
        best=(cost,medoids)
        for pos in range(k):
            for candidate in range(len(X)):
                if candidate in medoids:continue
                proposal=medoids.copy();proposal[pos]=candidate
                value=D[:,proposal].min(axis=1).sum()
                if value<best[0]-1e-10:best=(value,proposal)
        if best[0]>=cost-1e-10:break
        cost,medoids=best;trace.append(cost)
    return np.array(medoids),D[:,medoids].argmin(axis=1),trace
mi,ml,mt=pam_small(tiny,2);assert np.all(np.diff(mt)<0)
print('Medoids',tiny[mi],'distance objective',mt)
customers=work.groupby('Customer ID').agg(frequency=('Order ID','nunique'),monetary=('Sales','sum'),profit=('Profit','sum'))
customerZ=StandardScaler().fit_transform(np.log1p(customers[['frequency','monetary']]))
quality=[]
for k in [2,3,4,5,6]:
    clustering=KMeans(k,n_init=10,random_state=SEED).fit(customerZ)
    quality.append([k,clustering.inertia_,silhouette_score(customerZ,clustering.labels_),davies_bouldin_score(customerZ,clustering.labels_)])
table(pd.DataFrame(quality,columns=['k','SSE','silhouette','DB']),'customer_k')
customer_labels=KMeans(3,n_init=10,random_state=SEED).fit_predict(customerZ)
table(customers.assign(cluster=customer_labels).groupby('cluster').agg(n=('frequency','size'),frequency=('frequency','mean'),monetary=('monetary','mean'),profit=('profit','mean')).reset_index(),'customer_profiles')

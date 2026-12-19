from sklearn.cluster import KMeans,DBSCAN,AgglomerativeClustering,OPTICS,Birch,SpectralClustering
from sklearn.metrics import adjusted_rand_score,silhouette_score,davies_bouldin_score,calinski_harabasz_score
def kmeans_small(X,centers,max_iter=100):
    centers=np.array(centers,dtype=float).copy();history=[]
    for step in range(max_iter):
        labels=((X[:,None,:]-centers[None,:,:])**2).sum(axis=2).argmin(axis=1)
        new=np.array([X[labels==j].mean(axis=0) if np.any(labels==j) else centers[j] for j in range(len(centers))])
        sse=((X-new[labels])**2).sum();history.append([step,sse,*new.ravel()])
        if np.allclose(new,centers):centers=new;break
        centers=new
    labels=((X[:,None,:]-centers[None,:,:])**2).sum(axis=2).argmin(axis=1)
    return centers,labels,history
tiny=np.array([[0.,0.],[0,2],[2,0],[8,8],[8,10],[10,8]])
initial=tiny[[0,3]]
centers,labels,history=kmeans_small(tiny,initial)
km=KMeans(n_clusters=2,init=initial,n_init=1,random_state=SEED).fit(tiny)
assert adjusted_rand_score(labels,km.labels_)==1
assert np.isclose(((tiny-centers[labels])**2).sum(),km.inertia_)
assert np.all(np.diff(np.array(history)[:,1])<=1e-8)
table(pd.DataFrame(history,columns=['iteration','SSE','c1x','c1y','c2x','c2y']),'kmeans_trace')

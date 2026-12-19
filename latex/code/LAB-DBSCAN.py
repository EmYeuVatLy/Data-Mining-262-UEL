def dbscan_small(X,eps,min_samples):
    D=cdist(X,X);neighbors=[np.flatnonzero(row<=eps) for row in D]
    labels=np.full(len(X),-1);visited=np.zeros(len(X),bool);cluster=0
    for i in range(len(X)):
        if visited[i]:continue
        visited[i]=True
        if len(neighbors[i])<min_samples:continue
        labels[i]=cluster;queue=deque(neighbors[i].tolist());queued=set(queue)
        while queue:
            j=queue.popleft()
            if not visited[j]:
                visited[j]=True
                if len(neighbors[j])>=min_samples:
                    for q in neighbors[j]:
                        if q not in queued:queue.append(q);queued.add(q)
            if labels[j]==-1:labels[j]=cluster
        cluster+=1
    return labels
moon,_=make_moons(n_samples=400,noise=.06,random_state=SEED)
educ=dbscan_small(moon,.18,5);reference=DBSCAN(eps=.18,min_samples=5).fit_predict(moon)
assert adjusted_rand_score(educ,reference)==1
densityrows=[]
for eps in [.1,.18,.3]:
    lab=DBSCAN(eps=eps,min_samples=5).fit_predict(moon);mask=lab!=-1
    n=len(set(lab[mask]));sil=silhouette_score(moon[mask],lab[mask]) if 1<n<mask.sum() else np.nan
    densityrows.append([eps,n,(lab==-1).mean(),sil])
table(pd.DataFrame(densityrows,columns=['eps','clusters','noise_fraction','silhouette_without_noise']),'dbscan_sensitivity')
plt.figure(figsize=(6,4));plt.scatter(moon[:,0],moon[:,1],c=reference,cmap='tab10',s=12);figure('dbscan_moons')

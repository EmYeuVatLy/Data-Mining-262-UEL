from sklearn.mixture import GaussianMixture
from scipy.cluster.hierarchy import linkage,dendrogram
cluster_models={'Ward':AgglomerativeClustering(n_clusters=3,linkage='ward'),
 'BIRCH':Birch(n_clusters=3),'OPTICS':OPTICS(min_samples=20,min_cluster_size=.08),
 'GMM':GaussianMixture(n_components=3,n_init=3,random_state=SEED)}
clusterrows=[]
for name,model in cluster_models.items():
    lab=model.fit_predict(customerZ);mask=lab!=-1;n=len(set(lab[mask]))
    sil=silhouette_score(customerZ[mask],lab[mask]) if 1<n<mask.sum() else np.nan
    clusterrows.append([name,n,(lab==-1).mean(),sil])
table(pd.DataFrame(clusterrows,columns=['model','clusters','noise_fraction','silhouette']),'clustering_comparison')
gmmrows=[]
for k in [1,2,3,4,5]:
    gm=GaussianMixture(k,n_init=3,random_state=SEED).fit(customerZ)
    gmmrows.append([k,gm.bic(customerZ),gm.aic(customerZ),gm.converged_])
table(pd.DataFrame(gmmrows,columns=['k','BIC','AIC','converged']),'gmm_selection')
sample=rng.choice(len(customerZ),60,replace=False)
plt.figure(figsize=(10,3));dendrogram(linkage(customerZ[sample],method='ward'),no_labels=True);figure('customer_dendrogram')
stability=[]
for seed in range(5):
    trial=KMeans(3,n_init=1,random_state=seed).fit_predict(customerZ)
    stability.append([seed,adjusted_rand_score(customer_labels,trial)])
table(pd.DataFrame(stability,columns=['seed','ARI_vs_reference']),'cluster_stability')

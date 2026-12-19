from sklearn.decomposition import PCA,TruncatedSVD
Z=StandardScaler().fit_transform(Xw)
cov=Z.T@Z/(len(Z)-1)
values,vectors=np.linalg.eigh(cov);order=np.argsort(values)[::-1]
values=values[order];vectors=vectors[:,order]
pca=PCA(n_components=2).fit(Z);projected=pca.transform(Z)
assert np.allclose(values[:2],pca.explained_variance_)
assert np.allclose(abs(vectors[:,:2].T@pca.components_.T),np.eye(2),atol=1e-7)
U,S,Vt=np.linalg.svd(Z,full_matrices=False)
assert np.allclose(S**2/(len(Z)-1),values)
print('Explained ratios',pca.explained_variance_ratio_,'reconstruction MSE',np.mean((Z-pca.inverse_transform(projected))**2))
plt.figure(figsize=(6,4));plt.scatter(projected[:,0],projected[:,1],c=yw,cmap='viridis',s=16)
plt.xlabel('PC1');plt.ylabel('PC2');figure('wine_pca')

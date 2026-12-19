G=nx.Graph()
for basket in baskets:
    G.add_nodes_from(basket)
    for a,b in combinations(sorted(basket),2):
        if G.has_edge(a,b):G[a][b]['weight']+=1
        else:G.add_edge(a,b,weight=1)
central=pd.DataFrame({'item':list(G.nodes),'weighted_degree':[G.degree(v,weight='weight') for v in G]})
table(central.sort_values('weighted_degree',ascending=False).head(10),'item_graph')
communities=list(nx.community.greedy_modularity_communities(G,weight='weight'))
print('Graph nodes/edges/communities',G.number_of_nodes(),G.number_of_edges(),len(communities))
# Khoảng cách haversine: eps tính radian, ví dụ bán kính 1km.
coords=np.radians(housing[['lat','long']].iloc[:1500].to_numpy())
spatial=DBSCAN(eps=1/6371,min_samples=8,metric='haversine',algorithm='ball_tree').fit_predict(coords)
print('Spatial clusters',len(set(spatial)-{-1}),'noise',np.mean(spatial==-1))
digits=load_digits();digitpca=PCA(16,random_state=SEED).fit(digits.data)
recon=digitpca.inverse_transform(digitpca.transform(digits.data[:6]))
fig,axes=plt.subplots(2,6,figsize=(9,3))
for j in range(6):
    axes[0,j].imshow(digits.images[j],cmap='gray');axes[0,j].axis('off')
    axes[1,j].imshow(recon[j].reshape(8,8),cmap='gray');axes[1,j].axis('off')
figure('digits_reconstruction')
coocc=encoded.astype(int).T@encoded.astype(int)
np.fill_diagonal(coocc.values,0)
item=encoded.columns[0]
print('Co-occurrence suggestions for',item,coocc[item].nlargest(5))

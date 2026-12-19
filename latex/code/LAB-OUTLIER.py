from sklearn.neighbors import LocalOutlierFactor
from sklearn.ensemble import IsolationForest
temp=load('10 Outliers/Nov2Temp.csv',['high','low'])
T=StandardScaler().fit_transform(temp[['high','low']])
q1=temp.high.quantile(.25);q3=temp.high.quantile(.75);iqr=q3-q1
iqrflag=((temp.high<q1-1.5*iqr)|(temp.high>q3+1.5*iqr)).to_numpy()
flags={'IQR-high':iqrflag,
 'LOF':LocalOutlierFactor(n_neighbors=15,contamination=.05).fit_predict(T)==-1,
 'IsolationForest':IsolationForest(contamination=.05,random_state=SEED).fit_predict(T)==-1,
 'OneClassSVM':OneClassSVM(nu=.05,gamma='scale').fit_predict(T)==-1,
 'DBSCAN':DBSCAN(eps=.5,min_samples=5).fit_predict(T)==-1}
table(pd.DataFrame([{'method':k,'flagged':int(v.sum()),'fraction':v.mean()} for k,v in flags.items()]),'outlier_counts')
agreement=pd.DataFrame(index=flags,columns=flags,dtype=float)
for a,u in flags.items():
    for b,v in flags.items():agreement.loc[a,b]=(u&v).sum()/(u|v).sum() if (u|v).sum() else 1
table(agreement.reset_index(names='method'),'outlier_jaccard')
plt.figure(figsize=(6,4));plt.scatter(temp.high,temp.low,c=flags['IsolationForest'],cmap='coolwarm',s=18)
plt.xlabel('high (source units)');plt.ylabel('low (source units)');figure('temperature_outliers')

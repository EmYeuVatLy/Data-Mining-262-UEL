daily=work.groupby('Order Date').Sales.sum().sort_index().asfreq('D')
timeframe=pd.DataFrame({'target':daily,'lag1':daily.shift(1),'lag7':daily.shift(7),
 'mean7':daily.shift(1).rolling(7,min_periods=7).mean()}).dropna()
tsrows=[]
for fold,(a,b) in enumerate(TimeSeriesSplit(n_splits=3).split(timeframe)):
    assert timeframe.index[a].max()<timeframe.index[b].min()
    m=make_pipeline(StandardScaler(),Ridge(alpha=10))
    m.fit(timeframe.iloc[a][['lag1','lag7','mean7']],timeframe.target.iloc[a])
    pred=m.predict(timeframe.iloc[b][['lag1','lag7','mean7']])
    tsrows.append([fold,mean_absolute_error(timeframe.target.iloc[b],pred),
      mean_absolute_error(timeframe.target.iloc[b],timeframe.lag7.iloc[b])])
table(pd.DataFrame(tsrows,columns=['fold','Ridge_MAE','seasonal_naive_MAE']),'time_cv')
# Welford streaming mean/variance: O(1) trạng thái, không lưu mọi điểm.
count=0;mean=0.;M2=0.
for value in sales.Sales:
    count+=1;delta=value-mean;mean+=delta/count;M2+=delta*(value-mean)
assert np.isclose(mean,sales.Sales.mean()) and np.isclose(M2/(count-1),sales.Sales.var())
print('Streaming mean/variance',mean,M2/(count-1))

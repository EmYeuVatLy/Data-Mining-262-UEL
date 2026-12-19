from sklearn.ensemble import RandomForestRegressor
housing=load('07 Regression/kc_house_data.csv').copy()
housing['date']=pd.to_datetime(housing.date,format='%Y%m%dT%H%M%S')
housing=housing.sort_values(['date','id']).drop_duplicates('id',keep='last').reset_index(drop=True)
dates=np.sort(housing.date.unique());cut=dates[int(.8*len(dates))]
train_h=housing.date<cut;test_h=~train_h
features=['bedrooms','bathrooms','sqft_living','sqft_lot','floors','waterfront','view','condition',
 'grade','sqft_above','sqft_basement','yr_built','yr_renovated','lat','long','sqft_living15','sqft_lot15']
Xh=housing[features];yh=housing.price
assert housing.loc[train_h,'date'].max()<housing.loc[test_h,'date'].min()
assert set(housing.loc[train_h,'id']).isdisjoint(housing.loc[test_h,'id'])
train_dates=np.sort(housing.loc[train_h,'date'].unique());folds=[]
for da,db in TimeSeriesSplit(n_splits=3).split(train_dates):
    a=np.flatnonzero(housing.loc[train_h,'date'].isin(train_dates[da]).to_numpy())
    b=np.flatnonzero(housing.loc[train_h,'date'].isin(train_dates[db]).to_numpy())
    assert housing.loc[train_h,'date'].iloc[a].max()<housing.loc[train_h,'date'].iloc[b].min()
    folds.append((a,b))
regpipe=make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),Ridge())
search=GridSearchCV(regpipe,{'ridge__alpha':[.1,10,100]},cv=folds,scoring='neg_mean_absolute_error')
search.fit(Xh.loc[train_h],yh.loc[train_h])
from sklearn.dummy import DummyRegressor
regmodels={'Median':DummyRegressor(strategy='median'),'Ridge-CV':search.best_estimator_,
 'Forest-fixed':RandomForestRegressor(n_estimators=100,max_depth=14,min_samples_leaf=4,n_jobs=2,random_state=SEED)}
regrows=[];regpred={}
for name,model in regmodels.items():
    t=time.perf_counter();model.fit(Xh.loc[train_h],yh.loc[train_h]);pr=model.predict(Xh.loc[test_h]);regpred[name]=pr
    regrows.append(dict(model=name,MAE=mean_absolute_error(yh.loc[test_h],pr),
     RMSE=np.sqrt(mean_squared_error(yh.loc[test_h],pr)),R2=r2_score(yh.loc[test_h],pr),seconds=time.perf_counter()-t))
table(pd.DataFrame(regrows),'housing_test')
print('CV selected',search.best_params_,'MAE',-search.best_score_,'cut date',cut)
selected_reg=search.best_estimator_
residual=yh.loc[test_h].to_numpy()-regpred['Ridge-CV']
plt.figure(figsize=(6,3));plt.scatter(regpred['Ridge-CV'],residual,s=5,alpha=.4)
plt.axhline(0,color='black');plt.xlabel('Predicted price');plt.ylabel('Actual - predicted');figure('housing_residual')
group_error=housing.loc[test_h,['zipcode']].copy();group_error['abs_error']=np.abs(residual)
table(group_error.groupby('zipcode').abs_error.agg(['count','mean']).reset_index().head(12),'housing_group_errors')

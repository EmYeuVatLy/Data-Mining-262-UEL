prng=np.random.default_rng(SEED);xx=np.linspace(-2,2,60)[:,None]
yy=np.sin(2*xx[:,0])+prng.normal(0,.18,len(xx))
pa,pb=train_test_split(np.arange(len(xx)),test_size=.3,random_state=SEED)
polyrows=[]
for degree,alpha in [(1,0),(4,0),(12,0),(12,10)]:
    pm=make_pipeline(PolynomialFeatures(degree,include_bias=False),StandardScaler(),Ridge(alpha=alpha))
    pm.fit(xx[pa],yy[pa]);polyrows.append([degree,alpha,
      mean_squared_error(yy[pa],pm.predict(xx[pa])),mean_squared_error(yy[pb],pm.predict(xx[pb]))])
table(pd.DataFrame(polyrows,columns=['degree','alpha','train_MSE','test_MSE']),'polynomial_errors')
for cls in [Lasso,ElasticNet]:
    model=make_pipeline(StandardScaler(),cls(alpha=100,max_iter=5000))
    model.fit(Xh.loc[train_h],yh.loc[train_h]);print(cls.__name__,'nonzero',np.count_nonzero(model[-1].coef_))

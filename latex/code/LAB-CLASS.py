from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC,LinearSVC,OneClassSVM
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import RandomForestClassifier,HistGradientBoostingClassifier,GradientBoostingClassifier,BaggingClassifier,AdaBoostClassifier
models={'Dummy':DummyClassifier(strategy='most_frequent'),
 'Tree':DecisionTreeClassifier(max_depth=3,random_state=SEED),
 'GaussianNB':GaussianNB(),'kNN':KNeighborsClassifier(n_neighbors=7),
 'Logistic':LogisticRegression(max_iter=2000),'RBF-SVM':SVC(C=1,gamma='scale'),
 'MLP':MLPClassifier(hidden_layer_sizes=(16,),solver='lbfgs',max_iter=3000,random_state=SEED),
 'SGD':SGDClassifier(loss='log_loss',max_iter=3000,tol=1e-5,random_state=SEED),
 'Forest':RandomForestClassifier(n_estimators=100,random_state=SEED),
 'Boosting':GradientBoostingClassifier(n_estimators=50,random_state=SEED),
 'Bagging':BaggingClassifier(n_estimators=30,random_state=SEED),
 'AdaBoost':AdaBoostClassifier(n_estimators=50,random_state=SEED)}
records=[]
for name,est in models.items():
    pipeline=make_pipeline(StandardScaler(),est)
    t=time.perf_counter();scores=cross_val_score(pipeline,Xw.iloc[iw],yw.iloc[iw],cv=cv,scoring='f1_macro')
    pipeline.fit(Xw.iloc[iw],yw.iloc[iw]);pred=pipeline.predict(Xw.iloc[jw])
    records.append(dict(model=name,cv_f1=scores.mean(),cv_sd=scores.std(ddof=1),
      test_f1=f1_score(yw.iloc[jw],pred,average='macro'),seconds=time.perf_counter()-t))
table(pd.DataFrame(records).sort_values('cv_f1',ascending=False),'classification_comparison')

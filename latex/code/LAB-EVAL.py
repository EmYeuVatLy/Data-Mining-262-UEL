from sklearn.metrics import brier_score_loss
from sklearn.calibration import CalibratedClassifierCV,calibration_curve
from sklearn.model_selection import learning_curve,GroupShuffleSplit
a,b=train_test_split(np.arange(len(text_train)),test_size=.25,stratify=ys.iloc[is_],random_state=7)
threshold_model=make_pipeline(TfidfVectorizer(min_df=2),LogisticRegression(max_iter=1500))
threshold_model.fit(text_train.iloc[a],ys.iloc[is_].iloc[a])
pval=threshold_model.predict_proba(text_train.iloc[b])[:,1];truth=ys.iloc[is_].iloc[b].to_numpy()
cost=[]
for threshold in np.linspace(.05,.95,19):
    pr=pval>=threshold
    cost.append([threshold,5*np.sum((truth==1)&(~pr))+np.sum((truth==0)&pr)])
table(pd.DataFrame(cost,columns=['threshold','validation_cost']),'threshold_cost')
inner=GridSearchCV(make_pipeline(StandardScaler(),LogisticRegression(max_iter=1500)),
 {'logisticregression__C':[.1,1,10]},cv=3,scoring='f1_macro')
outer=cross_val_score(inner,Xw.iloc[iw],yw.iloc[iw],cv=cv,scoring='f1_macro')
print('Nested CV',outer)
binary=(yw==0).astype(int)
cal=CalibratedClassifierCV(make_pipeline(StandardScaler(),LinearSVC()),method='sigmoid',cv=3)
cal.fit(Xw.iloc[iw],binary.iloc[iw]);pcal=cal.predict_proba(Xw.iloc[jw])[:,1]
print('Calibration Brier (wine holdout)',brier_score_loss(binary.iloc[jw],pcal))
sizes,tr,va=learning_curve(make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)),
 Xw.iloc[iw],yw.iloc[iw],cv=cv,scoring='f1_macro',train_sizes=[.5,.75,1.0],shuffle=True,random_state=SEED)
table(pd.DataFrame({'n_train':sizes,'train_f1':tr.mean(axis=1),'validation_f1':va.mean(axis=1)}),'learning_curve')
groups=np.repeat(np.arange(20),3)
ga,gb=next(GroupShuffleSplit(test_size=.2,random_state=SEED).split(np.zeros((60,1)),groups=groups))
assert set(groups[ga]).isdisjoint(groups[gb])

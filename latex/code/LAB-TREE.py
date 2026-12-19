from sklearn.tree import DecisionTreeClassifier,export_text
from sklearn.datasets import load_wine,load_iris,load_digits,make_moons,make_blobs
from sklearn.metrics import accuracy_score,balanced_accuracy_score,f1_score,confusion_matrix,roc_auc_score,average_precision_score
from sklearn.dummy import DummyClassifier
def entropy(labels):
    p=np.unique(labels,return_counts=True)[1]/len(labels)
    return -(p*np.log2(p)).sum()
labels=np.array([0,0,1,1]);left=labels[:2];right=labels[2:]
gain=entropy(labels)-.5*entropy(left)-.5*entropy(right)
assert np.isclose(gain,1)
wine=load_wine(as_frame=True);Xw=wine.data;yw=wine.target
iw,jw=train_test_split(np.arange(len(Xw)),test_size=.25,stratify=yw,random_state=SEED)
cv=StratifiedKFold(5 if MODE=='extended' else 3,shuffle=True,random_state=SEED)
tree_search=GridSearchCV(DecisionTreeClassifier(random_state=SEED),
 {'max_depth':[1,2,3,5,None],'min_samples_leaf':[1,4]},cv=cv,scoring='f1_macro')
tree_search.fit(Xw.iloc[iw],yw.iloc[iw])
print('CART best',tree_search.best_params_,'CV',tree_search.best_score_)
print(export_text(tree_search.best_estimator_,feature_names=list(Xw.columns),max_depth=3))

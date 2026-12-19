from sklearn.feature_extraction.text import TfidfVectorizer,CountVectorizer
from sklearn.metrics import precision_score,recall_score,classification_report,PrecisionRecallDisplay,ConfusionMatrixDisplay
spam=load('02 Data Manipulation/spamdata.csv',['Category','Message']).dropna(subset=['Category','Message']).copy()
spam['key']=spam.Message.str.lower().str.replace(r'\s+',' ',regex=True).str.strip()
conflicts=spam.groupby('key').Category.nunique()
spam=spam[~spam.key.isin(conflicts[conflicts>1].index)].drop_duplicates('key').reset_index(drop=True)
ys=spam.Category.eq('spam').astype(int)
is_,js=train_test_split(np.arange(len(spam)),test_size=.2,stratify=ys,random_state=SEED)
assert set(spam.key.iloc[is_]).isdisjoint(spam.key.iloc[js])
text_train=spam.key.iloc[is_];text_test=spam.key.iloc[js]
choices={'Dummy':DummyClassifier(strategy='most_frequent'),'NB':MultinomialNB(alpha=1),
 'Logistic':LogisticRegression(C=2,max_iter=1500),'LinearSVM':LinearSVC(C=1)}
spam_cv=[];fitted={}
for name,est in choices.items():
    pipe=make_pipeline(TfidfVectorizer(min_df=2,ngram_range=(1,2),sublinear_tf=True),est)
    scores=cross_val_score(pipe,text_train,ys.iloc[is_],cv=cv,scoring='f1')
    spam_cv.append({'model':name,'cv_f1':scores.mean(),'cv_sd':scores.std(ddof=1)})
    fitted[name]=pipe
cv_table=pd.DataFrame(spam_cv).sort_values('cv_f1',ascending=False)
selected=cv_table.iloc[0].model
best_spam=fitted[selected].fit(text_train,ys.iloc[is_])
pred_spam=best_spam.predict(text_test)
score_spam=best_spam.decision_function(text_test) if hasattr(best_spam,'decision_function') else best_spam.predict_proba(text_test)[:,1]
table(cv_table,'spam_cv')
spam_result=pd.DataFrame([dict(model=selected,n_train=len(is_),n_test=len(js),
 precision=precision_score(ys.iloc[js],pred_spam,zero_division=0),recall=recall_score(ys.iloc[js],pred_spam),
 f1=f1_score(ys.iloc[js],pred_spam),roc_auc=roc_auc_score(ys.iloc[js],score_spam),
 average_precision=average_precision_score(ys.iloc[js],score_spam))])
table(spam_result,'spam_test')
print(classification_report(ys.iloc[js],pred_spam,zero_division=0))
fig,axes=plt.subplots(1,2,figsize=(10,3.5))
ConfusionMatrixDisplay.from_predictions(ys.iloc[js],pred_spam,ax=axes[0])
PrecisionRecallDisplay.from_predictions(ys.iloc[js],score_spam,ax=axes[1]);figure('spam_evaluation')
errors=pd.DataFrame({'message':text_test.values,'actual':ys.iloc[js].values,'predicted':pred_spam})
table(errors[errors.actual!=errors.predicted].head(6),'spam_errors')

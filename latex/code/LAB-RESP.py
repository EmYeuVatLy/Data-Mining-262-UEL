from sklearn.inspection import permutation_importance
perm=permutation_importance(selected_reg,Xh.loc[test_h],yh.loc[test_h],n_repeats=3,
 random_state=SEED,scoring='neg_mean_absolute_error')
table(pd.DataFrame({'feature':features,'MAE_increase':perm.importances_mean,'sd':perm.importances_std}).sort_values('MAE_increase',ascending=False).head(10),'housing_importance')
# Fairness toy: mỗi nhóm có positives/negatives đã biết.
toy_truth=np.array([1,1,0,0,1,1,0,0]);toy_pred=np.array([1,0,0,0,1,1,1,0]);toy_group=np.array(list('AAAABBBB'))
fair=[]
for g in ['A','B']:
    mask=toy_group==g;t=toy_truth[mask];p=toy_pred[mask]
    fair.append([g,p.mean(),np.mean(p[t==1]),np.mean(p[t==0])])
table(pd.DataFrame(fair,columns=['group','selection_rate','TPR','FPR']),'fairness_toy')
from scipy.stats import ks_2samp
ks=ks_2samp(housing.loc[train_h,'sqft_living'],housing.loc[test_h,'sqft_living'])
print('Descriptive feature drift KS',ks.statistic,'p',ks.pvalue)
report={'utc':datetime.now(timezone.utc).isoformat(),'python':sys.version,'versions':versions,
 'commit':COMMIT,'mode':MODE,'data_mode':DATA_MODE,'elapsed_seconds':time.perf_counter()-started,
 'spam_model':selected,'known_limits':['No direct Colab runtime validation in local execution',
 'No independent source data verification','No causal or deployment guarantee']}
(OUT/'run_summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print('Hoàn tất; kết quả nằm tại',OUT)

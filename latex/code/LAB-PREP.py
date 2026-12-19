from sklearn.model_selection import train_test_split, KFold, StratifiedKFold, GridSearchCV, cross_val_score, TimeSeriesSplit
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, PolynomialFeatures, KBinsDiscretizer
from sklearn.linear_model import Ridge, LinearRegression, Lasso, ElasticNet, LogisticRegression, SGDClassifier
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
rent=load('05 Data Preprocessing/data/House_Rent_Dataset.csv')
numeric=['BHK','Size','Bathroom'];categorical=['City','Furnishing Status','Area Type']
Xr=rent[numeric+categorical];yr=rent['Rent']
ar,br=train_test_split(np.arange(len(rent)),test_size=.2,random_state=SEED)
assert not set(ar)&set(br)
prep=ColumnTransformer([
 ('number',make_pipeline(SimpleImputer(strategy='median'),StandardScaler()),numeric),
 ('category',make_pipeline(SimpleImputer(strategy='most_frequent'),OneHotEncoder(handle_unknown='ignore')),categorical)])
rent_model=make_pipeline(prep,Ridge(alpha=10))
rent_model.fit(Xr.iloc[ar],yr.iloc[ar])
print('Rent MAE',mean_absolute_error(yr.iloc[br],rent_model.predict(Xr.iloc[br])))
# Rời rạc hóa minh họa: biên chỉ học trên train.
bins=KBinsDiscretizer(n_bins=4,encode='ordinal',strategy='uniform')
bins.fit(Xr.iloc[ar][['Size']]);print('Bin edges',bins.bin_edges_)

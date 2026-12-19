from pathlib import Path
import nbformat as nbf
import json, textwrap, re
from edit_vietnamese import humanize_text

ROOT=Path(__file__).resolve().parents[1]
labs=[]
editorial_path=ROOT/'tools/lab_editorial.json'
editorial=json.loads(editorial_path.read_text(encoding='utf-8')) if editorial_path.exists() else {}
def add(id,title,explanation,code,reading):
    lab=dict(id=id,title=title,explanation=humanize_text(explanation),code=textwrap.dedent(code).strip(),reading=humanize_text(reading))
    lab.update(editorial.get(id,{}))
    labs.append(lab)

add('LAB-SETUP','Môi trường, dữ liệu và khả năng tái lập',
'''Chạy từ trên xuống trong runtime CPU. Mặc định tải bản dữ liệu công khai tại commit cố định; không cần tài khoản hoặc khóa API. Đổi `DATA_MODE` thành `zip` hoặc `drive` nếu muốn dùng dữ liệu của bạn. ZIP chỉ cần chứa các thư mục dữ liệu nguyên cấu trúc của repository. Trên Windows có thể chọn `local` và đặt biến môi trường DM_DATA_ROOT; Colab không truy cập trực tiếp ổ D:. Chế độ standard chạy toàn bộ bài, extended tăng số vòng CV và kích thước mẫu. Các ví dụ thu thập mạng trong nguồn cũ được thay bằng snapshot có sẵn để không phụ thuộc dịch vụ đang hoạt động.''',r'''
import sys, subprocess, importlib.util, os, time, json, zipfile, io, urllib.request
from pathlib import Path
from datetime import datetime, timezone
requirements = {'numpy':'numpy>=2.0,<3', 'pandas':'pandas>=2.2,<4',
 'matplotlib':'matplotlib>=3.8,<4', 'seaborn':'seaborn>=0.13,<0.14',
 'scipy':'scipy>=1.13,<2', 'sklearn':'scikit-learn>=1.6,<1.9',
 'mlxtend':'mlxtend==0.23.4', 'openpyxl':'openpyxl>=3.1,<4',
 'networkx':'networkx>=3.3,<4'}
missing=[v for k,v in requirements.items() if importlib.util.find_spec(k) is None]
from importlib.metadata import version as package_version
if importlib.util.find_spec('sklearn') is not None:
    sklearn_release=tuple(int(x) for x in package_version('scikit-learn').split('.')[:2])
    if sklearn_release<(1,6):missing.append(requirements['sklearn'])
if missing:
    subprocess.check_call([sys.executable,'-m','pip','install',*missing])
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import scipy, sklearn, mlxtend, networkx as nx
from IPython.display import display
SEED=42
rng=np.random.default_rng(SEED)
MODE=os.environ.get('DM_MODE','standard')
DATA_MODE=os.environ.get('DM_DATA_MODE','github')
COMMIT='3104f0c26666586356e4dbb5943be734c251c5c6'
OUT=Path(os.environ.get('DM_OUTPUT','outputs')).resolve()
for name in ['figures','tables']:(OUT/name).mkdir(parents=True,exist_ok=True)
started=time.perf_counter()
def safe_extract(z, destination):
    destination=Path(destination).resolve()
    for member in z.infolist():
        dest=(destination/member.filename).resolve()
        if not dest.is_relative_to(destination):
            raise ValueError('ZIP chứa đường dẫn ngoài thư mục đích')
    z.extractall(destination)
if DATA_MODE=='local':
    DATA_ROOT=Path(os.environ['DM_DATA_ROOT']).resolve()
elif DATA_MODE=='github':
    base=Path('dm_public_snapshot').resolve()
    DATA_ROOT=base/f'Data-Mining-with-Python-{COMMIT}'
    if not DATA_ROOT.exists():
        url=f'https://codeload.github.com/diwucub/Data-Mining-with-Python/zip/{COMMIT}'
        with urllib.request.urlopen(url,timeout=120) as response:
            blob=response.read()
        with zipfile.ZipFile(io.BytesIO(blob)) as archive:safe_extract(archive,base)
elif DATA_MODE=='zip':
    filename=os.environ.get('DM_DATA_ZIP')
    if filename is None:
        from google.colab import files
        uploaded=files.upload()
        if len(uploaded)!=1:raise ValueError('Chọn đúng một ZIP dữ liệu')
        filename=next(iter(uploaded))
    dest=Path('dm_uploaded_data').resolve()
    with zipfile.ZipFile(filename) as archive:safe_extract(archive,dest)
    candidates=[dest]+[p for p in dest.rglob('*') if p.is_dir() and p.name!='__MACOSX']
    matches=[p for p in candidates if (p/'02 Data Manipulation/spamdata.csv').exists()]
    if len(matches)!=1:raise ValueError('ZIP phải có đúng một gốc dữ liệu repository')
    DATA_ROOT=matches[0]
elif DATA_MODE=='drive':
    from google.colab import drive
    drive.mount('/content/drive')
    DATA_ROOT=Path('/content/drive/MyDrive/Data-Mining-with-Python')
else:raise ValueError('DATA_MODE không hợp lệ')
def load(rel,columns=None):
    path=DATA_ROOT/rel
    if not path.is_file():raise FileNotFoundError(f'Thiếu dữ liệu: {path}')
    df=pd.read_excel(path) if path.suffix=='.xlsx' else pd.read_csv(path)
    if columns is not None and not set(columns)<=set(df):raise ValueError(f'Sai schema: {rel}')
    print(rel,df.shape)
    return df
def table(df,name):
    df.to_csv(OUT/'tables'/f'{name}.csv',index=False)
    display(df.round(4))
def figure(name):
    plt.tight_layout()
    plt.savefig(OUT/'figures'/f'{name}.pdf',bbox_inches='tight')
    plt.savefig(OUT/'figures'/f'{name}.png',dpi=150,bbox_inches='tight')
    plt.show()
versions={m:__import__(m).__version__ for m in ['numpy','pandas','scipy','sklearn','matplotlib','seaborn','mlxtend','openpyxl','networkx']}
print('Nguồn',COMMIT,'mode',MODE,'data',DATA_MODE)
print(json.dumps(versions,indent=2))
''','Dữ liệu public được đóng băng theo commit, không theo nhánh main thay đổi. Chạy lại cell setup không thay thế dữ liệu người dùng. Seed giúp tái lập phép ngẫu nhiên, không bảo đảm số thực bit-for-bit trên mọi thư viện/CPU.')

add('LAB-KDD','Đơn vị quan sát, kiểm toán và câu hỏi kinh doanh',
'''Bắt đầu bằng việc hiểu một dòng biểu diễn gì. Superstore là dòng hàng bán, không phải một khách hàng hoặc một đơn duy nhất. Trước mô hình hóa, xác định lỗi dữ liệu khác với giá trị lớn hợp lệ. Lập báo cáo về độ thiếu, trùng và số giá trị khác nhau; các kiểm tra này không chứng minh tính đúng của nguồn gốc dữ liệu.''',r'''
sales=load('02 Data Manipulation/superstore.csv',['Order ID','Sales','Customer ID'])
audit=pd.DataFrame({'column':sales.columns,'dtype':sales.dtypes.astype(str).values,
 'missing':sales.isna().sum().values,'unique':sales.nunique().values})
table(audit,'sales_audit')
assert sales['Row ID'].is_unique
print('Dòng hàng',len(sales),'đơn',sales['Order ID'].nunique(),
      'khách',sales['Customer ID'].nunique())
print('Nguồn thu thập ban đầu chưa được xác minh độc lập; dùng để học phương pháp.')
''','Câu hỏi “doanh thu theo vùng” là tổng hợp mô tả. Câu hỏi “những mặt hàng nào thường xuất hiện chung đơn?” dẫn đến luật kết hợp; “đơn nào lệch hành vi?” dẫn đến phát hiện bất thường. Không suy ra hiệu quả marketing từ quan hệ quan sát.')

add('LAB-MATH','Xác suất Bayes, gradient và thống kê tính tay',
'''Tính xác suất hậu nghiệm với một ví dụ giả định, kiểm tra gradient bằng sai phân trung tâm, rồi giải hồi quy bằng gradient descent và nghiệm least squares. Hàm mất mát dùng trung bình bình phương chia 2 nên gradient không có hệ số 2. Ví dụ số nhỏ nhằm thấy từng cập nhật, không phải dữ liệu khảo sát.''',r'''
prior=.01; sensitivity=.9; false_positive=.05
posterior=prior*sensitivity/(prior*sensitivity+(1-prior)*false_positive)
assert np.isclose(posterior, .009/.0585)
x=np.array([1.,2.,3.]); y=np.array([2.,4.,6.])
X=np.c_[np.ones(len(x)),x]; w=np.zeros(2)
def loss(w):return np.mean((X@w-y)**2)/2
def grad(w):return X.T@(X@w-y)/len(y)
eps=1e-6
numeric=np.array([(loss(w+np.eye(2)[j]*eps)-loss(w-np.eye(2)[j]*eps))/(2*eps) for j in range(2)])
assert np.allclose(grad(w),numeric,atol=1e-7)
trace=[]
for t in range(3000):
    if t<4:trace.append([t,*w,loss(w)])
    w-=.1*grad(w)
table(pd.DataFrame(trace,columns=['iteration','intercept','slope','loss']),'gradient_trace')
assert np.allclose(X@w,y,atol=1e-5)
print('Bayes posterior',posterior,'GD',w,'lstsq',np.linalg.lstsq(X,y,rcond=None)[0])
''','Hậu nghiệm khoảng 15.38% dù độ nhạy 90%: tỷ lệ nền thấp và dương tính giả làm thay đổi kết luận. Gradient analytic khớp sai phân là kiểm tra cơ chế đạo hàm, không chứng minh tối ưu toàn cục cho mọi mạng nơ-ron.')

add('LAB-PYTHON','NumPy, pandas, SciPy và biểu đồ',
'''Tập trung vào shape, trục và indexing thay vì học thuộc hàm. Broadcasting trừ vector trung bình khỏi từng dòng; `copy` tách bộ nhớ. pandas căn chỉnh theo nhãn, khác phép tính thuần vị trí trong NumPy. Dùng dữ liệu lương để tập groupby; đơn vị tiền trong cột salary_in_usd không được nhầm với salary theo tiền tệ gốc.''',r'''
from scipy.spatial.distance import pdist, squareform
from scipy import stats
A=np.arange(12.,dtype=float).reshape(4,3)
centered=A-A.mean(axis=0,keepdims=True)
assert np.allclose(centered.mean(axis=0),0)
copy=A[:2].copy();copy[0,0]=-100
assert A[0,0]==0
salaries=load('02 Data Manipulation/ds_salaries.csv')
g=salaries.groupby('experience_level')['salary_in_usd'].agg(['count','mean','median'])
table(g.reset_index(),'salary_groups')
v=np.array([1.,2.,3.,8.]);print('mean',v.mean(),'median',np.median(v),
 'sample variance',v.var(ddof=1),'IQR',stats.iqr(v))
points=np.array([[0,1],[1,1],[2,0.]])
print('Euclidean',squareform(pdist(points)))
fig,ax=plt.subplots(1,2,figsize=(10,3))
sns.histplot(salaries['salary_in_usd'],bins=30,ax=ax[0]);ax[0].set_title('Salary distribution (USD)')
sns.boxplot(data=salaries,x='experience_level',y='salary_in_usd',ax=ax[1])
figure('salary_eda')
''','Trung bình nhạy với đuôi phải; trung vị không phải dự báo trung bình. Boxplot biểu thị ngưỡng hình học, không kết luận quan sát nằm ngoài râu là sai. Bài tập: đổi `axis=0` sang `axis=1`, dự đoán shape rồi kiểm tra.')

add('LAB-DIST','Thang đo, khoảng cách hỗn hợp và nghịch lý Simpson',
'''Ví dụ Simpson dưới đây được tạo để kiểm chứng đại số, không phải số liệu y khoa thực. Đo khoảng cách nhị phân phải quyết định đồng vắng mặt có mang thông tin không; Jaccard bỏ các cặp 0-0. Gower kết hợp khoảng cách số đã chia range và khác biệt biến phân loại với trọng số trên các thuộc tính quan sát được.''',r'''
sim=pd.DataFrame([['A','easy',81,87],['A','hard',192,263],
 ['B','easy',234,270],['B','hard',55,80]],columns=['treatment','group','success','n'])
sim['rate']=sim.success/sim.n
table(sim,'simpson_strata')
agg=sim.groupby('treatment')[['success','n']].sum();agg['rate']=agg.success/agg.n
table(agg.reset_index(),'simpson_aggregate')
u=np.array([1,0,1,0]);v=np.array([1,1,0,0])
print('Jaccard',np.logical_and(u,v).sum()/np.logical_or(u,v).sum())
# Hai thuộc tính: tuổi range=40, vùng; A=(20,N), B=(40,S).
gower=(abs(20-40)/40+1)/2
assert np.isclose(gower,.75)
print('Gower',gower)
''','A tốt hơn B ở từng nhóm nhưng kém hơn khi gộp do trọng số nhóm khác nhau. Không tùy chọn phép gộp để tạo kết luận mong muốn. Khi mọi thuộc tính thiếu hoặc vector bằng 0, khoảng cách/cosine cần quy ước riêng và kiểm tra.')

add('LAB-PREP','Tiền xử lý dữ liệu bảng và kiểm soát fit/transform',
'''Dữ liệu thuê nhà có số, phân loại và văn bản bán cấu trúc. Đặt tiền xử lý trong pipeline để học median, vocabulary và scale chỉ trên phần train của từng fold. Cell này minh họa quy trình; nghiên cứu tình huống hồi quy đầy đủ dùng giá nhà có ngày giao dịch ở bài sau.''',r'''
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
''','Đây là holdout ngẫu nhiên cho cùng phân phối dữ liệu, không phải bằng chứng dự báo thị trường tương lai. `handle_unknown=ignore` tránh crash do mức mới nhưng không bảo đảm dự báo đúng. Tiền thuê có đuôi dài; nên so sánh target log và kiểm tra lỗi theo nhóm.')

add('LAB-OLAP','Kho dữ liệu, mô hình sao và SQL',
'''Định nghĩa grain là một dòng hàng giao dịch. Khóa dimension lấy từ những tổ hợp thuộc tính thực sự duy nhất; cùng Product ID trong snapshot có thể gắn tên/nhãn khác nhau nên không giả định nó là khóa duy nhất của bảng sản phẩm. Sau khi nối phải bảo toàn số dòng và tổng Sales. SQLite tạo ví dụ ETL/OLAP tự chứa, không yêu cầu server.''',r'''
import sqlite3
work=sales.copy()
work['Order Date']=pd.to_datetime(work['Order Date'],format='%m/%d/%y')
work['year']=work['Order Date'].dt.year
product_cols=['Product ID','Category','Sub-Category','Product Name']
dim_product=work[product_cols].drop_duplicates().reset_index(drop=True)
dim_product['product_key']=np.arange(len(dim_product))
fact=work.merge(dim_product,on=product_cols,how='left',validate='many_to_one')
assert len(fact)==len(work) and np.isclose(fact.Sales.sum(),work.Sales.sum())
con=sqlite3.connect(':memory:')
dim_product.rename(columns={'Sub-Category':'subcategory'}).to_sql('dim_product',con,index=False)
fact[['Row ID','Order ID','Customer ID','product_key','year','Region','Sales','Profit']].rename(
 columns={'Row ID':'row_id','Order ID':'order_id','Customer ID':'customer_id'}).to_sql('fact_sales',con,index=False)
olap=pd.read_sql_query("""SELECT f.year,f.Region,p.Category,
 SUM(f.Sales) AS sales, SUM(f.Profit) AS profit
 FROM fact_sales f JOIN dim_product p ON f.product_key=p.product_key
 GROUP BY f.year,f.Region,p.Category ORDER BY f.year,f.Region,p.Category""",con)
assert np.isclose(olap.sales.sum(),work.Sales.sum())
table(olap.head(12),'olap_example')
table(work.groupby(['Region','Category']).Sales.sum().unstack().reset_index(),'sales_pivot')
print('Warehouse total',olap.sales.sum(),'rows',len(fact))
''','SUM(Sales) là measure cộng được theo dòng hàng. Tỷ suất lợi nhuận phải tính tổng Profit/tổng Sales, không lấy trung bình tỷ suất từng dòng. Đếm khách distinct là measure không cộng được qua các vùng nếu một khách mua nhiều vùng.')

add('LAB-AOI','Đặc trưng hóa, phân biệt lớp và cube nhỏ',
'''Thay các giá trị chi tiết bằng cấp khái niệm rộng hơn rồi nhóm có trọng số. Đây là minh họa attribute-oriented induction, không phải một hệ quy nạp đầy đủ tự học concept hierarchy. Cube đầy đủ của d chiều có 2^d tập chiều, kể cả apex; chỉ dùng d=3 để thấy chi phí tăng theo chiều.''',r'''
from itertools import combinations
profile=work.groupby(['Segment','Region']).agg(n=('Row ID','size'),sales=('Sales','sum'),profit=('Profit','sum')).reset_index()
profile['within_segment_share']=profile.n/profile.groupby('Segment').n.transform('sum')
table(profile,'class_characterization')
cube={}
dims=['year','Region','Category']
for k in range(len(dims)+1):
    for subset in combinations(dims,k):
        cube[subset]=work.groupby(list(subset)).Sales.sum() if subset else work.Sales.sum()
assert len(cube)==8
for key,value in cube.items():assert np.isclose(np.asarray(value).sum(),work.Sales.sum())
print('Cuboids',[(k,np.size(v)) for k,v in cube.items()])
''','So sánh tỷ trọng theo Segment cần mẫu số trong từng Segment, không dùng tổng toàn bảng một cách vô thức. Một nhóm doanh thu cao có thể đơn giản có nhiều dòng hàng hơn. Đổi số lượng sang doanh thu là đổi câu hỏi, không phải chỉ đổi cách trình bày.')

add('LAB-APR','Apriori tự cài, closed/maximal và luật',
'''Mỗi giao dịch là một tập, vì mua hai lần cùng mặt hàng không làm tăng support nhị phân trong một giỏ. Với 5 giỏ giả định, minsup=0.4 nghĩa là ít nhất 2 giỏ. Apriori tạo ứng viên từ các tập phổ biến bậc trước và loại ứng viên có tập con không phổ biến.''',r'''
from collections import Counter, defaultdict, deque
from math import ceil
toy=[set('ABC'),set('AB'),set('AC'),set('BC'),set('ABC')]
def apriori_small(transactions,min_count):
    items=sorted(set().union(*transactions))
    level={frozenset([i]):sum(i in t for t in transactions) for i in items}
    level={s:c for s,c in level.items() if c>=min_count}
    result={};trace=[];k=1
    while level:
        result.update(level);trace.append((k,len(level)));k+=1
        prev=set(level)
        candidates={a|b for a in prev for b in prev if len(a|b)==k}
        candidates={s for s in candidates if all(frozenset(x) in prev for x in combinations(s,k-1))}
        level={s:sum(s<=t for t in transactions) for s in candidates}
        level={s:c for s,c in level.items() if c>=min_count}
    return result,trace
freq,trace=apriori_small(toy,2)
assert freq[frozenset('AB')]==3 and freq[frozenset('ABC')]==2
closed=[s for s,c in freq.items() if not any(s<t and c==v for t,v in freq.items())]
maximal=[s for s in freq if not any(s<t for t in freq)]
print('Frequent',freq,'levels',trace,'closed',closed,'maximal',maximal)
support=3/5;confidence=(3/5)/(4/5);lift=confidence/(4/5)
assert np.isclose(lift,.9375)
print('A -> B:',support,confidence,lift)
''','A→B có confidence 0.75 nhưng lift 0.9375: B vốn xuất hiện 80% nên luật không biểu thị liên hệ dương. Maximal chỉ giữ ABC; closed giữ thêm tập có support khác, nhờ vậy có thể phục hồi support của các tập phổ biến từ closed patterns.')

add('LAB-FP','FP-tree và FP-growth giáo dục có kiểm chứng',
'''Cài cây tiền tố với số đếm có trọng số, khai phá conditional pattern base rồi đệ quy. Bản này gom node theo item thay cho chuỗi header-link để dễ đọc; nguyên lý nén đường chung và conditional tree vẫn giữ. Thử cả các mức support trước khi đối chiếu mlxtend.''',r'''
class FPNode:
    def __init__(self,item=None,parent=None):
        self.item=item;self.parent=parent;self.count=0;self.children={}
def make_tree(weighted,min_count):
    counts=Counter()
    for transaction,weight in weighted:
        for item in set(transaction):counts[item]+=weight
    counts={i:c for i,c in counts.items() if c>=min_count}
    root=FPNode();header=defaultdict(list)
    for transaction,weight in weighted:
        ordered=sorted((i for i in set(transaction) if i in counts),key=lambda i:(-counts[i],str(i)))
        node=root
        for item in ordered:
            if item not in node.children:
                child=FPNode(item,node);node.children[item]=child;header[item].append(child)
            node=node.children[item];node.count+=weight
    return root,header,counts
def fpgrowth_small(transactions,min_count):
    found={}
    def mine(weighted,suffix):
        root,header,counts=make_tree(weighted,min_count)
        for item in sorted(counts,key=lambda i:(counts[i],str(i))):
            pattern=suffix|frozenset([item]);found[pattern]=counts[item]
            base=[]
            for node in header[item]:
                prefix=[];parent=node.parent
                while parent.item is not None:
                    prefix.append(parent.item);parent=parent.parent
                if prefix:base.append((prefix,node.count))
            if base:mine(base,pattern)
    mine([(list(t),1) for t in transactions],frozenset())
    return found
for minimum in [1,2,3,4,5]:
    assert fpgrowth_small(toy,minimum)==apriori_small(toy,minimum)[0]
print('FP-growth: tất cả tập và số đếm khớp Apriori ở 5 ngưỡng.')
''','Đệ quy đi qua các item support tăng dần. Số đếm của một prefix trong conditional base là count của node item cuối, không phải count của toàn bộ tổ tiên. Sai trọng số làm ra các support giả dù cây trông đúng.')

add('LAB-BASKET','Nghiên cứu giỏ hàng thực: Apriori và FP-growth',
'''Bakery snapshot có TransactionId và chuỗi mục trong cột Transaction. Cần parse danh sách trong từng ô sau khi pandas đã parse CSV. Đối chiếu hai thuật toán trên toàn bộ giỏ; so sánh thời gian chỉ là minh họa trên snapshot nhỏ, không phải benchmark tổng quát.''',r'''
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori,fpgrowth,association_rules
bakery=load('09 Frequent Patterns/bakery_data.csv',['TransactionId','Transaction'])
assert bakery.TransactionId.is_unique
baskets=[set(x.strip() for x in str(v).split(',') if x.strip()) for v in bakery.Transaction.fillna('')]
encoder=TransactionEncoder();encoded=pd.DataFrame(encoder.fit_transform(baskets),columns=encoder.columns_)
times={};results={}
for name,func in [('Apriori',apriori),('FP-growth',fpgrowth)]:
    t=time.perf_counter();results[name]=func(encoded,min_support=.04,use_colnames=True)
    times[name]=time.perf_counter()-t
maps=[dict(zip(v.itemsets,v.support)) for v in results.values()]
assert maps[0].keys()==maps[1].keys()
assert all(np.isclose(maps[0][k],maps[1][k]) for k in maps[0])
rules=association_rules(results['FP-growth'],metric='confidence',min_threshold=.2,num_itemsets=len(encoded))
rules=rules.sort_values(['lift','support'],ascending=False)
readable=rules[['antecedents','consequents','support','confidence','lift','leverage']].copy()
for c in ['antecedents','consequents']:readable[c]=readable[c].map(lambda x:', '.join(sorted(x)))
table(readable.head(15),'basket_rules')
table(pd.DataFrame([{'algorithm':k,'seconds':v,'patterns':len(results[k])} for k,v in times.items()]),'basket_runtime')
if len(rules):
    rule=rules.iloc[0];A=rule.antecedents;B=rule.consequents
    nAB=sum((A|B)<=t for t in baskets);nA=sum(A<=t for t in baskets)
    assert np.isclose(nAB/len(baskets),rule.support) and np.isclose(nAB/nA,rule.confidence)
print('Các luật là liên hệ mô tả; đề xuất combo cần kiểm nghiệm riêng.')
''','Support thấp có thể tạo lift cao từ vài giỏ. Không xếp hạng duy nhất bằng lift; xem số đếm, độ ổn định theo thời gian và khả năng hành động. Dữ liệu không có lịch sử A/B nên không ước lượng được doanh thu tăng do combo.')

add('LAB-TREE','Entropy, Gini, gain và cây quyết định',
'''Ví dụ 4 nhãn [0,0,1,1] có entropy 1 bit và Gini 0.5. Phép chia thuần khiết giảm entropy đúng 1 bit. Gain ratio chia gain cho entropy của kích thước các nhánh; khi split information bằng 0 thì phép chia không có ý nghĩa.''',r'''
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
''','scikit-learn DecisionTreeClassifier dùng cây chia nhị phân thuộc họ CART; chọn criterion entropy không biến nó thành C4.5. Code in rule bằng export_text giải thích mô hình đã fit; không tạo thêm một phương pháp học luật độc lập.')

add('LAB-BAYES','Naive Bayes tự tính và suy luận mạng Bayes',
'''Naive Bayes giả định các đặc trưng độc lập có điều kiện theo lớp. Mạng Bayes dưới đây C→X và C→Y biểu diễn chính giả định đó; thêm phụ thuộc X→Y đòi bảng xác suất khác. Dùng smoothing Laplace để tránh một tần suất 0 triệt tiêu toàn bộ posterior.''',r'''
from sklearn.naive_bayes import BernoulliNB,GaussianNB,MultinomialNB
xb=np.array([[1,1],[1,0],[0,0],[0,1],[1,1],[0,0]])
yb=np.array([1,1,0,0,1,0]);query=np.array([1,1])
priors=np.array([(yb==c).mean() for c in [0,1]])
theta=np.array([(xb[yb==c].sum(axis=0)+1)/((yb==c).sum()+2) for c in [0,1]])
joint=priors*np.prod(theta**query*(1-theta)**(1-query),axis=1)
post=joint/joint.sum()
nb=BernoulliNB(alpha=1).fit(xb,yb)
assert np.allclose(post,nb.predict_proba(query[None,:])[0])
print('P(C | X=1,Y=1)',post)
# Liệt kê chính xác joint distribution của DAG C->X,C->Y.
joint_rows=[]
for c in [0,1]:
    for a in [0,1]:
        for b in [0,1]:
            prob=priors[c]*(theta[c,0] if a else 1-theta[c,0])*(theta[c,1] if b else 1-theta[c,1])
            joint_rows.append([c,a,b,prob])
joint_frame=pd.DataFrame(joint_rows,columns=['C','X','Y','probability'])
assert np.isclose(joint_frame.probability.sum(),1)
table(joint_frame,'bayes_joint')
''','Đây là suy luận chính xác trên DAG 3 biến, không phải học cấu trúc mạng Bayesian từ dữ liệu. Khi biến phụ thuộc mạnh, NB có thể vẫn phân loại hữu ích nhưng xác suất thường cần đánh giá calibration riêng.')

add('LAB-MLP','Lan truyền ngược từ NumPy và kiểm tra đạo hàm',
'''Mạng 2-3-1 dùng tanh ở hidden, sigmoid ở output và binary cross entropy. Với sigmoid + BCE, delta output rút gọn thành (p-y)/n. Sai phân trung tâm kiểm tra từng trọng số ở điểm khởi tạo trước khi học XOR; 4 điểm XOR là dữ liệu tạo để học, không đại diện chất lượng tổng quát hóa.''',r'''
def sigmoid(z):return 1/(1+np.exp(-np.clip(z,-40,40)))
xorX=np.array([[0.,0.],[0.,1.],[1.,0.],[1.,1.]])
xory=np.array([[0.],[1.],[1.],[0.]])
nr=np.random.default_rng(11)
params=[nr.normal(0,.6,(2,3)),np.zeros((1,3)),nr.normal(0,.6,(3,1)),np.zeros((1,1))]
def forward_back(params):
    W1,b1,W2,b2=params;h=np.tanh(xorX@W1+b1);p=sigmoid(h@W2+b2)
    loss=-np.mean(xory*np.log(p+1e-12)+(1-xory)*np.log(1-p+1e-12))
    dz=(p-xory)/len(xorX);dh=(dz@W2.T)*(1-h*h)
    gradients=[xorX.T@dh,dh.sum(axis=0,keepdims=True),h.T@dz,dz.sum(axis=0,keepdims=True)]
    return loss,gradients,p
analytic=forward_back(params)[1];maxerr=0
for k,arr in enumerate(params):
    for index in np.ndindex(arr.shape):
        old=arr[index];arr[index]=old+1e-5;up=forward_back(params)[0]
        arr[index]=old-1e-5;down=forward_back(params)[0];arr[index]=old
        maxerr=max(maxerr,abs((up-down)/2e-5-analytic[k][index]))
assert maxerr<1e-7
losses=[]
for step in range(6000):
    loss,grads,prob=forward_back(params);losses.append(loss)
    params=[p-.5*g for p,g in zip(params,grads)]
prob=forward_back(params)[2]
assert np.array_equal(prob>.5,xory.astype(bool))
print('Gradient max error',maxerr,'XOR probabilities',prob.ravel())
plt.figure(figsize=(6,3));plt.plot(losses);plt.xlabel('Iteration');plt.ylabel('BCE');figure('xor_training')
''','Ngưỡng 0.5 chỉ dùng cho minh họa XOR cân bằng. Trên dữ liệu hiếm và chi phí sai khác nhau, chọn ngưỡng trên validation. Clip log để tránh log(0) không thay thế việc kiểm soát gradient và tốc độ học.')

add('LAB-CLASS','So sánh các bộ phân loại trên cùng split',
'''Wine là benchmark tích hợp của scikit-learn, bổ sung để minh họa dữ liệu bảng có nhãn tự nhiên. Tách test trước; chỉ dùng CV train để so sánh. Bảng test là đánh giá mô tả các ứng viên đã định trước; không được dùng nó để tuning rồi tuyên bố độc lập. Người học nên chọn ứng viên theo CV trước khi đọc test.''',r'''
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
''','CV SD phản ánh biến động giữa ba fold phụ thuộc, không phải sai số chuẩn tin cậy 95%. Mẫu wine nhỏ; chênh lệch vài điểm phần trăm không xác lập ưu thế chung cho tài chính hoặc marketing. Bài tập: thử không scale ở kNN/SVM và giữ nguyên split.')

add('LAB-RULE','Luật phân loại theo mẫu thường xuyên',
'''Minh họa associative classification bằng dữ liệu nhị phân nhỏ. Học các điều kiện liên hợp từ train; xếp luật theo confidence rồi support; dự đoán bằng luật đầu tiên khớp và fallback lớp phổ biến. Đây là bộ phân loại giáo dục theo nguyên lý, không phải triển khai đầy đủ CBA/CMAR/CPAR với mọi bước pruning.''',r'''
ruleX=[set('AB'),set('AB'),set('A'),set('C'),set('BC'),set('C')]
ruleY=np.array([1,1,1,0,0,0]);mined=[]
all_items=sorted(set().union(*ruleX))
for k in [1,2]:
    for subset in combinations(all_items,k):
        cond=set(subset);mask=np.array([cond<=t for t in ruleX])
        if mask.sum()<2:continue
        for label in [0,1]:
            conf=np.mean(ruleY[mask]==label)
            if conf>=.8:mined.append((conf,int(mask.sum()),cond,label))
mined.sort(key=lambda x:(-x[0],-x[1],sorted(x[2])))
def rule_predict(t):
    for conf,support,cond,label in mined:
        if cond<=set(t):return label
    return int(np.bincount(ruleY).argmax())
print('Rules',mined,'AB ->',rule_predict('AB'),'C ->',rule_predict('C'))
assert rule_predict('AB')==1 and rule_predict('C')==0
''','Độ chính xác trên chính sáu dòng huấn luyện không là ước lượng tổng quát hóa. Mô hình này minh họa conflict resolution; với dữ liệu thật cần discretization trong train, split và đánh giá toàn pipeline.')

add('LAB-SPAM','Case study 1: Phân loại spam không trùng xuyên split',
'''Câu hỏi: phân loại một tin nhắn mới thành spam/ham trong cùng kiểu dữ liệu snapshot. Loại những tin có nhãn mâu thuẫn, chuẩn hóa khoảng trắng/case để kiểm soát trùng rồi chia train/test stratified. TF-IDF được fit trong từng fold. Chọn mô hình theo CV train; test chỉ dùng sau khi đã chọn. Phân tích lỗi hiển thị văn bản công khai trong snapshot; không upload tin nhắn riêng.''',r'''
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
''','Macro-F1 và F1 lớp spam trả lời câu hỏi khác nhau; ở đây f1 là F1 lớp spam. Average precision tóm tắt PR theo công thức của thư viện, không nhất thiết bằng diện tích hình thang PR. Chưa có timestamp/người gửi nên chưa kiểm tra drift theo thời gian hoặc khả năng tổng quát sang người gửi mới.')

add('LAB-EVAL','Ngưỡng, calibration, nested CV và learning curve',
'''Chỉ chia tiếp trong train của spam để minh họa chọn ngưỡng theo chi phí giả định FN=5, FP=1. Không áp lại phép chọn này vào test để báo thêm một kết quả tối ưu. Calibration và learning curve dùng wine train; nested CV làm rõ inner loop tuning và outer loop đánh giá toàn bộ quy trình.''',r'''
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
''','Chi phí 5:1 là giả định để học, cần được xác nhận với người dùng thật. Calibration học mapping trên fold train nội bộ. Brier thấp không đồng nghĩa recall tốt ở mọi ngưỡng. Group split kiểm tra theo chủ thể, time split kiểm tra theo tương lai: hai cấu trúc này không thay thế cho nhau.')

add('LAB-REG','Case study 2: Dự báo giá nhà theo thời gian',
'''Câu hỏi: dùng các thuộc tính có ở thời điểm bán để dự báo giá giao dịch giai đoạn sau trong cùng khu vực. Giữ giao dịch cuối cùng mỗi id để một căn không đi qua hai tập; đây là thay đổi quần thể sang “giao dịch cuối mỗi căn”. Chia train/test bằng ngày duy nhất để không cùng ngày ở cả hai phía. CV train dùng TimeSeriesSplit với các khối ngày; chọn regularization bằng MAE.''',r'''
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
''','Giữ Ridge-CV là mô hình được tuning; Forest là ứng viên tham chiếu định trước, không được gọi là tối ưu nhờ test. Thiếu thời điểm công bố từng thuộc tính và quy trình thu thập độc lập; chưa chứng minh dự báo thị trường Việt Nam hoặc tác động nhân quả của diện tích lên giá.')

add('LAB-POLY','Underfitting, overfitting và regularization',
'''Dùng hàm sin có nhiễu được tạo cố định. So sánh bậc 1, 4, 12 với và không Ridge trên cùng holdout. Chuẩn hóa các cột đa thức bên trong pipeline để điều khiển độ lớn và điều kiện số. Đường cong nhiều bậc không mặc nhiên có ý nghĩa kinh tế.''',r'''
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
''','Đọc train và test đồng thời để hiểu bias-variance. Không chọn bậc bằng test trong một nghiên cứu cuối cùng; ví dụ này cố ý hiển thị test của nhiều bậc để học hiện tượng, không dùng để báo một mô hình “chiến thắng” độc lập.')

add('LAB-PCA','PCA từ trị riêng, SVD và thư viện',
'''Sau centering, ma trận covariance đối xứng có vector riêng trực giao. PCA chọn các vector tương ứng trị riêng lớn nhất, tương đương right singular vectors của dữ liệu centered. Dấu vector riêng không xác định; kiểm tra bằng trị riêng, không gian chiếu hoặc trị tuyệt đối thay vì so dấu từng phần tử.''',r'''
from sklearn.decomposition import PCA,TruncatedSVD
Z=StandardScaler().fit_transform(Xw)
cov=Z.T@Z/(len(Z)-1)
values,vectors=np.linalg.eigh(cov);order=np.argsort(values)[::-1]
values=values[order];vectors=vectors[:,order]
pca=PCA(n_components=2).fit(Z);projected=pca.transform(Z)
assert np.allclose(values[:2],pca.explained_variance_)
assert np.allclose(abs(vectors[:,:2].T@pca.components_.T),np.eye(2),atol=1e-7)
U,S,Vt=np.linalg.svd(Z,full_matrices=False)
assert np.allclose(S**2/(len(Z)-1),values)
print('Explained ratios',pca.explained_variance_ratio_,'reconstruction MSE',np.mean((Z-pca.inverse_transform(projected))**2))
plt.figure(figsize=(6,4));plt.scatter(projected[:,0],projected[:,1],c=yw,cmap='viridis',s=16)
plt.xlabel('PC1');plt.ylabel('PC2');figure('wine_pca')
''','PCA ở đây mô tả toàn bộ wine nên không có phát biểu đánh giá test. Khi dùng PCA trước phân loại phải đưa cả scaler/PCA vào pipeline trong CV. Scale thay đổi câu hỏi tối ưu: phương sai của USD không thể so trực tiếp với phần trăm.')

add('LAB-KMEANS','k-means từ đầu, vết lặp và so sánh thư viện',
'''Gán điểm về tâm gần nhất rồi thay tâm bằng trung bình cụm. Bản giáo dục khởi tạo tâm từ các chỉ số cho trước và giữ tâm cũ nếu cụm rỗng; thư viện có quy tắc xử lý cụm rỗng khác. Đối chiếu trên dữ liệu nhỏ không rỗng để kiểm tra nghiệm và SSE.''',r'''
from sklearn.cluster import KMeans,DBSCAN,AgglomerativeClustering,OPTICS,Birch,SpectralClustering
from sklearn.metrics import adjusted_rand_score,silhouette_score,davies_bouldin_score,calinski_harabasz_score
def kmeans_small(X,centers,max_iter=100):
    centers=np.array(centers,dtype=float).copy();history=[]
    for step in range(max_iter):
        labels=((X[:,None,:]-centers[None,:,:])**2).sum(axis=2).argmin(axis=1)
        new=np.array([X[labels==j].mean(axis=0) if np.any(labels==j) else centers[j] for j in range(len(centers))])
        sse=((X-new[labels])**2).sum();history.append([step,sse,*new.ravel()])
        if np.allclose(new,centers):centers=new;break
        centers=new
    labels=((X[:,None,:]-centers[None,:,:])**2).sum(axis=2).argmin(axis=1)
    return centers,labels,history
tiny=np.array([[0.,0.],[0,2],[2,0],[8,8],[8,10],[10,8]])
initial=tiny[[0,3]]
centers,labels,history=kmeans_small(tiny,initial)
km=KMeans(n_clusters=2,init=initial,n_init=1,random_state=SEED).fit(tiny)
assert adjusted_rand_score(labels,km.labels_)==1
assert np.isclose(((tiny-centers[labels])**2).sum(),km.inertia_)
assert np.all(np.diff(np.array(history)[:,1])<=1e-8)
table(pd.DataFrame(history,columns=['iteration','SSE','c1x','c1y','c2x','c2y']),'kmeans_trace')
''','Tâm cuối là (2/3,2/3) và (26/3,26/3), SSE=32/3. Nhãn 0/1 có thể đổi chỗ. SSE giảm không bảo đảm nghiệm toàn cục; nhiều lần khởi tạo giảm rủi ro local optimum. k-means++ chọn tâm theo khoảng cách bình phương, không phải luôn chọn điểm xa nhất.')

add('LAB-MEDOID','PAM swap và phân cụm khách hàng',
'''PAM giữ medoid là điểm quan sát thật và tối ưu tổng khoảng cách, khác SSE của k-means. Cài đầy đủ vòng xét mọi swap trên mẫu nhỏ để thấy cơ chế, không dùng nó cho hàng triệu dòng. Phân cụm khách hàng thực dùng log tần suất và tiền mua; đây là phân khúc hành vi khám phá, chưa xác nhận giá trị marketing.''',r'''
from scipy.spatial.distance import cdist
def pam_small(X,k,max_iter=100):
    D=cdist(X,X);medoids=list(range(k));cost=D[:,medoids].min(axis=1).sum();trace=[cost]
    for step in range(max_iter):
        best=(cost,medoids)
        for pos in range(k):
            for candidate in range(len(X)):
                if candidate in medoids:continue
                proposal=medoids.copy();proposal[pos]=candidate
                value=D[:,proposal].min(axis=1).sum()
                if value<best[0]-1e-10:best=(value,proposal)
        if best[0]>=cost-1e-10:break
        cost,medoids=best;trace.append(cost)
    return np.array(medoids),D[:,medoids].argmin(axis=1),trace
mi,ml,mt=pam_small(tiny,2);assert np.all(np.diff(mt)<0)
print('Medoids',tiny[mi],'distance objective',mt)
customers=work.groupby('Customer ID').agg(frequency=('Order ID','nunique'),monetary=('Sales','sum'),profit=('Profit','sum'))
customerZ=StandardScaler().fit_transform(np.log1p(customers[['frequency','monetary']]))
quality=[]
for k in [2,3,4,5,6]:
    clustering=KMeans(k,n_init=10,random_state=SEED).fit(customerZ)
    quality.append([k,clustering.inertia_,silhouette_score(customerZ,clustering.labels_),davies_bouldin_score(customerZ,clustering.labels_)])
table(pd.DataFrame(quality,columns=['k','SSE','silhouette','DB']),'customer_k')
customer_labels=KMeans(3,n_init=10,random_state=SEED).fit_predict(customerZ)
table(customers.assign(cluster=customer_labels).groupby('cluster').agg(n=('frequency','size'),frequency=('frequency','mean'),monetary=('monetary','mean'),profit=('profit','mean')).reset_index(),'customer_profiles')
''','k=3 cố định để minh họa profile, không phải “3 phân khúc tối ưu” được xác nhận. Thử seed khác và bootstrap trước quyết định nghiệp vụ. log1p phù hợp frequency/monetary dương; profit âm không đưa vào log1p một cách máy móc.')

add('LAB-DBSCAN','DBSCAN tự cài và density reachability',
'''min_samples đếm cả chính điểm. Một điểm từng là noise có thể được đổi thành border khi cụm khác mở rộng tới nó. Density-connected không đồng nghĩa mọi cặp điểm trong cụm đều có khoảng cách nhỏ hơn eps. Bản giáo dục dùng ma trận khoảng cách O(n²), không giả vờ là triển khai quy mô lớn.''',r'''
def dbscan_small(X,eps,min_samples):
    D=cdist(X,X);neighbors=[np.flatnonzero(row<=eps) for row in D]
    labels=np.full(len(X),-1);visited=np.zeros(len(X),bool);cluster=0
    for i in range(len(X)):
        if visited[i]:continue
        visited[i]=True
        if len(neighbors[i])<min_samples:continue
        labels[i]=cluster;queue=deque(neighbors[i].tolist());queued=set(queue)
        while queue:
            j=queue.popleft()
            if not visited[j]:
                visited[j]=True
                if len(neighbors[j])>=min_samples:
                    for q in neighbors[j]:
                        if q not in queued:queue.append(q);queued.add(q)
            if labels[j]==-1:labels[j]=cluster
        cluster+=1
    return labels
moon,_=make_moons(n_samples=400,noise=.06,random_state=SEED)
educ=dbscan_small(moon,.18,5);reference=DBSCAN(eps=.18,min_samples=5).fit_predict(moon)
assert adjusted_rand_score(educ,reference)==1
densityrows=[]
for eps in [.1,.18,.3]:
    lab=DBSCAN(eps=eps,min_samples=5).fit_predict(moon);mask=lab!=-1
    n=len(set(lab[mask]));sil=silhouette_score(moon[mask],lab[mask]) if 1<n<mask.sum() else np.nan
    densityrows.append([eps,n,(lab==-1).mean(),sil])
table(pd.DataFrame(densityrows,columns=['eps','clusters','noise_fraction','silhouette_without_noise']),'dbscan_sensitivity')
plt.figure(figsize=(6,4));plt.scatter(moon[:,0],moon[:,1],c=reference,cmap='tab10',s=12);figure('dbscan_moons')
''','Silhouette bỏ noise phải đi cùng tỷ lệ noise; một mô hình loại đa số điểm có thể có silhouette đẹp giả tạo. DBSCAN nhạy eps và mật độ thay đổi. OPTICS giữ thứ tự reachability để khảo sát nhiều mức mật độ, nhưng vẫn cần lựa chọn extraction.')

add('LAB-CLUSTER','Phân cấp, GMM/EM, OPTICS và ổn định',
'''So sánh các phương pháp trên customerZ, chỉ xem metric nội tại cho dữ liệu chưa nhãn. Dendrogram hiển thị một mẫu cố định để giữ khả năng đọc. GMM tối đa log-likelihood dưới giả định hỗn hợp Gaussian; BIC chọn số thành phần dựa trên chính mô hình xác suất đó, không phải chân lý về số phân khúc.''',r'''
from sklearn.mixture import GaussianMixture
from scipy.cluster.hierarchy import linkage,dendrogram
cluster_models={'Ward':AgglomerativeClustering(n_clusters=3,linkage='ward'),
 'BIRCH':Birch(n_clusters=3),'OPTICS':OPTICS(min_samples=20,min_cluster_size=.08),
 'GMM':GaussianMixture(n_components=3,n_init=3,random_state=SEED)}
clusterrows=[]
for name,model in cluster_models.items():
    lab=model.fit_predict(customerZ);mask=lab!=-1;n=len(set(lab[mask]))
    sil=silhouette_score(customerZ[mask],lab[mask]) if 1<n<mask.sum() else np.nan
    clusterrows.append([name,n,(lab==-1).mean(),sil])
table(pd.DataFrame(clusterrows,columns=['model','clusters','noise_fraction','silhouette']),'clustering_comparison')
gmmrows=[]
for k in [1,2,3,4,5]:
    gm=GaussianMixture(k,n_init=3,random_state=SEED).fit(customerZ)
    gmmrows.append([k,gm.bic(customerZ),gm.aic(customerZ),gm.converged_])
table(pd.DataFrame(gmmrows,columns=['k','BIC','AIC','converged']),'gmm_selection')
sample=rng.choice(len(customerZ),60,replace=False)
plt.figure(figsize=(10,3));dendrogram(linkage(customerZ[sample],method='ward'),no_labels=True);figure('customer_dendrogram')
stability=[]
for seed in range(5):
    trial=KMeans(3,n_init=1,random_state=seed).fit_predict(customerZ)
    stability.append([seed,adjusted_rand_score(customer_labels,trial)])
table(pd.DataFrame(stability,columns=['seed','ARI_vs_reference']),'cluster_stability')
''','Ward tối thiểu tăng SSE và yêu cầu hình học Euclidean; không áp Ward cho khoảng cách tùy ý. ARI ở đây so hai cách phân cụm cùng dữ liệu, không phải accuracy có ground truth. Bootstrap stability là thí nghiệm khác seed stability.')

add('LAB-GRID','Lưới, subspace và ràng buộc',
'''Minh họa chọn ô dày đặc trên lưới 2D và nối các ô kề cạnh. Đây là density-grid giáo dục, không được gọi là STING hoặc CLIQUE đầy đủ. CLIQUE thật tìm đơn vị dày trong các subspace bằng tính phản đơn điệu theo chiều; STING dùng thống kê phân cấp của ô. Tiếp theo minh họa must-link bằng gộp component rồi gán cụm trong điều kiện không có cannot-link xung đột.''',r'''
def dense_grid(X,width=.3,min_count=5):
    cells=np.floor(X/width).astype(int)
    counts=Counter(map(tuple,cells));dense={c for c,n in counts.items() if n>=min_count}
    mapping={};group=0
    for cell in sorted(dense):
        if cell in mapping:continue
        stack=[cell];mapping[cell]=group
        while stack:
            current=stack.pop()
            for axis in range(2):
                for delta in [-1,1]:
                    neighbor=list(current);neighbor[axis]+=delta;neighbor=tuple(neighbor)
                    if neighbor in dense and neighbor not in mapping:
                        mapping[neighbor]=group;stack.append(neighbor)
        group+=1
    return np.array([mapping.get(tuple(c),-1) for c in cells])
gridlab=dense_grid(moon)
print('Dense grid clusters',len(set(gridlab)-{-1}),'noise',np.mean(gridlab==-1))
# Subspace enumeration: một thuộc tính nhiễu làm thay đổi khoảng cách.
noisy=np.c_[moon,rng.normal(0,8,(len(moon),8))]
print('Silhouette full',silhouette_score(noisy,reference),'subspace',silhouette_score(moon,reference))
# Component must-link nhỏ, thử assignment thỏa cả cannot-link bằng liệt kê.
components=[[0,1],[2],[3,4],[5]];cannot=[(0,2),(1,3)]
from itertools import product
feasible=[]
for assignment in product(range(2),repeat=len(components)):
    labels_constraint=np.empty(len(tiny),int)
    for c,label in zip(components,assignment):labels_constraint[c]=label
    if any(labels_constraint[a]==labels_constraint[b] for a,b in cannot):continue
    if len(set(labels_constraint))<2:continue
    cc=np.array([tiny[labels_constraint==k].mean(axis=0) for k in range(2)])
    cost=((tiny-cc[labels_constraint])**2).sum();feasible.append((cost,labels_constraint.copy()))
assert feasible
constrained=min(feasible,key=lambda x:x[0]);print('Constraint optimum (tiny enumeration)',constrained)
''','Liệt kê chính xác chỉ khả thi cho ít component vì k^m cách gán. Must-link bắc cầu; cannot-link mâu thuẫn với closure must-link làm bài toán vô nghiệm. Không đơn giản “sửa nhãn sau k-means” rồi coi vẫn tối ưu mục tiêu cũ.')

add('LAB-OUTLIER','Ngoại lệ một chiều và nhiều chiều',
'''Tệp Nov2Temp có high/low, không có timestamp hay nhãn lỗi: chỉ mô tả các điểm khác thường. So sánh IQR, LOF, Isolation Forest, One-Class SVM và DBSCAN trên cùng dữ liệu scale. contamination là giả định về ngưỡng, không là tỷ lệ gian lận đã biết.''',r'''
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
''','Không biết đơn vị nhiệt độ chính thức từ CSV thì giữ “source units”, không tự đặt °C. Nu không đồng nhất chính xác với tỷ lệ prediction outlier. LOF mặc định phù hợp phát hiện ngoại lệ trong mẫu, chế độ novelty=True có quy tắc dùng trên điểm mới khác.')

add('LAB-TIME','Chuỗi thời gian, rolling và dòng dữ liệu',
'''Tổng hợp doanh thu theo ngày từ snapshot bán lẻ. Giữ ngày thiếu như thiếu thay vì ngầm coi bằng 0; ví dụ reindex đầy đủ rồi dùng các hàng có lag quan sát được. Rolling phải shift để feature ở ngày t không dùng doanh thu ngày t. Minh họa dự báo từng bước dùng doanh thu quá khứ thực đã biết; không phải dự báo nhiều ngày liên tiếp chưa có quan sát.''',r'''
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
''','Nếu dự báo cả tháng từ một thời điểm, lag trong test không thể dùng target thực của những ngày chưa diễn ra: phải recursive hoặc direct multi-horizon. Dropna tạo quần thể ngày có đủ lịch sử, cần báo rõ, không xem là mọi ngày bán lẻ.')

add('LAB-SEQUENCE','Mẫu tuần tự và motif sinh học nhỏ',
'''Mẫu A rồi B khác tập {A,B}. Liệt kê subsequence độ dài tới 3 trên bốn chuỗi tạo để học; đếm một lần mỗi chuỗi dù xuất hiện nhiều vị trí. Ví dụ motif DNA chỉ là đếm k-mer trên chuỗi giả định, không suy ra chức năng sinh học hoặc triển khai căn chỉnh toàn bộ hệ gen.''',r'''
seqs=[list('ABAC'),list('ABC'),list('BAC'),list('AC')]
def subsequences(sequence,max_length=3):
    patterns=set()
    for k in range(1,min(max_length,len(sequence))+1):
        for idx in combinations(range(len(sequence)),k):patterns.add(tuple(sequence[i] for i in idx))
    return patterns
seqcount=Counter(p for s in seqs for p in subsequences(s))
table(pd.DataFrame([{'pattern':' -> '.join(k),'sequence_count':v,'support':v/len(seqs)} for k,v in seqcount.items() if v>=2]).sort_values(['sequence_count','pattern'],ascending=[False,True]),'sequential_patterns')
assert seqcount[('A','B')]==2 and seqcount[('B','A')]==2
dna='ACGTACGTACGTTTACG';k=3
kmers=Counter(dna[i:i+k] for i in range(len(dna)-k+1))
print('Synthetic DNA k-mers',kmers.most_common(4))
''','Brute force subsequences có thể tăng theo 2^L, chỉ dùng cho chuỗi ngắn. PrefixSpan giảm việc sinh ứng viên bằng cơ sở dữ liệu chiếu theo prefix; cần xử lý itemset trong một thời điểm và gap constraint nếu bài toán có chúng.')

add('LAB-GRAPH','Đồ thị, không gian, ảnh và gợi ý',
'''Đồ thị đồng xuất hiện từ giỏ hàng khác đồ thị quan hệ xã hội; cạnh là số giỏ chứa cả hai mặt hàng, không phải ảnh hưởng nhân quả. Thêm một ví dụ graph cộng đồng giả định, phân cụm vị trí nhà theo tọa độ cầu, PCA ảnh digits và gợi ý item-item để minh họa các biểu diễn dữ liệu ngoài bảng thông thường.''',r'''
G=nx.Graph()
for basket in baskets:
    G.add_nodes_from(basket)
    for a,b in combinations(sorted(basket),2):
        if G.has_edge(a,b):G[a][b]['weight']+=1
        else:G.add_edge(a,b,weight=1)
central=pd.DataFrame({'item':list(G.nodes),'weighted_degree':[G.degree(v,weight='weight') for v in G]})
table(central.sort_values('weighted_degree',ascending=False).head(10),'item_graph')
communities=list(nx.community.greedy_modularity_communities(G,weight='weight'))
print('Graph nodes/edges/communities',G.number_of_nodes(),G.number_of_edges(),len(communities))
# Khoảng cách haversine: eps tính radian, ví dụ bán kính 1km.
coords=np.radians(housing[['lat','long']].iloc[:1500].to_numpy())
spatial=DBSCAN(eps=1/6371,min_samples=8,metric='haversine',algorithm='ball_tree').fit_predict(coords)
print('Spatial clusters',len(set(spatial)-{-1}),'noise',np.mean(spatial==-1))
digits=load_digits();digitpca=PCA(16,random_state=SEED).fit(digits.data)
recon=digitpca.inverse_transform(digitpca.transform(digits.data[:6]))
fig,axes=plt.subplots(2,6,figsize=(9,3))
for j in range(6):
    axes[0,j].imshow(digits.images[j],cmap='gray');axes[0,j].axis('off')
    axes[1,j].imshow(recon[j].reshape(8,8),cmap='gray');axes[1,j].axis('off')
figure('digits_reconstruction')
coocc=encoded.astype(int).T@encoded.astype(int)
np.fill_diagonal(coocc.values,0)
item=encoded.columns[0]
print('Co-occurrence suggestions for',item,coocc[item].nlargest(5))
''','Weighted degree thiên về mặt hàng phổ biến. Gợi ý đồng xuất hiện chưa được đánh giá theo người dùng/thời gian nên chỉ là minh họa. Haversine dùng latitude/longitude theo radian, khác khoảng cách Euclidean trên độ. Ảnh tái tạo tốt theo MSE chưa đồng nghĩa giữ đúng ngữ nghĩa.')

add('LAB-RESP','Giải thích, fairness, drift và lưu kết quả',
'''Permutation importance đo giảm chất lượng khi xáo một cột trên tập đánh giá; các cột tương quan chia sẻ tín hiệu nên importance không phải tác động nhân quả. Fairness minh họa theo nhóm trong dữ liệu giả định; không gán thuộc tính nhạy cảm thật cho benchmark wine. Drift được mô tả bằng sự khác phân phối, không đồng nhất với mô hình đã hỏng.''',r'''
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
''','KS p-value phụ thuộc kích thước mẫu và giả định; giá trị nhỏ không cho biết tác động nghiệp vụ lớn. Kiểm tra nhiều cột cần quan tâm multiple testing. Không lưu mô hình nhận dữ liệu riêng hoặc triển khai tự động chỉ từ kết quả notebook học tập. Có thể nén thư mục outputs và dùng google.colab.files.download để tải về.')

add('LAB-ADVANCED','Iceberg cube, Eclat, EM, fuzzy và semi-supervised',
'''Các ví dụ bổ sung dùng dữ liệu nhỏ nhằm đi từ phương trình tới phép tính: BUC-style recursive iceberg count có cả nhánh ALL, Eclat vertical intersections, một bước EM 1D, fuzzy c-means và self-training. Đây là bản giáo dục, không nhận hiệu năng hay mọi tối ưu của triển khai nghiên cứu gốc. Dữ liệu wine có nhãn ẩn được dùng để mô phỏng tình huống bán giám sát, không phải một bộ dữ liệu kinh doanh thật chưa nhãn.''',r'''
# Iceberg: duyệt các lựa chọn ALL/giá trị của từng chiều.
def iceberg_small(frame,dims,min_count):
    result={}
    def visit(part,level,key):
        if len(part)<min_count:return
        if level==len(dims):result[tuple(key)]=len(part);return
        visit(part,level+1,key+['ALL'])
        for value,sub in part.groupby(dims[level],dropna=False):
            visit(sub,level+1,key+[str(value)])
    visit(frame,0,[]);return result
cube_toy=pd.DataFrame({'region':['N','N','S'],'product':['A','A','B']})
ice=iceberg_small(cube_toy,['region','product'],2)
assert ice=={('ALL','ALL'):3,('ALL','A'):2,('N','ALL'):2,('N','A'):2}
print('Iceberg',ice)
def eclat_small(transactions,minimum):
    vertical={i:{j for j,t in enumerate(transactions) if i in t} for i in sorted(set().union(*transactions))}
    found={}
    def dfs(prefix,extensions):
        for pos,(item,tids) in enumerate(extensions):
            if len(tids)<minimum:continue
            pattern=prefix|{item};found[frozenset(pattern)]=len(tids)
            dfs(pattern,[(q,tids&qt) for q,qt in extensions[pos+1:] if len(tids&qt)>=minimum])
    dfs(set(),list(vertical.items()));return found
assert eclat_small(toy,2)==freq
# EM cho GMM 1D: responsibility -> N_k -> mean/variance/weight.
emx=np.array([-2.,-1.,1.,2.]);mu=np.array([-1.,1.]);var=np.ones(2);weight=np.array([.5,.5])
likelihood=weight[None,:]*np.exp(-.5*(emx[:,None]-mu)**2/var)/np.sqrt(2*np.pi*var)
responsibility=likelihood/likelihood.sum(axis=1,keepdims=True)
Nk=responsibility.sum(axis=0);newmu=(responsibility*emx[:,None]).sum(axis=0)/Nk
newvar=(responsibility*(emx[:,None]-newmu)**2).sum(axis=0)/Nk
assert np.allclose(responsibility.sum(axis=1),1)
print('EM updated',newmu,newvar,Nk/len(emx))
# Fuzzy c-means m=2; xử lý điểm trùng tâm bằng quy tắc tường minh.
cent=initial.copy();fuzzy_loss=[]
for iteration in range(30):
    distances=np.maximum(cdist(tiny,cent),1e-12)
    inv=distances**(-2);membership=inv/inv.sum(axis=1,keepdims=True)
    weights=membership**2
    cent=(weights.T@tiny)/weights.sum(axis=0)[:,None]
    fuzzy_loss.append(np.sum(weights*cdist(tiny,cent)**2))
assert np.allclose(membership.sum(axis=1),1) and np.all(np.diff(fuzzy_loss)<=1e-7)
print('Fuzzy centers',cent)
from sklearn.semi_supervised import SelfTrainingClassifier
semi_y=yw.iloc[iw].to_numpy().copy();keep=np.random.default_rng(SEED).random(len(semi_y))<.35
semi_y[~keep]=-1
semi=SelfTrainingClassifier(make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000)),threshold=.9,max_iter=10)
semi.fit(Xw.iloc[iw],semi_y)
print('Self-training illustrative wine holdout macro F1',f1_score(yw.iloc[jw],semi.predict(Xw.iloc[jw]),average='macro'))
''','Fuzzy membership là mức thuộc theo mục tiêu fuzzy, không tự là posterior GMM. Self-training có thể củng cố nhãn giả sai; confidence threshold không bảo đảm nhãn đúng. Các benchmark dùng cùng holdout để học cơ chế không tạo nhiều đánh giá độc lập; không tuning theo các kết quả này.')

add('LAB-COPULA','Copula, entropy, KL và phụ thuộc đuôi',
'''Đây là phần có trong slide phân tích dữ liệu nên không được bỏ qua. Copula tách phân phối biên khỏi cấu trúc phụ thuộc. Mô phỏng Gaussian copula bằng biến chuẩn tương quan rồi biến đổi CDF; minh họa Clayton và Gumbel bằng CDF tại một điểm và hệ số phụ thuộc đuôi. Ví dụ là mô phỏng xác suất, không dùng để đưa khuyến nghị tài chính.''',r'''
from scipy.stats import norm,multivariate_normal,rankdata,spearmanr
from scipy.special import rel_entr
P=np.array([.5,.5]);Q=np.array([.9,.1])
H=-np.sum(P*np.log2(P));CE=-np.sum(P*np.log2(Q));KL=np.sum(rel_entr(P,Q))/np.log(2)
assert np.isclose(CE-H,KL)
print('H bits',H,'cross-entropy',CE,'KL(P||Q)',KL,'reverse',np.sum(rel_entr(Q,P))/np.log(2))
z=rng.multivariate_normal([0,0],[[1,.7],[.7,1]],size=3000);u=norm.cdf(z)
simX=np.exp(z[:,0]);simY=-np.log1p(-u[:,1])
print('Spearman with ties via ranks',spearmanr([1,2,2,4],[4,1,1,3]).statistic)
def clayton(u,v,theta):
    if theta<=0:raise ValueError('Bài này dùng Clayton theta>0')
    return (u**(-theta)+v**(-theta)-1)**(-1/theta)
def gumbel(u,v,theta):
    if theta<1:raise ValueError('Gumbel theta>=1')
    return np.exp(-((-np.log(u))**theta+(-np.log(v))**theta)**(1/theta))
assert np.isclose(gumbel(.4,.6,1),.4*.6)
theta=2
print('C(.2,.3): Clayton',clayton(.2,.3,theta),'Gumbel',gumbel(.2,.3,theta))
print('Clayton lower-tail lambda',2**(-1/theta),'Gumbel upper-tail lambda',2-2**(1/theta))
plt.figure(figsize=(6,4));plt.scatter(u[:,0],u[:,1],s=3,alpha=.25)
plt.xlabel('U=F_X(X)');plt.ylabel('V=F_Y(Y)');figure('gaussian_copula')
''','Gaussian copula với |rho|<1 có phụ thuộc đuôi tiệm cận bằng 0, nhưng vẫn có đồng biến và đồng xuất hiện cực trị ở ngưỡng hữu hạn. Công thức Spearman 1-6Σd²/[n(n²-1)] chỉ dùng trực tiếp khi không có ties. KL không đối xứng và không là metric; nếu P>0 nhưng Q=0 thì KL vô hạn.')

def build():
    nb=nbf.v4.new_notebook()
    nb.metadata.update(kernelspec={'display_name':'Python 3','language':'python','name':'python3'},language_info={'name':'python','version':'3.13'},colab={'name':'Data_Mining_Master_Colab.ipynb','provenance':[]})
    toc='\n'.join(f'- [{l["id"]}: {l["title"]}](#{l["id"].lower()})' for l in labs)
    nb.cells=[nbf.v4.new_markdown_cell('# Khai phá dữ liệu: từ nguyên lý đến thực nghiệm\n\nTài liệu học tiếng Việt - BMA4002. Code tự biên soạn, sử dụng snapshot dữ liệu của Di Wu và cộng sự, CC BY-NC-SA 4.0; provenance gốc của từng dataset chưa được xác minh độc lập. Không sao chép output từ notebook nguồn.\n\n**Cách dùng:** Runtime → Run all. Mặc định tải dữ liệu GitHub; runtime CPU. Cài thư viện nếu thiếu có thể mất vài phút. Code không cần helper ngoài notebook.\n\n'+toc)]
    for lab in labs:
        nb.cells.extend([nbf.v4.new_markdown_cell(f'<a id="{lab["id"].lower()}"></a>\n## {lab["id"]}: {lab["title"]}\n\n{lab["explanation"]}'),nbf.v4.new_code_cell(lab['code'],metadata={'tags':[lab['id']]}),nbf.v4.new_markdown_cell('**Đọc kết quả và giới hạn.** '+lab['reading'])])
        (ROOT/'latex/code'/f'{lab["id"]}.py').write_text(lab['code']+'\n',encoding='utf-8')
    nbf.validate(nb);nbf.write(nb,ROOT/'colab/Data_Mining_Master_Colab.ipynb')
    (ROOT/'tools/labs.json').write_text(json.dumps(labs,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Created',len(labs),'labs',len(nb.cells),'cells')
if __name__=='__main__':build()

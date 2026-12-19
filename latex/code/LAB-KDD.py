sales=load('02 Data Manipulation/superstore.csv',['Order ID','Sales','Customer ID'])
audit=pd.DataFrame({'column':sales.columns,'dtype':sales.dtypes.astype(str).values,
 'missing':sales.isna().sum().values,'unique':sales.nunique().values})
table(audit,'sales_audit')
assert sales['Row ID'].is_unique
print('Dòng hàng',len(sales),'đơn',sales['Order ID'].nunique(),
      'khách',sales['Customer ID'].nunique())
print('Nguồn thu thập ban đầu chưa được xác minh độc lập; dùng để học phương pháp.')

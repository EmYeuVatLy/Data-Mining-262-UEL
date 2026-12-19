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

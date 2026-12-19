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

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

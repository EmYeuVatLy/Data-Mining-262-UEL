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

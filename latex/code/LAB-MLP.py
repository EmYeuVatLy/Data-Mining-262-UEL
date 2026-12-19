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

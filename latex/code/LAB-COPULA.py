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

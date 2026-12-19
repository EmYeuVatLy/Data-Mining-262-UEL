from pathlib import Path
import numpy as np,json
root=Path(__file__).resolve().parents[1]
checks=[]
def check(name,actual,expected,tol=1e-6):
    ok=bool(np.allclose(actual,expected,atol=tol,rtol=tol))
    checks.append({'example':name,'actual':np.asarray(actual).tolist(),'expected':np.asarray(expected).tolist(),'passed':ok})
    assert ok,name
check('Bayes prior 1 percent',.01*.9/(.01*.9+.99*.05),.153846153846)
check('Bayes prior 10 percent',.1*.9/(.1*.9+.9*.05),2/3)
x=np.array([1.,2.,3.,8.]);check('mean',x.mean(),3.5);check('median',np.median(x),2.5);check('sample variance',x.var(ddof=1),29/3)
X=np.c_[np.ones(3),[1,2,3]];y=np.array([2.,4.,6.]);w=-.1*(X.T@(-y)/3)
check('first GD weights',w,[.4,14/15]);check('first GD loss',np.mean((X@w-y)**2)/2,1.88148148148)
check('association lift',(.6/.8)/.8,.9375);check('association leverage',.6-.8*.8,-.04)
check('Gini 0.75/0.25',1-.75**2-.25**2,.375)
check('Entropy 0.75/0.25',-.75*np.log2(.75)-.25*np.log2(.25),.811278124459)
check('confusion F1',2*8/(2*8+2+4),8/11)
z=np.array([[1,1],[2,2],[3,3]],float);check('PCA covariance',np.cov(z.T),[[1,1],[1,1]])
check('RMSE illustration',np.sqrt((50**2+300**2)/2),215.058131676)
check('Clayton theta2 lower tail',2**(-.5),.707106781187)
check('Gumbel theta2 upper tail',2-2**.5,.585786437627)
check('Warehouse weighted mean',(100+200+900)/3,400)
check('Gower mixed illustration',(.5+1)/2,.75)
(root/'validation/math_audit.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
print('Mathematical examples checked:',len(checks))

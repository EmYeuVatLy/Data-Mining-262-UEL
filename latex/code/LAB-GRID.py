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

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

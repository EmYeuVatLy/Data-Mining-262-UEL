seqs=[list('ABAC'),list('ABC'),list('BAC'),list('AC')]
def subsequences(sequence,max_length=3):
    patterns=set()
    for k in range(1,min(max_length,len(sequence))+1):
        for idx in combinations(range(len(sequence)),k):patterns.add(tuple(sequence[i] for i in idx))
    return patterns
seqcount=Counter(p for s in seqs for p in subsequences(s))
table(pd.DataFrame([{'pattern':' -> '.join(k),'sequence_count':v,'support':v/len(seqs)} for k,v in seqcount.items() if v>=2]).sort_values(['sequence_count','pattern'],ascending=[False,True]),'sequential_patterns')
assert seqcount[('A','B')]==2 and seqcount[('B','A')]==2
dna='ACGTACGTACGTTTACG';k=3
kmers=Counter(dna[i:i+k] for i in range(len(dna)-k+1))
print('Synthetic DNA k-mers',kmers.most_common(4))

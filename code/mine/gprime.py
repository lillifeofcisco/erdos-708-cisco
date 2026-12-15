# Test "Lemma G'": every a in A with omega(a)>=3 gets a distinct site b in I that is
# divisible by a/P for some prime-power block P of a (i.e. by all blocks of a but one).
import sys, random
from networkx.algorithms.bipartite import hopcroft_karp_matching
import networkx as nx

def blocks(a):
    bl=[]; x=a; p=2
    while p*p<=x:
        if x%p==0:
            q=1
            while x%p==0: x//=p; q*=p
            bl.append(q)
        p+=1
    if x>1: bl.append(x)
    return bl

def labels(a):
    bl=blocks(a)
    return [a//P for P in bl]  # each has >=2 blocks when omega>=3

def deficiency(srcs, sites):
    G=nx.Graph(); left=[('a',a) for a in srcs]
    G.add_nodes_from(left)
    for a in srcs:
        for h in set(labels(a)):
            for b in sites:
                if b%h==0: G.add_edge(('a',a),('b',b))
    m=hopcroft_karp_matching(G, top_nodes=left)
    matched=sum(1 for u in left if u in m)
    return len(srcs)-matched

def main(Mlo, Mhi, step):
    worst=0
    for M in range(Mlo, Mhi+1, step):
        srcs=[a for a in range(2,M+1) if len(blocks(a))>=3]
        if not srcs: continue
        for c in range(0, M+1):
            sites=list(range(1-c, M-c+1))  # 0 stands for a multiple of lcm(1..M)
            d=deficiency(srcs, sites)
            if d>0:
                print("DEFICIENT M=%d c=%d n3=%d def=%d"%(M,c,len(srcs),d)); worst=max(worst,d)
    print("done", Mlo, Mhi, "worst", worst)
if __name__=="__main__": main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))

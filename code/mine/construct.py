# Build the cover described by the reduction: composite groups matched to distinct sites,
# then for each prime p pick the top-p-valuation unused sites (count = # single-prime groups of p).
import sys, random, math
from exact import factor, v, cover_min
import networkx as nx
from networkx.algorithms.bipartite import hopcroft_karp_matching
def groups_minmax(a):
    bl=[p**k for p,k in sorted(factor(a).items())]
    r=len(bl)
    if r<=1: return [bl[0]] if bl else []
    if r==2: return bl
    best=None
    for mask in range(1,1<<(r-1)):
        S=[bl[j] for j in range(r) if mask>>j&1]; T=[bl[j] for j in range(r) if not mask>>j&1]
        if not T: continue
        x=math.prod(S) if len(S)>=2 else 0; y=math.prod(T) if len(T)>=2 else 0
        key=(max(x,y),min(x,y))
        if best is None or key<best[0]: best=(key,[math.prod(S),math.prod(T)])
    return best[1]
def groups_onelabel(a):
    bl=[p**k for p,k in sorted(factor(a).items())]
    if len(bl)<=2: return bl
    P=max(bl); return [a//P, P]
def is_ppow(g): return len(factor(g))==1
def build(A, sites, rule):
    occ=[]; pp=[]
    for a in A:
        for g in rule(a):
            (pp if is_ppow(g) else occ).append(g)
    G=nx.Graph(); left=[('h',i) for i in range(len(occ))]; G.add_nodes_from(left)
    for i,h in enumerate(occ):
        for b in sites:
            if b%h==0: G.add_edge(('h',i),('b',b))
    m=hopcroft_karp_matching(G,top_nodes=left)
    if any(u not in m for u in left): return None, len(occ)
    B=set(m[u][1] for u in left)
    cnt={}
    for g in pp:
        p=list(factor(g))[0]; cnt[p]=cnt.get(p,0)+1
    for p,c in cnt.items():
        free=sorted([b for b in sites if b not in B], key=lambda b:-v(b,p))
        B|=set(free[:c])
    return B, len(occ)
random.seed(int(sys.argv[1])); fails={'minmax':0,'onelabel':0}; checked=0
for it in range(int(sys.argv[2])):
    M=random.randint(30,200); n=random.randint(2,max(2,M//3))
    pool=list(range(2,M))
    A=sorted(set(random.sample(pool,min(n-1,len(pool))))|{M}); n=len(A)
    Lm=math.lcm(*A); c=random.randint(0,M)
    x=Lm*random.choice([1,7919*104729])*random.randint(1,30)-c if random.random()<0.7 else random.randint(0,10**9)
    sites=list(range(x+1,x+M+1)); Q=math.prod(A)
    for name,rule in [('minmax',groups_minmax),('onelabel',groups_onelabel)]:
        B,t=build(A,sites,rule)
        if B is None: fails[name]+=1; continue
        assert len(B)<=2*n, (A,x,len(B))
        assert math.prod(B)%Q==0, (A,x,name)
    checked+=1
print("instances",checked,"matching failures",fails)

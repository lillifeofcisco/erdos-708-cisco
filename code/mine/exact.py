import sys, random, math
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
import networkx as nx
from networkx.algorithms.bipartite import hopcroft_karp_matching
def factor(a):
    f={}; p=2
    while p*p<=a:
        while a%p==0: f[p]=f.get(p,0)+1; a//=p
        p+=1
    if a>1: f[a]=f.get(a,0)+1
    return f
def v(b,p):
    k=0
    while b%p==0: b//=p; k+=1
    return k
def cover_min(A, sites, forced=()):
    """min |B| with forced subset included; returns size of extra part (rho) """
    e={}
    for a in A:
        for p,k in factor(a).items(): e[p]=e.get(p,0)+k
    P=sorted(e)
    D=[max(0, e[p]-sum(v(b,p) for b in forced)) for p in P]
    free=[b for b in sites if b not in set(forced)]
    if sum(D)==0: return 0
    cap=[[min(v(b,p),e[p]) for b in free] for p in P]
    Amat=np.array(cap,dtype=float)
    res=milp(np.ones(len(free)),constraints=LinearConstraint(Amat,np.array(D,float),np.inf),integrality=np.ones(len(free)),bounds=Bounds(0,1))
    assert res.status==0, res.message
    return int(round(res.fun))
def maxmatch(A, sites):
    G=nx.Graph(); left=[('a',a) for a in A]; G.add_nodes_from(left)
    for a in A:
        for b in sites:
            if b%a==0: G.add_edge(('a',a),('b',b))
    m=hopcroft_karp_matching(G,top_nodes=left)
    C=[m[u][1] for u in left if u in m]
    return C

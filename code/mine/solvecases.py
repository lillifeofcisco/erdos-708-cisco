import sys, math, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
def cd(a,b): return -(-a//b)
def lcm(a,b): return a//math.gcd(a,b)*b
def LB(M,hs):
    hs=sorted(set(hs)); s=sum(M//h for h in hs)
    for i in range(len(hs)):
        for j in range(i+1,len(hs)): s-=cd(M,lcm(hs[i],hs[j]))
    return s
def solve(line, L):
    parts=line.split(); t,M,h,K=map(int,parts[:4])
    occ=[tuple(map(int,p.split(':'))) for p in parts[4:]]
    K=len(occ); srcs=sorted(set(o[0] for o in occ)); sidx={s:i for i,s in enumerate(srcs)}
    nv=K+len(srcs)
    rows=[]; ub=[]; lb=[]
    for i in range(K):
        for j in range(i+1,K):
            if LB(M,[occ[i][1],occ[j][1]])>=t: rows.append({i:1,j:1}); ub.append(1); lb.append(-np.inf)
    for i in range(K):  # x_i <= y_s
        rows.append({i:1,K+sidx[occ[i][0]]:-1}); ub.append(0); lb.append(-np.inf)
    rows.append({K+s:1 for s in range(len(srcs))}); ub.append(L); lb.append(-np.inf)
    rows.append({i:1 for i in range(K) if occ[i][1]==h}); ub.append(np.inf); lb.append(1)
    c=np.zeros(nv); c[:K]=-1
    added=0
    while True:
        A=lil_matrix((len(rows),nv))
        for r,row in enumerate(rows):
            for k,v in row.items(): A[r,k]=v
        res=milp(c,constraints=LinearConstraint(A.tocsr(),lb,ub),integrality=np.ones(nv),bounds=Bounds(0,1))
        if res.status!=0: return t,M,h,K,-1,added  # infeasible => no family containing anchor
        sel=[i for i in range(K) if res.x[i]>0.5]
        best=len(sel)
        if best<t: return t,M,h,K,best,added
        viol=None
        for a,b,cc in itertools.combinations(sel,3):
            if LB(M,[occ[a][1],occ[b][1],occ[cc][1]])>=t: viol=(a,b,cc); break
        if viol is None: return t,M,h,K,best,added
        # add all violated triples among selected (cap) to speed up
        cnt=0
        for a,b,cc in itertools.combinations(sel,3):
            if LB(M,[occ[a][1],occ[b][1],occ[cc][1]])>=t:
                rows.append({a:1,b:1,cc:1}); ub.append(2); lb.append(-np.inf); cnt+=1
                if cnt>=400: break
        added+=cnt
L=int(sys.argv[2]); bad=0; n=0
for line in open(sys.argv[1]):
    n+=1
    t,M,h,K,best,added=solve(line,L)
    if best>=t: bad+=1; print("UNRESOLVED",t,M,h,K,best,flush=True)
print("cases",n,"unresolved",bad)

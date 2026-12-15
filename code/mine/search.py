import sys, random, math
from exact import *
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
best_ratio=0; best_mmr=0; recs=[]
def lcm(a,b): return a//math.gcd(a,b)*b
for it in range(N):
    M=random.randint(12,40)
    n=random.randint(2,(M-1)//2)
    # bias toward numbers with many prime factors
    pool=[a for a in range(2,M) if len(factor(a))>=2 or random.random()<0.3]
    if len(pool)<n-1: continue
    A=sorted(set(random.sample(pool,n-1))|{M})
    n=len(A)
    if M<=2*n: continue
    Lm=1
    for a in A: Lm=lcm(Lm,a)
    mode=random.random()
    if mode<0.6:
        c=random.randint(0,M)
        # make L have minimal valuations: multiply by random K coprime to small primes
        K=random.choice([1,1,1,13*17*19*23*29*31*37])
        x=Lm*K*random.randint(1,50)-c
        if any(K%p==0 for a in A for p in factor(a)): x=Lm*random.randint(1,50)-c
    else:
        x=random.randint(0,10**7)
    sites=list(range(x+1,x+M+1))
    tau=cover_min(A,sites)
    C=maxmatch(A,sites); k=n-len(C)
    rho=cover_min(A,sites,forced=C)
    r=tau/n
    if tau>2*n: print("COUNTEREXAMPLE",A,x,tau,flush=True)
    if k>=1 and rho>2*k: print("MMR-FAIL",A,x,"k",k,"rho",rho,"tau",tau,flush=True)
    if r>best_ratio: best_ratio=r; print("ratio",round(r,3),"n",n,"M",M,"A",A,"x",x,"tau",tau,flush=True)
    if k>=1 and rho/k>best_mmr: best_mmr=rho/k; print("  rho/k",round(rho/k,3),"k",k,"rho",rho,"A",A,"x",x,flush=True)
print("done",N)

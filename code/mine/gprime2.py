import sys, random, math
sys.path.insert(0,'.')
from gprime import blocks, deficiency
random.seed(int(sys.argv[3]))
def lcm(a,b): return a//math.gcd(a,b)*b
worst=0; tested=0
for M in range(int(sys.argv[1]), int(sys.argv[2])+1):
    srcs=[a for a in range(2,M+1) if len(blocks(a))>=3]
    if not srcs: continue
    for trial in range(40):
        # x chosen so the interval contains a multiple of lcm of a random subset of 2..M, at a random position
        S=[h for h in range(2,M+1) if random.random()<random.choice([0.3,0.6,0.9])]
        Lm=1
        for h in S: Lm=lcm(Lm,h)
        c=random.randint(0,M)
        x=Lm*random.randint(1,10**6)-c
        sites=list(range(x+1,x+M+1))
        d=deficiency(srcs,sites); tested+=1
        if d>0: print("DEFICIENT M=%d c=%d def=%d"%(M,c,d)); worst=max(worst,d)
print("tested",tested,"worst",worst)

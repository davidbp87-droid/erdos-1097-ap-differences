#!/usr/bin/env python3
"""Heuristic search that found the witnesses (simulated annealing + greedy
extension). Scoring here uses midpoint pairs; verify.py recomputes P(A) by
direct triple enumeration. Deterministic given the seeds below; running the
full search takes minutes and is not needed to check the claim.
Usage: python3 code/search.py [n] [iterations] [rounds]
"""
import random, math, sys
def score(A):
    S=set(A); out=set(); L=sorted(A)
    for i,a in enumerate(L):
        for b in L[i+1:]:
            if (a+b)&1==0 and (a+b)//2 in S: out.add((b-a)//2)
    return len(out)
SEEDS={
 17:[0,6,43,46,70,80,86,90,91,92,94,97,102,114,134,137,182],
 18:[0,6,43,46,70,80,86,90,91,92,94,97,102,114,134,137,182,188],
 19:[0,90,96,133,136,160,170,176,180,181,182,184,187,192,204,224,266,272,352],
 20:[0,90,96,133,136,160,170,176,180,181,182,184,187,192,204,224,266,272,278,352],
}
def anneal(n,iters,rounds):
    best=(score(SEEDS[n]),sorted(SEEDS[n]))
    for r in range(rounds):
        rng=random.Random(5000+r*17+n)
        A=set(SEEDS[n]); cur=score(A); lo=min(A)-60; hi=max(A)+120
        for it in range(iters):
            T=0.55*(1-it/iters)+0.03
            a=rng.choice(tuple(A))
            x=rng.randrange(lo,hi) if rng.random()<0.75 else a+rng.choice([-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,12,-12])
            if x in A: continue
            A.remove(a); A.add(x); s=score(A)
            if s>=cur or rng.random()<math.exp((s-cur)/T):
                cur=s
                if s>best[0]: best=(s,sorted(A)); print(n,'round',r,'it',it,'best',best,flush=True)
            else:
                A.remove(x); A.add(a)
    return best
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 17
    iters=int(sys.argv[2]) if len(sys.argv)>2 else 2000000
    rounds=int(sys.argv[3]) if len(sys.argv)>3 else 2
    print('RESULT',n,anneal(n,iters,rounds))
    # greedy extension used for n>=19 witnesses: repeatedly add the point
    # maximising score over a wide window (see README).

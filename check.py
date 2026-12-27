"""Finite tests only. Python 3, standard library."""
from itertools import product
from math import log,sqrt,prod,exp
from fractions import Fraction as F
from random import Random

for n in (2,4,8,16):
    W=[[(-1)**((i&j).bit_count()) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert sum(a*b for a,b in zip(W[i],W[j]))==n*(i==j)
    # Walsh transforms by a butterfly recursion.
    ss=0
    for row in product((-1,1),repeat=n):
        a=list(row)
        t=1
        while t<n:
            for i in range(0,n,2*t):
                for j in range(i,i+t):
                    a[j],a[j+t]=a[j]+a[j+t],a[j]-a[j+t]
            t*=2
        assert sum(v*v for v in a)==n*n
        ss+=max(1,max(v*v for v in a)/(n*2*log(n)))
    assert ss/2**n<=1+2/log(n)
    print('Walsh',n,'second moment',ss/2**n)

rng=Random(237)
checks=0
for m in range(1,8):
    patterns=list(product((0,1),repeat=m))
    for _ in range(30):
        rows=[[rng.randrange(-4,5) for _ in range(m)] for _ in range(5)]
        p=[F(rng.randrange(1,10),10) for _ in range(m)]
        left=right=0
        for b in patterns:
            pr=prod(t if z else 1-t for t,z in zip(p,b))
            left+=pr*max(sum((z-t)*abs(x) for z,t,x in zip(b,p,r)) for r in rows)
            right+=max(abs(sum((2*z-1)*x for z,x in zip(b,r))) for r in rows)
        assert left<=F(right,2**m)
        checks+=1
print('Exact selector inequalities',checks)
for q in [2,3,4,9,16,71,200]:
    for _ in range(200):
        a=[rng.random() for _ in range(120)]
        l=lambda p:sum(v**p for v in a)**(1/p)
        assert l(q)<=1.00000000001*l(2)**(1/(q-1))*l(2*q)**((q-2)/(q-1))
        assert l(q)<=1.00000000001*l(2)**(2/q)*max(a)**(1-2/q)
print('Interpolation tests passed')

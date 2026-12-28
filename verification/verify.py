"""Exact rational certificates. No input files, random trials or external packages."""
from fractions import Fraction as F
from math import comb
from itertools import permutations, product

a, c, b, w, p, d, r = (F(x,1000) for x in (246,400,680,450,160,560,308))
modes = [(c,w,p,0),(b,1-w,1,d)]
def integral(m,h,x,y=1):
    return ((1-x)**(m+h+1)-(1-y)**(m+h+1))/(m+h+1)

def W(m,t):
    return sum((c-(c-a)*(1-a)**(m-1-j))*(1-t)**j for j in range(m))

def I(m,h,x,y=1):
    return sum((c-(c-a)*(1-a)**(m-1-j))*integral(j,h,x,y)
               for j in range(m))

def S(m,t):
    return W(m,t)+(1-t)**m

def base(m):
    return I(m,0,c)+sum(v*integral(m,0,a,x) for x,v,_,_ in modes)

def top(m):
    return sum(v*q*S(m,x) for x,v,q,_ in modes)

def cross(m,h):
    l=m-h
    return base(m)+sum(v*((1-q)*S(l,x)*integral(0,h,x)-I(l,h,x))
                       for x,v,q,_ in modes)

def low(h):
    return sum(v*((1-u)*integral(h,0,x)+x*sum(integral(j,0,x)
                  for j in range(h))) for x,v,_,u in modes)

def loglower(x):
    return sum((1-x)**j/j for j in range(1,17))

assert w*c+(1-w)*b-a == (1-w)*d == r
L = w*c*loglower(c)+(1-w)*b*loglower(b)
assert L > F(309,1000)
assert low(0)==F('0.34744') and low(1)==F('0.3210704')
assert low(0)>r and low(1)>r
# Ordinary correction starting at h=2, growth ratio thereafter.
assert w*(1-c)**4 >= (1-w)*d*(1-b)**3*4
assert 4*(1-c)>=5*(1-b)
for f,args in [(base,[(m,) for m in range(20)]),
               (top,[(m,) for m in range(20)]),
               (cross,[(m,h) for m in range(20) for h in range(m+1)])]:
    z,arg=min((f(*arg),arg) for arg in args)
    assert z>=r
    expected={base:((0,),30800),top:((3,),31037),cross:((5,0),31094)}
    assert (arg,int(z*100000))==expected[f]
    print(f.__name__,len(args),'cases; minimum at',arg,'=',z)

z=(1-a)**20
B=c*loglower(c)-2*z*(1-c)
assert B>F(36,100)
assert (1-w)*(c/b-2*z)>r
assert B-(1-c)**6/6>r
assert B-w*(p+(1-a)**16)*(1-c)**2/2-(1-w)*(1-b)**2/2>r
assert w*(1-p)*(1-z)*(1-c)+(1-w)*(c*loglower(c/b)-2*z*(b-c))>r
print('ordinary and infinite tails: passed')

# Independent direct enumeration of random orders within time cells.
# v is the distinguished rank, or None if absent from the large stream.
def enumerate_orders(k,v,ordinary=False):
    # ordinary other ranks 0,...,k-1; larger is better
    best = max(k-1,v) if v is not None else k-1
    ans=0
    for cuts in product(range(4),repeat=k):
        weight=F(1)
        for j,length in enumerate([a,c-a,b-c,1-b]):
            weight*=length**cuts.count(j)
        for j in range(2,k+1):
            weight/=j
        for order in permutations(range(k)):
            if any(cuts[i]>cuts[j] for i,j in zip(order,order[1:])):
                continue
            # one ordering per cell has conditional probability 1/(cell size)!
            mass=weight
            rem=k
            for cell in range(4):
                mass*=comb(rem,cuts.count(cell))
                rem-=cuts.count(cell)
            for x,f,q,u in modes:
                pivot=2 if x==c else 3
                alive=mass*f
                record=-1
                seen=0
                for j in range(4):
                    if j==pivot:
                        if v is None:
                            if not seen:
                                break
                        elif v>record:
                            hire=alive*(u if ordinary else q)
                            if v==best:
                                ans+=hire
                            alive-=hire
                            record=v
                    for i in order:
                        if cuts[i]!=j:
                            continue
                        ready=j>=pivot if ordinary else j>=(2 if seen else 1)
                        if i>record and ready:
                            if i==best:
                                ans+=alive
                            alive=0
                        record=max(i,record)
                        seen+=1
    return ans

count=0
for k in range(1,5):
    assert enumerate_orders(k,None)==base(k-1)
    assert enumerate_orders(k,k)==top(k)
    count+=2
    for h in range(k):
        rank=k-1-h-F(1,2)
        assert enumerate_orders(k,rank)==cross(k-1,h)
        assert enumerate_orders(k,rank,True)==low(h)
        count+=2
print('independent cell and order enumeration:',count,'equalities passed')

# Right-endpoint Bellman majorant, using integers scaled by 100*N**(12-j).
N=5000
prior={1:25,4:56,12:19}
V=[0]*(N+1)
for j in range(12,0,-1):
    coeff=[(m-j,t*comb(m-1,j-1)*N**(12-m)) for m,t in prior.items() if m>=j]
    U=[0]
    for i in range(1,N+1):
        A=sum(t*i**e for e,t in coeff)
        G=max(A,V[i])+(j-1)*V[i]
        U.append(U[-1]+(i*G if j==1 else G))
    V=U
bound=F(V[N],100*N**13)
print('sentinel upper sum:',bound)
assert bound<F(30686,100000)
assert bound+F(78+2,10**6)<F(307,1000)
print('all exact checks passed')

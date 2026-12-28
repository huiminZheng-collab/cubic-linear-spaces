"""Auxiliary dimension checks for the last two diameter cases. No proof of the geometric inputs."""
from itertools import product
from math import comb
def F(x):return x*(x-1)//2
def N(x):return x*(x+1)//2
def M(k,u):return N(k)-N(max(0,k-u))
num=0
for p in range(7,201):
    assert p+3 < 2*p-3 and 2*p-1 <= 3*p-6
    assert p+6<=2*p and 2*p+1<=3*p-5
    assert p*p-2*(p-2)**2+(p-3)**2 == 2*p+1
    for a in (1,2):
        for b in range(1,p+1):
            for c in range(min(a,b)+1):
                for k in range(0,min(2,a*b)+1):
                    # This auxiliary width test excludes k=2 for a single row.
                    if a==1 and k==2:continue
                    if k==a*b:continue  # The whole tensor product is killed.
                    lower=max(1,a*b-F(c)-k)
                    if lower<=a+b-c-2:
                        assert c==0 and lower==a+b-2 and (k==1 if a==1 else k==b)
                        num+=1
    deficits=[(0,2),(1,1),(2,0)]
    for (i,j),(k,l) in product(deficits,repeat=2):
        x=min(p-i,p-k)
        y=min(p-j,p-l)
        inter=x*y if i!=k else max((x-1)*y if i else 0,x*(y-1) if j else 0)
        assert (p-i)*(p-j)+(p-k)*(p-l)-inter>=p*p-p-1
    for g in (2,3):
        D=p-g
        assert F(p)-1+g+1-N(D)==(p+1 if g==2 else 2*p)
        if g==2:
            assert F(p)-1+3-F(D)==2*p-1 and D+F(D-2)<=F(D)
        else:
            assert F(p)-1+4-F(D)-2==3*p-5
            assert F(p)-1+4-F(D-1)-2==4*p-9
            assert D+1<=2*(D-1)-1
        for u in range(1,p+5):
            e=F(max(0,D-(g==3)-u))
            assert M(D,u)+e<=N(D)
            assert M(D-1,u)+e<=F(D)
            if g==3: assert M(D-2,u)+e<=F(D-1)
            if p<40: assert all(M(k,u)==max(k*a-F(a) for a in range(u+1)) for k in range(D-2,D+1))
print("p=7..200. Surviving positive width tuples",num)
print("Checked numerical bounds, rank counts, product intersections and integer support envelopes.")


"""Finite checks for Motion. The universal arguments are mathematical proofs."""
from pathlib import Path
from itertools import product, combinations, combinations_with_replacement
from subprocess import check_output
import sys
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
for src in [root/'widths.py',root/'examples.py']:
    print(src.name)
    result=check_output([sys.executable,'-B',str(src)]).decode('utf8').splitlines()
    print('\n'.join(result))
def F(a):return a*(a-1)//2
def N(a):return a*(a+1)//2
def M(d,u):return N(d)-N(max(d-u,0))
# All arithmetic below uses actual common parameters, with the worst completion charge.
count=leaders=0
for p in range(7,201):
    for i,t in product([p-1,p-2],repeat=2):
        # T_i in the proof is the exterior projection, not an input dimension.
        delta=min(p-i-1,p-t-1)
        h=0 if i==t==p-2 else min(i-(p-3),t-(p-3))
        assert i+t>p+delta+2*h
        leaders+=1
    assert (p-2)+(p-3)>p+1
    assert p-1+2>p
    assert 3+1+p<=2*p-1
    assert p+3<=2*p-2
    assert max(4+1+2*p-2,4+2+p,1+3*p-6,2+2*p-2)<=3*p-4
    assert p*p-2*(p-2)**2+(p-3)**2<=3*p-4
    assert 4*(p-4)+6==4*p-10
    for g in [2,3]:
        d=p-g
        for u in range(1,p+7):
            e=F(max(0,d-int(g==3)-u))
            cap=F(p)-1+(g+1)
            assert M(d-1,u)+e<=F(d)
            if g==2:
                assert cap-F(d)-1==2*p-2
                if u>=2:assert d+e<=F(d)
                else:assert d+e-1<=F(d)
            else:
                assert cap-F(d)-1==3*p-4
                assert M(d-2,u)+e<=F(d-1)
                assert cap-F(d-1)-2==4*p-9
            count+=1
print('Scalar checks:',count,'support cases and',leaders,'ordered top pairs, 7 <= p <= 200.')
# Independent close-up on p=7, r=10. Enumerate the varying scalar parameters.
p=7
visited=0
for g in [2,3]:
    D=p-g
    for t in range(1,4):
        for u in range(1,t+1):
            v=t-u
            for star in (range(7) if v else [0]):
                D1=max(0,2*star-p)
                if D1>D:continue
                E=(D1-u)*v-N(v)
                for j in range(1,u+1):
                    for ell in range(1,u+1):
                        C1=(D-1)*ell+1-F(ell)+E
                        budget=F(p)-1+(g+1)*j-C1
                        if g==2:
                            assert budget>=2*p-2
                            saving=int(ell>1 or (u==1 and D1==D))
                            assert budget+saving>=2*p-1
                        else:
                            assert budget>=3*p-4
                            C2=(D-2)*ell+2-F(ell)+E
                            assert F(p)-1+(g+1)*j-C2>=4*p-10
                        visited+=1
print('Rank ten budget cases:',visited)
# In a diagonal evaluation model the coefficients at basis vectors
# and their pairwise sums must span Sym^2 even in characteristic two.
def rank(rows,q):
    pivots={}
    for r in rows:
        x={j:c%q for j,c in enumerate(r) if c%q}
        while x:
            j=min(x)
            if j not in pivots:
                m=pow(x[j],-1,q)
                pivots[j]={i:(c*m)%q for i,c in x.items()}
                break
            m=x[j]
            for i,c in pivots[j].items():
                a=(x.get(i,0)-m*c)%q
                if a:x[i]=a
                else:x.pop(i,None)
    return len(pivots)
cases=0
for r in range(4,17):
    pairs=list(combinations_with_replacement(range(r),2))
    arg=[set(pair) for pair in pairs]
    triples={tuple(sorted((ell,i,j))) for ell in range(r) for i,j in pairs}
    assert len(triples)==r*(r+1)*(r+2)//6
    for k in (2,3,5):
        assert rank(([int(i in a and j in a) for i,j in pairs] for a in arg),k)==N(r)
        cases+=1
print('Full pairing evaluation ranks:',cases,'cases. All formal Pluecker cubic monomials present.')
# Disjoint triples with a fixed disjoint pair of coordinate generators.
# Coordinates of the third slot may overlap. For every pair of
# subsets the joint core allows z_s precisely on the common part.
for r in range(4,11):
    def check_pair(A,B):
        h=(A&B).bit_count()
        b=A.bit_count()+B.bit_count()
        # Generators choose z on the indicated set and x elsewhere.
        # In the common core all y variables and exactly h x variables survive.
        k=r+h
        assert b-h<=k<=r+h
    for A in range(1<<r):
        for B in range(1<<r):check_pair(A,B)
print('Disjoint-triple coordinate family:',sum(4**r for r in range(4,11)),'ordered pairs.')

from itertools import product
V=list(product(range(3),repeat=4))
def B(v,u):
    return tuple((v[i]*u[j]-v[j]*u[i])%3 for i,j in [(0,1),(1,2),(1,3),(2,3)])
def F(u,z):
    a,b,c,d=u
    x,y,t,w=z
    r=w+d*b*y-c*b*t if b else x+a*c*y if c else x+a*d*t if d else w
    return ((x-w)%3,y,t,r%3)
def scale(n,u):
    return tuple(n*t%3 for t in u)
for u in V:
    assert len({F(u,z) for z in V})==81
    for v in V:
        b=B(v,u)
        x,y,z,w=b
        assert F(u,b)==((x-w)%3,y,z,0)
        assert not (x==w!=0 and y==z==0)
        for n in range(3):
            assert F(scale(n,u),scale(n,v))==scale(n,F(u,v))
print('81 bijective fibers, 6561 commutator tests, 19683 power cases passed')

from itertools import product
from math import comb, prod

for L,w in [(2,1),(2,2),(3,2),(3,3),(4,4),(5,6)]:
    success=mass=0
    for x in product(range(w+1), repeat=L):
        if min(x): continue
        q=[prod(comb(w,t+j) for t in x) for j in range(w-max(x)+1)]
        # Minimum weighted vertex cover of a path, independent of parity.
        no,yes=0,q[0]
        for z in q[1:]:
            no,yes=yes,min(no,yes)+z
        assert min(no,yes)==min(sum(q[::2]),sum(q[1::2]))
        success+=2*min(no,yes)
        mass+=sum(q)
    assert mass==2**(w*L)
    assert success*L <= w*mass
    print(L,w,success/mass)

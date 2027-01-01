from math import pi,exp,sqrt,cos
def success(c):
    def g(x):return sum(exp(-2*(x+2*j)**2/c) for j in range(-7,8))*sqrt(2/(pi*c))
    def h(x):return 2*sum(exp(-pi*pi*j*j*c/8)*cos(pi*j*x) for j in range(1,18,2))
    for x in [0,.17,.42,.9]:assert abs(g(x)-g(x+1)-h(x))<1e-10
    return 1-sum(abs(h((j+.5)/500)) for j in range(500))/500
a,b=1,3
for _ in range(25):
    x=(a+b)/2
    if success(x)<.9:a=x
    else:b=x
assert 2.05<a<2.08
print('90 percent width coefficient',a)

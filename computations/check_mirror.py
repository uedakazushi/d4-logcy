"""Exact checks for the mirror manuscript, sections 4–10 (2026-12-25 / v0.5).

Run python3 computations/check_mirror.py with SymPy, without -O.
These identities and examples do not check a Floer or categorical equivalence.
"""
from itertools import combinations
from math import gcd

from sympy import (Matrix, Poly, Rational, ZZ, cancel, diff, reduced, resultant,
                   symbols)
from sympy.matrices.normalforms import smith_normal_form


def zero(expr):
    assert cancel(expr) == 0, expr


def squarefree(expr, x):
    poly = Poly(expr, x)
    assert poly.degree() == 6 and poly.gcd(poly.diff()).degree() == 0
    assert poly.eval(0) != 0


x, y, z, t, R, s, h, a, d = symbols("x y z t R sigma h a d")
q = x**2 - a*x - d
sample = {d: Rational(1, 100), a: Rational(1, 10**4), h: Rational(1, 10**10)}
for theta in (y, z):
    V = x*y*z + y**2 + z**2 - h*theta + t*(q-y)
    scaled = V.subs({a: 1, h: 1, d: R**3}).subs(
        {x: R*x, y: R*y, z: R*z}, simultaneous=True)
    zero(scaled/R**3 - (x*y*z-t + (y**2+z**2+t*x**2)/R
                         - (theta+t*(x+y))/R**2))
    j, k = (y, z) if theta == y else (z, y)
    reflected = V.subs({t: h**2/t, y: h*j/t, z: h*k/t}, simultaneous=True)
    zero(reflected - h**2/t**2 * V)
    b, c = (s+h/s, 0) if theta == y else (s, -h/s)
    W = q + y**2 + z**2 - x*y*z - b*y - c*z
    zero(V.subs({t: s**2, y: s*y, z: -s*z}, simultaneous=True)/s**2-W)
    crit = {y: (2*b+x*c)/(4-x**2), z: (x*b+2*c)/(4-x**2)}
    for v in (y, z):
        zero(diff(W, v).subs(crit))
    H = (x**2-4)*q + (2*h if theta == y else -h*x)
    zero((x**2-4)*W.subs(crit) - H - s**2 - h**2/s**2)
    H0 = H.subs(sample)
    squarefree(resultant(diff(H0, x), t**2+H0*t+sample[h]**2, x), t)
    branch = (q*((x**2-4)*q+4*h) if theta == y
              else ((x-2)*q-h)*((x+2)*q-h))
    squarefree(branch.subs(sample), x)
    print(theta, "torus, reflection, quadratic reduction and sample sextics OK")

l, p, A, E, H = symbols("lambda p A E H")
coords = (l, p, A, E)


def equation(l, p, A, E):
    return A**2-E*(l*p*A-p**2-l*E)


def glue(twist, l, p, A, E):
    F = l**3*(l*p*A-p**2-l*E) if twist else l**4*E
    return (1/l, l*p, l**3*A, F)


P = p**2*(l*(p*A-E)-p**2)
zero((2*p*A-P)**2-P*(P-4*(p*A-E))-4*p**2*equation(*coords))
lt = ((H+E)**2+E*p**4)/(p**2*E*H)
zero(equation(lt, p, (H+E)/p, E))
zero(diff(equation(*coords), l) + E*(p*A-E))

for twist in (False, True):
    out = glue(twist, *coords)
    zero(equation(*out) - l**6*equation(*coords))
    zero(Matrix(out).jacobian(coords).det() - (1 if twist else -1)*l**6)
    for u, v in zip(glue(twist, *out), coords):
        zero(u-v)
    m, q, D, F = out
    X, Y, Z = l*p**2, l**2*E, l*(l*p*A-p**2-l*E)
    zero(m*q**2-X)
    zero(m**2*F-(Z if twist else Y))
    zero(m*(m*q*D-q**2-m*F)-(Y if twist else Z))
    zero((X+Y+Z)**2-X*Y*Z-l**4*p**2*equation(*coords))
    pair = Matrix([[-2, 2, int(twist)], [1, -2, -2 if twist else -1]])
    minors = [pair[:, [i, j]].det() for i, j in combinations(range(3), 2)]
    elementary = [1, 1 if twist else 2]
    assert gcd(*minors) == elementary[1]
    assert [abs(v) for v in smith_normal_form(pair, domain=ZZ).diagonal()] == elementary
    # Surface/surface entry is immaterial; try even and odd entries.
    for c in (0, 1):
        form = Matrix([[0, c], [-c, 0]]).row_join(-pair)
        form = Matrix.diag(
            form.col_join(pair.T.row_join(Matrix.zeros(3))), 0)
        diag = smith_normal_form(form, domain=ZZ).diagonal()
        assert [abs(v) for v in diag] == [1, 1, elementary[1], elementary[1], 0, 0]
    print("z" if twist else "y", "double cover and transition OK, minors", minors)

# Section 6.5. Local analytic normal form; we check the square of the unit.
def normal_data(l, p, A, E):
    V = l*p*A-p**2-l*E
    i, j = 1-l*V/8, 1-l**2*E/8
    return p-l*A/2, E*i, V*j, i*j


pn, un, vn, unit = normal_data(*coords)
zero(pn**2+l*un+vn-l**2*equation(*coords)/4)
zero(A**2*unit-un*vn-unit*equation(*coords))
for twist in (False, True):
    qn, fn, gn, other = normal_data(*glue(twist, *coords))
    zero(qn-l*pn)
    zero(fn-(l**3*vn if twist else l**4*un))
    zero(gn-(l**3*un if twist else l**2*vn))
    zero(other-unit)
print("Both local normal forms and transition laws OK")

# The three lifts in the transition theorem, on the entire affine chart.
def vieta(i, l, p, A, E):
    B = l*p*A-p**2-l*E
    return ((l, l*A-p, A, E),
            (l, p, p*B-A, p**2*B-2*p*A+E),
            (l, p, l*p*E-A, E))[i]


def invariants(l, p, A, E):
    return (l*p**2, l**2*E, l*(l*p*A-p**2-l*E))



for i in range(3):
    out = vieta(i, *coords)
    zero(equation(*out)-equation(*coords))
    for a0, a1 in zip(vieta(i, *out), coords):
        zero(a0-a1)
    xyz = list(invariants(*coords))
    j, k = [r for r in range(3) if r != i]
    xyz[i] = xyz[j]*xyz[k]-2*(xyz[j]+xyz[k])-xyz[i]
    for value, target in zip(invariants(*out), xyz):
        assert reduced((value-target).expand(), [equation(*coords).expand()],
                       A, p, E, l)[1] == 0
print("Three involutive Vieta lifts OK")

# Theorem 8.4. Columns give z on the displayed basis over C[s,h,e].
s0, e0, h0, z0 = symbols("s0 e0 h0 z0")
b0 = s0*h0-e0
d0 = e0*b0-4*h0
f0 = e0*b0*d0
basis = Matrix([[-e0, z0, 0, -e0*s0*d0],
                [h0, 0, z0, e0*d0],
                [0, -h0, -e0, z0]])
Z0 = Matrix([[0, e0*d0, e0*s0*d0, 0],
             [-e0, 0, 0, -e0*s0*d0],
             [h0, 0, 0, e0*d0],
             [0, -h0, -e0, 0]])
for entry in [*(Matrix([[h0, e0, z0]])*basis), *(z0*basis-basis*Z0)]:
    assert Poly(entry, z0).rem(Poly(z0**2-f0, z0)).is_zero
for entry in Z0**2 - f0*Matrix.eye(4):
    zero(entry)
H1, E1 = [Z0.diff(x0).subs({e0: 0, h0: 0}) for x0 in (h0, e0)]
assert H1**2 == E1**2 == H1*E1 + E1*H1 == Matrix.zeros(4)
v0 = Matrix.eye(4)[:, 0]
assert Matrix.hstack(v0, H1*v0, E1*v0, H1*E1*v0).det() in (1, -1)
print("Syzygy, z action and exterior algebra on the s-axis OK")

# The Laurent chart from the torus, and the possible filtered terms.
xt, at, ct = symbols("xt at ct")
Ht, Et, St = 1/(xt*at*ct), 1/(at*ct), xt + ct*(1+at)**2
Mt = Et*(Ht*St-Et)
zero(Mt*(Mt-4*Ht) - Ht**2*(at-1/at)**2)
assert {(i,j,k) for i in range(6) for j in range(6) for k in range(6)
        if i+j+k < 6 and -2*i+j-k == -4} == {
            (3,2,0),(2,1,1),(2,0,0),(1,1,3),(1,0,2),(0,0,4)}
divisors = Matrix([[2,0,0,0],[2,2,0,0],[1,1,1,0],[1,1,0,1]])
assert [abs(v) for v in smith_normal_form(divisors, domain=ZZ).diagonal()] == [1,1,2,2]
print("Closed-open chart, weights and divisor class relations OK")

# Exchange between N' and U; coordinates on N' are e*n0, e*n1, n2, n3.
D0 = Matrix.diag(e0,e0,1,1)
Z1 = (D0.inv()*Z0*D0).applyfunc(cancel)
for entry in Z1:
    assert entry.is_polynomial(s0,e0,h0) and entry.subs({e0:0,h0:0}) == 0
a1,c1,x1,y1 = Matrix.eye(4).columnspace()
ae = -4*a1
ab = (s0*b0-4)*a1-y1
zb = -4*c1+e0*b0*x1
A1 = Matrix.hstack(x1, y1-s0*b0*a1, s0*ae, s0*zb)
phi = Matrix.hstack(ae,d0*x1-zb,ab,zb,A1)
re = Matrix([[1,s0,0,0],[0,0,0,1]])
rb = Matrix([[1,0,0,0],[0,0,s0,-1]])
F0 = Matrix.hstack(c1,x1,-y1,d0*a1)
iota = Matrix.vstack(-re,rb,F0)
AU = Matrix([[h0,e0],[e0,s0*e0]])
ZU = Matrix.vstack(Matrix.hstack(Matrix.zeros(2), d0*AU.adjugate()),
                   Matrix.hstack(AU,Matrix.zeros(2)))
def rank_one_z(coord):
    return Matrix([[0,cancel(f0/coord)],[coord,0]])
ZB = Matrix.diag(rank_one_z(e0),rank_one_z(b0),Z0)
for err in (phi*iota, Z1*phi-phi*ZB, ZB*iota-iota*ZU,
            A1*D0*A1 + 4*s0*e0*D0.inv(), ZU**2-f0*Matrix.eye(4)):
    for entry in err:
        zero(entry)
assert abs(cancel(phi[:,[4,0,2,3]].det())) == 16
assert abs(iota[[5,6,7,1],:].det()) == 1
assert cancel(
    phi[:,:4].subs({e0:0,s0:0}).det()**2-64**2*h0**2) == 0
print("Exchange sequence and twisted composition -4s on N OK")

# Section 9.4. The inverse map on the s=1 surface.
X, Y, Z, u, v = symbols("X Y Z u v")
Y1 = (z + e0*(h0-e0))/2 - h0
g1 = z**2-e0*(h0-e0)*(e0*(h0-e0)-4*h0)
zero(4*((e0 + Y1 + h0-e0)**2-e0*Y1*(h0-e0))-g1)
zero(Y1.subs({e0: X, h0: X+Z, z: 2*(X+Y+Z)-X*Z})-Y)
# Section 10. The two branches in the exceptional tangent cone.
b1 = 1-u**2/4
zero((v-u*Y/2)**2+b1*(Y+u**2/(2*b1))**2-u**4/(4*b1)
     -(v**2+Y**2-u*v*Y+u**2*Y))
print("D4 specialization and transverse A3 equation OK")

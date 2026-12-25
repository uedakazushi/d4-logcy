"""Exact checks for the two d4-logcy papers. 2026-12-25, v0.2."""
from itertools import product
from fractions import Fraction
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

x, y, z, t, u, d = s.symbols("x y z t u d")


def length(G):
    # Localize at t and count the standard monomials of the Jacobian algebra.
    variables = x, y, z, t, u
    equations = [G, G.diff(x), G.diff(y), G.diff(z), t*u-1]
    basis = s.groebner(equations, *variables, domain=s.QQ, order="grevlex")
    assert basis.is_zero_dimensional
    leading = [p.LM(order=basis.order).exponents for p in basis.polys]
    bounds = [min(e[i] for e in leading if e[i] == sum(e))
              for i in range(len(variables))]
    return sum(not any(all(a >= b for a, b in zip(m, e)) for e in leading)
               for m in product(*map(range, bounds)))


def examples():
    g = x*y*z+y**2+z**2
    eq7 = g-y+t*(x**2-y-z)
    eq10 = g-x**2-z+t*(x**2-y)
    for eq, center in [(eq7, x**2-z), (eq10, x**2)]:
        D = s.discriminant(eq.subs(y, center), z)
        assert s.degree(D, x) == 6 and s.discriminant(D, x) == 8962048
        assert length(eq) == 7
    q = x**2-x-d
    for theta, branch, disc in [
        (y, q*((x**2-4)*q+4), (4*d+1)*(4*d**5-59*d**4+145*d**3+404*d**2-324*d-603)),
        (z, (x*q-1)**2-4*q**2, (4*d-7)*(d**2-10*d-7)*(4*d**3-15*d**2+66*d-23))]:
        eq = g-theta+t*(q-y)
        assert s.expand(s.discriminant(eq.subs(y, q), z)-branch) == 0
        assert s.expand(s.discriminant(branch, x)-4096*disc) == 0
        assert s.gcd(disc, disc.diff(d)) == 1
        assert disc.subs(d, 0) and length(eq.subs(d, 0)) == 6
    print("Jacobian lengths (Vy,Vz,V(c),U10) = 6,6,7,7. Six simple critical values per d-pencil.")


def ends():
    # Partitions into polar orbits m with k/m pole order. Nonpolar roots omitted.
    widths = {}
    def visit(h):
        ordered = sorted(h, reverse=True)+[0]*(4-len(h))
        W = sum(2*(3-i)*v for i, v in enumerate(ordered))
        if W > 7:
            return
        widths.setdefault(W, set()).add(tuple(ordered))
        for m in range(1, 5-len(h)):
            for k in range(1, m+1):
                visit(h+[Fraction(k, m)]*m)
    visit([])
    assert set(widths) == {0, 3, 4, 5, 6}
    assert widths[3] == {(Fraction(1, 4),)*4}
    assert widths[4] == {(Fraction(1, 3),)*3+(0,)}
    W, A, b, e = s.symbols("W A b e")
    L = A*z+W**2*A**2+z**2-b*W**2*A-e*W*z
    point = s.solve([L.diff(A), L.diff(z)], [A, z], dict=True)[0]
    assert s.cancel((1-4*W**2)*L.subs(point)-(b*b+e*e)*W**4+b*e*W**3) == 0
    print("Polar widths through 7 and local resolution coefficients verified.")


def moduli():
    r = x**4+x**3+2*x**2+2*x+1
    assert s.discriminant(r, x) == 117
    for p in [1, -1, s.I, -s.I]:
        res = s.cancel((r-(x-p)**4)/x)
        assert r.subs(x, p).expand() != 0 and s.discriminant(res, x).expand() != 0
    a, b, c, A, B, C, D = s.symbols("a b c A B C D")
    f, g = a*x**3+b*x**2+c*x+d, A*x**3+B*x**2+C*x+D
    W = s.expand(f.diff(x)*g-g.diff(x)*f)
    E = a*g-A*f
    M = s.expand(W.diff(x)**2-2*W*W.diff(x, 2)+8*W*E)
    assert s.degree(M, x) == 4
    # Reduce Y^3+(f'/f)Y^2+f''/(2f)Y+a/f modulo W Y^2 + W'/2 Y + E.
    assert s.expand(f*(W.diff(x)**2-4*W*E-M)-2*f.diff(x)*W.diff(x)*W+2*f.diff(x, 2)*W**2) == 0
    U, V, T = [W.coeff(x, i) for i in (4, 3, 2)]
    assert s.expand(M.coeff(x, 4)-(V**2-4*U*T+8*U*(a*D-A*d))) == 0
    assert s.expand(a*(V**2-4*U*(a*D-A*d)-M.coeff(x, 4))-2*b*V*U+4*c*U**2) == 0
    point = dict(zip((a,b,c,d,A,B,C,D), (1,2,3,4,1,-3,2,-1)))
    m, w, fg = [e.subs(point) for e in (M,W,f*g)]
    assert m == 164*x**4+880*x**3-720*x**2-976*x+752
    assert s.discriminant(m,x) and s.discriminant(fg,x) and s.gcd(m, w*fg) == 1
    print("Branch partitions: quartic formula and genericity witnesses verified.")


def quotient_chart():
    a, h, w = s.symbols("a h w")
    Q = -h
    L, q = x**2-4, x**2-a*x-d
    X = w+1/w
    for B, C, P, branch in [
        (t+h, 0, L*q-2*Q, q*(L*q+4*h)),
        (t, h, L*q+x*Q, (x*q-h)**2-4*q**2)]:
        k = -t*L*q-B**2+x*B*C-C**2
        assert s.expand(k+t**2+t*P+Q**2) == 0
        assert s.expand(P**2-4*Q**2-L*branch) == 0
        raw = (w**4+w**-4-a*(w**3+w**-3-X)-d*(w**2+w**-2-2)
               + (-2-2*Q if C == 0 else -2+Q*X))
        assert s.cancel(P.subs(x, X)-raw) == 0
        S = L*z-B*x+2*C
        R = L*(2*y+x*z-B)
        original = y**2+x*y*z+z**2-B*y-C*z+t*q
        assert s.expand(R**2-L*(S**2+4*k)-4*L**2*original) == 0
    print("Sp(2) curve quotients and both affine modification charts verified.")


def lattices():
    J = s.Matrix([[0, 1], [-1, 0]])
    for b in (1, 2):
        form = s.diag(s.zeros(2), J, b*J)
        assert list(map(abs, smith_normal_form(form, domain=s.ZZ).diagonal())) == [1,1,b,b,0,0]
    print("Smith forms verified for the proposed intersection matrices.")


if __name__ == "__main__":
    assert __debug__, "Please run with assertions enabled."
    examples()
    ends()
    moduli()
    lattices()
    quotient_chart()

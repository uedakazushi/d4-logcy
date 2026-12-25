from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod

def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in rows[1:]])
               for j,x in enumerate(rows[0]) if x)

def fricke_check():
    terms={(i,j,k) for i,j,k in product(range(7),repeat=3) if i+j+k<=6 and j-2*i-k==-4}
    top={v for v in terms if sum(v)==6}
    # Only h^2 s^2 e^2 may occur in weight six by the associated graded relation.
    assert (2,2,2) in top
    assert terms-top=={(3,2,0),(2,1,1),(2,0,0),(1,1,3),(1,0,2),(0,0,4)}
    assert {(i,j,k) for i,j,k in product(range(3),repeat=3) if i+j+k<3 and j-2*i-k==-2}=={(0,0,2),(1,0,0)}

    # Nonzero curve degrees allowed by the punctured three-point constraint.
    def classes(total):
        return {(n,r) for n in range(1+sum(total)//2) for r in range(1+sum(total))
                if n+r and all(x>=y for x,y in zip(total,(r,n+r,n-r)))}
    assert classes((0,1,1)) == {(1,0)}
    assert classes((1,1,1)) == {(1,0),(0,1)}
    assert {d for d in classes((2,2,2)) if d[0]>=2} == {(2,0)}
    # Symmetric torus; traces, inverse chart, branch polynomial and Fricke cubic.
    values = [F(-3,2),F(-1),F(1,2),F(1),F(2)]
    for x,a,c in product(values,repeat=3):
        h,e,s = 1/(x*a*c),1/(a*c),x+c*(1+a)**2
        P,z = e*(s*h-e),h*(a-1/a)
        assert (P-2*h+z)/(2*h)==a and (P-2*h-z)/(2*h)==1/a
        assert 1/(a*e)==c and e/h==x
        assert z**2 == P*(P-4*h) == (s**2*e**2-4*s*e)*h**2+e**2*(-2*s*e+4)*h+e**4
        H,E,Z = s**2*h,s*e,s**2*z
        u,v = -E,E-H
        w = (Z-u*v)/2-u-v
        assert (u+v+w)**2+u*v*w == 0
        r,t = e/h,h/e
        assert (z/h)**2 == h*r*(s-r)*(h*r*(s-r)-4)
        assert (z/e)**2 == e*(t*s-1)*(e*(t*s-1)-4*t)
        for q1,q2 in product(values,repeat=2):
            total=h*s*e-2*q1*h-q2*e**2
            assert total**2-4*q1**2*h**2==(h*s*e-q2*e**2)*(h*s*e-q2*e**2-4*q1*h)
    # Columns C, W, a, b, c. Rows are degrees on the two transverse resolutions.
    specialize=[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,1],[0,0,0,1,1],[0,0,1,1,0]]
    assert abs(determinant(specialize))==2
    vectors=[]
    for j,rank in zip([None,2,3,1,0,4],[1,1,1,1,2,2]):
        d4,arm3,arm1,arm2,a1=[row[j] if j is not None else 0 for row in specialize]
        row=[rank-arm1-arm2-arm3-2*d4,arm1,arm2,arm3,d4,a1,rank-a1]
        assert min(row)>=0
        vectors.append(row)
    assert abs(determinant([v[:-1] for v in vectors]))==2
    gram=[[sum(x*y for x,y in zip(u,v)) for v in vectors] for u in vectors]
    assert gram==[[2,0,0,1,2,2],[0,2,1,0,0,1],[0,1,2,0,0,1],
                  [1,0,0,2,2,2],[2,0,0,2,5,4],[2,1,1,2,4,6]]
    assert determinant(gram)==40

def d4_modules_check():
    # The four independent tube rows, a lift and the last tube.
    for signs in product([-1,1],repeat=6):
        cols=[[signs[j]*int(i==j) for i in range(4)]+[j-1,0] for j in range(4)]
        negative=[0,0,0,0,signs[4],0]
        fminus=[x-y-z for x,y,z in zip(negative,cols[2],cols[3])]
        cols.append(fminus)
        fplus=[-sum(row) for row in zip(*cols)]
        assert determinant(cols+[fplus])==0
        # [J]=2[E0]-[W], allowing arbitrary integral entries above the pivot.
        w=[1,-1,2,-3,4,signs[5]]
        assert abs(determinant(cols+[[2*x-y for x,y in zip(cols[0],w)]]))==1
        assert abs(determinant(cols+[fplus[:-1]+[signs[5]]]))==1

    # The mixed real ball: q=iQ, t=iT. Use p squared for exact arithmetic.
    for c in (F(5,4),F(2),F(7,2)):
        a,b=-(1+c*c)/2,-c
        for scale in (F(1,2),F(1,5),F(1,11)):
            rad=(c-1)*scale
            value=a+rad*rad/2
            assert a<value<b and 1<c-rad<c<c+rad
            for u,v,t in product(range(-2,3),repeat=3):
                w,Q,T=c+rad*u/2,rad*v/2,rad*t/2
                p2=w*w-1+Q*Q+T*T
                f=(p2+Q*Q)/2-c*w
                assert f-value==rad*rad*(u*u+2*v*v+t*t-4)/8
                assert p2>0 and w>1
                if f==value and Q==T==0:
                    assert (w>c)==(u==2)
    # The sphere K, including the pole missing from stereographic projection.
    sphere={(F(-1),F(0),F(0),F(0))}
    for u,v,t in product(range(-2,3),repeat=3):
        r2=u*u+v*v+t*t
        sphere.add(tuple(F(n,1+r2) for n in (1-r2,2*u,2*v,2*t)))
    assert len(sphere)==126
    for c in (F(5,4),F(2),F(7,2)):
        real=set()
        for w,P,Q,T in sphere:
            assert w*w+P*P+Q*Q+T*T==1
            f=(Q*Q-P*P)/2-c*w
            assert f+c==((w-c)**2-(1-c)**2)/2+Q*Q+T*T/2
            assert f>=-c and (f==-c)==(w==1)
            if P==Q==T==0:
                real.add((w,f))
        assert real=={(1,-c),(-1,c)}
    # Clear the three denominators support by support. Record twice the winding.
    from collections import Counter
    def weight(mask):
        return sum(x for j,x in enumerate((-2,1,-1)) if mask & (1<<j))
    expected=[(0,-4),(-2,-2),(1,-5),(-1,-3),(-1,-3),(-3,-1),(0,-4),(-2,-2)]
    for minimal,(first,last) in enumerate(expected):
        count,trace=Counter(),Counter()
        for active in range(8):
            if active & minimal != minimal:
                continue
            for extra in range(8):
                if extra & active:
                    continue
                exponent=weight(minimal)+2*(weight(active ^ minimal)+weight(extra))
                sign=(-1)**bin(extra).count("1")
                count[exponent]+=sign*(2 if active==7 else 1)
                trace[exponent]+=sign*(active!=7)
        count.subtract([first,last])
        trace[first]-=1
        trace[last]+=1
        assert not any(count.values()) and not any(trace.values())

    def mm(x,y):
        return [[sum(a*b for a,b in zip(row,col)) for col in zip(*y)] for row in x]
    def adj(x):
        (a,b),(c,d)=x
        return [[d,-b],[-c,a]]
    def matrix(plus,h,s,e):
        return [[s,e],[e,h*e]] if plus else [[h,e],[e,s*e]]
    def nz(h,s,e):
        a,b=e*s*(e*(h*s-e)-4*h),-e*(e*(h*s-e)-4*h)
        return [[0,-b,a,0],[-e,0,0,-a],[h,0,0,-b],[0,-h,-e,0]]
    def scalar(k):
        return [[k*int(i==j) for j in range(4)] for i in range(4)]
    def corner_check(h,s,e,p,d,z,zn):
        # z=Z_-, zn=Z_N. Products via N and the two twists by Q(e).
        f=[[0,0,0,d],[1,0,0,0],[0,1,0,0],[0,0,-1,0]]
        g=[[1,0,0,0],[0,0,0,d],[0,0,1,0],[0,-1,0,0]]
        assert mm(zn,f)==mm(f,z) and mm(z,g)==mm(g,zn)
        # Quotient leaving only N. Check images of n0 through U and Q(e).
        assert [r[0] for r in mm(f,g)]==[0,1,0,0]
        projection=[[1,0,0,s*d],[0,-1,0,0]]
        ze=[[0,p*d],[e,0]]
        assert mm(ze,projection)==mm(projection,zn)
        for i,col in [(2,[s*d,0,0,-1]),(3,[0,-s*d,d,0])]:
            section=[[int(j==i),col[j]] for j in range(4)]
            assert mm(zn,section)==mm(section,ze)
            assert [r[0] for r in mm(section,projection)]==[int(j==i) for j in range(4)]
        assert mm(g,f)==[[0,0,0,d],[0,0,-d,0],[0,1,0,0],[-1,0,0,0]]
        # Kill only the four rank-one vertices. Clear k=es-4 in the
        # section Q(d) -> N, so the identity can also be tested at k=0.
        k=e*s-4
        assert h*k-e*e==d
        zd=[[0,e*p],[d,0]]
        to_d=[[1,0,0,-4*e],[0,e,k,0]]
        from_d=[[0,e*k-e*e*s],[k,0],[-e,0],[0,-1]]
        assert mm(to_d,zn)==mm(zd,to_d)
        assert mm(zn,from_d)==mm(from_d,zd)
        assert [r[0] for r in mm(from_d,to_d)]==[0,k,-e,0]
        # Global three-term complex for the positive real chamber.
        re=[[1,s,0,0],[0,0,0,1]]
        rp=[[1,0,0,0],[0,0,s,-1]]
        zp_ideal=[[0,e*d],[p,0]]
        assert mm(ze,re)==mm(re,z)
        assert mm(zp_ideal,rp)==mm(rp,z)
        # Fricke plane.  Cokernel basis u,v is 1,b at s=0.
        assert abs(determinant(re+rp))==s*s
        if s==0:
            ev=[[1,0,-1,0],[0,1,0,1]]
            z_plane=[[0,e*(e*e+4*h)],[e,0]]
            z_target=[row+[0,0] for row in ze]+[[0,0]+row for row in zp_ideal]
            assert mm(ev,re+rp)==[[0]*4,[0]*4]
            assert mm(ev,z_target)==mm(z_plane,ev)
        first=[[0]*4 for _ in range(2)]+[[-x for x in r] for r in re]+rp+[[0]*4 for _ in range(2)]+f
        one=[[1,0],[0,-e],[0,h],[0,0]]
        qe=[[0,s*d],[0,0],[1,0],[0,-1]]
        qp=[[0,0],[-s,0],[1,0],[0,1]]
        last=[sum(rows,[]) for rows in zip(one,qe,qp,from_d,scalar(s))]
        assert mm(last,first)==scalar(0)
        def direct_sum(blocks):
            n=sum(map(len,blocks))
            result=[]
            for block in blocks:
                j=len(result)
                result.extend([[0]*j+row+[0]*(n-j-len(row)) for row in block])
            return result
        mid=direct_sum([[[0,e*p*d],[1,0]],ze,zp_ideal,zd,zn])
        assert mm(mid,first)==mm(first,z)
        assert mm(last,mid)==mm(zn,last)
        # Coordinates (Y,X)=(-y0,4*b_d,b0,-t). Split the first map by
        # projection to (y1,y2,-y3,-b_e); compare z after that projection.
        def rep(Y0,Y1,X0,X1):
            y0,bd,b0,t=-Y0,F(Y1,4),X0,-X1
            ad=-(e*b0+s*t)/4
            return [4*e*bd-s*y0,b0,-h*b0-t,0,t+e*ad,bd,ad,bd,y0,0,0,0]
        lift=list(map(list,zip(*(rep(*r) for r in scalar(1)))))
        assert mm(last,lift)==scalar(0)
        transformed=mm(mid,lift)
        correction=mm(first,[transformed[9],transformed[10],
                             [-x for x in transformed[11]],[-x for x in transformed[3]]])
        reduced=[[a-b for a,b in zip(row,other)] for row,other in zip(transformed,correction)]
        pos=matrix(True,h,s,e)
        zpos=[[0,0]+[d*x for x in row] for row in adj(pos)]+[row+[0,0] for row in pos]
        assert reduced==mm(lift,zpos)
        def diag(*v):
            return [[a*int(i==j) for j in range(4)] for i,a in enumerate(v)]
        c=diag(e,e,1,1)
        zn1=[[0,e*d,s*d,0],[-e,0,0,-s*d],[e*h,0,0,e*d],[0,-e*h,-e,0]]
        assert mm(zn,c)==mm(c,zn1)
        c=mm(diag(e,1,1,e),[scalar(1)[i] for i in (1,0,3,2)])
        a=matrix(True,h,s,e)
        zp=[[0,0]+[d*x for x in row] for row in adj(a)]+[row+[0,0] for row in a]
        assert mm(z,c)==mm(c,zp)

        # Nine factorizations through rank-one modules, without division.
        i,j,u=[1,0],[0,1],[s,-1]
        rows=[(1,e,j,j,(0,1,0,0)), (1,1,j,i,(0,h,0,-1)),
              (1,1,i,i,(h,0,1,0)), (1,1,i,j,(e,0,s,1)),
              (1,p,u,u,(s,-1,0,0)), (2,d,j,j,(0,0,-1,0)),
              (3,e,j,i,(1,0,0,0)), (3,1,i,i,(h,0,0,-1)),
              (4,1,j,i,(0,0,1,0))]
        zero=[0,0]
        s_identity=[[0]*4 for _ in range(4)]
        for kind,q,x,t,(a,b,y,w) in rows:
            v=x+zero if kind in (1,3) else zero+x
            r=t+zero if kind in (2,3) else zero+t
            vr=[[m*n for n in r] for m in v]
            prod=[[m+n for m,n in zip(l,k)] for l,k in zip(mm(vr,z),mm(z,vr))]
            assert mm(z,prod)==mm(prod,z)
            if kind==1 and (x==t==j or x==t==u):
                factor=p if x==j else e
                s_identity=[[v+factor*w for v,w in zip(row,inc)]
                            for row,inc in zip(s_identity,prod)]
            if kind<=2:
                assert prod[2][0:2]+prod[3][0:2]==[0]*4
                block=[[a,e*y],[b,a+s*b-h*y+p*w]]
                start=0
            else:
                assert prod[0][0:2]+prod[1][0:2]==[0]*4
                block=[[a,b],[s*a-b+h*y+p*w,e*y]]
                start=2
            assert [r[:2] for r in prod[start:start+2]]==[[q*n for n in l] for l in block]
        assert s_identity==scalar(e*p*s)

    def branch_check(h,s,e):
        # Both elementary and nontriangular changes. All entries are
        # polynomials, including at e=0, p=0, and their intersection.
        a=matrix(False,h,s,e)
        t=e*s
        g0=[[1,0],[s,1]]
        right=mm([[1,s*t*(t-1)],[0,1]],[[1,0],[e*(t+1),1]])
        assert determinant(right)==1
        for k in (-2,1,3):
            g=mm(g0,[[1+k*t*t,k*e*t*t],[-k*s*t,1-k*t*t]])
            assert determinant(g)==1
            changed=mm(mm(g,adj(g0)),mm(a,right))
            assert determinant(changed)==e*(h*s-e)
            left=mm(g0,adj(g))
            assert determinant(left)==1
            if not e:
                assert left==[[1,0],[0,1]] and changed==[[h,0],[0,0]]
            if e==h*s:
                assert mm(adj(g),changed)[1]==[0,0]
            numerator=mm(adj(a),mm(left,changed))
            assert numerator==[[e*(h*s-e)*x for x in row] for row in right]
            assert mm(left,changed)==mm(a,right)
    assert 2*F(40,39)**3 < 2*F(41,39)**3 < 3
    # Check the numerical windows. These tests do not compute continuation maps.
    for n in range(129):
        d = F(n,2)
        eta = 1/(16*(d+F(1,2)))   # bound for 2*pi*delta
        m, M = d+F(1,4), d+F(3,8)
        assert m/(1-eta) < M < (1-eta)*(d+F(1,2))
        for gap in (F(1,5), F(1,101), F(1,10007)):
            w = n
            slope = w+gap
            a = 1-gap/(100*slope)
            eps = gap/10
            L = 10*(slope+1)
            cross = 1+slope*(1-a)/(L-slope)
            assert a < 1 < cross and slope*a > w+5*eps
            assert slope*(cross-a) == L*(cross-1)
            # At a convex second bend every supporting line has intercept
            # at most -slope*a in the unsmoothed limit.
            for t in (F(0), F(1,3), F(1)):
                assert slope*(cross-a) - cross*((1-t)*slope+t*L) <= -slope*a
    # Count support branches independently of the dimension calculation.
    # Entries encode twice the winding in each normal direction.
    cap = 48
    for signs in product((0,1),repeat=3):
        counts = [0]*(cap+1)
        for v in product(*(range(j,cap+1,2) for j in signs)):
            if sum(v)<=cap:
                counts[sum(v)] += 1+int(all(v))
        total = 0
        for n,count in enumerate(counts):
            total += count
            # Shift of the first orthant, then of its all-positive part.
            def orthant(shift):
                return comb((n-shift)//2+3,3) if n>=shift else 0
            assert total == orthant(sum(signs))+orthant(6-sum(signs))
            if not any(signs):
                assert total == comb(n//2+3,3)+comb(n//2,3)
        # A shift of 2 is one full turn, so the third difference is 2.
        assert sum((1,-3,3,-1)[j]*sum(counts[:cap+1-2*j]) for j in range(4))==2
    vals=[F(-3,2),F(-1),F(0),F(1,2),F(2)]
    for h,s,e in product(vals,repeat=3):
        p=h*s-e
        d=e*p-4*h
        for plus in (True,False):
            a=matrix(plus,h,s,e)
            assert determinant(a)==e*p
            z=[[0,0]+[d*x for x in row] for row in adj(a)]+[row+[0,0] for row in a]
            assert mm(z,z)==scalar(e*p*d)
        # Congruences on the two principal opens, with denominators cleared.
        for plus,w,diag in [(False,s,(s*p,s*s*s*e)),(True,h,(h*p,h*h*h*e))]:
            change=[[w,-1],[0,w]]
            assert mm(mm(change,matrix(plus,h,s,e)),list(zip(*change)))==[[diag[0],0],[0,diag[1]]]
        left=[[s,0],[-e,s]]
        assert mm(mm(left,matrix(True,h,s,e)),list(zip(*left)))==[[s**3,0],[0,s*e*p]]
        branch_check(h,s,e)
        corner_check(h,s,e,p,d,z,nz(h,s,e))
        z=nz(h,s,e)
        assert mm(z,z)==scalar(e*p*d)
        # The six P rows of the four syzygies, with the constant rows first.
        a,b=e*s*d,-e*d
        n=[[-e,0,0,-a],[h,0,0,-b],[0,-h,-e,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
        assert mm([[h,e,0,0,0,e*p*d],[0,0,1,h,e,0]],n)==[[0]*4]*2
        assert mm(n,z)==[[e*p*d*x for x in row] for row in n[3:]]+n[:3]
    for s in vals:
        # Linear part in h,e by antisymmetric differences (degree <= 3).
        H=nz(1,s,0)
        B=[[F(x-y,2) for x,y in zip(r,t)] for r,t in zip(nz(0,s,1),nz(0,s,-1))]
        cubic=[[F(x-y,4)-v for x,y,v in zip(r,t,u)] for r,t,u in zip(nz(0,s,2),nz(0,s,-2),B)]
        E=[[x-y/3 for x,y in zip(r,t)] for r,t in zip(B,cubic)]
        assert mm(H,H)==mm(E,E)==scalar(0)
        assert mm(H,E)==[[-x for x in row] for row in mm(E,H)]
        assert abs(determinant([[r[0] for r in m] for m in (scalar(1),H,E,mm(H,E))]))==1
    for h,s in product(vals,repeat=2):
        branch_check(h,s,h*s)
        for plus in (True,False):
            c,r=(s,h) if plus else (h,s)
            assert matrix(plus,h,s,h*s)==[[c,c*r],[c*r,c*r*r]]
            assert adj(matrix(plus,h,s,h*s))==[[c*r*r,-c*r],[-c*r,c]]

def marked_fricke_check():
    # Coordinates (a,d,c3,c4,c5) for the b=0 representative. The two
    # component degrees give c1=a-d and c2=a-2d-c3-c4-c5.
    def coordinates(a,d,c3,c4,c5):
        return (a,)+(tuple(a-d-c for c in (a-2*d-c3-c4-c5,c3,c4,c5)))
    basis=[coordinates(*(int(i==j) for j in range(5))) for i in range(5)]
    assert abs(determinant(basis))==2 and all(sum(b)%2==0 for b in basis)
    # A hyperplane is counted up to sign.
    def root(a,d,coeffs):
        c=[coeffs.get(j,0) for j in range(1,6)]
        assert d+c[0]==2*d+sum(c[1:])==a
        v=coordinates(a,d,*c[2:])
        return max(v,tuple(-x for x in v))
    walls={root(2,3,{i:-1 for i in range(1,6)})}
    for i,j in combinations(range(2,6),2):
        walls.add(root(0,0,{i:1,j:-1}))
        walls.add(root(0,1,{1:-1,i:-1,j:-1}))
    for i in range(2,6):
        walls.add(root(1,1,{i:-1}))
        walls.add(root(1,2,{j:-1 for j in range(1,6) if j!=i}))
    # 2e0 represents ((1,-1),0), or ((2,0),h).
    assert walls=={(2,0,0,0,0)} | {
        tuple(int(k==i)+sign*int(k==j) for k in range(5))
        for i,j in combinations(range(5),2) for sign in (-1,1)}
    assert len(walls)==21
    # Contact identity and effectiveness. Bounds follow from r<=I2,
    # t<=I3 and 3n-r-t<=I1. Exclude the constant term here.
    def effective(I):
        m,a,b=I[1:]
        return {(n,r,t) for n in range((m+a+b)//3+1)
                for r in range(3*n-m-b,a+1) for t in range(3*n-m-r,b+1)
                if n-r>=0 and 2*n-r-t>=0 and n-r-t<=I[0] and (n,r,t)!=(0,0,0)}
    assert effective((1,1,0,0))=={(0,-1,0),(0,0,-1)}
    assert effective((0,0,1,1))=={(0,-1,1)}
    assert effective((2,0,0,0))==set()
    assert {v for v in effective((1,1,1,1)) if v[0]>0}=={(1,1,1)}
    # Polynomial identities of multidegree at most four in each variable.
    grid=range(-2,3)
    def double(h,s,e,z):
        P=e*(s*h-e)
        return z*z-P*(P-4*h)
    for s,x,y,w in product(grid,repeat=4):
        h=x+y
        a=s*x*y-2*w
        assert double(h,s,s*x,s*a)==4*s*s*(w*w-(s*w-x-y)*x*y)
        assert double(h,s,s*x,s*a)==s*s*(a*a-x*(h-x)*(s*s*x*(h-x)-4*h))
        e,t,b,h=x,s,w,y
        assert double(h,e*t,e,e*b)==e*e*(b*b-(t*h-1)*(e*e*(t*h-1)-4*h))
        assert double(F(b*b-e*e,4),0,e,e*b)==0
    # Move the critical point to infinity using f=abc+a^2+b^2+c^2-1.
    # At epsilon=0 the critical values are -1 (once), 3 (four times).
    # At c=+-2 there are two points each, with t=3/(1-epsilon*c).
    # At a=b=0 the two remaining roots are parametrized by q and 1/q.
    for j in range(4,55):
        q=F(1,j)
        eps=2*q/(1+q*q)
        for c in (q,1/q):
            assert 2*c-eps*(c*c+1)==0 and c*c!=4
            value=(c*c-1)/(1-eps*c)
            assert value==-(1+c*c)
            assert eps*eps*value==-4*c*c/(1+c*c)
        for c in (-2,2):
            value=3/(1-eps*c)
            # b=-(c/2) a, so ab+2c+eps*t=0 fixes a^2.
            a2=4+2*eps*value/c
            assert a2!=0 and -c*a2/2+2*c+eps*value==0
    print("OK: D5 index, 21 walls, four contact bounds, both charts, kernel and 51 critical pencils")

def fricke_cocore_check():
    # Weight n is minus winding. Compare endpoint and circle counts
    # with the two A-bases in weights (0,1), (2,3).
    def coeff(n):
        return 0 if n<0 else 1+n//2
    for n in range(129):
        assert coeff(n)+coeff(n-1)==n+1
        assert coeff(n-2)+coeff(n-3)==max(0,n-1)
    # C^2=m^2-1. Critical values other than the two vertices.
    for m in map(F,range(6,65)):
        c2=m*m-1
        for a in (m+2,m-2):
            r=c2/a
            assert 2*m-r-c2/r == -3/a
            assert (1<r and (r*r<c2)==(a>m))
        for x,y,u in product([F(0),F(1,2),F(-2)],repeat=3):
            if not u:
                continue
            c=m+u
            t=((x*x+y*y)*c+2*(x*x-y*y)+c*c-1)/(1-c/m)
            v=-t/m-u-x*x-y*y-2*m
            assert u*v==c2+(m+2)*x*x+(m-2)*y*y
            assert (u+v)**2-(u-v)**2==4*u*v
            assert -t/m==x*x+y*y+u+v+2*m
    # At s=0, verify the kernel map also on the conductor and the origin.
    for h,e in product(range(-4,5),repeat=2):
        b2=4*h+e*e
        assert e*e*b2==(-e*e)*(-e*e-4*h)
        for s in range(-3,4):
            assert abs(determinant([[1,s,0,0],[0,0,0,1],
                                    [1,0,0,0],[0,0,s,-1]]))==s*s
    print("OK: Fricke cone determinant, normalization, 129 weights, 59 real parameters")

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O")
    fricke_cocore_check()
    marked_fricke_check()
    fricke_check()
    d4_modules_check()
    print("OK: computations/fricke.py")

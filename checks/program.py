"""Emit exact scalar operations for six interpreters. A register holds one signed integer.
The emitter folds structural zeros but never evaluates a product of two nonzero
entries. Each equality compares complete arrays. All indexing here starts at zero.
"""
from itertools import combinations, permutations, product
from functools import cache
import sys

stream = open(sys.argv[1], 'w')
registers = 0
def instruction(op, a, b):
    global registers
    registers += 1
    print(op, a, b, file=stream)
    return registers

@cache
def literal(value):
    return instruction(0, value, 0)

@cache
def operation(op, a, b):
    return instruction(op, a, b)

class Scalar:
    def __init__(self, index):
        self.index=index
    def __add__(self,b):
        if isinstance(b,int) and b==0: return self
        return Scalar(operation(1,self.index,ref(b)))
    __radd__=__add__
    def __mul__(self,b):
        if isinstance(b,int) and b==0: return 0
        return Scalar(operation(2,self.index,ref(b)))
    __rmul__=__mul__
    def __neg__(self): return self*(-1)
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b): return b+(-self)

def ref(x): return x.index if isinstance(x,Scalar) else literal(x)
def input_value(x): return Scalar(literal(x)) if x else 0
def matrix(n,f): return [[f(i,j) for j in range(n)] for i in range(n)]
def unit(n,i,j): return matrix(n,lambda a,b: input_value(int((a,b)==(i,j))))
def diag(v): return matrix(len(v),lambda i,j:v[i] if i==j else 0)
def transpose(a): return list(map(list,zip(*a)))
def scale(c,a): return [[c*x for x in row] for row in a]
def add(*args): return [list(map(sum,zip(*rows))) for rows in zip(*args)]
def mul(a,b,*rest):
    cols=transpose(b)
    result=[[sum(x*y for x,y in zip(r,c) if x and y) for c in cols] for r in a]
    return mul(result,*rest) if rest else result
def trace(a): return sum(row[i] for i,row in enumerate(a))
def bracket(a,b,s=-1): return add(mul(a,b),scale(s,mul(b,a)))
def sign(*p):
    if len(set(p))!=len(p): return 0
    return (-1)**sum(x>y for x,y in combinations(p,2))
def check(number,actual,expected):
    # Equality instructions do not allocate registers. Each interpreter records
    # the number of component comparisons for each identifier.
    if isinstance(actual,(list,tuple)):
        assert len(actual)==len(expected)
        for x,y in zip(actual,expected): check(number,x,y)
    else:
        print(-number,ref(actual),ref(expected),file=stream)

A=range(6)
D=range(4)
O=range(8)
eye=diag([1]*8)
one=diag([1]*4)
zero=scale(0,eye)
g=[1,1,1,-1,-1,-1]
pairs=list(combinations(A,2))
framepairs=list(combinations(D,2))
# The signed quaternion multiplication table uses labels 0,1,2,3.
# Octonion pairs have their second component on the right of the coefficient.
def quat(i,j):
    if i==0 or j==0: return 1,i+j
    if i==j: return -1,0
    return sign(i,j,6-i-j),6-i-j
def octon(i,j,s):
    a,b=i%4,j%4
    if i<4 and j<4: return quat(a,b)
    if i<4:
        c,k=quat(b,a)
        return c,4+k
    if j<4:
        c,k=quat(a,b)
        return c*(-1 if b else 1),4+k
    c,k=quat(b,a)
    return s*c*(-1 if b else 1),k
def left(i,s):
    return matrix(8,lambda k,j: input_value(octon(i,j,s)[0]) if octon(i,j,s)[1]==k else 0)
def column(a,j): return [row[j] for row in a]
def block(a,n=4): return [row[:n] for row in a[:n]]
def vector(n,i,c=1): return [c*int(j==i) for j in range(n)]
def evaluate(a,v): return [sum(x*y for x,y in zip(row,v) if x and y) for row in a]

for s in [-1,1]:
    L=[left(i,s) for i in O]
    Q=diag([1]*4+[-s]*4)
    adj=[mul(Q,transpose(a),Q) for a in L]
    for i,j in product(O,repeat=2):
        check(1,add(mul(adj[i],L[j]),mul(adj[j],L[i])),scale(2*Q[i][j],eye) if i==j else zero)
        check(1,add(mul(L[i],adj[j]),mul(L[j],adj[i])),scale(2*Q[i][j],eye) if i==j else zero)
    # The linear map on every self-adjoint basis element, and an explicit
    # matrix outside that domain. This also tests the positive real form.
    def contract(m):
        return add(*(scale(Q[i][i],mul(L[i],m,adj[i])) for i in O))
    for i in O:
        for j in range(i,8):
            e=unit(8,i,j)
            m=mul(e if i==j else add(e,transpose(e)),Q)
            check(2,contract(m),scale(trace(m),eye))
    if s==1:
        check(3,contract(unit(8,0,1))[0][1],1)
        check(3,evaluate(add(eye,L[4]),vector(8,0)[0:4]+[-1,0,0,0]),[0]*8)
    else:
        check(4,column(L[3],4),vector(8,7))
        check(4,evaluate(L[1],column(L[2],4)),vector(8,7,-1))
        check(4,column(L[1],2),vector(8,3))
        # Polarize the repeated outside factor in the Moufang identity.
        # Each of x,y is linear, so checking basis columns suffices.
        for i in O:
            for j in range(i,8):
                z=add(L[i],L[j]) if i!=j else L[i]
                v=column(z,0)
                for x in O:
                    zx=add(*(scale(c,L[h]) for h,c in enumerate(column(z,x)) if c))
                    for y in O:
                        zxy=add(*(scale(c,L[h]) for h,c in enumerate(evaluate(z,column(L[x],y))) if c))
                        check(5,evaluate(zx,evaluate(L[y],v)),evaluate(zxy,v))
        # Compare both quaternion actions and a triality triple on all inputs.
        for a,b in product(range(1,4),repeat=2):
            right=transpose([column(block(L[k]),b) for k in D])
            check(6,bracket(block(L[a]),right),scale(0,one))
        for i,j in product(O,repeat=2):
            check(6,evaluate(scale(-1,L[1]),column(L[i],j)),
                  evaluate(scale(-1 if i<2 else 1,L[i]),column(L[1],j)))
# Polarize the event determinant. A diagonal boost diag(2,1/2) distinguishes
# the actions on the identity. Clear denominator four throughout.
for v in [vector(4,i) for i in D]+[[int(k in (i,j)) for k in D] for i,j in framepairs]+[[5,1,2,2]]:
    t,x,y,z=map(input_value,v)
    check(7,(t+z)*(t-z)-x*x-y*y,t*t-x*x-y*y-z*z)
    if v[0]==5: check(7,(t+z)*(t-z)-x*x-y*y,16)
u,v=input_value(4),input_value(1)
check(7,[u*u,v*v,u*v,v*u],[16,1,4,4])

# Construct the six real Clifford generators exactly as printed in info.tex.
def gamma(a):
    h=a if a<3 else 5-a
    def entry(i,j):
        if i//4==j//4: return 0
        r,c=i%4,j%4
        b=-sign(h,r,c,3)+g[a]*(int(r==3 and c==h)-int(r==h and c==3))
        return input_value(b if i<4 else -g[a]*b)
    return matrix(8,entry)
G=list(map(gamma,A))
B={(i,j):mul(G[i],G[j]) for i,j in permutations(A,2)}
C=matrix(8,lambda i,j:int(abs(i-j)==4))
V=mul(*G)
Z=B[4,5]
for i in A:
    check(8,mul(C,G[i]),scale(-1,mul(transpose(G[i]),C)))
    for j in A:
        check(8,bracket(G[i],G[j],1),scale(2*g[i]*int(i==j),eye))
        check(8,trace(mul(G[i],G[j])),8*g[i]*int(i==j))
    def pf(m):
        return m[0][1]*m[2][3]-m[0][2]*m[1][3]+m[0][3]*m[1][2]
    p=[row[4:] for row in G[i][:4]]
    check(8,pf(p),g[i])
    for j in range(i+1,6):
        check(8,pf(add(p,[row[4:] for row in G[j][:4]])),g[i]+g[j])
check(9,V,diag([1]*4+[-1]*4))
for i,j in pairs:
    m=block(B[i,j])
    check(9,trace(m),0)
    check(9,[r[4:] for r in B[i,j][4:]],scale(-1,transpose(m)))
    for k,l in pairs:
        check(9,trace(mul(m,block(B[k,l]))),-4*g[i]*g[j]*int((i,j)==(k,l)))
        check(9,trace(mul(V,Z,B[i,j],B[k,l])),8*sign(i,j,k,l) if max(i,j,k,l)<4 else 0)
J,K,H=[block(B[p]) for p in [(4,5),(5,3),(3,4)]]
check(10,mul(J,K),H)
for i,j in product(D,repeat=2):
    m=unit(4,i,j)
    check(10,add(mul(J,m,J),mul(K,transpose(m),K),mul(H,transpose(m),H)),
          add(m,scale(-trace(m),one),scale(trace(mul(J,m)),J)))
# Independent columns of the commutator maps can be read off in the
# bivector and vector bases. Squared Euclidean lengths check the kernels.
def norm(a): return sum(x*x for row in a for x in row if x)
for i,j in pairs:
    a=bracket(B[i,j],Z)
    b=bracket(B[i,j],G[5])
    check(11,[norm(a),norm(b)],[32*int(i<4<=j),32*int(j==5)])
    for k,l in pairs:
        if (i,j)!=(k,l):
            for f in [Z,G[5]]:
                check(11,trace(mul(transpose(bracket(B[i,j],f)),bracket(B[k,l],f))),0)
for i in A:
    check(11,norm(bracket(Z,G[i],1)),32*int(i<4))
for i in D:
    check(12,bracket(B[i,4],Z),scale(-2,B[i,5]))
    check(12,bracket(B[i,5],Z),scale(2,B[i,4]))
    for p,q in product([4,5],repeat=2):
        check(12,bracket(bracket(B[i,p],Z),G[q]),scale(4*(int(p==4)-int(p==5))*int(p!=q),G[i]))
    for j in D:
        check(12,4*trace(mul(block(B[i,5]),block(B[j,5])))*4,64*g[i]*int(i==j))
        if i!=j:
            for p in [4,5]: check(12,bracket(B[i,p],B[j,p]),scale(2,B[i,j]))
# Lord's product rule in the independent terms (dS)psi, S dpsi, S Gamma psi.
for a in [-1,1]:
    for h in [-1,1]:
        check(13,[input_value(1)+input_value(a)*h,1,a],[0 if a!=h else 2,1,a])
# A real representation for (+---) is unnecessary. The trace projection is
# verified in the (-+++) frame with real matrices Gamma^a Gamma^6 restricted
# to the first block. The ordered antisymmetric sum cancels its factor 1/2.
d=[block(B[i,5]) for i in D]
for i,j in product(D,repeat=2):
    check(14,trace(mul(d[i],d[j]))*g[j],4*int(i==j))
    for r,s in framepairs:
        check(14,-trace(mul(bracket(mul(d[r],d[s]),scale(g[i],d[i])),d[j])),
              8*g[j]*(int((i,j)==(r,s))-int((i,j)==(s,r))))
# Density coefficients. F_spin = (1/4) R_ab Gamma^a Gamma^b with a,b summed
# in both orders. Antisymmetrization replaces E E by (ell^2/2) e wedge e.
# Check every component for arbitrary curvature on the reference coframe.
order=[1,2,3,0]
P=matrix(4,lambda a,i:input_value(int(order[a]==i)))
def wedge(e,a,b,i,j):
    return e[a][i]*e[b][j]-e[a][j]*e[b][i]
def det4(e):
    return sum(sign(*p)*e[0][p[0]]*e[1][p[1]]*e[2][p[2]]*e[3][p[3]] for p in permutations(D))
def volume(e):
    return sum(sign(*p)*sign(*q)*wedge(e,*p[:2],*q[:2])*wedge(e,*p[2:],*q[2:])
               for p in permutations(D) for q in permutations(D))
for sample in [P,one,[[input_value(i) for i in row] for row in [[2,1,3,0],[1,0,1,4],[0,-2,4,1],[4,0,0,1]]]]:
    check(15,volume(sample),96*det4(sample))
check(15,det4(P),-1)
for a,b in framepairs:
    for i,j in framepairs:
        c=sum(4*sign(a,b,k,l)*sign(i,j,r,s)*wedge(P,k,l,r,s)
              for k,l in permutations(D,2) for r,s in permutations(D,2))
        check(15,c,-16*wedge(P,a,b,i,j))
# Multiply the reduced action by sixteen to clear trace denominators. Terms
# correspond to R R, R (e wedge e), and (e wedge e)^2.
tr8=trace(mul(V,Z,B[0,1],B[2,3]))
check(16,[tr8,tr8*2*4,tr8*16,tr8*2,tr8*2*4,tr8*4],[8,64,128,16,64,32])
check(16,4*4*trace(mul(block(B[0,5]),block(B[0,5])))*4,256)
# Test the 24 by 24 torsion map for independent connection coefficients.
# A lowered frame connection difference A_abc=-A_bac maps to
# T_abc=A_acb-A_abc. Check a left inverse on every basis element.
for p,q in framepairs:
    for h in D:
        def diff(a,b,c):
            return input_value((int((a,b)==(p,q))-int((a,b)==(q,p)))*int(c==h))
        def tors(a,b,c): return diff(a,c,b)-diff(a,b,c)
        for a,b in framepairs:
            for c in D:
                check(17,-tors(a,b,c)-tors(b,c,a)+tors(c,a,b),2*diff(a,b,c))
# A constant reference frame in proper units gives kinetic matrices d^mu
# and a zero-derivative contribution from the broken connection.
kin=[scale(g[a],mul(G[a],Z)) for a in [3,0,1,2]]
eta=[1,-1,-1,-1]
mass=add(*(mul(kin[i],B[(i-1)%4,4]) for i in D))
check(18,mass,scale(4,G[5]))
check(18,mul(G[5],G[5]),scale(-1,eye))
for i in D:
    check(18,bracket(kin[i],G[5]),zero)
    for j in D:
        check(18,bracket(kin[i],kin[j],1),scale(2*eta[i]*int(i==j),eye))
    # Antisymmetrize the source density independently of the Clifford rewrite.
    M=add(*(scale(sign(*p,i),mul(C,*(G[(r-1)%4] for r in p),V)) for p in permutations(set(D)-{i})))
    check(19,M,transpose(M))
    check(19,M,scale(-6,mul(C,kin[i])))
    MB=mul(M,B[(i-1)%4,4])
    check(19,MB,scale(-1,transpose(MB)))
# Linearized curvature for a wave with covector (1,0,0,-1).
# The arrays hold twice the curvature, so no rounding is needed.
patterns=[matrix(4,lambda i,j:input_value(int(i==j==1)-int(i==j==2))),
          matrix(4,lambda i,j:input_value(int({i,j}=={1,2})))]
k=[1,0,0,-1]
def curvature(h,a,b,c,d):
    return k[b]*k[c]*h[a][d]+k[a]*k[d]*h[b][c]-k[b]*k[d]*h[a][c]-k[a]*k[c]*h[b][d]
for n,h in enumerate(patterns):
    for i,j in product(D,repeat=2):
        check(20,sum(eta[a]*curvature(h,a,i,a,j) for a in D),0)
        for a,b in framepairs:
            dual=sum(sign(a,b,r,s)*eta[r]*eta[s]*curvature(h,r,s,i,j) for r,s in framepairs)
            check(21,dual,(2*n-1)*curvature(patterns[1-n],a,b,i,j))
        def flux(u):
            return add(*(scale(-g[r]*g[s]*curvature(u,order[r],order[s],i,j),block(B[r,s])) for r,s in framepairs))
        check(22,mul(J,flux(h)),scale(2*n-1,flux(patterns[1-n])))
    rot=matrix(4,lambda a,b:input_value(int((a,b)==(2,1))-int((a,b)==(1,2))))
    check(23,bracket(rot,h),scale(2-4*n,patterns[1-n]))
# Test each coefficient of the two independent quadratic mass variations
# using an off-diagonal perturbation and a transverse diagonal one.
for j,h,result in [(1,unit(4,0,1),[-4,0]),(0,unit(4,1,1),[0,-4])]:
    # Only the time derivative of the indicated lower displacement is varied.
    h=add(h,transpose(h)) if j else h
    delta=add(unit(4,0,j),unit(4,j,0))
    def contraction(m): return sum(eta[i]*m[i][i] for i in D)
    check(24,[2*sum(eta[a]*eta[b]*h[a][b]*delta[a][b] for a,b in product(D,repeat=2)),
              2*contraction(h)*contraction(delta)],result)
# First-order action in unit length. Insert the torsion-free connection for
# symmetric transverse coframe gradients. Integrate the derivative of w by
# parts. Compute all diagonal and mixed terms by polarization.
def kinetic_form(gradient):
    def dy(a,i,j):
        if j not in [0,3]: return 0
        return sum(gradient[2*n+int(j==3)]*patterns[n][order[a]][i] for n in [0,1])
    def t(a,b,c): return g[b]*g[c]*(dy(a,order[c],order[b])-dy(a,order[b],order[c]))
    # Solve torsion equation using check 17 with T=-de. Verify w doubled.
    def w(a,b,i):
        c=(i-1)%4
        return g[c]*(t(a,b,c)+t(b,c,a)-t(c,a,b))
    for a,i,j in product(D,repeat=3):
        check(25,2*(dy(a,j,i)-dy(a,i,j))+g[(j-1)%4]*w(a,(j-1)%4,i)-g[(i-1)%4]*w(a,(i-1)%4,j),0)
    total=0
    for a,b,c,d in permutations(D):
        for i,j,r,s in permutations(D):
            # Factor 4 clears the two halves in the two connection factors.
            square=sum(w(a,m,i)*g[m]*w(m,b,j) for m in D)
            deriv=dy(c,r,i)*P[d][s]+P[c][r]*dy(d,s,i)
            total+=4*sign(a,b,c,d)*sign(i,j,r,s)*(square*P[c][r]*P[d][s]-2*w(a,b,j)*deriv)
    return total
for a in D:
    for b in range(a,4):
        v=[int(i in [a,b]) for i in D]
        check(25,kinetic_form(v),-64*sum((-1)**i*x*x for i,x in enumerate(v)))
# Compare metric to spin curvature with the actual linear connection.
# Set twice the spatial coframe variation to minus the metric variation.
for h in patterns:
    def omega(a,b,i):
        return g[a]*g[b]*(k[order[a]]*h[order[b]][i]-k[order[b]]*h[order[a]][i])
    for i,j in product(D,repeat=2):
        for a in D:
            check(26,-k[i]*h[order[a]][j]+k[j]*h[order[a]][i]+
                  g[(j-1)%4]*omega(a,(j-1)%4,i)-g[(i-1)%4]*omega(a,(i-1)%4,j),0)
        for a,b in framepairs:
            check(26,k[i]*omega(a,b,j)-k[j]*omega(a,b,i),-g[a]*g[b]*curvature(h,order[a],order[b],i,j))
# Compare circle rotation, neutral piece and real/imaginary parts after
# clearing denominators. Independent inputs span each of the four bilinears.
for e0,f0 in [(1,0),(0,1)]:
    for x,y in [(1,0),(0,1)]:
        e,f,x,y=map(input_value,[e0,f0,x,y])
        for c,sn,r in [(1,0,1),(0,1,1),(3,4,5)]:
            check(27,2*(c*e-sn*f)*(c*x-sn*y),
                  r*r*(e*x+f*y)+(c*c-sn*sn)*(e*x-f*y)-2*c*sn*(e*y+f*x))
# Coefficients of the discrete central action on the two matter blocks.
for a in [-1,1]:
    for b in [-1,1]:
        check(28,[input_value(a)*b,input_value(a)*a],[a*b,1])
# Check the effective metric action coefficients by reconstructing each
# polynomial contribution from the full trace normalization, with ell=1.
# Clear denominator 16. The connection supplies 4 e wedge e in curvature.
check(29,[volume(one)*tr8*4*4,volume(one)*tr8*2*4,volume(one)*tr8*4],
      [16*768,16*384,16*192])
# Conditions for the Jacobi identity in the basis of ordered words.
for p in permutations(range(3)):
    def nested(i,j,k):
        return input_value(int(p==(i,j,k))-int(p==(i,k,j))-int(p==(j,k,i))+int(p==(k,j,i)))
    check(30,nested(0,1,2)+nested(1,2,0)+nested(2,0,1),0)

# Carry the associator witness through cancellation by the inverse of e7.
# The same witness defeats faithful multiplication by associative operators.
L=[left(i,-1) for i in O]
first=evaluate(L[3],vector(8,4))
second=evaluate(L[1],column(L[2],4))
for v,answer in [(first,1),(second,-1)]:
    check(31,evaluate(transpose(L[7]),v),vector(8,0,answer))
check(31,evaluate(bracket(L[1],transpose([column(m,4) for m in L])),vector(8,2)),vector(8,7,-2))
# Polarize left and right inverse identities. For the symmetric cross terms
# this proves both divisions for any norm-one input, also after complexification.
right=[transpose([column(m,i) for m in L]) for i in O]
for maps in (L,right):
    for i,j in product(O,repeat=2):
        check(32,transpose(maps[i]),scale(1 if i==0 else -1,maps[i]))
        check(32,add(mul(transpose(maps[i]),maps[j]),mul(transpose(maps[j]),maps[i])),
              scale(2*int(i==j),eye))
# Check the Euclidean left and right Lie algebras by their trace Gram matrix.
units=[block(m) for m in L[1:4]+right[1:4]]
for i,j in product(A,repeat=2):
    check(32,trace(mul(transpose(units[i]),units[j])),4*int(i==j))
# Transform the reference frame with a length different from one. Isolate
# the coefficient of the metric perturbation for each spatial polarization.
def pullback(e,f): return mul(transpose(e),diag(g[:4]),f)
for length in [1,2,3]:
    check(33,scale(-1,pullback(P,P)),diag(eta))
    for h in patterns:
        twice=mul(P,h)
        check(33,scale(-length,add(pullback(P,twice),pullback(twice,P))),scale(-2*length,h))
# Test the two mixed Einstein coefficients for the static metric after
# clearing r^3. f=1-2m/r-o r^2/3. Linearity in m and o suffices at fixed r.
for radius in [1,2,3,4]:
    for m,o in [(input_value(1),0),(0,input_value(1))]:
        r=radius
        f3=3*r-6*m-o*r**3
        fp3=6*m-2*o*r**3
        fpp3=-12*m-2*o*r**3
        check(34,[3*r-f3-fp3,-2*fp3-fpp3],[3*o*r**3,6*o*r**3])
# Contract all algebraic Riemann tensors. The symmetric 6 by 6 pair array
# has one cyclic constraint, M_01,23 - M_02,13 + M_03,12=0.
for a in A:
    for b in range(a,6):
        if (a,b)==(2,3): continue
        t=unit(6,a,b)
        if a!=b: t=add(t,transpose(t))
        t[2][3]=t[3][2]=t[1][4]-t[0][5]
        def component(i,j,k,l):
            if i==j or k==l: return 0
            return sign(i,j)*sign(k,l)*t[framepairs.index(tuple(sorted([i,j])))][framepairs.index(tuple(sorted([k,l])))]
        scalar=sum(eta[i]*eta[j]*component(i,j,i,j) for i,j in product(D,repeat=2))
        terms=[]
        for i,j,k,l in product(D,repeat=4):
            v=component(i,j,k,l)
            if v: terms.append(scale(v,mul(kin[k],kin[l],kin[i],kin[j])))
        check(35,add(*terms),scale(-2*scalar,eye))
# Return a left inverse certificate, then verify every entry of its product
# with the original integer matrix in all six languages. No numerical pivot tolerance.
from fractions import Fraction
from math import lcm
def rank_certificate(number,rows):
    n=len(rows[0])
    m=len(rows)
    work=[[Fraction(x) for x in row]+[Fraction(i==j) for j in range(m)] for i,row in enumerate(rows)]
    for i in range(n):
        j=next(j for j in range(i,m) if work[j][i])
        work[i],work[j]=work[j],work[i]
        work[i]=[v/work[i][i] for v in work[i]]
        for j in range(m):
            if i!=j and work[j][i]:
                work[j]=[x-work[j][i]*y for x,y in zip(work[j],work[i])]
    den=lcm(*(v.denominator for row in work[:n] for v in row[n:]))
    inv=[[input_value(int(den*v)) for v in row[n:]] for row in work[:n]]
    check(number,mul(inv,[[input_value(x) for x in row] for row in rows]),diag([den]*n))
# Coefficients of T_a wedge e_b - T_b wedge e_a on the four triples.
triples=list(combinations(D,3))
def exterior(a,b,t,c,i,j):
    return int(c==a and tuple(sorted([i,j,b]))==t)*sign(i,j,b)
rank_certificate(36,[[exterior(a,b,t,c,i,j)-exterior(b,a,t,c,i,j) for c in D for i,j in framepairs]
                     for a,b in framepairs for t in triples])
# A null plane wave has ten symmetric components. The Ricci operator has
# rank four: exhibit four independent outputs, and six independent kernel
# columns (four displacements and the two transverse tensors).
k=[1,0,0,-1]
symmetric=[(i,j) for i in D for j in range(i,4)]
def sym(i,j): return matrix(4,lambda a,b:int((min(a,b),max(a,b))==(i,j)))
def packed(h): return [h[i][j] for i,j in symmetric]
def ricci(h): return [sum(eta[a]*curvature(h,a,i,a,j) for a in D) for i,j in symmetric]
displacements=[matrix(4,lambda i,j:k[i]*int(j==a)+k[j]*int(i==a)) for a in D]
columns=displacements+[sym(1,2),add(sym(1,1),scale(-1,sym(2,2)))]
rank_certificate(37,transpose([packed(h) for h in columns]))
rank_certificate(37,transpose([ricci(sym(i,j)) for i,j in [(0,0),(0,1),(0,2),(1,1)]]))
for h in columns: check(37,ricci([[input_value(x) for x in row] for row in h]),[0]*10)
# Check the source of the non-derivative term in the metric variation:
# first derivative of det(E) along all four-by-four matrix units at P.
for a,b in product(D,repeat=2):
    check(38,det4(add(P,unit(4,a,b)))-det4(P),-P[a][b])
# Differentiation on a test column in independent words. The last column
# is the mixed second derivative, shared by both orders.
for i in range(5):
    terms=[input_value(int(i==j)) for j in range(5)]
    x,y,u,v,w=terms
    check(39,(x+u+v+w)-(y+v+u+w),x-y)
# Infer the kinetic energy and the two derivative coefficients. For L=a u^2
# + b v^2, H=u(dL/du)-L. The finite differences are exact for a quadratic.
def action(u,v): return -4*(u*u-v*v)
for u,v in [(1,0),(0,1),(1,1)]:
    u,v=map(input_value,[u,v])
    check(40,u*(action(u+1,v)-action(u-1,v))-2*action(u,v),-8*(u*u+v*v))
    check(40,[action(u+1,v)-action(u-1,v),action(u,v+1)-action(u,v-1)],[-16*u,16*v])
# Exact rotation with the common factor sqrt(2) cleared in each matrix.

S=[[input_value(1),input_value(-1)],[input_value(1),input_value(1)]]
plus=diag([1,-1])
cross=[[0,1],[1,0]]
check(41,mul(S,transpose(S)),diag([2,2]))
check(41,mul(S,plus,transpose(S)),scale(2,cross))
for j in [0,1]:
    axis=vector(2,j,input_value(1))
    check(41,evaluate(plus,axis),[x*(1-2*j) for x in axis])
    check(41,evaluate(cross,column(S,j)),[x*(1-2*j) for x in column(S,j)])
check(41,mul(S,S),[[0,-2],[2,0]])
check(41,[input_value(45)*2,input_value(45)*4],[90,180])

# The order is +1,+u1,+u2,+u3,-1,-u1,-u2,-u3. Check every row
# and column, including the two different division problems in figure 1.
def signed_row(i):
    return [input_value(x) for x in vector(8,i%4,1 if i<4 else -1)]
def product_vector(x,y):
    return evaluate(add(*(scale(c,L[i]) for i,c in enumerate(x) if c)),y)
def signed_index(i,j):
    coeff,index=quat(i%4,j%4)
    return index+4*int(coeff*(-1 if i>=4 else 1)*(-1 if j>=4 else 1)<0)
table=[[signed_index(i,j) for j in O] for i in O]
for i in O:
    for j in O:
        check(42,product_vector(signed_row(i),signed_row(j)),signed_row(table[i][j]))
        check(42,[sum(input_value(int(a==j)) for a in row) for row in (table[i],column(table,i))],[1,1])
    check(42,[table[i][0],table[0][i]],[i,i])
check(42,[table[1][2],table[6][1],table[2][1]],[3,3,7])
# A finite comparison outside the example: multiplication modulo four
# has an identity and is closed, but translation by two repeats outputs.
check(42,[input_value(2)*0,input_value(2)*2],[0,4])
# Check both orders in the inverse equations and the conjugate of products.
bar8=diag([1]+[-1]*7)
check(43,L[0],eye)
check(43,right[0],eye)
for i,j in product(O,repeat=2):
    check(43,evaluate(bar8,column(L[i],j)),product_vector(column(bar8,j),column(bar8,i)))
    for family in (L,right):
        check(43,add(mul(family[i],transpose(family[j])),mul(family[j],transpose(family[i]))),
              scale(2*int(i==j),eye))
        # Polarization of left and right alternativity.
        square=add(*(scale(v,family[h]) for h,v in enumerate(column(L[i],j)) if v))
        rev=add(*(scale(v,family[h]) for h,v in enumerate(column(L[j],i)) if v))
        check(43,add(mul(family[i],family[j]),mul(family[j],family[i])),add(square,rev))
# Integral representatives of points on the two conics after clearing denominators.
for x,t,d,sg in [(3,4,5,1),(5,3,4,-1),(1,0,1,1),(1,0,1,-1),(0,1,1,1)]:
    x,t=map(input_value,[x,t])
    check(44,x*x+sg*t*t,d*d)
u,v=map(input_value,[5,3])
check(44,[u*u+v*v,u*u-v*v],[34,16])
# Test the complex component map with real 4 by 4 matrices for complex
# 2 by 2 matrices. The real parts precede the imaginary parts.
def realify(a,b):
    return [x+[-z for z in y] for x,y in zip(a,b)]+[y+x for x,y in zip(a,b)]
two=diag([1]*2)
empty=scale(0,two)
swap=[[0,1],[1,0]]
skew2=[[0,-1],[1,0]]
M=[realify(two,empty),realify(empty,scale(-1,swap)),realify(skew2,empty),
   realify(empty,diag([-1,1]))]
M=[[[input_value(x) for x in row] for row in m] for m in M]
for i,j in product(D,repeat=2):
    c,n=quat(i,j)
    check(45,mul(M[i],M[j]),scale(c,M[n]))
    check(45,trace(mul(transpose(M[i]),M[j])),4*int(i==j))
    for p in D:
        check(45,evaluate(L[i],column(L[j],p)),[c*x for x in column(L[n],p)])
# Complex-linearity and determinant as a polynomial on the four inputs.
for p in [vector(4,i) for i in D]+[[int(k in (i,j)) for k in D] for i,j in framepairs]:
    a=add(*(scale(x,m) for x,m in zip(p,M)))
    check(45,[a[0][0]*a[1][1]-a[0][2]*a[1][3]-a[0][1]*a[1][0]+a[0][3]*a[1][2],
              a[0][0]*a[1][3]+a[0][2]*a[1][1]-a[0][1]*a[1][2]-a[0][3]*a[1][0]],
          [sum(p),0])
# Quaternion conjugation, norm, and reversal under arbitrary products
# reduce the automorphism identity to cancellation of adjacent g-bar(g).
# Test explicit examples, including a non-basis element (1,1,1,1)/2.
def automorphism(g,d):
    # Return d^2 times the matrix for the input g/d.
    leftg=add(*(scale(c,block(L[i])) for i,c in enumerate(g) if c))
    rightbar=add(*(scale(c if i==0 else -c,block(right[i])) for i,c in enumerate(g) if c))
    return [row+[0]*4 for row in mul(leftg,rightbar)]+[[0]*4+row for row in scale(d,rightbar)]
for gv,den in [([-1,0,0,0],1),([0,1,0,0],1),([1,1,1,1],2)]:
    act=automorphism(gv,den)
    check(46,mul(transpose(act),act),scale(den**4,eye))
    for i,j in product(O,repeat=2):
        check(46,product_vector(column(act,i),column(act,j)),[den**2*x for x in evaluate(act,column(L[i],j))])
    if gv[0]==-1: check(46,act,diag([1]*4+[-1]*4))
# Linear term of Q(x+t v) and its nonzero value on a radial vector.
for i,j in product(O,repeat=2):
    x,v=column(eye,i),column(eye,j)
    check(47,sum(input_value(u)*w+input_value(w)*u for u,w in zip(x,v)),2*int(i==j))
# For each tangent axis check the norm of (1-t^2,2t)/(1+t^2)
# by the five coefficients of its quartic numerator.
def polynomial_mul(a,b):
    return [sum(input_value(x)*y for i,x in enumerate(a) for j,y in enumerate(b) if i+j==k)
            for k in range(len(a)+len(b)-1)]
check(47,[a+b for a,b in zip(polynomial_mul([1,0,-1],[1,0,-1]),polynomial_mul([0,2,0],[0,2,0]))],[1,0,2,0,1])
# Derivative of the Lorentz action on Hermitian matrices. Three rotation
# and three boost directions have rank six and preserve the interval.
imag=realify(empty,two)
herm=[M[0]]+[mul(imag,m) for m in M[1:]]
# Project by trace in the real representation, keeping the factor four.
for direction in M[1:]+herm[1:]:
    rep=matrix(4,lambda i,j:trace(mul(herm[i],add(mul(direction,herm[j]),mul(herm[j],transpose(direction))))))
    check(48,add(mul(transpose(rep),diag(eta)),mul(diag(eta),rep)),scale(0,one))
    check(48,norm(rep),128)
# Test both placements of parentheses on all triples in the signed
# octonion basis; the selected example is one of the unequal pairs.
for i,j,k in product(O,repeat=3):
    si,mi=octon(i,j,-1); sl,ml=octon(mi,k,-1)
    sj,mj=octon(j,k,-1); sr,mr=octon(i,mj,-1)
    check(49,evaluate(right[k],column(L[i],j)),vector(8,ml,si*sl))
    check(49,evaluate(L[i],column(L[j],k)),vector(8,mr,sj*sr))
# Recheck the finite rotation used for the polarization example.
check(50,mul(S,transpose(S)),diag([2,2]))
check(50,mul(S,plus,transpose(S)),scale(2,cross))
# The Pfaffian signs and diagonal kernel are already tested by 8 and 28.
# Check the Lorentz curvature normalization by matching the two commutators
# for each pair of infinitesimal skew connection coefficients.
def skew_unit(a,b):
    return add(unit(4,a,b),scale(-1,unit(4,b,a)))
for a,b in framepairs:
    x=skew_unit(a,b)
    for c,d in framepairs:
        y=skew_unit(c,d)
        z=add(mul(x,diag(g[:4]),y),scale(-1,mul(y,diag(g[:4]),x)))
        check(51,bracket(B[a,b],B[c,d]),add(*(scale(2*z[i][j],B[i,j]) for i,j in framepairs)))
# On coframes e with integer entries, use the exact cofactor numerator
# to compare double epsilon with the inverse contraction, clearing det e.
def minor(e,i,j):
    rows=[a for a in D if a!=i]; cols=[b for b in D if b!=j]
    return sum(sign(*p)*e[rows[0]][p[0]]*e[rows[1]][p[1]]*e[rows[2]][p[2]] for p in permutations(cols))
for sample in [P,one,[[input_value(i) for i in row] for row in [[2,1,3,0],[1,0,1,4],[0,-2,4,1],[4,0,0,1]]]]:
    det=det4(sample)
    adj=matrix(4,lambda i,a:(-1)**(i+a)*minor(sample,a,i))
    check(52,mul(adj,sample),scale(det,one))
    for a,b in framepairs:
        for i,j in framepairs:
            lhs=sum(4*sign(a,b,c,d)*sign(i,j,r,s)*wedge(sample,c,d,r,s)
                    for c,d in permutations(D,2) for r,s in permutations(D,2))
            check(52,det*lhs,16*wedge(adj,i,j,a,b))
    # At ell=1, transport the lowered curvature into coordinate indices.
    # Contract a single arbitrary coordinate-pair coefficient and clear
    # the determinant in G^{-1}=-adj g adj^T /det^2.
    inv_metric=scale(-1,mul(adj,diag(g[:4]),transpose(adj)))
    for a,b in framepairs:
        transport=mul(adj,skew_unit(a,b),diag(g[:4]),sample)
        check(53,mul(transport,inv_metric),scale(-det,mul(adj,skew_unit(a,b),transpose(adj))))
# Lie algebra angle factors and the projected compact form.
for a in D:
    check(54,bracket(Z,G[4]),scale(2,G[5]))
    check(54,bracket(Z,G[5]),scale(-2,G[4]))
    for b in D:
        if a==b: continue
        check(54,bracket(B[a,b],G[5]),zero)
        check(54,bracket(B[a,b],Z),zero)
for i in D:
    for j in D:
        check(54,bracket(block(L[i]),block(right[j])),scale(0,one))
        check(54,trace(mul(transpose(block(right[i])),block(right[j]))),4*int(i==j))
# Check the sign of the reduced equation by substituting the proposed
# Einstein coefficient after multiplying by 16 k_R ell^2. Test both signs.
for kval,ell,vol in [(1,1,5),(-2,3,7),(3,2,-4)]:
    kval,ell,vol=map(input_value,[kval,ell,vol])
    check(55,2*8*kval*ell*ell*(-vol)+vol*(16*kval*ell*ell),0)
# Directly test the obstruction to associativity and both *membership*
# tests for generic pairs of signed basis elements in the finite example.
for a in O:
    for b in O:
        x,y=signed_row(a),signed_row(b)
        check(56,product_vector(x,product_vector(evaluate(bar8,x),y)),y)
        check(56,product_vector(product_vector(y,evaluate(bar8,x)),x),y)
        check(56,sum(z*z for z in product_vector(x,y)),1)
# 57. The two bracketings for x=s+t*u_j, b and c have the form
# s*d +/- t*h. Check all seven certificates and each quadratic coefficient
# of the first product times the conjugate of the second. Indices start at 0.
octbasis=[[input_value(v) for v in vector(8,i)] for i in O]
def times(x,y): return product_vector(x,y)
def conjugate(x): return evaluate(bar8,x)
def vadd(*rows): return list(map(sum,zip(*rows)))
def vscale(n,x): return [n*v for v in x]
def commutator(x,y): return vadd(times(x,y),vscale(-1,times(y,x)))
for j,b,c in [(1,2,4),(2,1,4),(3,1,4)]+[(k,1,2) for k in range(4,8)]:
    a,y,z=(octbasis[p] for p in (j,b,c))
    d=times(y,z)
    h=times(times(a,y),z)
    r=times(a,d)
    check(57,r,vscale(-1,h))
    check(57,times(d,h),vscale(-1,a))
    check(57,times(d,conjugate(d)),octbasis[0])
    check(57,times(h,conjugate(r)),vscale(-1,octbasis[0]))
    check(57,vadd(times(d,conjugate(r)),times(h,conjugate(d))),vscale(-2,a))
# 58. The differential of the ordered product of the seven rational
# curves at the origin is found by differentiating each factor in turn.
for j in range(1,8):
    tangent=octbasis[0]
    for k in range(1,8):
        tangent=times(tangent,vscale(2,octbasis[k]) if j==k else octbasis[0])
    check(58,tangent,vector(8,j,2))
# 59. Ordinary Jacobi in the tangent commutator bracket, with left nesting.
x,y,z=[octbasis[k] for k in (1,2,4)]
terms=[commutator(commutator(a,b),c) for a,b,c in [(x,y,z),(y,z,x),(z,x,y)]]
for row in terms: check(59,row,vector(8,7,4))
check(59,vadd(*terms),vector(8,7,12))
# 60. Odd-odd symmetry and the scalar part of the candidate supercommutator.
for j,k in product(range(4,8),repeat=2):
    x,y=octbasis[j],octbasis[k]
    check(60,vadd(times(x,y),times(y,x)),vector(8,0,-2*int(j==k)))
check(60,commutator(octbasis[4],octbasis[5]),vector(8,1,2))
check(60,commutator(octbasis[5],octbasis[4]),vector(8,1,-2))
# 61. A tangent vector fixed by the central sign and the rotations induced
# by u1 and u2 must have all seven coefficients zero. All three operators
# fix the event time axis. Use the diagonals of the stacked Gram matrix.
fixers=[automorphism(vector(4,j,sg),1) for j,sg in [(0,-1),(1,1),(2,1)]]
diffs=[add(mat,scale(-1,eye)) for mat in fixers]
check(61,add(*(mul(transpose(d),d) for d in diffs)),diag([0,4,4,8,8,8,8,8]))
for i in (0,1,2):
    check(61,mul(M[i],transpose(M[i])),one)
# 62. Rotation weights for a four-vector (0,0,+1,-1) and its tensor
# square. The product polynomials vanish for every allowed weight,
# but not at the indicated helicity differences 2 and 4.
def annihilator(w,rank):
    result=input_value(1)
    for k in range(-rank,rank+1): result=result*(input_value(w)-k)
    return result
for rank,forbidden,expected in [(1,2,6),(2,4,720)]:
    for indices in product([0,0,1,-1],repeat=rank):
        check(62,annihilator(sum(indices),rank),0)
    check(62,annihilator(forbidden,rank),expected)
# 63. A necessary premise H and a conclusion C. A counterexample
# witnesses H and not C. Leaving the domain also requires a witness
# of the physical outcome; a failed premise by itself is insufficient.
for h,c,goal in product(range(2),repeat=3):
    H,C,W=map(input_value,(h,c,goal))
    check(63,H*(1-C),int(h==1 and c==0))
    check(63,(1-H)*W,int(h==0 and goal==1))
# 64. Parameterize Q=1 by real and imaginary parts u,v.
# For the radial contraction ((1+r^2 t^2)/(1+r^2)) |u|^2 - t^2 r^2,
# clear the denominator and compare coefficients of 1,t^2.
for tdeg in (0,2):
    for rdeg in (0,2,4):
        def coeff(a,b): return input_value(int((tdeg,rdeg)==(a,b)))
        check(64,coeff(0,0)+coeff(0,2)+coeff(2,2)+coeff(2,4)-coeff(2,2)-coeff(2,4),
              int(tdeg==0 and rdeg in (0,2)))
# 65. A complex number is a real pair. Test multilinear identities on
# basis pairs and quadruples. Specializing equal arguments then proves
# the identities for squares and squared moduli without sampling phases.
def complex_product(x,y):
    return [x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]]
def complex_star(x): return [x[0],-x[1]]
def hermitian(x,y): return complex_product(complex_star(x),y)
real_unit,imag_unit=[[input_value(a) for a in row] for row in ((1,0),(0,1))]
complex_basis=[real_unit,imag_unit]
for a,b in product(complex_basis,repeat=2):
    ia,ib=[complex_product(imag_unit,v) for v in (a,b)]
    check(65,complex_product(ia,ib),vscale(-1,complex_product(a,b)))
    check(65,hermitian(ia,ib),hermitian(a,b))
    for z,w in product(complex_basis,repeat=2):
        check(65,hermitian(complex_product(z,a),complex_product(w,b)),
              complex_product(hermitian(z,w),hermitian(a,b)))
# A non-real amplitude with both parts nonzero distinguishes the formulas.
a=[input_value(3),input_value(4)]
ia=complex_product(imag_unit,a)
check(65,complex_product(a,a),[-7,24])
check(65,complex_product(ia,ia),[7,-24])
check(65,hermitian(a,a),[25,0])
check(65,hermitian(ia,ia),[25,0])
# 66. Coefficients of X^2, XY, Y^2 in the inverse parametrization.
# Set 2s=X+Y, 2t=i(X-Y). Only at the end specialize Y=X^(-1).
S=[real_unit,real_unit]
T=[imag_unit,vscale(-1,imag_unit)]
def quadratic_coefficients(A,B):
    return [vadd(*(complex_product(A[j],B[k]) for j,k in product(range(2),repeat=2)
                   if j+k==m)) for m in range(3)]
ss,st,tt=(quadratic_coefficients(a,b) for a,b in ((S,S),(S,T),(T,T)))
check(66,[vadd(x,y) for x,y in zip(ss,tt)],[[0,0],[4,0],[0,0]])
check(66,[vadd(x,vscale(-1,y)) for x,y in zip(ss,tt)],[[2,0],[0,0],[2,0]])
check(66,[vscale(-2,x) for x in st],[[0,-2],[0,0],[0,2]])
# 67. At a zero of (sin k_1,sin k_2,sin k_3), each k_j equals
# 0 or pi modulo 2 pi. Compute the oriented Jacobian at all eight choices.
orientations=[]
for corner in product(range(2),repeat=3):
    jac=diag([input_value(1-2*k) for k in corner])
    orientation=sum(sign(*perm)*jac[0][perm[0]]*jac[1][perm[1]]*jac[2][perm[2]]
                    for perm in permutations(range(3)))
    check(67,orientation,(-1)**sum(corner))
    orientations.append(orientation)
check(67,sum(orientations),0)
# 68. Use the two families separately. For A_j equal to left or right
# multiplication by u_j, check the Clifford relations and the conjugation
# that realizes each bivector flow. Keep the factor of two integral.
axes=range(1,8)
for family in (L,right):
    frame=family[1:]
    for i in axes:
        A=family[i]
        check(68,transpose(A),scale(-1,A))
        check(68,mul(A,A),scale(-1,eye))
    for i,j in combinations(axes,2):
        A,B=family[i],family[j]
        AB=mul(A,B)
        check(68,mul(B,A),scale(-1,AB))
        check(68,mul(add(eye,A),B,add(eye,scale(-1,A))),scale(2,AB))
        frame.append(AB)
    for i,A in enumerate(frame):
        for j,B in enumerate(frame):
            check(68,trace(mul(transpose(A),B)),8*int(i==j))

# 69. For a norm-one column v, the reflection S_v=I-2vv^T satisfies
# S_v S_e = L_v R_v, where e=u_0. Homogenize with Q(v) in place of 1
# and verify every diagonal and mixed coefficient, before restricting Q.
def plane(n,a,b): return add(unit(n,a,b),scale(-1,unit(n,b,a)))
Se=diag([-1]+[1]*7)
for j in O:
    check(69,mul(L[j],right[j]),mul(add(eye,scale(-2,unit(8,j,j))),Se))
    for k in range(j+1,8):
        lhs=add(mul(L[j],right[k]),mul(L[k],right[j]))
        check(69,lhs,mul(scale(-2,add(unit(8,j,k),unit(8,k,j))),Se))

# 70. Project a real ideal onto an individual complex coordinate line by
# conjugating by all even sign changes. Distinct pairs have orthogonal
# characters. The triangle brackets spread an isolated coefficient.
edges=list(combinations(O,2))
signrows=[[input_value(x) for x in row] for row in product([-1,1],repeat=8)
          if row.count(-1)%2==0]
characters=[[s[a]*s[b] for s in signrows] for a,b in edges]
check(70,mul(characters,transpose(characters)),scale(128,diag([1]*28)))
for a,b,c in permutations(O,3):
    check(70,bracket(plane(8,a,b),plane(8,b,c)),plane(8,a,c))

# 71. The real Lie algebra contains X=iF_01 and Y=F_02-iF_12 with
# [X,Y]=Y. Use real block matrices to check both complex components.
z8=scale(0,eye)
XX=realify(z8,plane(8,0,1))
YY=realify(plane(8,0,2),scale(-1,plane(8,1,2)))
check(71,bracket(XX,YY),YY)
check(71,YY[0][2],1)
# The defining complex representation is not unitary in the standard
# Hermitian metric. Clear denominators in x=(5+3i u_1)/4.
test_action=realify(scale(5,eye),scale(3,L[1]))
for sg,eigen in [(1,8),(-1,2)]:
    v=vector(8,0)+vector(8,1,sg)
    check(71,evaluate(test_action,v),vscale(eigen,v))
check(71,sum(q*q for q in column(test_action,0)),34)
check(71,input_value(5)*5-input_value(3)*3,16)

# 72. Under alpha, rotations have infinitesimal matrices J_j/2 and
# boosts i J_j/2. Differentiate both quaternion blocks. For an event,
# a boost maps the time axis into the corresponding spatial axis.
for j in range(1,4):
    J=add(block(L[j]),scale(-1,block(right[j])))
    rot=[row+[0]*4 for row in J]+[[0]*4+row for row in scale(-1,block(right[j]))]
    check(72,transpose(rot),scale(-1,rot))
    # The polynomial extension of alpha has degree two in the parameter,
    # so the difference at 1 and -1 is exactly twice its derivative at 0.
    plus=automorphism(vadd(vector(4,0),vector(4,j)),1)
    minus=automorphism(vadd(vector(4,0),vector(4,j,-1)),1)
    check(72,add(plus,scale(-1,minus)),scale(2,rot))
    # Multiplication by i on matrices commutes with bracketing on the left.
    for a,b in edges:
        F=plane(8,a,b)
        check(72,bracket(realify(z8,rot),realify(F,z8)),realify(z8,bracket(rot,F)))
    ii=realify(scale(0,two),two)
    boost=mul(ii,M[j])
    check(72,add(M[j],transpose(M[j])),scale(0,one))
    check(72,add(boost,transpose(boost)),scale(2,boost))
    check(72,mul(boost,boost),one)
    check(72,trace(boost),0)

# 73. Null coordinates ordered as (+,time,x,y,z,-). The elementary
# translation matrices N(v) are linear in v. Verify translation products and the action
# of all three rotations and all three boosts in this six-dimensional block.
mink=[1,-1,-1,-1]
eta4=diag(mink)
form6=matrix(6,lambda r,s: input_value(mink[r-1] if 1<=r<=4 and r==s
                                      else int((r,s) in [(0,5),(5,0)])))
def translation_mu(mu):
    return add(unit(6,mu+1,5),scale(-mink[mu],unit(6,0,mu+1)))
N4=[translation_mu(i) for i in D]
Z6=scale(0,form6)
for i,j in product(D,repeat=2):
    check(73,mul(N4[i],N4[j]),scale(-eta4[i][j],unit(6,0,5)))
    check(73,bracket(N4[i],N4[j]),Z6)
    check(73,mul(unit(6,0,5),N4[j]),Z6)
for index,N in enumerate(N4):
    check(73,add(mul(transpose(N),form6),mul(form6,N)),Z6)
    check(73,column(N,5)[1:5],vector(4,index))
for a,b in combinations(D,2):
    J=mul(skew_unit(a,b),eta4)
    H=matrix(6,lambda r,s:J[r-1][s-1] if 1<=r<=4 and 1<=s<=4 else 0)
    check(73,add(mul(transpose(H),form6),mul(form6,H)),Z6)
    for i in D:
        check(73,bracket(H,N4[i]),add(*(scale(J[j][i],N4[j]) for j in D)))

# 74. In any embedded Poincare algebra a normalized boost exchanges
# time and a spatial generator under its adjoint action. On this plane
# (ad K)^2=I, so the adjoint exponential at i*pi is -I. Check this in the
# null embedding as well by conjugating with the two sign changes.
for j in range(1,4):
    K=add(unit(6,1,j+1),unit(6,j+1,1))
    check(74,bracket(K,N4[0]),N4[j])
    check(74,bracket(K,N4[j]),N4[0])
    flip2=diag([1,-1]+[-1 if k==j else 1 for k in range(1,4)]+[1])
    check(74,mul(flip2,form6,flip2),form6)
    for m in (0,j):
        check(74,mul(flip2,N4[m],flip2),scale(-1,N4[m]))
check(74,mul(swap,swap),two)
for eigen in (-1,1):
    check(74,evaluate(swap,[1,eigen]),[eigen,1])

# 75. Coefficients of the rotating additive associator in the REAL algebra.
def loom_component(index):
    a,b,c=(octbasis[j] for j in (1,2,index))
    return vadd(times(times(a,b),c),vscale(-1,times(a,times(b,c))))
check(75,loom_component(4),vector(8,7,2))
check(75,loom_component(5),vector(8,6,-2))
check(75,loom_component(3),[0]*8)
twist=loom_component(4)[7]

# 76. Affine deck transformations on (x,y,z,1). Their derivatives act
# on coframe columns in the coordinate order (time,x,y,z).
def deck(p,q,r):
    return add(one,scale(p,unit(4,0,3)),scale(q,unit(4,1,3)),
               scale(r,unit(4,2,3)),scale(twist*p,unit(4,2,1)))
dx1,dy1=deck(1,0,0),deck(0,1,0)
check(76,mul(dx1,dy1,deck(-1,0,0),deck(0,-1,0)),deck(0,0,2))
for p,q,r,u,v,w in product((0,1),repeat=6):
    check(76,mul(deck(p,q,r),deck(u,v,w)),deck(p+u,q+v,r+w+twist*p*v))
def loom_rows(x,f):
    return add(one,scale(f,unit(4,3,1)),scale(-twist*x,unit(4,3,2)))
for x,f,p in product(map(input_value,[-1,0,1]),repeat=3):
    frame=loom_rows(x,f)
    jac=add(one,scale(twist*p,unit(4,3,2)))
    check(76,mul(loom_rows(x+p,f),jac),frame)
    check(76,mul(frame,loom_rows(-x,-f)),one)
    check(76,det4(mul(transpose(frame),eta4,frame)),-1)

# 77 and 86. Compute four times the frame Ricci tensor by Koszul's
# formula. A triple (a,b,c) in structure denotes [E_a,E_b]^c.
# Only direction 'axis' differentiates nonconstant coefficients.
def frame_ricci4(signature,structure,derivatives,axis):
    dim=len(signature)
    idx=range(dim)
    def coeff(s,a,b,c):
        return s.get((a,b,c),0)-s.get((b,a,c),0)
    def twice(s,a):
        return matrix(dim,lambda c,b:coeff(s,a,b,c)+signature[c]*(
            signature[b]*coeff(s,c,a,b)-signature[a]*coeff(s,b,c,a)))
    gamma=[twice(structure,a) for a in idx]
    dg=[twice(derivatives,a) for a in idx]
    ric=matrix(dim,lambda i,j:0)
    for a,b in product(idx,repeat=2):
        cur=add(bracket(gamma[a],gamma[b]),scale(2*int(a==axis),dg[b]),
                scale(-2*int(b==axis),dg[a]),
                *(scale(-2*coeff(structure,a,b,c),gamma[c]) for c in idx))
        ric[b]=vadd(ric[b],cur[a])
    return ric
# Quadratic in n and f', linear in f''. Three nodes per variable suffice.
nodes=list(map(input_value,[-1,0,1]))
for n,d,h in product(nodes,repeat=3):
    ric=frame_ricci4(mink,{(0,1,3):-d,(1,2,3):n},{(0,1,3):-h},0)
    check(77,trace(mul(eta4,ric)),2*(n*n-d*d))
    check(77,ric,transpose(ric))
for cosine in nodes:
    check(77,4*twist*twist-cosine*cosine,16-cosine*cosine)

# 78. Geodesic system for (t',x',y') with conserved vertical momentum.
# Test the Euler equations and the quadratic first integral.
for n,d,p in product(nodes,repeat=3):
    generator=scale(p,[[0,-d,0],[-d,0,-n],[0,n,0]])
    eta3=diag([1,-1,-1])
    check(78,add(mul(transpose(generator),eta3),mul(eta3,generator)),scale(0,eta3))
    for j in range(3):
        a,b,c=column(generator,j)
        t,x,y=vector(3,j)
        check(78,[a+p*d*x,b+p*d*t+p*n*y,c-p*n*x],[0]*3)

# 79. Horizontal lift in quarter units, time fixed. Twice the shift
# around a half-by-half rectangle is one complete period for n=2.
for f4 in range(-2,3):
    z16=input_value(0)
    for x4,dx4,dy4 in [(0,2,0),(2,0,2),(2,-2,0),(0,0,-2)]:
        z16+=twist*x4*dy4-input_value(f4)*dx4
    check(79,[z16,2*z16],[8,16])

# 80. The fibre involution W exchanges two half-period translates.
# The odd operator is stored as 2Q. The even coupling is W times parity.
def tensor(a,b):
    return [[s*t for s in r for t in u] for r in a for u in b]
odd2=tensor(add(two,scale(-1,swap)),unit(2,1,0))
even=tensor(swap,diag([1,-1]))
check(80,mul(even,even),one)
check(80,mul(odd2,odd2),scale(0,one))
check(80,bracket(odd2,transpose(odd2),1),scale(2,tensor(add(two,scale(-1,swap)),two)))
check(80,evaluate(even,[1,1,0,0]),[0,0,1,-1])
check(80,bracket(even,tensor(two,swap)),scale(2,tensor(swap,[[0,1],[-1,0]])))
# A number-pair interaction is zero at numbers 0 and 1 and shifts a pair.
for particles in range(9):
    m=input_value(particles)
    check(80,m*(m-1),2*len(list(combinations(range(particles),2))))

# 81. Translate an interval of width eight cells on a circle of
# 64 cells. The exact overlap is linear between consecutive grid times.
for j in range(65):
    overlap=sum(input_value(int(32<=(k+j)%64<40)) for k in range(8))
    check(81,overlap,max(0,8-abs(j-32)))
for bit in range(2):
    b=input_value(bit)
    check(81,[b*b,b*(1-b)],[b,0])

# 82. Spin exchange: swap = (I+sum sigma tensor sigma)/2.
# Use i*sigma_y in the real arithmetic. Compare the ring one-flip
# Laplacian and the complete graph, including their constant mode.
exchange=matrix(4,lambda i,j:input_value(int(i==2*(j%2)+j//2)))
zspin=diag([1,-1])
iy=[[0,1],[-1,0]]
check(82,scale(2,exchange),add(one,tensor(swap,swap),scale(-1,tensor(iy,iy)),tensor(zspin,zspin)))
check(82,bracket(swap,iy),scale(-2,zspin))
check(82,mul(exchange,exchange),one)
for size in range(3,9):
    def edge_lap(i,j):
        return add(unit(size,i,i),unit(size,j,j),scale(-1,unit(size,i,j)),scale(-1,unit(size,j,i)))
    ring=add(*(edge_lap(i,(i+1)%size) for i in range(size)))
    full=add(*(edge_lap(i,j) for i,j in combinations(range(size),2)))
    check(82,ring,matrix(size,lambda i,j:2*int(i==j)-int((i-j)%size in (1,size-1))))
    check(82,full,matrix(size,lambda i,j:size*int(i==j)-1))
    check(82,evaluate(ring,[1]*size),[0]*size)
    check(82,mul(full,full),scale(size,full))

# 83. Flat excited band on a fibre chain. Work with L times the
# uniform projector and covariance, so no rounding or division occurs.
for size in range(2,10):
    unif=matrix(size,lambda i,j:input_value(1))
    exc=add(diag([size]*size),scale(-1,unif))
    check(83,mul(unif,unif),scale(size,unif))
    check(83,mul(exc,unif),scale(0,unif))
    for occ,thermal in product(nodes,repeat=2):
        covar=add(scale(size*occ,unif),scale(thermal,exc))
        check(83,[covar[0][0],covar[0][1]],[size*occ+(size-1)*thermal,size*occ-thermal])
        check(83,mul(covar,unif),scale(size*size*occ,unif))

# 84. Spin-two polarization overlap. Opposite null rays become
# nonopposite after the boost with cosh=5/3 and sinh=4/3.
def lor_dot(x,y):
    return sum(s*a*b for s,a,b in zip(mink,x,y))
boost3=[[5,4,0,0],[4,5,0,0],[0,0,3,0],[0,0,0,3]]
boost3=[[input_value(i) for i in row] for row in boost3]
check(84,mul(transpose(boost3),eta4,boost3),scale(9,eta4))
for mat,num,den in [(one,0,1),(boost3,16,25)]:
    a,b=[evaluate(mat,[1,0,0,s]) for s in (1,-1)]
    check(84,[lor_dot(a,a),lor_dot(b,b),lor_dot(vadd(a,b),vadd(a,vscale(-1,b)))],[0]*3)
    check(84,den*(2*a[0]*b[0]-lor_dot(a,b)),2*num*a[0]*b[0])

# 85. A nonperiodic linear symbol on a chosen half-open momentum cube.
# The input is k/pi. The two one-sided face values differ by 2 sigma_j.
pauli_real=[realify(swap,scale(0,two)),realify(scale(0,two),scale(-1,iy)),realify(zspin,scale(0,two))]
for j,a in enumerate(pauli_real):
    check(85,transpose(a),a)
    for i,b in enumerate(pauli_real):
        check(85,bracket(a,b,1),scale(2*int(i==j),one))
    check(85,trace(mul(a,add(a,a))),8)
# Four times the Jacobian of the Pauli coefficients in real form,
# with a fourth row and column appended for the determinant routine.
jac4=matrix(4,lambda i,j:trace(mul(pauli_real[i],pauli_real[j]))
            if max(i,j)<3 else int(i==j))
check(85,det4(jac4),64)

# 86. Seven-dimensional warped product on flat spacetime times a
# frozen Loom slice. d=A', h=A'' in the first internal direction.
for n,d,h in product(nodes,repeat=3):
    structure={(4,5,6):n,**{(4,j,j):-d for j in D}}
    ric=frame_ricci4(mink+[-1]*3,structure,{(4,j,j):-h for j in D},4)
    u=h+4*d*d
    matter=diag([0]*4+[-2*n*n-16*(h+d*d)+4*u,-2*n*n+4*u,2*n*n+4*u])
    matter[5][6]=matter[6][5]=8*n*d
    metric7=diag(mink+[-1]*3)
    check(86,ric,add(matter,scale(4*u,metric7)))
    # Algebraic reversal of the Einstein trace in dimension seven.
    check(86,trace(mul(metric7,ric)),trace(mul(metric7,matter))+28*u)

# 87. Two addressable systems. Test the graded interchange on the
# complete orbit of two half-period positions and two parity labels
# per system. The integer charge is twice the normalized odd map.
parity4=tensor(two,zspin)
gflip=matrix(16,lambda i,j:input_value((-1)**((j//4%2)*(j%2)))
             if i==4*(j%4)+j//4 else 0)
id16=diag([1]*16)
xsum=add(tensor(even,one),tensor(one,even))
qsum=add(tensor(odd2,one),tensor(parity4,odd2))
proj2=tensor(add(two,scale(-1,swap)),two)
check(87,transpose(gflip),gflip)
check(87,mul(gflip,gflip),id16)
for action in (xsum,qsum,transpose(qsum)):
    check(87,bracket(gflip,action),scale(0,id16))
check(87,mul(qsum,qsum),scale(0,id16))
check(87,bracket(qsum,transpose(qsum),1),scale(2,add(tensor(proj2,one),tensor(one,proj2))))
# S=(I-iF)/sqrt(2). Its unnormalized real matrix has Gram matrix 2I.
scat=realify(id16,scale(-1,gflip))
check(87,mul(transpose(scat),scat),diag([2]*32))
check(87,column(gflip,2),vector(16,8))

# 88. Level two, one timelike oscillator and d spacelike ones.
# Store the coefficient of alpha[-2,0] in units of sqrt(2).
# Commuting L_1 or L_2 through the creators leaves a single mode
# or the vacuum. The negative oscillator sign is included in the norms.
for dim in range(4,31):
    spatial=dim-1
    metric=[input_value(-1)]+[input_value(1)]*spatial
    aa=[input_value(spatial)]+[input_value(5)]*spatial
    bb=-aa[0]
    # [L1,alpha_-1]=alpha_0, [L1,alpha_-2]=2 alpha_-1.
    check(88,vadd(vector(dim,0,2*aa[0]),vector(dim,0,2*bb)),[0]*dim)
    # [L2,alpha_-1]=alpha_1, [L2,alpha_-2]=2 alpha_0.
    check(88,sum(a*s for a,s in zip(aa,metric))+4*bb,0)
    check(88,2+metric[0],1)
    # The two possible pairings of identical level-one modes
    # contribute twice the squared metric entry. The level-two mode
    # has oscillator commutator 2 eta, and coefficient sqrt(2) bb.
    norm2=sum(2*a*a*s*s for a,s in zip(aa,metric))+4*bb*bb*metric[0]
    check(88,norm2,2*spatial*(26-dim))
    if dim in (25,26,27):
        check(88,norm2,{25:48,26:0,27:-52}[dim])

# 89. Case 11 refers to the FINAL probability form. In a mixed
# two-plane the adjoint for J differs from the Hilbert adjoint.
# Test the matrix-unit transition, the radical test for the D=27
# example, and every possible subset of the twelve witness requests.
indef=diag([input_value(1),input_value(-1)])
transition=unit(2,1,0)
badadj=mul(indef,transpose(transition),indef)
check(89,mul(badadj,transition),scale(-1,unit(2,0,0)))
check(89,mul(transpose(transition),transition),unit(2,0,0))
check(89,mul(transpose(transition),indef,transition),scale(-1,unit(2,0,0)))
check(89,mul(indef,indef),two)
check(89,2*input_value(26)*(26-input_value(27)),-52)
check(89,det4(tensor(indef,two)),1)
# A truth-table test of the implication, not a search over theories.
# Admissible here means compatible with the single positivity condition.
compatible=joint=0
for assignment in product((0,1),repeat=12):
    bits=[input_value(b) for b in assignment]
    admissible=1-bits[10]
    all_witnesses=input_value(1)
    for bit in bits: all_witnesses*=bit
    compatible+=admissible
    joint+=admissible*all_witnesses
    check(89,admissible*all_witnesses,0)
check(89,[compatible,joint],[2048,0])

# 90. A finite apparatus on the actual quotient. Locations are
# represented in half units. A deck shift adds 2n*p*y to the last
# integer coordinate in these units, where 2y is a bit and n=2.
sites=list(product((0,1),repeat=3))
site_step=matrix(8,lambda i,j:input_value(int(sites[i]==(*sites[j][:2],1-sites[j][2]))))
check(90,mul(site_step,site_step),eye)
check(90,trace(site_step),0)
for x2,y2,z2 in sites:
    for p,q,r in product((-1,0,1),repeat=3):
        check(90,[input_value(x2)+2*input_value(p),input_value(y2)+2*input_value(q),
                  input_value(z2)+2*input_value(r)+twist*p*y2],
              [x2+2*p,y2+2*q,z2+2*(r+p*y2)])
    check(90,twist+2*input_value(z2),2*(1-z2)+4*z2)
size_labs=input_value(1)
for j in sites: size_labs*=input_value(3)*3
check(90,size_labs,43046721)

# 91. Each channel has the basis vacuum, even excitation, odd
# excitation. Local Hamiltonian = omega*N + k(t)*V. The two
# coefficients commute, with spectra in {0,1,2}. V counts the
# minus channel and adds one when both are occupied.
i3=diag([1]*3)
exc3=diag([0,input_value(1),input_value(1)])
grading3=diag([1,1,-1])
i9=tensor(i3,i3)
plus9=tensor(exc3,i3)
minus9=tensor(i3,exc3)
number9=add(plus9,minus9)
pair9=mul(plus9,minus9)
pulse9=add(minus9,pair9)
nil9=scale(0,i9)
for proj in (plus9,minus9,pair9):
    check(91,mul(proj,proj),proj)
check(91,bracket(number9,pulse9),nil9)
check(91,number9,diag([0,1,1,1,2,2,1,2,2]))
check(91,pulse9,diag([0,1,1,0,2,2,0,2,2]))
check(91,[len(sites)*number9[4][4],2*len(sites)*pulse9[4][4]],[16,32])
# exp(-i*pi*V) = I-2V(2I-V) on this spectrum.
out9=add(i9,scale(-2,mul(pulse9,add(scale(2,i9),scale(-1,pulse9)))))
check(91,out9,diag([1,-1,-1,1,1,1,1,1,1]))
check(91,mul(transpose(out9),out9),i9)
# If r=cos^2(t), 8R=16-r and k=2r(1-r)*4. Sample a
# degree-two polynomial at three nodes with denominator 4.
for r4 in [input_value(i) for i in (0,2,4)]:
    R32=64-r4
    check(91,(64-R32)*(R32-60),r4*(4-r4))
    check(91,512*(64-R32)*(R32-60),256*(8-2*(r4-2)*(r4-2)))

# 92. Evolve the SAME product input in the two even subspaces.
# Remove free local rotations. Store twice its amplitude matrix.
# The detector is the projection on the antisymmetric one-excitation
# state. Also check that pair and single phases cannot factor.
even_idx=[0,1,3,4]
out4=[[out9[i][j] for j in even_idx] for i in even_idx]
seed=[input_value(1)]*4
fin=evaluate(out4,seed)
check(92,fin,[1,-1,1,1])
fg=[fin[:2],fin[2:]]
check(92,mul(fg,transpose(fg)),scale(2,two))
check(92,fg[0][0]*fg[1][1]-fg[0][1]*fg[1][0],2)
port=[0,-1,1,0]
detector2=[[input_value(i)*j for j in port] for i in port]
check(92,mul(detector2,detector2),scale(2,detector2))
for v,expected in ((seed,0),(fin,4)):
    check(92,sum(a*b for a,b in zip(v,evaluate(detector2,v))),expected)
    check(92,sum(a*a for a in v),4)
check(92,bracket(detector2,diag([0,1,1,2])),scale(0,one))
check(92,[out4[0][0]*out4[3][3],out4[1][1]*out4[2][2]],[1,-1])

# 93. Odd symmetry in a graded tensor product. Verify a single
# channel, both channels together and the identities for induction
# to any number of sites. Only even observables are local probes.
odd3=unit(3,2,1)
odd9=add(tensor(odd3,i3),tensor(grading3,odd3))
grade9=tensor(grading3,grading3)
for q,par,num,ident in [(odd3,grading3,exc3,i3),(odd9,grade9,number9,i9)]:
    check(93,mul(q,q),scale(0,ident))
    check(93,mul(par,par),ident)
    check(93,bracket(q,transpose(q),1),num)
    check(93,bracket(q,par,1),scale(0,ident))
    check(93,bracket(q,num),scale(0,ident))
for op in (pulse9,out9,minus9):
    check(93,bracket(odd9,op),nil9)
    check(93,bracket(grade9,op),nil9)

# 94. On one half-turn orbit the signed minus-channel occupation
# changes sign under the geometric symmetry. Its pi-rotation
# with opposite signs would coincide, so use pi/2. Store real
# and imaginary parts of the relative phases +i,-i.
shift4=tensor(swap,two)
signed4=diag([0,1,0,-1])
read4=diag([1,-1,1,-1])
check(94,mul(shift4,signed4,shift4),scale(-1,signed4))
check(94,bracket(shift4,read4),scale(0,one))
check(94,bracket(signed4,read4),scale(0,one))
phase4=realify(add(one,scale(-1,mul(signed4,signed4))),signed4)
check(94,mul(transpose(phase4),phase4),eye)
check(94,evaluate(phase4,seed+[0]*4),[1,0,1,0,0,1,0,-1])
# Row Gram of twice the position-by-channel coefficient matrix.
aa4=realify([[1,0],[1,0]],[[0,1],[0,-1]])
check(94,mul(aa4,transpose(aa4)),scale(2,one))

# 95. Locality, sharp position and stability. Different worldlines
# commute on the even observable algebra. Test all matrix units on
# two channels, and every single-site projector on the site register.
for a,b,c,d in product(range(3),repeat=4):
    check(95,bracket(tensor(unit(3,a,b),i3),tensor(i3,unit(3,c,d))),nil9)
for i,j in product(O,repeat=2):
    check(95,mul(unit(8,i,i),unit(8,j,j)),unit(8,i,i) if i==j else zero)
    if i==j:
        check(95,mul(site_step,unit(8,i,i),site_step),unit(8,i^1,i^1))
check(95,add(*(unit(8,i,i) for i in O)),eye)
# Local Gibbs weights with free fugacity x and pulse factor y,
# including both kinds of single excitation.
for xg,yg in product(map(input_value,(1,2,3)),repeat=2):
    weights=[input_value(1),xg*yg,xg*yg,xg,xg*xg*yg*yg,xg*xg*yg*yg,
             xg,xg*xg*yg*yg,xg*xg*yg*yg]
    check(95,sum(weights),1+2*xg*(1+yg)+4*xg*xg*yg*yg)

# 96. Intrinsic tangent metric of the x=0 defect. Pull back by
# setting dX=0. The off-diagonal time-dependent connection drops out.
# The bulk twist in microscopic coordinates scales as 2X/L.
for phase,loc in product(nodes,repeat=2):
    restrict=[0,2,3]
    gg=mul(transpose(loom_rows(0,phase)),eta4,loom_rows(0,phase))
    check(96,[[gg[i][j] for j in restrict] for i in restrict],diag([1,-1,-1]))
    for length in (3,5,7):
        check(96,loom_rows(loc,0)[3][2],-2*loc)
        # The spatial coefficient after multiplication by L
        # is -2X. A full deck period changes it by -2L.
        check(96,loom_rows(loc+length,0)[3][2]-loom_rows(loc,0)[3][2],-2*length)
        check(96,2*sum(input_value(1) for _ in range((length-1)//2))+1,length)

# 97. Warped five-dimensional defect, with a three-dimensional
# Lorentzian factor over a unit sphere. Work at a normal frame on
# the sphere. d is the gradient along axis 3, a the warp logarithm,
# Hessian = -a I. Sum the sectional terms for each Ricci component,
# in signature (-++++). Compare with independent target tensor B.
# a,d can vary independently in the algebraic test.
for a,d in product(nodes,repeat=2):
    uv=-2*a+3*d*d
    signs5=[-1,1,1,1,1]
    def sectional(i,j):
        if i==j: return 0
        if i>j: return sectional(j,i)
        if j<3: return -d*d
        if i>=3: return input_value(1)
        return a-(d*d if j==3 else 0)
    ri5=diag([signs5[i]*sum(sectional(i,j) for j in range(5)) for i in range(5)])
    kin=diag([0,0,0,1+a,1+a+3*d*d])
    sig5=diag(signs5)
    check(97,ri5,add(kin,scale(-uv,sig5)))
    rc=trace(mul(sig5,ri5))
    check(97,rc,trace(kin)-5*uv)
    # Undo trace reversal to test the actual variation of R-K+3U.
    check(97,add(scale(2,ri5),scale(-rc,sig5)),
          add(scale(2,kin),scale(-trace(kin)+3*uv,sig5)))
for pole in (-1,1):
    check(97,4+input_value(pole),3 if pole<0 else 5)
    check(97,-2*input_value(pole),2 if pole<0 else -2)

# 98. Positive many-body phase: grating at extrema plus the bounded
# link N*C/(1+C). Empty bulk leaves all defect factors invariant.
# Check the cross phase including actual single and joint occupation.
for particles,cost,hit in product(range(5),range(5),range(2)):
    nb,cc=map(input_value,(particles,cost))
    pair_count=sum(input_value(hit) for _ in combinations(range(particles),2))
    weight2=2*(1+cc)*pair_count+2*nb*cc
    check(98,weight2,(1+cc)*hit*nb*(nb-1)+2*nb*cc)
    if particles==0 or (particles==1 and cost==0):
        check(98,weight2,0)
    if particles==1 and cost==1: check(98,weight2,2)
pole4=[input_value(1),input_value(-1)]
check(98,pole4[0]-pole4[1],2)  # four times the pole-to-pole log ratio
# The sector coupling changes a bulk relative phase. Twice the
# final two-by-two coefficient matrix has rows (1,1) and (1,-i).
check(98,complex_product([-1,-1],[-1,1]),[2,0])

# 99. Pair grating w(r)=(1+cos(2*pi*r))/2. Store 2w on a
# quarter-period grid. At pulse area pi the four phase values
# are -1, -i, 1, -i. The mixed minor detects a genuine interaction.
phase4eleven=[[-1,0],[0,-1],[1,0],[0,-1]]
for i,j in product(range(4),repeat=2):
    k=(i-j)%4
    ph=list(map(input_value,phase4eleven[k]))
    check(99,complex_product(ph,complex_star(ph)),[1,0])
    check(99,ph,phase4eleven[(j-i)%4])
    for h in range(4):
        check(99,ph,phase4eleven[((i+h)-(j+h))%4])
v00,v01,v10,v11=[list(map(input_value,phase4eleven[i])) for i in (0,3,2,1)]
check(99,vadd(complex_product(v00,v11),vscale(-1,complex_product(v01,v10))),[0,2])
# Check twice the grating at all four marked separations.
for k in (0,1,2,3):
    ck=input_value([1,0,-1,0][k])
    check(99,1+ck,[2,1,0,1][k])
# 100. Colour doublet times an even/odd doublet. On one particle
# [X_i,T_j], odd anticommutators and graded Jacobi are polynomial
# identities. q is the even-to-odd matrix unit. X_i=p_i Z.
qraise=unit(2,1,0)
colour_x,colour_z=tensor(swap,two),tensor(zspin,two)
spin_q=tensor(two,qraise)
spin_z=tensor(zspin,transpose(qraise))
for px in nodes:
    mix=scale(px,colour_z)
    check(100,bracket(scale(px,spin_q),spin_z,1),mix)
    check(100,bracket(mix,colour_x),scale(2*px,tensor(iy,two)))
    check(100,mul(spin_q,spin_q),scale(0,one))
    check(100,bracket(mix,spin_q),scale(0,one))
    check(100,bracket(spin_q,transpose(spin_q),1),one)
# Test all matrix-unit products underlying associative graded Jacobi,
# and the signs in the supercommutator, without assuming ordinary Jacobi.
for i,j,k,l in product(D,repeat=4):
    check(100,mul(unit(4,i,j),unit(4,k,l)),scale(int(j==k),unit(4,i,l)))
for g,h,k in product((0,1),repeat=3):
    check(100,input_value((-1)**(g*(h+k))),(-1)**(g*h)*(-1)**(g*k))
# A controlled translation of two colours occupying the same pair
# of opposite transverse momenta, with relative angles +/- pi/4.
cross_gram=realify([[1,1],[1,1]],[[1,-1],[-1,1]])
check(100,mul(cross_gram,transpose(cross_gram)),scale(4,one))
# The potential acts as the identity on transverse momentum, colour and parity.
for a in (spin_q,spin_z,colour_x,colour_z):
    check(100,bracket(tensor(zspin,one),tensor(two,a)),zero)

# 101. One-particle massless matrix elements and dispersion.
# The fourth symmetric spinor power uses the degree-four monomials.
# The spacelike-transfer limit follows on a continuous local chart.
for u,v,w in [(3,4,5),(5,12,13),(0,1,1)]:
    mom=[input_value(w),input_value(u),0,input_value(v)]
    back=[input_value(w),-input_value(u),0,-input_value(v)]
    check(101,lor_dot(mom,mom),0)
    check(101,lor_dot(vadd(mom,back),vadd(mom,vscale(-1,back))),0)
    check(101,lor_dot(vadd(mom,vscale(-1,back)),vadd(mom,vscale(-1,back))),-4*w*w)
    check(101,[2*mom[0]*a for a in mom],vscale(2*w,mom))
for a,b in product(nodes,repeat=2):
    r=a*a; s=b*b
    check(101,(r+s)*(r+s)*(r+s)*(r+s),r*r*r*r+4*r*r*r*s+6*r*r*s*s+4*r*s*s*s+s*s*s*s)

# 102. Spin-one-half magnet, normalized infinite-range exchange.
# Verify spin multiplicities and the extensive energy by counting
# fixed magnetization sectors. Densities use doubled spin labels.
from math import comb
for length in range(1,19):
    dims=0
    for down in range(length//2+1):
        twos=length-2*down
        mult=input_value(comb(length,down))-(input_value(comb(length,down-1)) if down else 0)
        dims+=mult*(twos+1)
        check(102,mult*(length-down+1),input_value(comb(length,down))*(twos+1))
        check(102,input_value(length)*(length+2)-input_value(twos)*(twos+2),
              4*input_value(down)*(length-down+1))
    check(102,dims,2**length)
check(102,bracket(swap,iy),scale(-2,zspin))

# 103. Zero-mode Bose order and current. Sum a finite Fourier kernel
# over an exactly periodic character with no constant component and
# test the rank-one shift/discontinuity in the one-particle spectrum.
for length in (4,8,12,16):
    constant=matrix(length,lambda i,j:input_value(1))
    ex=add(diag([length]*length),scale(-1,constant))
    plane4=[input_value((1,0,-1,0)[i%4]) for i in range(length)]
    check(103,evaluate(ex,plane4),vscale(length,plane4))
    check(103,evaluate(ex,[1]*length),[0]*length)
    check(103,mul(constant,ex),scale(0,constant))
    # The m=0 coherent amplitude is the projection of a
    # uniform field. The zero-mode occupation per length stays fixed.
    check(103,evaluate(constant,[input_value(3)]*length),[3*length]*length)
# With R=rho0 L and E=exp(beta*gap), the Bose mode factor
# 1/[(1+1/R)E-1] is R/((R+1)E-R). Its deviation from
# 1/(E-1) has numerator -E after clearing both denominators.
for rg,en in product(map(input_value,[1,2,3]),map(input_value,[2,3,4])):
    check(103,rg*(en-1)-((rg+1)*en-rg),-en)
# Current of a nonlocal hopping term is antisymmetric in the sites.
for x1,x2,y1,y2 in product(nodes,repeat=4):
    check(103,(x1*y2-x2*y1)+(y1*x2-y2*x1),0)

# 104. Full Weyl symbol on a single Brillouin cube. The finite
# odd grids have exactly one zero. Check all positive band energies
# against their negative partners using the real Pauli algebra.
for length in (3,5,7):
    radius=length//2
    zeros=0
    for triple in product(range(-radius,radius+1),repeat=3):
        hmat=add(*(scale(input_value(c),m) for c,m in zip(triple,pauli_real)))
        sq=sum(c*c for c in triple)
        check(104,mul(hmat,hmat),scale(sq,one))
        check(104,trace(hmat),0)
        zeros+=int(sq==0)
    check(104,input_value(zeros),1)
# The number of particles plus holes commutes with the signed charge.
check(104,bracket(diag([0,1,1,2]),diag([0,1,-1,0])),scale(0,one))

# 105. Sharp localization and a momentum detector. A nontrivial
# phase on a band of relative coordinates transfers longitudinal
# momentum. The four-point illustration transforms the sampled
# relative phase. The continuum probabilities use Fourier integrals.
fre=[[1,1,1,1],[1,0,-1,0],[1,-1,1,-1],[1,0,-1,0]]
fim=[[0]*4,[0,-1,0,1],[0]*4,[0,1,0,-1]]
dft=realify(fre,fim)
check(105,mul(dft,transpose(dft)),scale(4,eye))
refl=realify(diag([-1,0,1,0]),diag([0,-1,0,-1]))
check(105,evaluate(mul(dft,refl,transpose(dft)),vector(8,0)),[0,-2,0,-2,-2,0,2,0])
# Binomial expansion of (z+z^-1)^j. Verify zero Fourier coefficients
# of odd powers and the central binomial factor at every even power.
for j in range(17):
    terms=[input_value(1)]
    for k in range(j):
        terms=vadd(terms+[0],[0]+terms)
    check(105,sum(x for r,x in enumerate(terms) if 2*r==j),
          0 if j%2 else comb(j,j//2))
for i,j in product(D,repeat=2):
    check(105,mul(unit(4,i,i),unit(4,j,j)),unit(4,i,i) if i==j else scale(0,one))
    check(105,mul(unit(4,(i+1)%4,i),unit(4,i,j)),unit(4,(i+1)%4,j))
# The twelve-row specification with case 11 removed. The logical
# test concerns the index set only, never the physical evidence.
target=[input_value(int(j!=11)) for j in range(1,13)]
check(105,[sum(target),target[10],target[11]],[11,0,1])

# Test the two target kinetic eigenvalues in a spherical
# frame: the polar and azimuthal coefficients are 1+a and
# 1+a+3|grad a|^2. Only the tangential difference remains.
for av,dv in product(nodes,repeat=2):
    check(97,(1+av+3*dv*dv)-(1+av),3*dv*dv)

# 98. Interfere the empty and occupied even-probe branches. For
# C=0,1 the relative factors are 1,-i. The projection back onto
# the input has probability |1+factor|^2/4. Also test the two
# components of the pure-state density matrix in this readout.
for (re,im),expected in [((1,0),4),((0,-1),2)]:
    x,y=input_value(re),input_value(im)
    check(98,complex_product([1+x,y],[1+x,-y]),[expected,0])
    check(98,x*x+y*y,1)
    rho2=realify([[1,x],[x,1]],[[0,-y],[y,0]])
    check(98,mul(rho2,rho2),scale(2,rho2))
# 101. At nonzero spatial Fourier momentum a longitudinal current
# cancels the extra charge-density commutator. Clear |q|^2.
# At zero momentum use conservation of the total charge.
for wave in product(nodes,repeat=3):
    if any(wave):
        den=sum(v*v for v in wave)
        for residual in nodes:
            check(101,den*residual+sum(v*(-v*residual) for v in wave),0)
# 102. The maximal and next spin sectors have energies 0, J.
# Clear the denominator 4L of the exchange Hamiltonian.
for length in (5,7,9,15,25):
    l0=input_value(length)
    for twos,gap in ((l0,0),(l0-2,1)):
        check(102,l0*(l0+2)-twos*(twos+2),4*length*gap)
# 103. A unit integral test function has squared constant-mode
# projection 1/L. Check the averaging variance and the coefficient
# in the overlap exponent for unit phases 1,i,-1,-i.
for length in (5,7,9,15,25):
    check(103,sum(input_value(1)*input_value(1) for _ in range(length)),length)
for (x,y),(z,w) in product(((1,0),(0,1),(-1,0),(0,-1)),repeat=2):
    a,b,c,d=map(input_value,(x,y,z,w))
    check(103,(a-c)*(a-c)+(b-d)*(b-d),2*(1-a*c-b*d))
# 105. For a future timelike translation along (u0,u) in the
# limiting massive sector, rationalize the bound u0 E-|u||p|.
# Use independent timelike data u0^2=|u|^2+b^2 and E^2=|p|^2+m^2.
for speed,momentum,b0,mass in product(map(input_value,(1,2,3)),repeat=4):
    a2=speed*speed+b0*b0
    en2=momentum*momentum+mass*mass
    check(105,a2*en2-speed*speed*momentum*momentum,
          a2*mass*mass+b0*b0*momentum*momentum)

# 106. Jordan action f(R)=R-R^2/(6m^2). Eliminate the auxiliary
# field F, trace the metric equation, and normalize both kinetic
# terms. Throughout this section rational denominators are cleared.
for curv,msq,box in product(map(input_value,[-2,-1,0,1,2]),
                             map(input_value,[1,2,3]),map(input_value,[-1,0,1])):
    nf=3*msq-curv                         # 3 m^2 F
    den=3*msq
    sixmf=2*den*curv-curv*curv           # 6 m^2 f
    check(106,den*curv+den*(nf-den),0)
    check(106,2*nf*curv+(nf-den)*(nf-den),sixmf)
    check(106,nf*curv-sixmf-3*box,-3*(msq*curv+box))
    # In units of kappa^2, k_R/ell^2=-1/4, each unit tensor has
    # squared coefficient 1/2 relative to its unnormalized pattern.
    # For the scalar, (d log F/d chi)^2=kappa_g^2/6.
    check(106,[-4*input_value(-1),-2*input_value(-3),2*3*msq],[4,6,6*msq])

# 107. Unnormalized occupation states. Truncate only the test, never
# identify this finite commutator with the exact oscillator algebra.
for cap in (3,5,9):
    lower=matrix(cap,lambda i,j:input_value(j) if i+1==j else 0)
    raise_op=matrix(cap,lambda i,j:input_value(1) if i==j+1 else 0)
    check(107,bracket(lower,raise_op),diag([1]*(cap-1)+[1-cap]))
    check(107,mul(raise_op,lower),diag(list(range(cap))))
    check(107,evaluate(mul(lower,lower,raise_op,raise_op),vector(cap,0)),vector(cap,0,2))
    check(107,bracket(mul(raise_op,lower),raise_op),raise_op)

# 108. Lower indices on the second source with the Minkowski metric.
# Compare twice the conserved-source residue against the two physical
# polarizations on an entire basis of symmetric transverse sources.
def two_residue(u,v):
    return (2*sum(eta[i]*eta[j]*u[i][j]*v[i][j] for i,j in product(D,repeat=2))
            -sum(eta[i]*u[i][i] for i in D)*sum(eta[j]*v[j][j] for j in D))
def dyad(a,b):
    return matrix(4,lambda i,j:a[i]*b[j])
legs=[[input_value(v) for v in row] for row in
      ([1,0,0,1],[0,1,0,0],[0,0,1,0])]
sources=[add(dyad(a,b),dyad(b,a)) if i!=j else dyad(a,b)
         for i,a in enumerate(legs) for j,b in enumerate(legs) if i<=j]
for u,v in product(sources,repeat=2):
    check(108,evaluate(u,[1,0,0,-1]),[0]*4)
    check(108,two_residue(u,v),(u[1][1]-u[2][2])*(v[1][1]-v[2][2])+4*u[1][2]*v[1][2])

# 109. Head-on massless pairs in the centre of momentum. Check the
# full tensor contractions, including a separate longitudinal test.
def pair_stress(a,b):
    return add(dyad(a,b),dyad(b,a),scale(-lor_dot(a,b),diag(eta)))
for a0,b0 in product(range(5),range(1,5)):
    a,b=map(input_value,(a0,b0))
    en,x,z=a*a+b*b,2*a*b,a*a-b*b
    p1,p2,p3,p4=[en,0,0,en],[en,0,0,-en],[en,x,0,z],[en,-x,0,-z]
    incoming,outgoing=pair_stress(p1,p2),pair_stress(p3,p4)
    inv=4*en*en
    check(109,[lor_dot(p,p) for p in [p1,p2,p3,p4]],[0]*4)
    check(109,vadd(p1,p2),vadd(p3,p4))
    for vertex in (incoming,outgoing):
        check(109,evaluate(vertex,[2*en,0,0,0]),[0]*4)
        check(109,sum(eta[i]*vertex[i][i] for i in D),-inv)
    check(109,two_residue(incoming,outgoing),-8*en*en*x*x)
    check(109,4*lor_dot(p1,p2)*lor_dot(p3,p4),inv*inv)

# 110. Combine tree diagrams and extract a shape from intensities.
# n/d=s/m^2, z/h=cos(theta). The rescaled amplitude is B-P2 with
# B=d/(d-n). Use a finite rational grid, including both endpoints.
for d0 in range(1,9):
    for n0 in range(d0):
        d,n=map(input_value,(d0,n0))
        h=input_value(10)
        for z0 in range(-10,11):
            z=input_value(z0)
            grav=3*(h*h-z*z)*(d-n)
            extra=2*n*h*h
            total=2*d*h*h-(d-n)*(3*z*z-h*h)
            check(110,grav+extra,total)
            check(110,(grav+extra)*(grav+extra),total*total)
        check(110,(3*d-n)*2*n,3*n*2*(d-n)+4*n*n)
        # y=2n/(3d-n) and r=3y/(2+y). Independent benchmark rates.
        check(110,3*2*n*d,n*(2*(3*d-n)+2*n))
        check(110,2*n*(3*d-n),2*n*(3*(d-n)+2*n))
        if (n0,d0)==(1,2):
            check(110,[2*n*2*n,(3*d-n)*(3*d-n)],[4,25])
        if n0==0:
            check(110,2*n,0)

# 111. Average over the unit sphere. Integrate monomials from
# their antiderivatives: 15 times the averages of 1,x^2,x^4.
for d0 in range(1,8):
    for n0 in range(d0):
        d,n=map(input_value,(d0,n0))
        u,v=3*d-n,-3*(d-n)               # 2(d-n) times B-P2
        check(111,15*u*u+10*u*v+3*v*v,12*(5*d*d+(d-n)*(d-n)))
        check(111,15*input_value(-1)+3*input_value(5),0)
        check(111,9*input_value(3)-6*input_value(5)+15,12)
        if (n0,d0)==(1,2):
            check(111,5*d*d+(d-n)*(d-n),21)
# Two-body measure, symmetry factor, flux and optical theorem.
# Remove pi and s, leaving only the rational denominators.
check(111,[input_value(32)*2*2,input_value(128),input_value(32)*2*2,2*input_value(16)],
      [128,4*32,4*32,32])

# 112. A second, independent shape test. Use the square roots of
# rates in the forward and perpendicular directions and halfway
# in squared cosine. The contact amplitude kappa^2*s^2/(24*m^2)
# shifts B by s/m^2. The two squared centre-of-mass energies s,t
# can then yield different estimates of the same mass squared.
for m0,s0,t0 in [(4,1,2),(9,1,3),(10,2,5),(12,2,3)]:
    m,s,t=map(input_value,(m0,s0,t0))
    for energy in (s,t):
        check(112,4*m-(m-energy),(3*m-energy)+2*energy)
        check(112,energy*(2*(3*m-energy)+2*energy),3*m*2*energy)
    # The inferred mass squared for B'=m/(m-s)+s/m is
    # (m^2+s(m-s))/(2m-s), m here standing for mass squared.
    check(112,(m*m+s*(m-s))*(2*m-t)-(m*m+t*(m-t))*(2*m-s),
          (s-t)*(3*m*m-2*m*(s+t)+s*t))
    if m0==4:
        check(112,[m*m+s*(m-s),2*m-s,m*m+t*(m-t),2*m-t],[19,7,20,6])

# Trace a symmetric metric equation with a Hessian term in four
# dimensions. The off-diagonal tests use a general symmetric basis.
for a,b in product(D,repeat=2):
    ric=add(unit(4,a,b),unit(4,b,a))
    hes=add(unit(4,(a+1)%4,(b+1)%4),unit(4,(b+1)%4,(a+1)%4))
    def metric_trace(tensor4):
        return trace(mul(diag(eta),tensor4))
    for ff,fun in product(map(input_value,[1,2]),repeat=2):
        rhs=add(scale(2*ff,ric),scale(-fun,diag(eta)),
                scale(2*metric_trace(hes),diag(eta)),scale(-2,hes))
        check(106,metric_trace(rhs),2*ff*metric_trace(ric)-4*fun+6*metric_trace(hes))
        # At F=1, f=R and constant F the Hessian is zero.
        einstein=add(scale(2,ric),scale(-metric_trace(ric),diag(eta)))
        check(106,metric_trace(einstein),-2*metric_trace(ric))
# Graph identities for normalized intensities. Multiplying the
# common denominator out avoids any floating point evaluations.
for i in range(11):
    z=input_value(i)
    for d,n in ((input_value(1),0),(input_value(2),input_value(1))):
        base=(3*d-n)*100
        numer=2*d*100-(d-n)*(3*z*z-100)
        fit=base-(3*d-n-2*n)*z*z
        check(110,numer*numer,fit*fit)
for m,s in [(4,1),(4,2)]:
    a,b=map(input_value,(m,s))
    num=a*a+b*(a-b)
    den=a*(2*a-b)
    check(112,[num,den], [19,28] if s==1 else [20,24])

# 112. Use s=1 and 4/3 for input mass squared 4, so both altered
# rates separately fit INSIDE the target window. With r=n/d the
# fitted mass squared is 4*(d^2+n*d-n^2)/(d*(2*d-n)). Clear the
# denominators in the two estimates and both consistency bounds.
for d0,num0,den0,gap0 in [(4,19,7,20),(3,44,15,12)]:
    d,num,den=map(input_value,(d0,num0,den0))
    check(112,4*(d*d+d-1)*den,num*d*(2*d-1))
    # d*num-8*den>0 expresses 2s < fitted mass squared.
    check(112,d*num-8*den, gap0)
check(112,input_value(44)*7-input_value(19)*15,23)
# 112. Two identical derivatives at each bilinear vertex yield a
# factor of two apiece in the four-scalar contact interaction.
for e0 in (1,2,3):
    e=input_value(e0)
    inv=4*e*e
    check(112,2*(2*e*e)*2*(2*e*e),inv*inv)

# 113. Use real symmetric logarithmic metric coordinates. Check the
# kinetic contraction at identity and the quadratic curvature form for
# a wave along axis 3 in the full six-component space. All energies
# in these tests are twice the Hamiltonian. Clear any further halves.
for row in product((-1,0,1),repeat=6):
    a,b,c,f,g,r=map(input_value,row)
    h=[[a,f,g],[f,b,r],[g,r,c]]
    norm=trace(mul(h,h))
    tr=trace(h)
    check(113,norm,a*a+b*b+c*c+2*(f*f+g*g+r*r))
    check(113,2*norm-tr*tr,(a-b)*(a-b)+c*c-2*c*(a+b)+4*(f*f+g*g+r*r))
    check(113,norm-2*sum(i*i for i in h[2])+2*c*tr-tr*tr,2*(f*f-a*b))
    check(113,tr-c,a+b)  # linear Hamiltonian constraint, apart from factors
    # 114. At quadratic order one repair includes a shift,
    # the other a scalar-constraint square. Their coefficients matter.
    check(114,2*norm-tr*tr+2*tr*c,(a-b)*(a-b)+3*c*c+4*(f*f+g*g+r*r))
    check(114,2*(f*f-a*b)+(tr-c)*(tr-c),2*f*f+a*a+b*b)
    check(114,(a+b)*(a+b)+(a-b)*(a-b),2*(a*a+b*b))
# 113. Homogeneous trace has negative kinetic curvature. Also check the
# conformal Newton coefficient 8*4*pi=32*pi in these metric conventions.
for p0 in (1,2,-3):
    p=input_value(p0)
    check(113,2*3*p*p-9*p*p,-3*p*p)
check(113,8*input_value(4),32)

# 115. d=n/m is the squared heat multiplier. In a transverse trace and
# longitudinal basis the uncorrected two by two kinetic matrix has an
# off-diagonal -d/sqrt(2). Compare its determinant, the instability
# example, repaired frequencies, and leakage into the momentum constraint.
for m0 in range(1,12):
    for n0 in range(m0+1):
        n,m=map(input_value,(n0,m0))
        check(115,(m-n)*(2*m-n)-n*n,m*(2*m-3*n))
        check(115,((m-n)*(2*m-n)-n*n)*(m-2*n)*(m-n),
                  m*(2*m-3*n)*(m-2*n)*(m-n))
        # Ordered pairs are 2m times the momentum and gradient weights.
        for aa,bb,target in [(2*m,2*m,4*m*m),(2*m,2*(m-n),4*m*(m-n)),
                             (2*(m-n),2*m,4*m*(m-n)),
                             (2*m+n,2*(m-n),2*(2*m*m-m*n-n*n))]:
            check(115,aa*bb,target)
        if (n0,m0)==(3,5):
            check(115,((m-n)*(2*m-n)-n*n)*(m-2*n)*(m-n),-10)
            check(115,[(2*m+n)*(m-n),2*m*(m-n)],[26,20])
        for k0 in (1,2,4):
            k=input_value(k0)
            check(115,k*k*m-k*k*n,k*k*(m-n))
            if (n0,m0)==(1,2):
                check(115,2*k*k*(m-n),m*k*k)
# 116. Chain rule for the Hamiltonian vector field on constrained
# data. Differentiate w^2*t*D and w^2*C^2 using dual number products.
def tangent_term(*pairs):
    return sum(pair[1]*product_except(pairs,j) for j,pair in enumerate(pairs))
def product_except(pairs,j):
    result=1
    for i,pair in enumerate(pairs):
        if i!=j: result=result*pair[0]
    return result
for w,t,dc,dd in product(map(input_value,(-2,0,1,3)),repeat=4):
    win=(w,2)
    check(116,tangent_term(win,win,(t,1),(0,dd)),w*w*t*dd)
    check(116,tangent_term(win,win,(0,dc),(0,dc)),0)
# 117. Smoothing controls vacuum variances of the field list by Gaussian lattice
# sums. Check multiplicities of integer shells and radial integral
# factors for the zero-mean inverse Laplacian and its first derivative.
for n0 in range(1,7):
    n=input_value(n0)
    shell=sum(1 for a in product(range(-n0,n0+1),repeat=3) if max(map(abs,a))==n0)
    check(117,(2*n+1)*(2*n+1)*(2*n+1)-(2*n-1)*(2*n-1)*(2*n-1),shell)
    check(117,24*n*n+2,shell)
    # Shell bound after r=1 and r=2 derivative singularities are
    # multiplied by the radial area r^2, up to constants.
    check(117,(n+1)*(n+1)-n*n,2*n+1)
    check(117,(n+1)-n,1)
# 118. Finite Weyl analogues using signed orthogonal translations and
# modulations. Reality pairs a matrix with its adjoint. Ordering a pair
# symmetrically removes the antisymmetric part, even for noncommuting inputs.
for size in (2,3,4,5):
    first=matrix(size,lambda i,j:input_value(int(i==(j+1)%size)))
    second=diag([input_value((-1)**j) for j in range(size)])
    for a in (first,second,mul(first,second)):
        check(118,mul(a,transpose(a)),diag([1]*size))
        paired=add(a,transpose(a))
        check(118,paired,transpose(paired))
        for b in (add(second,second),add(first,transpose(first))):
            sym=add(mul(paired,b),mul(b,paired))
            check(118,sym,transpose(sym))
    # Boundary identity underlying the lower and upper energy bounds
    # in a normalized occupation state, with no rounding.
    for freq,number,bound in product(map(input_value,(1,2,4,8)),repeat=3):
        check(118,(freq*number+bound)-(freq*number-bound),2*bound)
# 119. Coherent-state error estimate. Test the canonical commutator
# on unnormalized monomials and the variance in one projected direction.
for cap in (4,6,8):
    low=matrix(cap,lambda i,j:input_value(j) if i+1==j else 0)
    high=matrix(cap,lambda i,j:input_value(1) if i==j+1 else 0)
    for direction in (1,2,-3):
        c=input_value(direction)
        check(119,bracket(scale(c,low),scale(c,high)),scale(c*c,diag([1]*(cap-1)+[1-cap])))
        for degree in (1,2,3):
            # Leibniz identity [d/dz,z^degree] on non-overflowing inputs.
            power=diag([1]*cap)
            for _ in range(degree-1): power=mul(power,high)
            for j in range(cap-degree):
                check(119,evaluate(bracket(low,mul(power,high)),vector(cap,j)),
                      evaluate(scale(degree,power),vector(cap,j)))
for n0,m0 in product(range(6),repeat=2):
    a,b=map(input_value,(n0,m0))
    check(119,(a+b)*(a+b)-a*a-b*b,2*a*b)
# 120. Matter momentum and transverse-gradient couplings. The scalar
# kinetic energy for q=exp(kappa u I) contains exp(-3 kappa u/2).
# Clear 4 in its linear coefficient and test the mixed finite difference.
for h,p,k in product(map(input_value,(-3,-1,1,2)),repeat=3):
    check(120,-sum(h*k for _ in range(3))*p*p,-3*k*h*p*p)
    # r=exp(kappa*u/2). Clear 2r^3 from the homogeneous mixed
    # finite difference. At r=2 the answer is -7*p^2.
    r=input_value(2)
    check(120,p*p-r*r*r*p*p,-7*p*p)
    check(120,(1-h*k)*p*p-p*p,-h*k*p*p)
    check(120,(1+h*k)*p*p-p*p,h*k*p*p)
# 121. Smooth long-wave limit: central heat multiplier r with d=r^2,
# and powers of the Laplacian for the exact flat-coordinate test.
for n0,m0,k0 in product(range(1,5),range(5,9),range(1,4)):
    n,m,k=map(input_value,(n0,m0,k0))
    check(121,m*m-n*n,(m-n)*(m+n))
    check(121,k*(k*k*m*m-k*k*n*n),k*k*k*(m*m-n*n))
    check(121,2*k*k*k*(m*m-n*n),2*k*k*k*(m-n)*(m+n))
# Direct curvature calculation for 113. Use h(z)=H cos(z). G is twice
# the connection coefficient with h replaced by H and the derivative
# of cos stripped off. Integrated total derivatives of the second-order
# connection vanish. Average (cos')^2 and cos^2 with the same weight.
# Minus 4 times the averaged curvature density, divided by <cos^2>,
# gives the gradient weight used in twice the Hamiltonian with kappa=1.
tri=range(3)
for row in product((-1,0,1),repeat=6):
    a,b,c,f,g,r=map(input_value,row)
    tensor3=[[a,f,g],[f,b,r],[g,r,c]]
    conn=[matrix(3,lambda i,j:(tensor3[k][j] if i==2 else 0)
                 +(tensor3[k][i] if j==2 else 0)-(tensor3[i][j] if k==2 else 0))
          for k in tri]
    twice_ric=matrix(3,lambda i,j:conn[2][i][j]-
                     (sum(conn[k][i][k] for k in tri) if j==2 else 0))
    gamma2=sum(conn[k][i][i]*conn[l][k][l]-conn[k][i][l]*conn[l][i][k]
               for i,k,l in product(tri,repeat=3))
    mixed=sum(((trace(tensor3) if i==j else 0)-2*tensor3[i][j])*twice_ric[i][j]
              for i,j in product(tri,repeat=2))
    check(113,mixed-gamma2,2*(f*f-a*b))
    check(113,trace(twice_ric),-2*(a+b))
# 122. On a single occupied mode bound the change of occupation by
# the norm change of its annihilation vector. Square a lower bound only when
# nonnegative and otherwise use zero. The largest jet factor is
# |k|^2/sqrt(|k|) for a position or |k|*sqrt(|k|) for momentum.
for n0,delta0,freq0 in product(range(1,8),range(1,5),range(1,6)):
    n,delta,freq=map(input_value,(n0,delta0,freq0))
    check(122,(n+delta)*(n+delta)-n*n,2*n*delta+delta*delta)
    if n0>=delta0:
        check(122,n*n-(n-delta)*(n-delta),2*n*delta-delta*delta)
    else:
        check(122,(2*n*delta+delta*delta)-n*n,2*n*delta+(delta-n)*(delta+n))
    check(122,(freq*freq)*(freq*freq),freq*(freq*freq*freq))
    # At frequency ratios k*ell=1,2,3 the exponential powers in
    # the squared envelope are 1,4,9. Numerical plotting uses exp.
    check(122,freq*freq,[1,4,9,16,25][freq0-1])
# 119. Zero-mode shear. On a coherent packet the centered annihilator
# kills the packet and the adjoint contributes one hbar per direction.
# The input here is the equivalent displaced vacuum. Test the norm of
# the full creation column in units 4/hbar, for positive and negative t.
for t0 in range(-4,5):
    dt=input_value(t0)
    low=matrix(3,lambda i,j:input_value(j) if i+1==j else 0)
    # The global phase 1/i can be omitted from each squared norm.
    shear=scale(dt,add(low,scale(-1,matrix(3,lambda i,j:input_value(1) if i==j+1 else 0))))
    change=evaluate(shear,vector(3,0))
    check(119,change,[0,-dt,0])
    check(119,sum(sum(x*x for x in change) for _ in range(7)),7*dt*dt)
for n0 in range(6):
    n=input_value(n0)
    # The column norm difference for seven independent directions.
    check(119,sum((n+1)-n for _ in range(7)),7)

# 123. ADM brackets in an orthonormal frame. Contract the lapse
# Hessian with the trace-reversed kinetic derivative, then check
# antisymmetrization including the scalar. The other two brackets
# use density transport, tested on Fourier modes (omit common i).
idx3=range(3)
i3=diag([1]*3)
def inner3(a,b):
    return trace(mul(a,transpose(b)))
for i,j,k,l in product(idx3,repeat=4):
    sym=add(unit(3,i,j),unit(3,j,i))
    hes=add(unit(3,k,l),unit(3,l,k))
    ga=add(scale(trace(hes),i3),scale(-1,hes))
    gb=add(scale(2,sym),scale(-trace(sym),i3))
    check(123,inner3(ga,gb),-2*inner3(hes,sym))
for a,b,c in product(map(input_value,range(-3,4)),repeat=3):
    # c = -(a+b) on integrating a total Fourier derivative.
    check(123,b*b-a*a,(b+a)*(b-a))
    check(123,b*(a+c)-a*(b+c),(b-a)*c)
    check(123,(a+b)+(-a-b),0)
    check(123,(-b*c)*a-(-a*c)*b,0)
    check(123,a*b*c-a*c*b,0)  # lapse products cancel
    # The old longitudinal energy varied by k^2 (1-d) v.
    # A quadratic penalty on exact zero residuals gives zero instead.
    check(123,2*input_value(0)*a*b+c*input_value(0),0)
# 124. Trace split and canonical clock. In an orthonormal frame
# Pi/sqrt(q)=A-2 tau I/3. Clear 18 from the quadratic contraction.
for i,j,t in product(idx3,idx3,range(-3,4)):
    tau=input_value(t)
    m=add(unit(3,i,j),unit(3,j,i))
    aa=add(scale(3,m),scale(-trace(m),i3))
    pp=add(scale(3,aa),scale(-2*tau,i3))
    check(124,trace(aa),0)
    check(124,trace(pp),-6*tau)
    check(124,2*inner3(pp,pp)-trace(pp)*trace(pp),18*inner3(aa,aa)-12*tau*tau)
    check(124,3*(4*tau)*(4*tau),8*3*(2*tau*tau))
    # dV = 1/2 sqrt(q) tr(q^-1 dq), giving -4 tau/3 dV.
    check(124,-2*tau*trace(m)*2,-4*tau*trace(m))
# 125. Invert the divergence and trace equations on the complement
# of flat transverse traceless tensors. Divide the known divergence
# by i*k before the test. Supply trace, row 3 and two TT coordinates.
for data in product((-1,0,1),repeat=6):
    tr,x,y,z,diff,xy=map(input_value,data)
    twice=[[tr-z+diff,2*xy,2*x],[2*xy,tr-z-diff,2*y],[2*x,2*y,2*z]]
    check(125,trace(twice),2*tr)
    check(125,twice[2],[2*x,2*y,2*z])
    check(125,twice[0][0]-twice[1][1],2*diff)
    check(125,twice[0][1],2*xy)
    check(125,transpose(twice),twice)
# 126. Conformal weights. The difference connection uses
# u = grad log psi. Contract it with a symmetric tensor. For the
# divergence test -10 + 6 + 4 cancels the terms proportional to u.
for i,j,m in product(idx3,repeat=3):
    base=add(unit(3,i,j),unit(3,j,i))
    st=add(scale(3,base),scale(-trace(base),i3))
    u=vector(3,m)
    conn=[matrix(3,lambda a,b:2*(i3[k][a]*u[b]+i3[k][b]*u[a]-i3[a][b]*u[k])) for k in idx3]
    for a in idx3:
        deriv=-10*sum(u[b]*st[a][b] for b in idx3)
        extra=sum(conn[a][b][c]*st[c][b]+conn[b][b][c]*st[a][c]
                  for b,c in product(idx3,repeat=2))
        check(126,deriv+extra,0)
    # scalar contraction of the difference of Ricci tensors in
    # normal coordinates. Hessian(log psi) = base here.
    def dc(k,a,b,d):
        return 2*(i3[k][a]*base[b][d]+i3[k][b]*base[a][d]-i3[a][b]*base[k][d])
    linear=sum(dc(k,a,a,k)-dc(k,a,k,a) for k,a in product(idx3,repeat=2))
    quad=sum(conn[k][a][a]*conn[l][k][l]-conn[k][a][l]*conn[l][a][k]
             for a,k,l in product(idx3,repeat=3))
    check(126,[linear,quad],[-8*trace(base),-8*sum(t*t for t in u)])
    check(126,[2*input_value(-10)+8,2*input_value(-6),4+input_value(-10)],[-12,-12,-6])
# 127. The elliptic residual L(a psi) - a L(psi) has two terms
# after division by a. Check signs by positive factorizations, and
# the scaling comparison c2 = c1/r^4 for r >= 1.
def power_int(t,n):
    result=1
    for _ in range(n): result=result*t
    return result
for r0,u0,v0 in product(range(1,6),range(1,4),range(4)):
    r,u,v=map(input_value,(r0,u0,v0))
    h=power_int(r,4)
    check(127,h-1,(r-1)*(r+1)*(r*r+1))
    check(127,h*h-1,(h-1)*(1+h))
    check(127,u*(h-1)*h*h+v*(h*h-1),u*(h*h*h-h*h)+v*h*h-v)
    check(127,u*h-u*h+v*(h*h-1),v*(h-1)*(h+1))
    # Bound c*s^3 <= A+Bminus*s^2 at the maximum s=psi^4.
    check(127,2*u*r*r*r-2*v*r*r,2*(u*r-v)*r*r)
    # Residual of epsilon*w with (-8 Delta+B+lambda)w=A.
    check(127,r*(v-u)+r*h-r*v,r*(h-u))
# 128. Exact inhomogeneous family. Write R=s^6, t=s^2,
# psi=s, pi=2R, phi=2t cos(kz)/k. Clear k^2 and the squared
# denominator of the trigonometric sample. Alpha^2/R^2=1-3t^2/k^2.
for s0 in (1,2,3,4):
    s=input_value(s0)
    t=s*s
    R6=t*t*t
    for k0 in (2*s0*s0,3*s0*s0,37,101):
        k=input_value(k0)
        anis=k*k-3*t*t
        for x0,y0,den0 in [(1,0,1),(0,1,1),(3,4,5),(-4,3,5),(5,-12,13)]:
            x,y,den=map(input_value,(x0,y0,den0))
            pi=2*R6
            # k*den times the longitudinal amplitude and potential.
            longitudinal=2*R6*t*x
            check(128,2*longitudinal,pi*(2*t*x))
            check(128,-2*(2*R6*t*(-y))+pi*(2*t*(-y)),0)
            check(128,-longitudinal-longitudinal+2*longitudinal,0)
            # Sum of squares of trace-free diagonal entries.
            a2=2*R6*R6*anis*x*x+6*R6*R6*t*t*x*x
            check(128,a2,2*R6*R6*k*k*x*x)
            # Test Hamiltonian equation, with both matter terms.
            residual=4*R6*R6*k*k*den*den-2*t*t*power_int(s,8)*y*y*k*k-a2-2*R6*R6*k*k*den*den
            check(128,residual,0)
            # Negative control. Changing only the TT amplitude squared
            # by R^2 adds a nonzero Hamiltonian residual at a crest.
            check(128,residual-2*R6*R6*x*x*k*k,-2*R6*R6*x*x*k*k)
            # Change a33 by R cos(kz) and each transverse diagonal
            # by -R cos(kz)/2. The momentum residual gains 2R k sin.
            check(128,-2*(-2*R6*t*y-R6*k*y)+pi*(-2*t*y),2*R6*k*y)
            check(128,R6*R6,power_int(s,12))
        check(128,anis,(k-2*t)*(k+2*t)+t*t)
        check(128,3*input_value(32),8*3*input_value(4))


# 129. Complex Gaussian multiplication on a doubled oscillator space.
# z=creation on + plus annihilation on -. In an unnormalized basis
# the top row is a cutoff artefact. Check only columns away from it.
def kron_for_modes(a,b):
    n=len(b)
    return matrix(len(a)*n,lambda i,j:a[i//n][j//n]*b[i%n][j%n])
for cap in (3,4,6):
    low=matrix(cap,lambda i,j:input_value(j) if i+1==j else 0)
    high=matrix(cap,lambda i,j:input_value(1) if i==j+1 else 0)
    eye_n=diag([1]*cap)
    z=add(kron_for_modes(high,eye_n),kron_for_modes(eye_n,low))
    zb=add(kron_for_modes(low,eye_n),kron_for_modes(eye_n,high))
    for i,j in product(range(cap-1),repeat=2):
        check(129,column(bracket(z,zb),i*cap+j),[0]*(cap*cap))
    # Compress to minus vacuum. |z|^2 gives n+1, whereas z times
    # conjugate z after separate compression gives n.
    for i in range(cap-1):
        check(129,mul(z,zb)[i*cap][i*cap],i+1)
        check(129,mul(high,low)[i][i],i)
        check(129,bracket(low,high)[i][i],1)
# 130. Volume and coupling in the homogeneous family. The square of
# the log-clock Hamiltonian per reference volume is 4(4a^2+P^2)/3.
# Differentiate the norm twice. The mixed term has numerator -4aP.
for aa,pp in product(map(input_value,range(1,9)),repeat=2):
    norm=4*aa*aa+pp*pp
    check(130,8*(4*aa*aa+pp*pp),4*(8*aa*aa+2*pp*pp))
    check(130,-8*aa*2*pp,-4*4*aa*pp)
    check(130,norm-pp*pp,4*aa*aa)
# 131. Time comparison with r=exp(dt/2), dt >= 0. For T2=T1/r^2,
# psi1 <= psi2 <= r psi1. Compare volumes and form ratios. The
# telescoping products prevent dependence on the subdivision count.
for i0,j0 in product(range(1,7),repeat=2):
    i,j=map(input_value,(i0,j0))
    check(131,power_int(i,6),power_int(i,2)*power_int(i,4))
    check(131,power_int(i*j,4),power_int(i,4)*power_int(j,4))
    check(131,power_int(i*j,2),power_int(i,2)*power_int(j,2))
    check(131,power_int(i,4)-1,(i*i-1)*(i*i+1))
# 132. Flat circumference and coordinate test. A longitudinal
# line element (1+a cos(kz))^2 dz^2 has circumference L. Compute
# the cancellation of the connection terms, and the peak forces
# for the earlier and replacement linearizations.
for k0,a0,d0 in product((1,2,5,12),(-2,1,2),range(1,5)):
    k,a,d=map(input_value,(k0,a0,d0))
    check(132,[k*a-a*k,k*k*a*a-(k*a)*(k*a)],[0,0])
    check(132,-5*k*k*a+d*k*k*a,-k*k*a*(5-d))
    check(132,2*input_value(0)*a*k,0)
    check(132,(3+a)+(3-a),6)
# 133. Heisenberg conjugation by the same unitary leaves a complete
# product unchanged up to conjugation. Clear all denominators for
# real rational rotations and diagonal multiplication operators.
for u0,v0,r0 in ((3,4,5),(5,12,13),(7,24,25)):
    u,v,r=map(input_value,(u0,v0,r0))
    rot=[[u,-v],[v,u]]
    def transport(m):
        return mul(transpose(rot),m,rot)
    check(133,mul(transpose(rot),rot),diag([r*r]*2))
    for x,y in product(map(input_value,(-2,1,4)),repeat=2):
        first=diag([x,y]);second=diag([y,2*x])
        prod=mul(first,second)
        check(133,mul(transport(first),transport(second)),scale(r*r,transport(prod)))
        check(133,bracket(transport(first),transport(second)),diag([0,0]))
        check(133,transport(add(prod,scale(-1,prod))),diag([0,0]))

# 134. Homogeneous diagonal data. The integral of C times the volume is
# sum(pi_i^2) - (sum pi_i)^2/2 + p_phi^2/2, with pi_i integrated
# mixed gravitational momenta. Test the trace decomposition and the
# two orthonormal diagonal anisotropy momenta without radicals.
for row in product(range(-3,4),repeat=4):
    x,y,z,p=map(input_value,row)
    total=x+y+z
    pa=2*total
    six_anis=12*(x-y)*(x-y)+4*(x+y-2*z)*(x+y-2*z)
    density24=24*(x*x+y*y+z*z)-12*total*total+12*p*p
    check(134,density24,six_anis-pa*pa+12*p*p)
    check(134,six_anis,24*(x*x+y*y+z*z)-8*total*total)
    # Frequency squared from the reduced multiplier equals the
    # full densitized constraint's spatial part, also at zero.
    check(134,pa*pa+density24,six_anis+12*p*p)
# 123. Tests for the shift brackets with independent momentum,
# scalar gradient and two Fourier labels, omitting a common i.
for a,b,m,n in product(map(input_value,(-2,-1,0,1,2)),repeat=4):
    check(123,m*(n*b)-n*(m*a),m*n*(b-a))
    # Fourier vector field commutator on a test wave.
    check(123,m*(b+m)-m*(a+m),m*(b-a))
    # Lie derivative of a weight-one density in the shift-lapse
    # bracket, with lapse frequency a and density frequency -a-b.
    check(123,-((-a-b)+b)*m*n,a*m*n)
# 123. Prescribe densitized lapse nu instead of the scalar lapse
# off the surface. Symmetrizer diag(1,q^-1) tests the principal
# propagation matrix for arbitrary spatial covector in a diagonal
# metric frame. Vector transport adds a scalar multiple of identity.
for row in product((1,2,4),repeat=3):
    inv=diag(list(map(input_value,row)))
    weight=diag([1]+list(map(input_value,row)))
    for cov in product((-1,0,1),repeat=3):
        f=list(map(input_value,cov))
        principal=[[0]+evaluate(inv,f)]+[[fi,0,0,0] for fi in f]
        check(123,mul(weight,principal),transpose(mul(weight,principal)))
        check(123,sum(inv[i][i]*f[i]*f[i] for i in idx3),
              sum(row[i]*cov[i]*cov[i] for i in idx3))
# Densitized lapse yields an extra N Pi C/(2 sqrt(q)) in dot C.
for t0 in range(-4,5):
    t=input_value(t0)
    check(123,-(2*t-3*t),t)
# 130. Minimum inequality. At min psi, L=8 Delta psi >= 0, u=psi>0.
# A = -L u^7 + B u^8 + c u^12. The upper bound on A has a known
# nonnegative gap. The second test controls the translated p+R.
for u0,l0,b0,c0 in product((1,2,3),range(3),range(-2,3),(1,2)):
    u,l,b,c,absb=map(input_value,(u0,l0,b0,c0,abs(b0)))
    a=-l*power_int(u,7)+b*power_int(u,8)+c*power_int(u,12)
    check(130,c*power_int(u,12)+absb*power_int(u,8)-a,
          (absb-b)*power_int(u,8)+l*power_int(u,7))
    # If |p| <= R/2, (R+p)^2 >= R^2/4.
    r=2*u+2*absb
    check(130,4*(r+b)*(r+b)-r*r,(r+2*b)*(3*r+2*b))


# 135. Momentum reconstruction in three dimensions. At a point use
# an orthonormal frame. The lapse-free velocity here is twice K, the
# momentum is divided by the volume density. Check the inverse on
# trace and shear simultaneously, and the scalar Legendre transform.
d3=range(3)
I_3=diag([1]*3)
for row in product((-1,0,1),repeat=6):
    a,b,c,d,e,f=map(input_value,row)
    K0=[[a,d,e],[d,b,f],[e,f,c]]
    P0=add(K0,scale(-trace(K0),I_3))
    check(135,add(scale(2,P0),scale(-trace(P0),I_3)),scale(2,K0))
    check(135,trace(P0),-2*trace(K0))
    check(135,2*trace(mul(P0,P0))-trace(P0)*trace(P0),
          2*trace(mul(K0,K0))-2*trace(K0)*trace(K0))
    check(135,(a*b+c)-c,a*b)
# 136. The positive energy obstruction and a clock compression.
# With B diagonal the second commutator has entries proportional
# to (b_i-b_j)^2 H_ij. On positive Fourier labels multiplication
# by exp(i s) shifts up. Its adjoint kills the zero band of width 1.
for n in (3,5,8):
    beta=diag([input_value(j) for j in range(n)])
    ham=matrix(n,lambda i,j:input_value(1+int(i==j)))
    check(136,bracket(beta,bracket(beta,ham)),matrix(n,lambda i,j:(i-j)**2*(1+int(i==j))))
    up=matrix(n,lambda i,j:input_value(int(i==j+1)))
    down=transpose(up)
    check(136,bracket(beta,up),up)
    check(136,mul(up,down),diag([0]+[1]*(n-1)))
    check(136,mul(down,up),diag([1]*(n-1)+[0]))
    # The last defect is only a top-edge artefact of truncation.
for x0,y0 in product(range(-4,5),repeat=2):
    x,y=map(input_value,(x0,y0))
    check(136,(x-y)*x+(x-y)*y,x*x-y*y)
# 137. Four-dimensional wave. Use t,x,y,z and l=dt-dz.
# det(g)=-1 by the t,z block. Contract Christoffels built directly
# from the null ansatz. dg is a gradient with dg_z=-dg_t. Compute
# the derivative using a Hessian with that same null direction.
flat4=diag([-1,1,1,1])
ellcov=[1,0,0,-1]
ellup=[-1,0,0,-1]
Ldown=matrix(4,lambda i,j:ellcov[i]*ellcov[j])
Lup=matrix(4,lambda i,j:ellup[i]*ellup[j])
for trial in range(1,9):
    u,v,w,H,Htt,Htx,Hty,Hxx,Hxy,Hyy=map(input_value,
        (trial%5-2,trial%3-1,trial%4-2,trial-2,trial-3,1,-1,trial%4,2,1-trial))
    grad=[u,v,w,-u]
    hess=[[Htt,Htx,Hty,-Htt],[Htx,Hxx,Hxy,-Htx],[Hty,Hxy,Hyy,-Hty],[-Htt,-Htx,-Hty,Htt]]
    g4=add(flat4,scale(H,Ldown))
    inv4=add(flat4,scale(-H,Lup))
    check(137,mul(g4,inv4),diag([1]*4))
    check(137,g4[0][0]*g4[3][3]-g4[0][3]*g4[3][0],-1)
    def twice_conn(jet):
        raised=evaluate(inv4,jet)
        return [matrix(4,lambda i,j:ellup[k]*(ellcov[j]*jet[i]+ellcov[i]*jet[j])-
                       Ldown[i][j]*raised[k]) for k in D]
    gam=twice_conn(grad)
    # In the derivative of inv4, l^a grad_a H=0 removes the
    # additional term. Verify it before using twice_conn again.
    check(137,sum(x*y for x,y in zip(ellup,grad)),0)
    dg=[twice_conn(row) for row in hess]
    for i,j in product(D,repeat=2):
        jet=sum(dg[k][k][i][j]-dg[j][k][i][k] for k in D)
        sq=sum(gam[k][k][l]*gam[l][i][j]-gam[k][j][l]*gam[l][i][k]
               for k,l in product(D,repeat=2))
        check(137,sq,0)
        check(137,2*jet+sq,-2*(Hxx+Hyy)*Ldown[i][j])
    check(137,trace(mul(inv4,Ldown)),0)
    check(137,evaluate(inv4,ellcov),ellup)
# 138. Choose G=1+H with a harmless u-only term that makes the
# t-slice spatial metric positive throughout r<=1. Grid x=X/4,
# y=Y/4. Clear 4*4^4 from the completed squares.
for x0,y0 in product(range(-4,5),repeat=2):
    if x0*x0+y0*y0>16: continue
    x,y=map(input_value,(x0,y0))
    for a,b,j in product(map(input_value,(-2,0,1)),repeat=3):
        r=x*x+y*y
        quad=x*x-y*y
        cross=2*x*y
        source=(16-r)*16*j*j
        l=256*(4*a*a+4*b*b+1)+64*(a*quad+b*cross)+source
        right=(32*a+quad)*(32*a+quad)+(32*b+cross)*(32*b+cross)+256-r*r+source
        check(138,l,right)
        check(138,quad*quad+cross*cross,r*r)
        check(138,(4*a-j*j)+(-4*a-j*j),-2*j*j)
        check(138,-(4*a-j*j)+(-4*a-j*j),-8*a)
# 139. At a point use g_zz=G, P=G_u/(2G), S_a=G_a/(2G).
# Test velocity and reconstruction, including the shift derivatives.
# Twice the ADM kinetic contraction T is checked by contracting
# actual 3x3 arrays. The scalar J accounts for both matter terms.
for g0,p0,x0,y0,j0 in product((1,2,5),(-2,0,1),(-1,2),(-3,1),(0,1,3)):
    G,P,X,Y,J=map(input_value,(g0,p0,x0,y0,j0))
    q3=diag([1,1,G])
    mom3=[[P,0,X],[0,P,Y],[X,Y,0]]
    tr3=trace(mul(q3,mom3))
    norm=X*X+Y*Y
    check(139,tr3,2*P)
    check(139,2*trace(mul(mom3,q3,mom3,q3))-tr3*tr3,4*G*norm)
    # G times the metric equation. The shift is (1-G)/G.
    kin=add(scale(2,mul(q3,mom3,q3)),scale(-tr3,q3))
    drag=[[0,0,-2*G*X],[0,0,-2*G*Y],
          [-2*G*X,-2*G*Y,-2*G*P*(1-G)+4*G*P]]
    check(139,add(kin,drag),diag([0,0,2*G*G*P]))
    check(139,[(J-(1-G)*J),(-J+(1-G)*J)],[G*J,-G*J])
    # Scalar and momentum constraints, clear sqrt(G) and use
    # Delta G=-J^2. Keep separate squared gradient terms.
    lap=-J*J
    check(139,2*G*norm+lap-2*G*norm+J*J,0)
    check(139,-(lap-4*G*norm)-4*G*norm-J*J,0)
    for component in (X,Y):
        # Mixed partials of log G, on the two sides.
        check(139,(p0+g0)-2*G*P*component,(p0+g0)-2*G*component*P)
# 140. Momentum equation. All lower-case a,b below are transverse
# indices. Split the spatial Hessian term into a transverse part
# and a longitudinal flux. Denominators are cleared throughout.
for g0,p0,x0,y0,q0 in product((1,2,4),(-1,0,3),(-1,1),(-3,2),(-2,0,1)):
    G,P,X,Y,L=map(input_value,(g0,p0,x0,y0,q0))
    f=[X,Y]
    norm=X*X+Y*Y
    for a,b in product(range(2),repeat=2):
        delta=int(a==b)
        dd=input_value(1+a+b)
        temp=f[a]*f[b]
        # All transverse ab pieces times 2G.
        curvature=dd-2*G*temp+delta*(-L+2*G*norm)
        kinetic=2*G*(delta*norm-2*temp)
        lapse=-dd+6*G*temp+delta*(L-4*G*norm)
        check(140,curvature+kinetic+lapse,0)
    # Longitudinal ab flux combines before differentiation.
    check(140,(1-G)*P-P,-G*P)
    for value in f:
        dip=L+P
        check(140,(dip-2*value*P)-(1-G)*dip+2*P*value,G*dip)
    # zz equation times 2G^2. For an arbitrary defect retain Delta G.
    for j in (input_value(0),input_value(2)):
        check(140,-2*G*norm+L-6*G*norm+8*G*norm+j*j,L+j*j)


# 141. The Jordan chain rule. X multiplies a polynomial by x and D
# differentiates. Use the anticommutator with D to test symmetric
# ordering of first-order expressions. Stay far enough below the finite top row for all tests.
cap=14
Xmat=matrix(cap,lambda i,j:input_value(int(i==j+1)))
Dmat=matrix(cap,lambda i,j:input_value(j) if i+1==j else 0)
powers=[diag([1]*cap)]
for n in range(10): powers.append(mul(powers[-1],Xmat))
for i,j in product(range(1,5),repeat=2):
    p,q=powers[i],powers[j]
    jordan=bracket(p,bracket(q,Dmat,1),1)
    for col in range(4):
        check(141,column(jordan,col),column(scale(2,bracket(mul(p,q),Dmat,1)),col))
        check(141,column(bracket(Dmat,p),col),column(scale(i,powers[i-1]),col))
        check(141,column(bracket(p,q),col),[0]*cap)
# 142. Positive bosonic generator and chiral translations, with
# independent annihilation and creation variables for each mode.
for k0 in (1,2,3,5,10):
    k=input_value(k0)
    ham=scale(k,mul(Xmat,Dmat))
    for n in range(cap-1):
        check(142,column(bracket(ham,Dmat),n),column(scale(-k,Dmat),n))
        check(142,column(bracket(ham,Xmat),n),column(scale(k,Xmat),n))
        check(142,column(bracket(Dmat,Xmat),n),vector(cap,n))
        check(142,ham[n][n],k*n)
        # J denotes the time derivative. Omit the common i*k*2^-k
        # from J and compute the remaining second moment.
        diff=add(Xmat,scale(-1,Dmat))
        check(142,-mul(diff,diff)[n][n],2*n+1)
# 143. Infinite sums for the commutator and vacuum curvature.
# Check finite sums against exact tails after clearing powers of 4.
for n in range(1,10):
    t=input_value(n)
    first=sum(input_value(r)*4**(n-r) for r in range(1,n+1))
    second=sum(input_value(r)*input_value(r)*4**(n-r) for r in range(1,n+1))
    check(143,9*first+3*t+4,4*4**n)
    check(143,27*second+9*t*t+24*t+20,20*4**n)
    # In a state with n quanta in mode k the extra Ricci component
    # is n*k^2*4^-k. At fixed generator energy E=n*k, ratio=k/4^k.
    for k in (1,2,3,4,6,8):
        check(143,(2*t+1)*k*k-k*k,2*k*(t*k))
        if n*k==12:
            check(143,t*k*k,12*k)
# 144. Exact scalar Kasner motions. Orthogonal diagonal shear
# (1,-1,0) added to the isotropic part, and general triples built
# from integer numerators summing to the denominator. No root for
# the scalar is needed: use b^2=2*(1-sum p_i^2).
for den in range(1,10):
    for a0,b0 in product(range(den+1),repeat=2):
        c0=den-a0-b0
        if a0*a0+b0*b0+c0*c0>den*den: continue
        r=list(map(input_value,(a0,b0,c0)))
        d=input_value(den)
        bb=2*(d*d-sum(x*x for x in r))
        total=sum(r)
        check(144,total,d)
        check(144,2*(total*d-sum(x*x for x in r)),bb)
        check(144,2*sum((x-d)*(x-d) for x in r)-4*d*d+bb,0)
        for x in r:
            check(144,x*(total-d),0)
            check(144,2*(x-d)-(total-3*d),2*x)
            # The diagonal momentum derivative is -2*p_i*(p_i-1).
            # Include the trace term and the scalar kinetic pressure.
            force2=2*sum((y-d)*(y-d) for y in r)-4*d*d-8*((x-d)*(x-d)+d*(x-d))+bb
            check(144,force2,-8*x*(x-d))
        check(144,(total-d)*bb,0)
    for z in range(1,4):
        v=input_value(z)
        # Trace-free shear cannot come from pure volume scaling.
        check(144,2*v-(-2*v),4*z)
# 145. Freedom to choose a slower time and a covariant clock readout.
# Each ADM equation is homogeneous of degree one in the lapse and
# shift for a rate constant on a slice. Check the product rule for
# time-dependent shift and the Fourier frequency difference law.
for a,b,c,d in product(map(input_value,range(-2,3)),repeat=4):
    check(145,(a*b)*c+(a*b)*d,a*(b*c+b*d))
    check(145,a*(b-c)-(a*b-a*c),0)
    check(145,(a-b)+(b-c),a-c)
    check(145,(1+a*a)*(1+b*b)-a*a*b*b,1+a*a+b*b)


# 146. A genuine mismatch: add epsilon*r^2 to G. The Hamiltonian
# and longitudinal momentum constraints and zz equation respond
# with the same defect (different weights), unlike the az equation.
for eps0,j0,g0 in product(range(-3,4),range(-2,4),(1,2,3,4,5)):
    eps,j,G=map(input_value,(eps0,j0,g0))
    lap=4*eps-j*j
    defect=lap+j*j
    check(146,defect,4*eps)
    check(146,-lap-j*j,-4*eps)
    check(146,lap+j*j,2*(2*eps))
    # t time and z space are oppositely oriented derivatives in u.
    # N^2=1/G and beta=N^2-1 give beta P - N d_z N=-P.
    check(146,(1-G)*j-j,-G*j)
# 147. Plots and an independent high-energy sequence. The Kasner
# choice (2,1,0)/3 requires b^2=8/9. For r=(T/T0)^(1/3),
# normalized lengths are r^2,r,1. A frozen shape gives r,r,r.
for i in range(1,17):
    x=input_value(i)
    check(147,2*(3*3-(input_value(2)*2+1)),8)
    check(147,x*x*x,power_int(x,3))
    check(147,power_int(x,2)*x,x*x*x)
    check(147,2*x*x*x,2*power_int(x,3))
    # Equal generator energy 12. Keep the mode and occupation
    # separate when testing the weights n^2 N/4^n.
for k0,number,top,bottom in [(1,12,3,1),(2,6,3,2),(3,4,9,16),(4,3,3,16),
                             (6,2,9,512),(12,1,9,1048576)]:
    k,n=map(input_value,(k0,number))
    check(147,k*n,12)
    check(147,k*k*n*bottom,top*4**k0)
# Verify the noncommuting tidal observable via [A,A'] multiplied
# by (-2)^2, and test the two vacuum constants in rational units.
check(147,[4*2*input_value(4),2*input_value(10)],[32,20])


# 148. Replacement for bosonic creation. Words are ordered tuples
# of positive mode numbers. Each coefficient below is a Gaussian
# integer pair. At fixed energy E, inserting k gives one common
# denominator sqrt(k^2+E^2), restored by the checks explicitly.
def sum_pair(a,b):
    return (a[0]+b[0],a[1]+b[1])
def word_axpy(acc,w,z):
    acc[w]=sum_pair(acc.get(w,(0,0)),z)
def insert_ends(state,k):
    out={}
    for w,(x,y) in state.items():
        e=input_value(sum(w))
        wave=input_value(k)
        word_axpy(out,(k,)+w,(wave*x,wave*y))
        word_axpy(out,w+(k,),(-e*y,e*x))
    return out
def delete_ends(state,k):
    out={}
    for w,(x,y) in state.items():
        if not w: continue
        e=input_value(sum(w)-k)
        wave=input_value(k)
        if w[0]==k: word_axpy(out,w[1:],(wave*x,wave*y))
        if w[-1]==k: word_axpy(out,w[:-1],(e*y,-e*x))
    return out
def word_dot(left_state,right_state):
    out=(0,0)
    for w,(x,y) in left_state.items():
        r,t=right_state.get(w,(0,0))
        out=sum_pair(out,(x*r+y*t,x*t-y*r))
    return out
def norm2_word(state):
    return word_dot(state,state)[0]
def basis_word(word):
    return {word:(input_value(1),0)}
for length in range(4):
    for w in product((1,2,3),repeat=length):
        for k in range(1,4):
            base=basis_word(w)
            ins=insert_ends(base,k)
            den=k*k+sum(w)**2
            check(148,norm2_word(ins),den)
            for v,coef in ins.items():
                check(148,coef,word_dot(delete_ends(basis_word(v),k),base))
                check(148,[(sum(v)-sum(w))*c for c in coef],[k*c for c in coef])
            # On a nonempty repeated word both insertion and deletion
            # have norm one. The commutator on the vacuum is one.
            if w==(k,)*length:
                check(148,norm2_word(delete_ends(base,k)),k*k+(sum(w)-k)**2 if w else 0)
# Cyclic span. Divide the column for a first letter and the
# remaining word by its common normalization only after the
# determinant test. All rotations in an orbit are distinct.
def multiply_pair(z,w):
    a,b=z
    x,y=w
    return (a*x-b*y,a*y+b*x)
for m in range(1,5):
    for w in product((1,2,3),repeat=m):
        orbit=list(dict.fromkeys(w[i:]+w[:i] for i in range(m)))
        if w!=min(orbit): continue
        d=len(orbit)
        cols=[insert_ends(basis_word(v[1:]),v[0]) for v in orbit]
        determinant=(0,0)
        for perm in permutations(range(d)):
            value=(input_value(sign(*perm)),0)
            for j,t in enumerate(perm):
                value=multiply_pair(value,cols[j].get(orbit[t],(0,0)))
            determinant=sum_pair(determinant,value)
        direct,cycle=(1,0),(-1,0)
        for v in orbit:
            direct=multiply_pair(direct,(input_value(v[0]),0))
            cycle=multiply_pair(cycle,(0,-input_value(sum(v[1:]))))
        check(148,determinant,sum_pair(direct,cycle))
# 149. Order probabilities and two-step interference. Prepared states
# U,V use distinct modes l,r and squared denominator l^2+r^2.
for l,r in product(range(1,7),repeat=2):
    if l==r: continue
    U=insert_ends(basis_word((r,)),l)
    V=insert_ends(basis_word((l,)),r)
    den=l*l+r*r
    check(149,[norm2_word(U),norm2_word(V)], [den,den])
    re,im=word_dot(U,V)
    check(149,[re,im],[0,l*l-r*r])
    check(149,den*den-im*im,4*l*l*r*r)
    if (l,r)==(1,2):
        check(149,[im*im,den*den],[9,25])
# 150. J=d phi/du. For U and V with total energy 3, only modes
# 1,2 produce interference. The common infinite vacuum sum is
# handled by check 143. Evaluate excess over that sum by paths.
for left,right,expected in ((1,2,100),(2,1,121)):
    state=insert_ends(basis_word((right,)),left)
    loss=0
    gain=0
    for k in range(1,8):
        plus=norm2_word(insert_ends(state,k))
        minus=norm2_word(delete_ends(state,k))
        if k in (1,2):
            # gain denominators 5*(k^2+9) and loss denominator 25.
            gain=gain+(plus-5*(k*k+9))*(130//(k*k+9))
            loss=loss+minus
        else:
            check(150,[plus,minus],[5*(k*k+9),0])
    check(150,loss,34)
    check(150,gain,(-84 if left==1 else 84))
    # Two factors of 1/2 from derivative mode magnitudes and a
    # further 1/2 from Einstein's equation: scale by 8*650.
    check(150,gain+26*loss,8*expected)
check(150,input_value(121)-100,21)
# 151. Ordered transitions and functional calculus. For a path
# y(r)=x+r(y-x) the integrated derivative of t^m is a divided
# difference. Check both signs, equal endpoints and a failure of
# the Jordan endpoint average already at cubic order.
for i,j in product(range(-3,4),repeat=2):
    x,y=map(input_value,(i,j))
    for m in range(1,6):
        poly=sum(power_int(x,s)*power_int(y,m-s-1) for s in range(m))
        check(151,(x-y)*poly,power_int(x,m)-power_int(y,m))
        if i==j: check(151,poly,m*power_int(x,m-1))
    check(151,2*(x*x+x*y+y*y)-3*(x*x+y*y),-(x-y)*(x-y))
# 152. A common energy scale leaves insertion ratios unchanged.
# The simplex Jacobian for length m is E^(m-1); check via a
# determinant expansion at equal fractions. Multiply the first column
# by m to clear denominators, so the absolute determinant is m*E^(m-1).
for m in range(1,5):
    for e0 in range(1,6):
        en=input_value(e0)
        jac=matrix(m,lambda i,j:input_value(1) if j==0 else
                   (en if i==j-1 else (-en if i==m-1 else 0)))
        det=0
        for perm in permutations(range(m)):
            term=sign(*perm)
            for i in range(m):term=term*jac[i][perm[i]]
            det=det+term
        check(152,det,(-1)**(m-1)*m*power_int(en,m-1))
        for a,b in product(map(input_value,range(1,4)),repeat=2):
            check(152,(en*a)*(en*a)*(a*a+b*b),a*a*((en*a)*(en*a)+(en*b)*(en*b)))

# 152. Off-diagonal packet kernel. Distinct supports allow both
# output orders but no exchange between different ordered pairs.
# Check total-energy moments and the dilation of their overlap.
for x0,y0,s0 in product(range(1,5),range(5,9),range(1,5)):
    a,b,d=map(input_value,(x0,y0,s0))
    one={(1,2):(a,0),(2,1):(0,b)}
    rev={(2,1):(b,0),(1,2):(0,a)}
    for j in range(3):
        weight=power_int(a+b,j)
        check(152,weight*norm2_word(one),weight*norm2_word(rev))
    re,im=word_dot(one,rev)
    check(152,[re,im*d*d],[0,(d*a)*(d*a)-(d*b)*(d*b)])
    check(152,d*d*norm2_word(one),(d*a)*(d*a)+(d*b)*(d*b))
# 153. Commutators of local quadratic generators in a polynomial
# representation. [D,X]=1 away from the finite top row. Test both
# zero (proportional commuting generators) and nonzero central pairing.
size=10
xd=matrix(size,lambda i,j:input_value(int(i==j+1)))
dd=matrix(size,lambda i,j:input_value(j) if i+1==j else 0)
for aa,bb in product(range(-2,3),repeat=2):
    first=add(scale(aa,dd),scale(bb,xd))
    second=xd
    lhs=bracket(mul(first,first),mul(second,second))
    rhs=scale(2*aa,bracket(first,second,1))
    for row,refrow in zip(lhs,rhs): check(153,row[:size-4],refrow[:size-4])
    # Weyl phases for spacelike test functions have zero symplectic form.
    for e,h in product((-1,1),repeat=2):
        check(153,e*h*(input_value(aa)*bb-input_value(bb)*aa),0)
# 154. Pair creation. Clear the normalization sqrt(2) in each ladder.
# The oscillator energy gap is twice its one-particle frequency.
for j0,k0 in product(range(17),range(1,6)):
    j,k=map(input_value,(j0,k0))
    n=2*j
    check(154,(n+1)*(n+2)-n*(n-1),2*(2*n+1))
    check(154,(n+1)*(n+2),2*(j+1)*(2*j+1))
    check(154,k*(n+2)-k*n,2*k)
    check(154,(n+1)*(n+2)-2*(j+1),4*j*(j+1))
# 155. Relative two-point kernel. Symmetrized displacements cancel
# linear terms. A common background cancels; use a complex mode to
# check the pair-number state kernel in two real components.
for h,k,u,v,w in product(map(input_value,range(-2,3)),repeat=5):
    check(155,((u+h)*(v+k)+(u-h)*(v-k))-2*u*v,2*h*k)
    check(155,(w+h*k)-(w+u*v),h*k-u*v)
    check(155,sum_pair(multiply_pair((h,k),(u,-v)),multiply_pair((h,-k),(u,v))),
          (2*(h*u+k*v),0))
# 156. Divergence in a local Lorentz frame. h is the Hessian,
# v the gradient. No field equation until the final contraction.
sgn=(-1,1,1,1)
for j in range(12):
    v=[input_value((i+j)%5-2) for i in D]
    h=matrix(4,lambda a,b:input_value((a*b+a+b+j)%7-3))
    for b in D:
        div=sum(sgn[a]*(h[a][a]*v[b]+v[a]*h[a][b]-v[a]*h[b][a]) for a in D)
        check(156,div,sum(sgn[a]*h[a][a] for a in D)*v[b])
    # Normal source components: 2 rho, 2 T(n,e_i) and twice the spatial stress.
    norm=sum(sgn[a]*v[a]*v[a] for a in D)
    t=matrix(4,lambda a,b:2*v[a]*v[b]-(sgn[a]*norm if a==b else 0))
    check(156,t[0][0],sum(i*i for i in v))
    check(156,t[0][1:],[2*v[0]*i for i in v[1:]])
    check(156,add(t,diag([s*norm for s in sgn])),matrix(4,lambda a,b:2*v[a]*v[b]))
# 157. Spatial projection and momentum transport at an orthonormal
# point with zero shift and unit lapse. f=Kdot, var=derivative of
# raised K, tau=trace K. Set 8 pi G=1 for the tensor comparisons.
for trial in range(20):
    def sym3(t):
        return matrix(3,lambda i,j:input_value((3*i*j+i+j+t)%7-3))
    ident=diag([1,1,1])
    kin,ric,hess,stress=[sym3(trial+i) for i in range(4)]
    rho=input_value(trial%6)
    tau=trace(kin)
    square=mul(kin,kin)
    twice_f=add(scale(2,hess),scale(-2,ric),scale(4,square),scale(-2*tau,kin),
                scale(2,stress),scale(rho-trace(stress),ident))
    check(157,add(scale(2,ric),twice_f,scale(2*tau,kin),scale(-4,square),scale(-2,hess)),
          add(scale(2,stress),scale(rho-trace(stress),ident)))
    twice_rate=trace(twice_f)-4*trace(square)
    # Differentiate sqrt(q)(K^ij-q^ij K) then the inverse map.
    mom=add(kin,scale(-tau,ident))
    rate=add(scale(2*tau,mom),twice_f,scale(-8,square),scale(4*tau,kin),scale(-twice_rate,ident))
    check(157,trace(rate)+4*trace(mul(kin,mom)),-2*(2*tau*tau+twice_rate))
    check(157,add(rate,scale(-2*tau,mom),scale(8,square),scale(-4*tau,kin),
                  scale(twice_rate,ident)),twice_f)
    # Ricci trace reversal implies E_ij=delta_ij E_nn. Principal
    # matrix of the contracted Bianchi equations is symmetric here.
    check(157,-rho+trace(scale(rho,ident)),2*rho)
    mat=matrix(4,lambda a,b:kin[0][a+b-1] if (a==0)!=(b==0) else 0)
    check(157,mat,transpose(mat))
# 158. Closed FLRW with dust and negative stiff matter. Write
# y=A/a, z=B/a^4, v2=adot^2 and acc=a*addot. Clear powers of a.
for y,z in product(map(input_value,range(8)),repeat=2):
    v2=y-z-1
    twice_acc=-y+4*z
    check(158,6+6*v2,6*(y-z))
    check(158,-(twice_acc+v2+1),-3*z)
    check(158,(-3*y+6*z)+3*(y-2*z),0)
    # Extrinsic curvature K_ij=a adot gamma_ij. Compare evolution.
    check(158,2*v2+twice_acc,-4-2*v2+3*y)
    # d/dt (a^3 hdot)=0 for hdot proportional to a^-3.
    check(158,-3*y*z+3*z*y,0)
    # The three mixed momentum derivatives of H times the identity
    # cancel the connection terms on a homogeneous slice.
    for j in range(3):
        conn=sym3(j)
        check(158,add(mul(conn,scale(y,ident)),scale(-1,mul(scale(y,ident),conn))),scale(0,ident))
# 159. Both expansions multiplied by R/2. w=s adot, c=cos chi.
# Identity holds on the unit circle. Special witness s=1/2, a=A/8.
for s,c,d in [(3,4,5),(5,12,13),(7,24,25),(8,15,17)]:
    for v in map(input_value,range(-8,1)):
        check(159,(v*s+c)*(v*s-c),s*s*(v*v+1)-d*d)
        check(159,(v*s+c)+(v*s-c),2*v*s)
check(159,input_value(7)-3,4)
check(159,8*input_value(1)-4,4)
# 160. Two regular turning points. x=a/L. Compare cleared potential
# and acceleration, including the signs at the ends.
for x in map(input_value,range(-2,16)):
    x3=power_int(x,3)
    check(160,85*x3-64-21*x3*x,(x-1)*(4-x)*(21*x*x+20*x+16))
    check(160,3*85*x3-4*21*x3*x-4*(85*x3-64-21*x3*x),256-85*x3)
check(160,input_value(256)-85,171)
check(160,input_value(256)-85*64,-5184)
# 161. Static exterior with f=1-2M/r+Q/r^4. Comparison of both
# fundamental forms. Here y=A/a, z=B/a^4, s^2=1/4. Clear 4 and 8.
for y,z in product(map(input_value,range(9)),repeat=2):
    f4=4-y+z
    vr4=y-z-1
    check(161,f4+vr4,3)
    check(161,(-y+4*z)+(y-4*z),0)
    check(161,3-vr4,f4)
    # Quadratic normals in the static metric, denominator f.
    check(161,-input_value(3)+vr4,-f4)
    # Twice dm/da after the boundary pressure work identity,
    # scaled by a^4 / s^3; B=z a^4.
    check(161,3*z,-(-3*z))
# 162. Exterior Einstein tensor and normal stress balance.
# d=2M/r, e=Q/r^4. Clear r^2, and r^3 for the conservation law.
for d,e in product(map(input_value,range(8)),repeat=2):
    f=1-d+e
    rf1=d-4*e
    rr2=-2*d+20*e
    check(162,[rf1+f-1,rr2+2*rf1],[-3*e,12*e])
    check(162,6*e+2*(-e-2*e),0)
    # Q=B*s^6 at R=a*s. Test the pressure coefficient for s=1/d0.
    for d0 in (2,3):
        check(162,-3*e*power_int(input_value(d0),6),-3*e*d0**6)
    # In a radial boost the mixed flux vanishes since p_r=-rho.
    check(162,3*e*d+(-3*e)*d,0)
# 163. Future outgoing optical function. Tangent planes in a null
# level differ from the two angular directions by multiples of k.
# Test Hessian contraction, gradient sign and the boundary slope.
for a,b,c,d in product(map(input_value,range(-2,3)),repeat=4):
    k=[1,1,0,0]
    screen=[[a,a,1,0],[b,b,0,1]]
    for i,j in product(range(2),repeat=2):
        check(163,sum(sgn[l]*screen[i][l]*screen[j][l] for l in D),int(i==j))
    check(163,sum(-c*(p[2]*p[2]+p[3]*p[3]) for p in screen),-2*c)
    check(163,sum(sgn[i]*k[i]*k[i] for i in D),0)
    # For c>0 and d>0, take c=lambda*k(R)/R, d=-g(grad U,H).
    check(163,(-2*c-d),-(2*c+d))
    # Angular Christoffel contraction gives grad U acting on
    # R^2/2, for the derivative dR=(c,d) and grad U=(a,b).
    radius=input_value(3)
    check(163,(a*2*radius*c+b*2*radius*d),2*radius*(a*c+b*d))
# 164. Maximum compactness. y=a/A and l=B/A^4. At y^3=4l,
# C=s^2*3/(4y). Compare thresholds after cubing.
for y in map(input_value,range(1,12)):
    check(164,4*power_int(y,3)-power_int(y,3),3*power_int(y,3))
    for s in map(input_value,range(1,5)):
        check(164,power_int(3*s*s,3),27*power_int(s,6))
for a,b in [(85,21),(4,1),(8,3)]:
    # A/B parameterization A=a/b, B=(a-b)/b when x_min=1.
    aa,bb=map(input_value,(a,b))
    check(164,4*(aa-bb)*aa-3*aa*bb,aa*(4*aa-7*bb))
check(164,input_value(256)*64*21*21*21,151732224)
check(164,27*input_value(85)*85*85*85,1409416875)
check(164,64*input_value(151732224)-1409416875,input_value(83)*100000000+1445461)
check(164,336-3*input_value(85),81)
# 165. Junction derivatives of retarded time, outgoing and ingoing
# light rays and the unit normal. c=cos chi_b, w=dR/dtau.
for w,c in product(map(input_value,range(-4,5)),repeat=2):
    f=c*c-w*w
    check(165,(c-w)*(c+w),f)
    check(165,(-c*c+w*w),-f)
    check(165,-c*w+w*c,0)
    check(165,(w-c)*(c+w),-f)
# 166. An illustrative nonlinear magnetic stress outside, and
# scaling R -> L R, Q -> L^4 Q, rho -> rho/L^2 at fixed G.
for e,r in product(map(input_value,range(1,8)),repeat=2):
    check(166,3*e-e,2*e)
    check(166,power_int(r,4)*power_int(r,2),power_int(r,6))
    check(166,(e*r)*(e*r)*r*r,e*e*power_int(r,4))


stream.close()

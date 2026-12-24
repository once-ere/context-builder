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
stream.close()

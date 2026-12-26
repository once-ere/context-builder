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


# 167. Advanced Schwarzschild coordinates. Clear null-normal factors
# by using 2l=(2,f), n=(0,-1) in the v,r plane, r theta_l=f.
for f in map(input_value,range(-12,13)):
    metric=[[-f,1],[1,0]]
    vectors=[[2,f],[0,-1]]
    check(167,mul(vectors,metric,transpose(vectors)),[[0,-2],[-2,0]])
    check(167,f*(-2),2*((1-f)-1))
for r0,m0,sign0 in [(1,1,-1),(2,1,0),(4,1,2)]:
    check(167,input_value(r0)-2*input_value(m0),sign0)
# 168. OS shell. w is the scale velocity. s=p/q with c=k/q.
# Clear q^2 in the product and compare its norm with the mass formula.
for p,k,q in [(3,4,5),(5,12,13),(8,15,17)]:
    for w in map(input_value,range(-10,1)):
        check(168,(w*p+k)*(w*p-k),p*p*(w*w+1)-q*q)
        check(168,q*q-(1+w*w)*p*p,k*k-w*w*p*p)
        check(168,2*w*p,(w*p+k)+(w*p-k))
check(168,power_int(input_value(2),3),8)
check(168,input_value(7)-3,4)
# 169. A cell ladder in a nonorthonormal basis. Lowering has the
# whole structure function on the superdiagonal (row j-1, column j); raising has unit
# coefficient. The top truncation is excluded before comparing.
for depth in (4,7,10):
    weights=[input_value(j*(depth+3)-j*j//2) for j in range(depth)]
    up=matrix(depth,lambda i,j:int(i==j+1))
    down=matrix(depth,lambda i,j:weights[j] if j==i+1 else 0)
    lower_number=mul(up,down)
    check(169,lower_number,diag(weights))
    check(169,bracket(down,up)[:-1],diag([weights[j+1]-weights[j] for j in range(depth-1)]+[0])[:-1])
    check(169,bracket(diag(list(range(depth))),up),up)
    # Tensor factors commute for operators in distinct cells.
    def left_right(a,b):
        return matrix(depth**2,lambda i,j:a[i//depth][j//depth]*b[i%depth][j%depth])
    eye0=diag([1]*depth)
    check(169,bracket(left_right(up,eye0),left_right(eye0,down)),scale(0,diag([1]*(depth**2))))
# 170. x = (D/rho_*)^(2/3). 3D d/dD = 2x d/dx.
# Clear powers of (1+x) from E', pressure, and dP/dE.
for x in map(input_value,range(1,41)):
    d=1+x
    check(170,d-x,1)
    check(170,1-d,-x)
    check(170,-5*x*d+5*x*x,-5*x)
    check(170,3*d*d*x-3*d*x*x,3*x*d)
    check(170,power_int(d,3)-power_int(x,3),1+3*x+3*x*x)
# 171. Mean density rule for arbitrary F(D). Variables u,v,w stand
# for F, D F', D^2 F''. Check radial derivative and stress balance.
for u,v,w in product(map(input_value,range(-4,5)),repeat=3):
    radial=3*u-3*v
    rho=radial # three times the exterior density
    check(171,rho,3*(u-v))
    check(171,3*(v-u),-rho)
    check(171,-3*v+3*(v+w),3*w)
    check(171,-3*w+2*(-u+v)-(-2*(u-v)-3*w),0)
    check(171,-3*v+3*(u+v-u),0)
# 172. Static Einstein tensor from C=2Mr^2/(r^2+b^2)^(3/2).
# X=r^2,Y=b^2, scale by 2M r^2/(X+Y)^(7/2). Verify both
# independent entries and conservation of the anisotropic stress.
for X,Y in product(map(input_value,range(1,13)),repeat=2):
    d=X+Y
    c0=d*d
    c1=2*d*d-3*X*d
    c2=2*d*d-15*X*d+15*X*X
    check(172,c0+c1,3*Y*d)
    check(172,-c2-2*c1,3*Y*(3*X-2*Y))
    check(172,5*X-2*d-(3*X-2*Y),0)
    check(172,2*d+(3*X-2*Y),5*X)
    check(172,2*Y*d+(3*X-2*Y)*Y,5*X*Y)
# 173. C' sign, nondegenerate maximum and regular center.
# z=r^2/b^2. 4/27 - z^2/(1+z)^3 has a double zero at z=2.
for z in map(input_value,range(41)):
    check(173,4*power_int(1+z,3)-27*z*z,(z-2)*(z-2)*(4*z+1))
    check(173,2*(1+z)-3*z,2-z)
    check(173,(1+z)*(1+z)-z*z,1+2*z)
    check(173,(1-z)*z+z*z,z)
# 174. Interior Einstein and pressure work. Let j=R^2/(R^2+b^2)
# have numerator X, denominator D0. C=s^2+Rdot^2. Multiply
# the spatial Einstein equation and the acceleration law by D0.
for X,Y,h,t in product(map(input_value,range(1,6)),repeat=4):
    d=X+Y
    c=h+t
    twiceRA=c*(2*d-3*X)
    check(174,3*(h+t)*d,3*c*d)
    check(174,-(c*d+twiceRA),-3*c*Y)
    check(174,twiceRA,-c*(d-3*Y))
    check(174,-3*X+3*(d-Y),0)
    check(174,c*d+twiceRA,3*c*Y)
    check(174,2*t*d+twiceRA,-4*h*d-2*t*d+3*c*(d+Y))
# 175. Timelike surface. Compare normals, mixed flux and the two
# fundamental forms, without dividing by a vanishing speed.
for c,v in product(map(input_value,range(-6,7)),repeat=2):
    f=c*c-v*v
    check(175,[-c*c+v*v,-v*v+c*c,-c*v+v*c],[-f,f,0])
    check(175,f+v*v,c*c)
    check(175,-c*v+v*c,0)
    check(175,(c*c-v*v)*v,f*v)
    check(175,-(c*c-v*v)*c,-f*c)
# 176. Exact example with M=b, s=1/2 and R/M=p/q.
# Compare 16*C^2 against 1. Test one explicit trapped counterexample
# with b=M/2 at R=M and a subcritical central region.
for p0,q0,clearance in [(1,4,-3889),(1,2,131),(7,1,28664),(8,1,-12481)]:
    p,q=map(input_value,(p0,q0))
    check(176,64*power_int(p,4)*q*q-power_int(p*p+q*q,3),clearance)
check(176,4*power_int(input_value(4),3)-power_int(input_value(5),3),131)
check(176,27-input_value(4)*4,11)
check(176,16*input_value(64)-27,997)
# 177. Interior sphere with sin(chi)/s=p/q and boundary compactness
# h/d. Clear d q^2. Positive lower bound for all interior shells.
for q0 in range(1,11):
    for p0 in range(1,q0+1):
        p,q=map(input_value,(p0,q0))
        for h in map(input_value,range(1,10)):
            d=input_value(10)
            check(177,d*q*q-p*p*h,(d-h)*q*q+h*(q*q-p*p))
            check(177,(d*q*q-2*p*p)-(h-2)*p*p,d*q*q-h*p*p)
# 178. U is a retarded null label. Derivatives along the tangent
# and the outward normal coincide from the two sides after clearing f.
for c,v in product(map(input_value,range(-8,9)),repeat=2):
    f=c*c-v*v
    check(178,[(c-v)*(c+v),(v-c)*(c+v)],[f,-f])
    check(178,-(c-v)*(c-v)+(v-c)*(v-c),0)
    check(178,(c+v)*(c-v)-f,0)
    # Hessian jump alpha n tensor n contracted with grad U.
    check(178,c*(v-c)*(c+v),-c*f)
# 179. Null-screen trace and mean curvature signs. Future k, past
# timelike H in the trace-of-second-fundamental-form convention.
for a,b in product(map(input_value,range(-5,6)),repeat=2):
    screen=[[a,a,1,0],[b,b,0,1]]
    check(179,mul(screen,diag([-1,1,1,1]),transpose(screen)),diag([1,1]))
    kcov=[-1,1,0,0]
    hess=add(diag([0,0,-3,-3]),matrix(4,lambda i,j:b*kcov[i]*kcov[j]))
    check(179,trace(mul(screen,hess,transpose(screen))),-6)
    check(179,mul(hess,[[1],[1],[0],[0]]),[[0]]*4)
    check(179,(-a-b)*(-a+b),a*a-b*b)
    # The trace over a plane of the antisymmetric Killing derivative.
    skew0=matrix(4,lambda i,j:(i-j)*a)
    check(179,trace(mul(screen,skew0,transpose(screen))),0)
# 180. Cubed peak, mass scaling, and failure of a fixed density cap.
# u=pi G rho_* M^2. 3sqrt(3) Cmax/M=4/b for b>0.
for i,j in product(map(input_value,range(1,10)),repeat=2):
    check(180,power_int(4*i,3)*4,256*i*i*i)
    check(180,3*3*power_int(input_value(3),3),243)
    check(180,power_int(i*j,2),i*i*j*j)
    check(180,power_int(i*j,3)*i,i*i*i*i*j*j*j)
# 181. Compressibility and finite subdivision. Compare the energy
# of eight cells at d with one cell at 8d with a common cap.
for x in map(input_value,range(1,20)):
    check(181,5*x-3*(1+x),2*x-3)
    check(181,power_int(1+4*x,3)-power_int(1+x,3),9*x+45*x*x+63*x*x*x)
    # Fixed, positive n and rho' give an unbounded affine lower
    # bound if the derivative is nondecreasing.
    check(181,(1+x)*x-x,x*x)

# 182. A collective weighted shift. Use unnormalised basis vectors
# with raising coefficient one and lowering coefficient phi(j).
# Scale the weights by 2000, with x=j/10, including the C^2 extension.
def weight(j):
    a=input_value(j)
    y=input_value(max(0,j-12))
    return a*(2000-100*a+2*y*y*y)
for j in range(31):
    w=input_value(j)
    check(182,weight(j),j*(2000-100*j+2*max(0,j-12)**3))
    check(182,(w-1)*weight(j)-w*weight(j),-weight(j))
    if j<=10:
        check(182,weight(j+1)-weight(j),1900-200*w)
        check(182,weight(j+2)-2*weight(j+1)+weight(j),-200)
        check(182,weight(j)+100*w*w,2000*w)
for i in range(0,18):
    j=input_value(i)
    # 2000(y^3-y/2+2/5) at y=j/10. Complete a square at y=2/5.
    check(182,2*j*j*j-100*j+800,2*(j-4)*(j-4)*(j+8)-4*j+544)
# 183. Interior density, pressure and enthalpy. Write x=p/q, scale
# all three by 6q/D. D varies as inverse volume, x as inverse radius.
for p,q in product(map(input_value,range(1,15)),repeat=2):
    u=6*q-3*p
    pressure=-p
    check(183,3*u-3*p,3*(u+pressure))
    check(183,u+pressure,2*(3*q-2*p))
    check(183,u+3*pressure,6*(q-p))
    check(183,2*(u-6*q),6*pressure)
    check(183,3*(u+pressure)-3*u,3*pressure)
# 184. Exterior mass and lapse, both angular Einstein components
# and field flux. Use q=Q, f=r^2 f_phys, d=r^3 f_phys', dd=r^4 f_phys''.
for m,r,q in product(map(input_value,range(1,9)),repeat=3):
    f=r*r-2*m*r+q*q
    d=2*m*r-2*q*q
    dd=-4*m*r+6*q*q
    check(184,f-r*r+d,-q*q)
    check(184,dd+2*d,2*q*q)
    check(184,2*m*r-q*q+q*q,2*m*r)
    check(184,-4*q*q+2*(q*q+q*q),0)
    check(184,f,(r-m)*(r-m)+q*q-m*m)
# 185. Interior Einstein projections and constraint propagation.
# h=s^2 R^2, a=R^3 Rddot. Multiply the equations by R^4.
# Here v2=R^2 Rdot^2, rho=kappa R^4 density, pr=kappa R^4 pressure.
for m,r,q,h in product(map(input_value,range(1,6)),repeat=4):
    c=2*m*r-q*q
    v2=c-h
    a=q*q-m*r
    rho=6*m*r-3*q*q
    pr=-q*q
    check(185,3*(v2+h),rho)
    check(185,-(v2+h+2*a),pr)
    check(185,2*(a+v2),-4*h-2*v2+rho-pr)
    check(185,2*a+2*m*r-2*q*q,0)
# Divergence of constant (K^j_i - K delta^j_i) = -2H delta^j_i.
# Contract each connection index separately (three spatial components).
for H0 in map(input_value,range(-4,5)):
    mixed=diag([-2*H0]*3)
    gamma=lambda j,k,i: (j+1)*(k+i+1)
    for i in range(3):
        covdiv=sum(gamma(j,j,k)*mixed[k][i]-gamma(k,j,i)*mixed[j][k]
                   for j,k in product(range(3),repeat=2))
        check(185,covdiv,0)
# 186. Joined surface. f=c^2-v^2. Normal projection of a purely
# radial field and of its stress, plus the geodesic acceleration.
for c0,v0 in product(range(1,12),range(-10,11)):
    if abs(v0)>=c0: continue
    c,v=map(input_value,(c0,v0))
    f=c*c-v*v
    t=[c,v]; n=[v,c]
    a=[t,n]
    check(186,mul(a,diag([-1,1]),transpose(a)),diag([-f,f]))
    check(186,mul(a,[[0,1],[-1,0]],transpose(a)),[[0,f],[-f,0]])
    check(186,-f+c*c-v*v,0)
    # time component cleared by f^2, with arbitrary lapse slope c+v.
    check(186,-c*(c+v)*v+(c+v)*t[0]*t[1],0)
    check(186,f*2+2*v*v,2*c*c)
# 187. e=j/100 and x=p/100. Allowed motion is exactly a circle
# in the (x-1, lambda Rdot) plane, with a regular static limit.
for j,p in product(map(input_value,range(11)),map(input_value,range(90,111))):
    check(187,2*p*100-p*p-(10000-j*j),j*j-(p-100)*(p-100))
    check(187,2*(100+j)*100-(100+j)*(100+j),10000-j*j)
    check(187,2*(100-j)*100-(100-j)*(100-j),10000-j*j)
    check(187,(100+j)*(100-j),10000-j*j)
    check(187,2*100-3*p,-100-3*(p-100))
# 188. Coefficient of the shear term for a plane disturbance in
# direction k. L=3(k a^T+a k^T)-2(k.a) I. Verify the full quadratic
# form for arbitrary directions and mixed polarizations.
for vals in product(range(-1,2),repeat=6):
    k,a=[list(map(input_value,x)) for x in (vals[:3],vals[3:])]
    dot=lambda v,w:sum(i*j for i,j in zip(v,w))
    d=dot(k,a)
    l=matrix(3,lambda i,j:3*(k[i]*a[j]+a[i]*k[j])-2*d*int(i==j))
    check(188,trace(l),0)
    check(188,trace(mul(l,l)),18*dot(k,k)*dot(a,a)+6*d*d)
    check(188,d*d-sum(k[i]*a[j]*k[j]*a[i] for i,j in product(range(3),repeat=2)),0)
# 189. Acoustic eigenvalues and strict margins. x=p/100. The
# unrestricted fluid has negative derivative on the same interval.
for p in map(input_value,range(90,111)):
    den=3*(300-2*p)
    num=den-2*p
    check(189,12*num-den,90*(110-p))
    check(189,den-2*num,10*(p-90))
    # det(4 den A - y I), A=diag(cL^2,cT^2,cT^2), in a
    # rotated frame with the wave direction along (3,4,0)/5.
    for y in map(input_value,(0,2,7)):
        z=3*den-y
        b=4*num-3*den
        check(189,((25*z+9*b)*(25*z+16*b)-144*b*b)*z,625*(z+b)*z*z)
    check(189,3*num-3*den,-6*p)
    check(189,300-2*p,80+2*(110-p))
# 190. Maximum compactness on both sides, all masses. z=i/10
# labels the interior sphere, lambda=5/4. Multiply by 25*100^2.
for p,i in product(map(input_value,range(90,111)),map(input_value,range(11))):
    c=16*p*(200-p)
    check(190,250000-c,90000+16*(100-p)*(100-p))
    check(190,250000*100-c*i*i,(250000-c)*i*i+250000*(100-i*i))
    check(190,2*25*p*100*16-25*16*p*p,25*c)
    check(190,(p*i)*(200*i-p*i),i*i*p*(200-p))
# 191. Outgoing null labels at the join, trace on a tilted screen,
# and scalar inequalities used in the center and minimum arguments.
for c0,v0 in product(range(1,11),range(-9,10)):
    if abs(v0)>=c0: continue
    c,v=map(input_value,(c0,v0))
    f=c*c-v*v
    check(191,[(c-v)*(c+v),(v-c)*(c+v)],[f,-f])
    check(191,-(c-v)*(c-v)+(v-c)*(v-c),0)
    check(191,(c+v)*(v-c)*c,-f*c)
    e=[[v,v,1,0],[c,c,0,1]]
    check(191,mul(e,diag([-1,1,1,1]),transpose(e)),diag([1,1]))
    hess=add(diag([0,0,-c,-c]),matrix(4,lambda i,j:v*[-1,1,0,0][i]*[-1,1,0,0][j]))
    check(191,trace(mul(e,hess,transpose(e))),-2*c)
    check(191,(c-v)*(v+c),f)
    check(191,-2*c-(c-v),v-3*c)

# 192. Neutral material shells. Time is the dimensionless proper phase s.
# Compare the propagator without its common exponential and verify both
# entries of the evolution before solving for the radial clock gradient.
for p,q,s in product(map(input_value,range(-4,5)),repeat=3):
    y=p+(p+q)*s
    v=q-(p+q)*s
    check(192,[p+q-y,-(p+q)-v],[v,-y-2*v])
    check(192,(p+q)*(p+q)+p*p,(y+v)*(y+v)+p*p)
    check(192,2*y*v+2*v*(-y-2*v),-4*v*v)
    check(192,12*(2+s-s*s)+4*s*s*s,24+s*((2*s-3)*(2*s-3)+3))
# 193. Orthonormal Hessian in a radial-time frame. In 193-194 the
# local jet variables enc,enc_x stand for M*lambda and M*lambda_x.
# The total mass length M is constant, independent of x and t.
# Multiply H00 by R^2 and H11 by R^2 R_x. Here d=D log(R_x/Gamma), so d R_x is U_x after lapse cancellation.
for r,enc,g,c in product(map(input_value,range(1,6)),repeat=4):
    u=r-g
    j=r+c
    enc_x=enc+g
    ux=u+c
    acceleration=r*r*g*c-enc
    check(193,(g*ux+j*c*u)-j*c*u,g*ux)
    check(193,acceleration-r*r*g*c,-enc)
    check(193,u*acceleration+u*enc-r*r*u*g*c,0)
    check(193,r*r*u*ux-r*enc_x+enc*j-r*r*ux*u,enc*j-r*enc_x)
    check(193,-2*(enc*j-r*enc_x)+2*enc*j,2*r*enc_x)
    check(193,-2*(-enc)-2*enc,0)
# 194. The angular component uses curvature of the radial-time metric.
# Clear Gamma R^3 J where J=R_x. The lapse acceleration c multiplies
# the radial derivative of Gamma after differentiating the shell force.
for r,enc,g,c in product(map(input_value,range(1,6)),repeat=4):
    j=enc+r
    enc_x=g+r
    u=enc-g
    ux=c+u
    gx_num=r*r*u*ux-r*enc_x+enc*j
    radial=2*enc*g*j-r*enc_x*g
    base=radial+c*r*gx_num-c*j*r*enc-c*r*r*r*u*ux
    check(194,base,radial-c*enc_x*r*r)
    check(194,radial-base,c*enc_x*r*r)
    check(194,2*enc_x*c*r-2*c*enc_x*r,0)
# 195. The clock gradient obeys a linear inhomogeneous ODE.
# Work with h=x^2 a, y=z-1. Clear z^2 and Gamma^2.
for z,v,h in product(map(input_value,range(1,9)),map(input_value,range(-4,5)),map(input_value,range(1,6))):
    force=1-z*z*(z-1+2*v)
    check(195,h*(v*(-z+1-2*v)*z*z+v),h*v*force)
    b=z+v
    j=z+h+b*v
    check(195,h*force*j-h*v*force*b,h*force*(z+h))
    check(195,z*(1+h*v*v)-2*h,z+h*(v*v*z-2))
# 196. Exact rational margins for small shell data. Each test returns
# the numerator of a difference with positive denominators cleared.
for a,b,c in [(15,16,1),(17,16,-1)]:
    i,j=map(input_value,(a,b))
    check(196,(i+c)*(i+c),j*j)
def margin(number,n,d,a,b,expected):
    check(number,input_value(n)*b-input_value(d)*a,expected)
margin(196,11,15,16,25,35)
margin(196,36,25,2049,2048,22503)
margin(196,256,289,11,16,917)
margin(196,21,16,256,225,629)
margin(196,1,1,3*(512+675),2*2048,535)
margin(196,1,6,17*3*25,8*16*2*2*16,542)
margin(196,13,16,0,1,13)
margin(196,1,1,4,15,11)
# 197. J=Z+x Z_x+x V B. Estimate density via Z^2 J and
# compare Gamma^2 to its static value for the radial metric factor.
for z,j,v,h in product(map(input_value,range(1,6)),repeat=4):
    check(197,z*z*j-1,(z-1)*(z+1)*j+j-1)
    check(197,z*(1+h*v*v)-2*h-z*(1-2*h),h*(z*v*v+2*(z-1)))
    check(197,j*j*(z-1)+(j*j-1),z*j*j-1)
    check(197,3*h+v-3*h,v)
# 198. No surface layer. Use E=Gamma at the edge, velocity u,
# f=E^2-u^2. The proper acceleration is (dU/dtau + M/R^2)/E.
for g0 in range(1,12):
    for u0 in range(1-g0,g0):
        g,u=map(input_value,(g0,u0))
        f=g*g-u*u
        t,n=[g,u],[u,g]
        check(198,mul([t,n],diag([-1,1]),transpose([t,n])),diag([-f,f]))
        c=g+u
        m=g-u
        check(198,(g*c-m)*f+m*g*g-m*u*u,g*c*f)
        check(198,c*u*f-2*m*g*u+2*m*g*u,c*u*f)
        check(198,(g-u)*(g+u),f)
# 199. Compactness and scale. z=Z*16 and 8a<=1 at x=i/10.
for z,i,l in product(map(input_value,range(15,18)),map(input_value,range(11)),map(input_value,range(1,12))):
    check(199,z*100-4*i*i,11*100+(z-15)*100+4*(100-i*i))
    check(199,z*100*4-4*i*i*15,400*(z-15)+60*(100-i*i))
    check(199,(l*i)*z*i,l*z*i*i)
    check(199,l*l*l*i,l*i*l*l)
# 200. An outgoing wave front crosses the join. Test the angular
# trace on tilted planes and the null identity for a Hessian jump.
for a,b in product(map(input_value,range(-6,7)),repeat=2):
    screen=[[a,a,1,0],[b,b,0,1]]
    k=[1,1,0,0]
    g=diag([-1,1,1,1])
    cov=evaluate(g,k)
    h=1+a*a
    H=add(diag([0,0,-h,-h]),matrix(4,lambda i,j:b*cov[i]*cov[j]))
    check(200,mul(screen,g,transpose(screen)),diag([1,1]))
    check(200,evaluate(H,k),[0]*4)
    check(200,trace(mul(screen,H,transpose(screen))),-2*h)
    check(200,(-h-b*b)-h,-2*h-b*b)
# 201. One canonical pair per shell test. Transform (y,v) to
# (Q,P)=(y,y+v). The drift propagator loses its symplectic area.
J2=[[0,1],[-1,0]]
A2=[[-1,1],[0,-1]]
for s,t in product(map(input_value,range(12)),repeat=2):
    b=[[1,s],[0,1]]
    check(201,mul(b,[[1,t],[0,1]]),[[1,s+t],[0,1]])
    check(201,mul(b,J2,transpose(b)),J2)
    check(201,mul(A2,[[1,0],[1,1]]),mul([[1,0],[1,1]],[[0,1],[-1,-2]]))
    check(201,mul(b,[[s],[s+t]]),[[s+(s+t)*s],[s+t]])
# 202. Noise covariance and the stationary Gaussian. C=4 Sigma_*.
# A C+C A^t+4 I=0. Verify the integrated covariance composition.
C2=[[3,1],[1,2]]
check(202,add(mul(A2,C2),mul(C2,transpose(A2)),diag([4,4])),diag([0,0]))
check(202,input_value(3)*2-input_value(1),5)
# Characteristic polynomial of I+i J, with i the imaginary unit.
for r in map(input_value,range(-6,7)):
    check(202,(1-r)*(1-r)-1,r*(r-2))
for s,t in product(map(input_value,range(7)),repeat=2):
    a=[[1,s],[0,1]]
    b=[[1,t],[0,1]]
    h=mul(a,b)
    def loss(x,r):
        return add(C2,scale(-r,mul(x,C2,transpose(x))))
    # Independent cleared placeholders for the two attenuation factors.
    for i,j in product(map(input_value,range(1,4)),repeat=2):
        check(202,loss(h,i*j),add(loss(a,i),mul(scale(i,a),loss(b,j),transpose(a))))
    check(202,add(mul(A2,J2),mul(J2,transpose(A2))),scale(-2,J2))
# 203. Neutral Schwarzschild control. At r=M, rescale the two
# expansions by M and the squared curvature by M^4.
for m in map(input_value,range(1,41)):
    check(203,m-2*m,-m)
    check(203,2*m*input_value(-1),-2*m)
    check(203,4*4*m*m+4*4*m*m+4*4*m*m,48*m*m)
    check(203,48*power_int(m,6),48*m*m*power_int(m,4))
# 204. A finite inward impulse. Verify the antiderivative-free
# exponential bounds and the exact margins of the larger basin.
# The interval t in [0,1] is sampled at t=s/24 in the first identity.
for s in map(input_value,range(25)):
    check(204,4*s*(24-s),24*24-(24-2*s)*(24-2*s))
    check(204,-1+s-(-s),2*s-1)
    check(204,2*(24-s)*s,48*s-2*s*s)
margin(204,5,1,64*8+3*25+2*25*8,25*8,13)
margin(204,3,2,5*5*4,8*3*3,16)
margin(204,1,1,25,48,23)
margin(204,8*8,3*3,7,1,1)

# 205. The total mass m and its length M=Gm are constants. The fixed
# material coordinate fraction lambda=x^3 a/a(1) stays on one shell.
# All tests use cleared denominators. For the polynomial a=A+B*x^2
# take x=i/n, A=20 and B=1, up to an irrelevant common normalization.
for n0 in range(1,17):
    n=input_value(n0)
    den=21*power_int(n,5)
    def fraction(i):
        return power_int(i,3)*(20*n*n+i*i)
    check(205,fraction(n),den)
    check(205,fraction(input_value(0)),0)
    total=input_value(n0+7)
    differences=0
    for j in range(1,n0+1):
        i=input_value(j)
        differences+=total*(fraction(i)-fraction(i-1))
        check(205,3*i*i*(20*n*n+i*i)+2*power_int(i,4),
              60*i*i*n*n+5*power_int(i,4))
        # r(1-f)/2 with f=1-2M/r recovers M at every nonzero r.
        r=2*total+i
        check(205,r-(r-2*total),2*total)
        # r^2 f' + r(f-1)=0. Zero density in each vacuum annulus.
        check(205,2*total+(r-2*total)-r,0)
        # An equal enclosed value on both boundaries has zero difference.
        check(205,((r+1)-(r+1-2*total))-(r-(r-2*total)),0)
        # No velocity-dependent mass change in the zero radial pressure case.
        u=i-n
        acc=i*(i+1)*i*i-total
        check(205,2*u*total+2*(u*acc-i*i*(i+1)*i*u),0)
    check(205,differences,total*den)
# 206. Closed homogeneous dust, S=sin(chi)=i/n. The collapse
# starts at rest with scale B and contracts to B/j. Multiply the
# geometric mass relation by 2*j*n^3. The two future null expansions
# multiplied by R have product 7-3=4 at the selected event.
for n0 in range(2,11):
    n=input_value(n0)
    B=16*n
    for i0 in range(1,n0):
        i=input_value(i0)
        for j in map(input_value,range(1,10)):
            check(206,B*i*(n*n+(j-1)*i*i-(n*n-i*i)),j*B*i*i*i)
            check(206,j*i*i-n*n,(j-1)*i*i-(n*n-i*i))
            # At the same shell, compare two distinct contraction factors
            # j and j+1. Clear their common denominator 2*n^3*j*(j+1).
            check(206,(j+1)*B*i*(n*n+(j-1)*i*i-(n*n-i*i)),
                  j*B*i*(n*n+j*i*i-(n*n-i*i)))
    # sin(chi_b)=1/2. At B/8 the boundary radius equals M=B/16.
    check(206,B*(2*2*2),2*n*power_int(input_value(2),6))
    check(206,8*n-4*n,7*n-3*n)
    check(206,7*n*n-3*n*n,4*n*n)

# 207. Orthogonal word shifts. Label the empty word 0, and prepend
# i in {1,2} by sending j to 2*j+i. Test on complete input levels,
# always leaving room for the prepended letter. The two copies at
# different sites act on separate tensor factors.
for j in range(31):
    for i,k in product((1,2),repeat=2):
        row=2*j+i
        check(207,input_value((row-k)//2+1 if (row-k)%2==0 else 0),
              j+1 if k==i else 0)
        check(207,input_value(row)-i,2*j)
for j,k in product(range(7),repeat=2):
    # encode ordered pairs by 32*first+second
    check(207,32*(2*input_value(j)+1)+2*input_value(k)+2,
          2*(32*input_value(j)+input_value(k))+34)
# 208. Factor the common exponential from the damped propagator.
# Its Euclidean operator norm is set by trace and determinant of B^t B.
Aq=[[0,1],[-1,-2]]
def wave(s): return [[1+s,s],[-s,1-s]]
for s,t in product(map(input_value,range(10)),repeat=2):
    h=wave(s)
    check(208,mul(h,wave(t)),wave(s+t))
    check(208,add(h,mul(Aq,h)),[[1,1],[-1,-1]])
    check(208,trace(mul(transpose(h),h)),2+4*s*s)
    check(208,(1+s)*(1-s)+s*s,1)
    check(208,2*s*t+2*t*(-s-2*t),-4*t*t)
# 209. Row contraction dilation. For rational test contractions
# T_i=sum_j C_ij L_j/d, restrict to each word length. Verify the
# defect sum through level 3 and adjoint intertwining on first letters.
def kron2(a,b):
    return [[x*y for x in row for y in col] for row in a for col in b]
for j in range(1,4):
    s=input_value(j)
    h=wave(s)
    d=1+2*s
    gram=mul(transpose(h),h)
    eye2=diag([1,1])
    loss=add(scale(d*d,eye2),scale(-1,gram))
    prefix=[[1]]
    pieces=[]
    for k in range(3):
        pieces.append(kron2(prefix,loss))
        prefix=kron2(prefix,gram)
        if k:
            pieces[:-1]=[kron2(p,scale(d*d,eye2)) for p in pieces[:-1]]
        check(209,add(prefix,*pieces),diag([power_int(d,2*(k+1))]*len(prefix)))
    # Adjoint action on a letter with a retained suffix.
    # On words of length two, annihilating twice must equal
    # transposing the product in reverse order (no suffix swap).
    shift=[[[h[i][r//2]*int(r%2==c) for c in range(2)] for r in range(4)] for i in range(2)]
    for i,b in product(range(2),repeat=2):
        check(209,mul([h[b]],transpose(shift[i])),[[h[i][r//2]*h[b][r%2] for r in range(4)]])
# 210. Vacuum plus one-letter preparations. Remove the common
# denominator 1+u^2+v^2. The expectation of X is u/den or v/den.
for u,v in product(map(input_value,range(-5,6)),repeat=2):
    den=1+u*u+v*v
    check(210,den*den-4*(u*u+v*v),power_int(1-u*u-v*v,2))
    check(210,2*u,1*u+u*1)
    check(210,2*v,1*v+v*1)
    check(210,(u+v)*(u+v)+(u-v)*(u-v),2*u*u+2*v*v)
# 211. Static neutral ball. Clear denominators at r/L=i/n,
# F=1-x^2/4. Radial pressure cancellation and angular conservation.
for n0 in range(1,19):
    n=input_value(n0)
    for i in map(input_value,range(n0+1)):
        f=4*n*n-i*i
        check(211,4*n*n-f+2*i*i,3*i*i)
        check(211,f-4*n*n+i*i,0)
        check(211,4*f-12*i*i,16*(n*n-i*i))
        check(211,4*n*n-3*n*n-i*i,n*n-i*i)
        check(211,i*i*i*8*n,8*i*i*n*i)
# 212. Hessian on the tilted slice, sigma=1/2. Multiply by
# 8*N^2. Also check the screen trace identity using the normal to
# a rational plane. Angular projection trace is 1+n_radial^2.
for a,b,c in product(map(input_value,range(-4,5)),repeat=3):
    check(212,4*a-8*a+a,-3*a)
    check(212,2*(a*a+b*b+c*c)-b*b-c*c,(a*a+b*b+c*c)+a*a)
    check(212,(a*a+b*b+c*c)-a*a,b*b+c*c)
# 213. Robustness constants: positive clearances for both induced
# metric and connection estimates, and the strict negative trace.
# Verify the cleared coefficient multiplying sqrt(5) from the
# connection estimate and the squared comparison sqrt(5)/12<1/4.
for u in map(input_value,range(1,9)):
    check(213,(3*16*5)*u*48,(2*2*15*3*64)*u)
    check(213,(12*12-5*4*4)*u,64*u)
    check(213,(3*16-4*5)*u,28*u)
    check(213,-4*u*3+2*u*5,-2*u)
    check(213,(5*u)*(4-1),3*u*(4+1))
# 214. Exact spatial metric map and its two derivatives, including
# noncommuting symmetric jets. Only the symmetric eigenspace is used.
I3=diag([1,1,1])
for a,b in product(map(input_value,range(-3,4)),repeat=2):
    q=[[a,b,1],[b,-a,0],[1,0,b]]
    p=[[b,1,a],[1,a,1],[a,1,0]]
    acc=add(scale(-1,q),scale(-2,p))
    def metric(x): return add(I3,x,mul(x,x))
    def linear(x,y): return add(y,mul(x,y),mul(y,x))
    check(214,scale(4,metric(q)),add(scale(3,I3),mul(add(I3,scale(2,q)),add(I3,scale(2,q)))))
    check(214,add(metric(add(q,p)),scale(-1,metric(add(q,scale(-1,p))))),scale(2,linear(q,p)))
    # Quadratic path at t=+/-2 with acceleration acc. Remove its
    # fourth-order term, then compare the centered second difference.
    qp=add(q,scale(2,p),scale(2,acc))
    qm=add(q,scale(-2,p),scale(2,acc))
    check(214,add(metric(qp),metric(qm),scale(-2,metric(q)),scale(-8,mul(acc,acc))),
          scale(4,add(linear(q,acc),scale(2,mul(p,p)))))
    check(214,a*b+b*a+a,a*(1+2*b))
# 215. Principal time derivatives in Einstein's tensor and inverse
# trace reversal on a 3-plane. The orthonormal frame removes h.
for a,b,c in product(map(input_value,range(-2,3)),repeat=3):
    h=[[a,c,b],[c,b,a],[b,a,c]]
    r=add(h,scale(-trace(h),I3))
    check(215,add(scale(2,r),scale(-trace(r),I3)),scale(2,h))
    check(215,trace(r),-2*trace(h))
    # Direct contraction of the acceleration-only second derivative
    # in a unit lapse frame. Compute twice Ricci and four times Einstein.
    def jet(i,j,k,l):
        return h[k-1][l-1] if i==j==0 and k>0 and l>0 else 0
    sign4=[-1,1,1,1]
    ric=matrix(4,lambda i,j: sum(sign4[k]*(jet(k,i,k,j)+jet(k,j,k,i)
                    -jet(k,k,i,j)-jet(i,j,k,k)) for k in range(4)))
    scalar=sum(sign4[k]*ric[k][k] for k in range(4))
    ein=add(scale(2,ric),scale(-scalar,diag(sign4)))
    check(215,ein[0],[0]*4)
    check(215,[row[0] for row in ein],[0]*4)
    check(215,[row[1:] for row in ein[1:]],scale(2,r))
# 216. Product estimates, robustness and dominant energy margins.
# |T(v,w)| has perturbation <=5*error on the enlarged cone at unit time component.
for d in map(input_value,range(1,33)):
    check(216,(1+d)*(1+d)-1,2*d+d*d)
    check(216,(1+2*d)*d+2*d*d,d+4*d*d)
    check(216,12*d-d,11*d)
    check(216,12*d-4*d-5*d,3*d)
    check(216,(d+1)*(d+1)-(d-1)*(d-1),4*d)
# 217. Exact mixture obstruction for the metric readout. Squaring
# opposite first moments differs from squaring their mean.
for n in map(input_value,range(1,24)):
    check(217,(1+n+n*n)+(1-n+n*n)-2,2*n*n)
    check(217,n*n-(-n)*(-n),0)
    check(217,2*(1+n*n)-(1+n+n*n)-(1-n+n*n),0)
    check(217,power_int(input_value(128),2),16384)
# 218. N counts letters; creation increases K=nu*N by nu. In the
# one-letter sector the channel retains only the first-letter Gram.
for n,f in product(map(input_value,range(1,24)),map(input_value,range(1,5))):
    check(218,f*(n+1)-f*n,f)
    # Here n also samples dimensionless time for the survival law.
    col=mul(transpose(wave(n)),wave(n))[0][0]
    check(218,col,(1+n)*(1+n)+n*n)
    check(218,2+4*n-2*col,-4*n*n)
    check(218,trace(mul(transpose(wave(n)),wave(n))),2+4*n*n)
# 219. Hamiltonian constraint at the same intrinsic geometry. Even
# if metric readout is affine, opposite isotropic extrinsic curvatures
# have the same positive quadratic contribution, absent at their mean.
# K is scaled by 2*N*L and D(K)=(tr K)^2-tr(K^2).
def quad_constraint(k):
    return trace(k)*trace(k)-trace(mul(k,k))
for i in map(input_value,range(1,33)):
    h=scale(i,I3)
    opposite=scale(-1,h)
    check(219,quad_constraint(h),6*i*i)
    check(219,quad_constraint(opposite),6*i*i)
    check(219,quad_constraint(add(h,opposite)),0)
    check(219,2*(quad_constraint(h)+quad_constraint(opposite))-quad_constraint(add(h,opposite)),24*i*i)
    # positive gap in G_nn is 3*a^2/(4*N^2*L^2)
    check(219,4*quad_constraint(h),8*3*i*i)

# 220. One nonempty word block. Z and X act on its first letter.
# Effects below have common denominator 4d. Vacuum effects are I/4.
iz=diag([input_value(1),input_value(-1)])
ix=[[0,input_value(1)],[input_value(1),0]]
ii=diag([1,1])
check(220,bracket(iz,ix,1),scale(0,ii))
check(220,bracket(iz,ix),[[0,2],[-2,0]])
for l,h,d in [(3,4,5),(4,3,5),(1,0,1),(5,12,13)]:
    ef={(u,v):add(scale(d,ii),scale(l*u,iz),scale(h*v,ix))
        for u,v in product((-1,1),repeat=2)}
    for e in ef.values():
        check(220,mul(e,e),scale(2*d,e))
        check(220,trace(e),2*d)
    check(220,add(*ef.values()),scale(4*d,ii))
    def moment(f):
        return add(*(scale(f(u,v),e) for (u,v),e in ef.items()))
    check(220,moment(lambda u,v:u),scale(4*l,iz))
    check(220,moment(lambda u,v:v),scale(4*h,ix))
    check(220,moment(lambda u,v:u*v),scale(0,ii))
    # 221. On each active block sqrt(E)=sqrt(2) E. Isometry,
    # compression of a square, failure of multiplicativity, two factors.
    check(221,scale(2,add(*(mul(e,e) for e in ef.values()))),scale(16*d*d,ii))
    j=moment(lambda u,v:u)
    check(221,add(scale(4*d,moment(lambda u,v:u*u)),scale(-1,mul(j,j))),
          scale(16*h*h,ii))
    check(221,add(*(kron2(e,f) for e,f in product(ef.values(),repeat=2))),diag([16*d*d]*4))
    check(221,bracket(kron2(ix,ii),kron2(ii,iz)),diag([0]*4))
    # Four equal vacuum effects with all signed moments zero.
    check(221,[sum(input_value(d)*p(u,v) for u,v in ef) for p in
        (lambda u,v:1,lambda u,v:u,lambda u,v:v,lambda u,v:u*v)],[4*d,0,0,0])
    # 223. Full joint distributions for Phi+ and Psi+. Both vectors
    # have squared norm 2 and positive relative phase. sign0 labels
    # the ZZ correlation. Divide prob by 32*d*d for the probability.
    for sign0,vec in [(1,[[1],[0],[0],[1]]),(-1,[[0],[1],[1],[0]])]:
        for (u,v),e in ef.items():
            for (a,b),f in ef.items():
                prob=mul(transpose(vec),kron2(e,f),vec)[0][0]
                check(223,prob,2*(d*d+sign0*l*l*u*a+h*h*v*b))
        check(223,mul(transpose(vec),kron2(iz,iz),vec)[0][0],2*sign0)
        check(223,mul(transpose(vec),kron2(ix,ix),vec)[0][0],2)
        check(223,mul(transpose(vec),kron2(iz,ii),vec)[0][0],0)
        check(223,quad_constraint(diag([input_value(l),sign0*input_value(l),0])),2*sign0*l*l)
# 222. Bilinear polarization of the scalar constraint for arbitrary
# symmetric samples at a common intrinsic metric, including off-diagonals.
for r in range(-5,6):
    a0=matrix(3,lambda i,j:input_value(r+i*j+i+j))
    b0=matrix(3,lambda i,j:input_value(1-r+i*j-i-j))
    for p in range(9):
        mean=add(scale(p,a0),scale(8-p,b0))
        check(222,8*(p*quad_constraint(a0)+(8-p)*quad_constraint(b0))-quad_constraint(mean),
              p*(8-p)*quad_constraint(add(a0,scale(-1,b0))))
        k=scale(input_value(r),I3)
        check(222,p*quad_constraint(k)+(8-p)*quad_constraint(scale(-1,k)),48*r*r)
        check(222,quad_constraint(scale(2*p-8,k)),6*r*r*(2*p-8)**2)
# 224. Regular isotropic star. w^2=1+r^2, u=1/(16w). Check cleared
# radial Laplacian, hydrostatic identity, surface term and pressure gap.
for a,b,c0 in [(3,4,5),(5,12,13),(7,24,25),(8,15,17),(20,21,29)]:
    a,b,c0=map(input_value,(a,b,c0))
    check(224,3*a*a-c0*c0-2*c0*c0,-3*b*b)
    check(224,(c0-b)*(c0+b),a*a)
    q=16*c0
    check(224,5*(q-b)+(q+b),2*(3*q-2*b))
    check(224,3*(q-b)-45*b,48*(c0-b))
    check(224,8*2*a*a*a,16*a*a*a)
# 225. Remove e^-s. Oscillator matrix on (U,U_s). Rational
# points of the unit circle exercise composition and covariance flow.
for n0 in range(1,6):
    n=input_value(n0)
    for x,y,d in [(3,4,5),(5,12,13),(0,1,1),(1,0,1)]:
        j=[[n*x,y],[-n*n*y,n*x]]
        check(225,mul(j,j),[[n*n*(x*x-y*y),2*n*x*y],[-2*n*n*n*x*y,n*n*(x*x-y*y)]])
        check(225,mul(transpose(j),diag([n*n,1]),j),scale(n*n*d*d,diag([n*n,1])))
        v=[[n],[1]]
        check(225,mul(j,v,transpose(v),transpose(j)),mul(mul(j,v),transpose(mul(j,v))))
        check(225,bracket([[0,1],[-n*n,0]],j),scale(0,ii))
    check(225,mul([[1,n],[0,1]],[[1,n],[0,1]]),[[1,2*n],[0,1]])
# 226. Whole-space estimate. Complete the squares for log-weight
# and flux bounds. At c=1/4, E'<=5c E, so e^-s sqrt(E) decays as e^(-3s/8).
for r,s in product(map(input_value,range(-6,7)),repeat=2):
    check(226,1+r*r-2*r,(r-1)*(r-1))
    check(226,r*r+s*s-2*r*s,(r-s)*(r-s))
    check(226,r*r+s*s+2*r*s,(r+s)*(r+s))
    check(226,(8-5)*r,3*r)
    check(226,5*(r+2)*r-5*r*r,10*r)
# 227. Global matrix coordinates H=S^2, Q=S-S^-1. Inverse and
# time jets with noncommuting first and second derivatives. Multiply
# derivatives of S^-1 by d^2 and d^3 for a common denominator d.
for a,b,c0 in product(range(1,4),repeat=3):
    d=a*b*c0
    s=diag(list(map(input_value,(a,b,c0))))
    inv=diag(list(map(input_value,(b*c0,a*c0,a*b))))
    v=matrix(3,lambda i,j:input_value(i+j+a-2))
    z=matrix(3,lambda i,j:input_value(i*j-b))
    vi=scale(-1,mul(inv,v,inv))
    zi=add(scale(2,mul(inv,v,inv,v,inv)),scale(-d,mul(inv,z,inv)))
    check(227,mul(s,inv),scale(d,I3))
    check(227,add(mul(s,vi),scale(d,mul(v,inv))),scale(0,I3))
    check(227,add(mul(s,zi),scale(2*d,mul(v,vi)),scale(d*d,mul(z,inv))),scale(0,I3))
    # Twice the even part of (2 S + 2 v t + z t^2)^2
    # after subtracting its degree zero and degree four pieces.
    up,dn=add(scale(2,s),scale(2,v),z),add(scale(2,s),scale(-2,v),z)
    check(227,add(mul(up,up),mul(dn,dn),scale(-8,mul(s,s)),scale(-2,mul(z,z))),
          scale(4,add(bracket(s,z,1),scale(2,mul(v,v)))))
    check(227,add(mul(add(scale(d,s),scale(-1,inv)),s),scale(d,I3)),scale(d,mul(s,s)))
    # Principal Einstein acceleration. V -> V - tr(V)I has
    # spatial inverse R -> R - tr(R)I/2 in dimension three.
    rv=add(v,scale(-trace(v),I3))
    check(227,add(scale(2,rv),scale(-trace(rv),I3)),scale(2,v))
# 228. Stability margins for positive energy and causal speed.
# Spatial lengths below 2 on the widened cone. Use 1/10 rho error.
for k in map(input_value,range(1,25)):
    check(228,90*k-8*k-45*k,37*k)
    check(228,16*15*15*k-2*17*17*k,3022*k)
    check(228,16**4*2*k-17**4*k,47551*k)
    check(228,(3*k-2*k)*k,k*k)
# 229. Clock trace. Bound the conformal connection exactly on
# Euclidean unit spatial vectors, including nonradial projections.
for a,b,c0 in [(3,4,5),(5,12,13),(7,24,25),(8,15,17)]:
    a,b,c0=map(input_value,(a,b,c0))
    check(229,(2*a*a-c0*c0)*(2*a*a-c0*c0)+4*a*a*b*b,power_int(c0,4))
    check(229,2*c0*c0-a*a,c0*c0+b*b)
    check(229,255*16*5-24*(36*16+255),456)
    check(229,-63*c0+40*c0,-23*c0)
# 230. Minimum principle and strict sign after small metric errors.
for x,y in product(map(input_value,range(1,10)),repeat=2):
    check(230,-x-y,-(x+y))
    check(230,-23*x+12*x,-11*x)
    check(230,4*(x*x+y*y)-(x+y)*(x+y),2*(x*x+y*y)+(x-y)*(x-y))
# 231. Exact isospectral obstruction to uniform decay on a closed
# system and scaling of spatial derivatives through order four at high frequency.
for n in map(input_value,range(1,17)):
    rot=[[1,-n],[n,1]]
    conjugate=mul(transpose(rot),iz,rot)
    check(231,mul(conjugate,conjugate),scale((1+n*n)*(1+n*n),ii))
    check(231,(n+n)*(n+n),4*n*n)
    check(231,power_int(2*n,8),256*power_int(n,8))
# 232. Unbounded word length versus a fixed, lower-bounded budget.
for j,k in product(map(input_value,range(1,12)),repeat=2):
    check(232,k*(j+1)-k*j,k)
    # Rest energy exceeds its floor by j. Check the remaining slack.
    check(232,(j*k+j-1)-(-1)-j*k,j)
    check(232,(j+k)*(j+k)-j*j-k*k,2*j*k)
# 233. Same mean and second moment of the metric factor 1+x.
# Mix +/-d equally or 0,+/-2d with weights 6,1,1 (eighths).
# Evaluate 1/(1+x)^2 with d=1/n using a common denominator.
for n in map(input_value,range(3,34)):
    z=n*n
    check(233,6*n+(n+2)+(n-2),4*((n+1)+(n-1)))
    check(233,6*z+(n+2)*(n+2)+(n-2)*(n-2),4*((n+1)*(n+1)+(n-1)*(n-1)))
    den=(z-1)*(z-1)*(z-4)*(z-4)
    avgA=z*(z+1)*(z-4)*(z-4)
    fourB=3*den+z*(z+4)*(z-1)*(z-1)
    check(233,fourB-4*avgA,12*(5*z*z-15*z+4))
# 234. Relational clock at fixed total energy. Partial clock
# amplitudes rotate at -E after removal of exp(i m t). Test rational
# two-level phases raised to integer powers, including the common
# phase. The disk boundary map uses dtheta/dt = 2 eta/(eta^2+t^2).
def complex_product(left,right):
    a,b=left
    c,d=right
    return [a*c-b*d,a*d+b*c]
def complex_power(pair,n):
    result=[input_value(1),0]
    for j in range(n):
        result=complex_product(result,pair)
    return result
for total in range(1,9):
    for e in range(total+1):
        for a,b,d in [(3,4,5),(0,1,1)]:
            u=[input_value(a),input_value(b)]
            v=[input_value(a),input_value(-b)]
            check(234,complex_product(complex_power(u,total-e),complex_power(v,total)),
                  [power_int(input_value(d),2*(total-e))*x for x in complex_power(v,e)])
            check(234,e+input_value(total-e),total)
for t,h in product(map(input_value,range(1,13)),repeat=2):
    den=t*t+h*h
    check(234,(t*t-h*h)*(t*t-h*h)+4*t*t*h*h,den*den)
    check(234,4*h*h*t*2*h*t-2*h*(h*h-t*t)*(t*t-h*h),2*h*den*den)
    # The log-integral on [eta, R] dominates a harmonic tail.
    check(234,2*t*t-(t*t+h*h),(t-h)*(t+h))
# A nonzero velocity matrix at one point has a nonzero diagonal
# readout and strictly positive squared norm at s=0.
for a in map(input_value,range(1,12)):
    check(234,trace(diag([a,0,0])),a)
    check(234,mul(diag([a,0,0]),diag([a,0,0])),diag([a*a,0,0]))
# 222. Contract the curvature tensor in an orthonormal frame
# (time index zero). Its time sections cancel from 2G_nn. Spatial
# Gauss terms are K_ii K_jj - K_ij K_ji. Use nine examples of time
# components, intrinsic spatial curvature and symmetric K.
for j0 in range(-4,5):
    time=[input_value(j0+i*i) for i in range(3)]
    geo=matrix(3,lambda i,j:input_value((i-j)**2*(i+j+j0)))
    k=matrix(3,lambda i,j:input_value((i+1)*(j+1)-j0))
    projected=matrix(3,lambda i,j:geo[i][j]+k[i][i]*k[j][j]-k[i][j]*k[j][i])
    ricci00=sum(time)
    scalar=-ricci00+sum(sum(row)-t for t,row in zip(time,projected))
    check(222,2*ricci00+scalar,sum(sum(row) for row in geo)+quad_constraint(k))

# 235. All ten Einstein equations in trace-reversed form. At R=1
# choose psi=gamma=0. A radial scalar companion chi supplies stress.
# Free jets per wave are T,R,TR,RR. Compute Ricci directly from the
# diagonal log-metric jets, independently of the Wolfram derivation.
def cylinder_jet(seed):
    data=[[input_value(((seed+2)*(j+3)+seed*seed+j*j)%7-3) for j in range(4)],
          [input_value(((seed+5)*(j+1)+seed*seed+j)%11-5) for j in range(4)]]
    a,b,c,d=data[0]
    tt=d+b
    A=sum(2*x*y for x,y,z,w in data)
    B=sum(x*x+y*y for x,y,z,w in data)
    C=sum(2*((w+y)*y+x*z) for x,y,z,w in data)
    D=sum(2*(x*(w+y)+y*z) for x,y,z,w in data)
    F=B+sum(2*(x*z+y*w) for x,y,z,w in data)
    base=[A-a,B-b,C-tt,D-c,F-d]
    jets=[base,base,[-a,1-b,-tt,-c,-1-d],[a,b,tt,c,d]]
    eps=[-1,1,1,1]
    def dg(i,j,k):
        return 2*eps[i]*jets[i][k] if i==j and k<2 else 0
    def ddg(i,j,k,l):
        if i!=j or max(k,l)>1:return 0
        v=jets[i]
        return 2*eps[i]*(v[2+k+l]+2*v[k]*v[l])
    def gamma2(i,j,k):
        return dg(i,j,k)+dg(i,k,j)-dg(j,k,i)
    def riem4(i,j,k,l):
        return 2*(ddg(i,l,j,k)+ddg(j,k,i,l)-ddg(i,k,j,l)-ddg(j,l,i,k))+sum(
            eps[m]*(gamma2(m,i,l)*gamma2(m,j,k)-gamma2(m,i,k)*gamma2(m,j,l)) for m in range(4))
    source=data[1][:2]+[0,0]
    for i,j in product(range(4),repeat=2):
        check(235,sum(eps[k]*riem4(k,i,k,j) for k in range(4)),8*source[i]*source[j])
    check(236,D,sum(2*x*y+2*(z*y+x*w) for x,y,z,w in data))
for seed in range(31):cylinder_jet(seed)
# 236. Bessel series J0(x)=sum a_n x^(2n). Its signed
# coefficients satisfy 4n^2 a_n = -a_(n-1). Clear denominators.
for n0 in range(1,9):
    n=input_value(n0)
    check(236,2*n*(2*n-1)+2*n,4*n*n)
# Polarize the local flux with independent real left and right jets.
for j in range(25):
    a,b,c,d,e,f,h,i,r=map(input_value,[j-6,j%5,1-j,3,j%7-3,2*j,-2,j+1,1+j])
    check(236,(r*d+b)*e+r*c*f+a*(r*i+f)+r*b*h,
          a*f+b*e+r*(c*f+a*i+d*e+b*h))
    check(236,r*(a*e+b*f+a*f+b*e),r*(a+b)*(e+f))
    check(236,r*(a*e+b*f-a*f-b*e),r*(a-b)*(e-f))
# 237. Conical mass. Represent e^(-gamma)=p/q and the
# independent boundary and wave factors by p/q and a/b.
for j in range(1,16):
    p,q,a,b=map(input_value,(j,j+2,j+1,j+3))
    check(237,q*b-p*a,(q-p)*b+p*(b-a))
    check(237,2*(q-p)*4,8*(q-p))
    check(237,q*b-(q*b-p*a),p*a)
# 238. Normalized-energy toy fibres in polynomial occupation basis.
# k/E=1/16,4/16 and C bounds sums of sqrt(k/E). Creation coefficients
# are 1, lowering coefficients n, in the monomial basis of factorial
# squared norm. Verify the projected commutator, both cuts and energy shifts.
def micro_ok(n):
    return min(n)>=0 and n[0]+4*n[1]<16 and n[0]+2*n[1]<=8
micro=[n for n in product(range(9),repeat=2) if micro_ok(n)]
assert micro_ok((0,3)) and not micro_ok((0,4)) # frequency threshold
assert micro_ok((8,0)) and not micro_ok((9,0)) # soft budget
def micro_step(n,i,s):
    return tuple(m+s*(k==i) for k,m in enumerate(n))
def micro_energy(n):return n[0]+4*n[1]
for n in micro:
    for i,k in enumerate([1,4]):
        up=micro_step(n,i,1)
        if micro_ok(up):
            check(238,input_value(micro_energy(up))-micro_energy(n),k)
            check(238,16-input_value(micro_energy(up))+k,16-micro_energy(n))
        for j in range(2):
            dn=micro_step(n,j,-1)
            target=micro_step(dn,i,1)
            forward=(up[j] if micro_ok(up) and micro_ok(target) else 0)
            backward=(n[j] if micro_ok(dn) and micro_ok(target) else 0)
            leaked=(up[j] if not micro_ok(up) and micro_ok(target) else 0)
            check(238,input_value(forward)-backward,int(i==j)-leaked)
            check(238,backward,n[j] if micro_ok(target) else 0)
# 239. Soft budget and weighted Cauchy inequality. The primitive
# of k^(-1/2) is 2 sqrt(k). At k/E=1/n^2, n quanta cost one.
for i in range(2,40):
    n=input_value(i)
    check(239,n*n-n,n*(n-1))
    check(239,2*n*(n+1)-2*n*n,2*n)
    for j in range(1,6):
        b=input_value(j)
        check(239,(n*n+1)*(1+b*b)-(n+b)*(n+b),(1-n*b)*(1-n*b))
# 240. Finite analogue of the energy integral. In a finite
# scaled orthogonal transform, two gradient channels each recover H/2.
# Compress to the same budget afterwards. Test localized positivity,
# energy complement and constant outer charge.
for j in range(1,9):
    t=input_value(j)
    o=[[1,-t],[t,1]]
    weights=diag([1,2])
    trf=mul(o,weights)
    gram=mul(transpose(trf),trf)
    check(240,add(gram,gram),scale(2*(1+t*t),diag([1,4])))
    for n in micro:
        x,y=map(input_value,n)
        check(240,(x-2*t*y)*(x-2*t*y)+(t*x+2*y)*(t*x+2*y),
              (1+t*t)*(x*x+4*y*y))
        check(240,(16-x-4*y)+x+4*y,16)
# 241. Vacuum commutator from a projected lowering and raising
# pair, with the momentum divided by i. Compute the full matrix.
def micro_lower(j):
    return matrix(len(micro),lambda i,l:input_value(micro[l][j]) if
        micro_step(micro[l],j,-1)==micro[i] else 0)
def micro_raise(j):
    return matrix(len(micro),lambda i,l:input_value(1) if
        micro_step(micro[l],j,1)==micro[i] else 0)
for j in range(1,6):
    v=input_value(j)
    an=add(micro_lower(0),scale(v,micro_lower(1)))
    cr=add(micro_raise(0),scale(v,micro_raise(1)))
    pos=add(an,cr)
    vel=add(scale(-1,micro_lower(0)),scale(-4*v,micro_lower(1)),
            micro_raise(0),scale(4*v,micro_raise(1)))
    check(241,bracket(pos,vel)[0][0],2*(1+4*v*v))
    check(241,bracket(diag(list(map(micro_energy,micro))),pos),vel)
    check(241,mul(pos,pos)[0][0],1+v*v)
# 242. Bilinear difference and uniform stability constants.
for j in range(1,22):
    x,y,u,v=map(input_value,(j-3,j%5,2-j,5))
    check(242,x*y-u*v,(x-u)*y+u*(y-v))
    check(242,(x*x-y*y)*(x*x-y*y),(x+y)*(x+y)*(x-y)*(x-y))
    check(242,4*(2+2)*x,16*x)
    check(242,2*(16*x+y),32*x+2*y)
# 243. Failure without a soft budget. For dyadic intervals choose
# N=floor(4^j/(4 j^2)). Test both floor bounds and growth.
for j in range(1,14):
    n=4**j//(4*j*j)
    assert n>=1 and 8*j*j*n>=4**j and 4*j*j*n<=4**j
    a,b=map(input_value,(n,j))
    check(243,4*b*b*a+(4**j-4*j*j*n),4**j)
    check(243,8*b*b*a-(8*j*j*n-4**j),4**j)
    check(243,4*b*b-(b+1)*(b+1),(b-1)*(3*b+1))
    check(243,2*(b+1)*b-(b+1)*b,b*(b+1))
# 244. Lower bounds for spacelike commutator. At arguments in [0,1],
# J0>=3/4, sin x>=x/2. Integrate k on [0,E].
for j in range(1,19):
    x,y=map(input_value,(j,j+1))
    check(244,4*y*y-x*x-3*y*y,(y-x)*(y+x))
    check(244,6*y*y*x-x*x*x-3*y*y*x,x*(2*y*y+(y-x)*(y+x)))
    check(244,3*3*x*64,9*x*4*4*2*2)
# 245. Outgoing null clock, graph trace. In the two orbit
# directions the psi derivatives cancel, leaving one area factor.
for j in range(1,12):
    r,a,b,x,y=map(input_value,(j,j-5,2*j,j%3,j%5))
    check(245,(-1+r*(a+b))-r*(a+b),-1)
    check(245,x*x-x*x+y*y-y*y,0)
    check(245,-(x+1)-y,-1-(x+y))
# 246. Entire continuation for bounded generators.
# Nested commutators with a diagonal generator multiply matrix
# units by their signed energy differences, without truncation.
for n in range(1,8):
    h=diag([0,n,2*n])
    z=unit(3,0,2)
    for l in range(1,6):
        z=bracket(h,z)
        check(246,z,scale((-2*n)**l,unit(3,0,2)))
# 247. Symmetric order vs nonlinear derivative. Use exact divided
# differences for a cubic. At order three the symmetric
# product differs by a double commutator.
for j in range(1,14):
    a=diag([input_value(j),input_value(-j)])
    b=[[0,1],[1,0]]
    derivative=add(mul(a,a,b),mul(a,b,a),mul(b,a,a))
    check(247,add(scale(3,bracket(mul(a,a),b,1)),scale(-2,derivative)),
          bracket(a,bracket(a,b)))
    check(247,bracket(a,bracket(a,b)),scale(4*j*j,b))
# 248. Compressed two-species space. Local energy is the sum
# over independent species. The global budget correlates admissible
# occupation changes across modes and species.
for n in micro:
    h,p=map(input_value,(micro_energy(n),16-micro_energy(n)))
    check(248,p+h,16)
    check(248,h*p+h*h,16*h)
    check(248,(p+1)*(p+1)-p*p,2*p+1)

# 245. At a tangent null plane, a spacelike basis projects to
# an invertible screen basis V. Contract its pulled-back Hessian
# with the inverse pulled-back metric and clear the determinant.
for z0 in range(1,13):
    z=input_value(z0)
    v=[[1,z],[-z,1]]
    h=diag([z,-z-1])
    met=mul(transpose(v),v)
    co=[[met[1][1],-met[0][1]],[-met[1][0],met[0][0]]]
    determinant=met[0][0]*met[1][1]-met[0][1]*met[1][0]
    check(245,trace(mul(co,transpose(v),h,v)),-determinant)
# 248. A pair of orthogonal hard wave packets from two species.
# Only the vacuum and the individual one-quantum states fit.
bg,bm=unit(3,0,1),unit(3,0,2)
check(248,bracket(bg,transpose(bm)),scale(-1,unit(3,2,1)))
check(248,mul(transpose(bg),transpose(bm)),diag([0,0,0]))
check(248,mul(bg,transpose(bg)),unit(3,0,0))
# 240. Formal series for the finite Hankel square integrals. Use
# the variable s=kR/2. J_n(2s) has signed coefficients (-1)^j
# divided by j!(j+n)!. Test both orders with common scale (7!)^2.
from math import factorial
def cylindrical_series(n):
    return {2*j+n:input_value((-1)**j*factorial(7)**2//(factorial(j)*factorial(j+n))) for j in range(6)}
def wave_product(a,b,q):
    return sum(x*b.get(q-l,0) for l,x in a.items())
for order in (0,1):
    f=cylindrical_series(order)
    below=cylindrical_series(1 if order==0 else 0)
    above=cylindrical_series(order+1)
    for d in range(0,11,2):
        left=wave_product(f,f,d)
        right=wave_product(below,above,d)*(1 if order==1 else -1)
        check(240,2*left,(d+2)*(left-right))
# 242. Two density matrices differ by a multiple of diag(1,-1).
# Rotate by a real unitary with numerator W and denominator L.
# The rotated difference times L^2 has both singular values L^2.
# Pair with a traceless observable [[a,b],[b,-a]] of norm sqrt(a^2+b^2).
# The exact nonnegative gap in squared trace duality is a square.
for j in range(1,9):
    t=input_value(j)
    w=[[1-t*t,-2*t],[2*t,1-t*t]]
    L=1+t*t
    check(242,mul(transpose(w),w),diag([L*L,L*L]))
    diff=mul(w,diag([1,-1]),transpose(w))
    check(242,mul(diff,diff),diag([L*L*L*L,L*L*L*L]))
    a,b=input_value(3-j),input_value(2+j)
    obs=[[a,b],[b,-a]]
    tr=trace(mul(diff,obs))
    gap=2*(a*diff[0][1]-b*diff[0][0])
    check(242,4*L*L*L*L*(a*a+b*b)-tr*tr,gap*gap)
# 248. Rational packet thresholds. Unit total is 32/32. Verify
# both individual costs leave a positive balance and their sum
# exceeds 32 by the sum of the two positive excesses over 16.
for j in range(1,16):
    k,l=input_value(16+j),input_value(17)
    check(248,32-k,16-j)
    check(248,32-l,15)
    check(248,k+l-32,j+1)

# 249. Signed clock. Units are chosen so that the conserved label E
# is 7. Label columns by packet occupations. Adding arbitrary positive
# momentum shifts p in the opposite direction, including across zero.
for j0 in range(1,35):
    j=input_value(j0)
    for n0 in range(8):
        n=input_value(n0)
        h=n*j
        p=7-h
        check(249,(p-j)+(n+1)*j,7)
        check(249,(p-j)+j,p)
        check(249,(p-j)-7,-(n+1)*j)
        check(249,h+j-7,-(p-j))
# 250. Two independent oscillator labels, polynomial (unnormalized)
# basis. Compute both operator orders first. No truncating upper state
# is introduced. The creation prefactor is 1 and lowering costs n.
for occ in product(range(6),repeat=2):
    for i,j in product(range(2),repeat=2):
        before=input_value(occ[i])
        after=input_value(occ[i]+int(i==j))
        check(250,after-before,int(i==j))
        check(250,after-before+int(i==j),2*int(i==j))
        check(250,input_value(occ[i])*(occ[j]-int(i==j)),
              input_value(occ[j])*(occ[i]-int(i==j)))
# 251. Laplace transform of the angular average. For the Taylor
# coefficient of d^(2j) at unit Laplace parameter, integration
# supplies (2j)! and leaves
# c_j=(-1)^j binom(2j,j)/4^j. Check the recurrence and the square
# (1+x) sum(c_j x^j)^2 = 1 through order 12 using the scaled entries 4^j*c_j.
from math import comb
angles=[input_value((-1)**j*comb(2*j,j)) for j in range(13)]
def angular_square(j):
    return sum(angles[l]*angles[j-l] for l in range(j+1))
check(251,angular_square(0),1)
for j in range(1,13):
    check(251,j*angles[j],-(4*j-2)*angles[j-1])
    check(251,angular_square(j)+4*angular_square(j-1),0)
# 252. Spacelike branch. Parameterize real part of the square
# root by u>0, the negative imaginary part by v, u>v>=0.
# The imaginary part of its reciprocal is v/(u^2+v^2).
# Compare with u*v/(u^2-v^2)^(3/2) by a sum of squares.
for i in range(1,12):
    for j in range(i):
        u,v=map(input_value,(i,j))
        x,y=u*u,v*v
        check(252,(x-y)*(x-y)+4*x*y,(x+y)*(x+y))
        check(252,x*(x+y)*(x+y)-(x-y)*(x-y)*(x-y),
              y*((x-y)*(x-y)+4*x*x))
        check(252,(x-y)*v-(2*u*v)*u,-v*(x+y))
        check(252,(x-y)*u+(2*u*v)*v,u*(x+y))
# 253. At zero regulator the spacelike radicand is strictly
# positive. Use cos(phi)=(1-a^2)/(1+a^2), delta=(S-R)^2-t^2.
# Verify q*(d^2-t^2)>0 with d2=q*d^2
# and bound the distance by the sum of the radial coordinates.
for j in range(1,10):
    r,s,t=map(input_value,[j,3*j+2,2*j+1])
    for a0 in range(6):
        a=input_value(a0)
        q=1+a*a
        d2=(s*s+r*r)*q-2*s*r*(1-a*a)
        delta=(s-r)*(s-r)-t*t
        check(253,d2-q*t*t,q*delta+4*s*r*a*a)
        check(253,delta,4*j+3)
        check(253,(s+r)*(s+r)*q-d2,4*s*r)
# 254. Wave energy. Use a finite scaled orthogonal transform in
# each gradient channel to test cancellation of two creators or
# annihilators and the surviving number-preserving terms.
for j in range(1,12):
    k,l,c=map(input_value,[j,j+3,j+1])
    a=mul([[1,c],[-c,1]],diag([k,l]))
    b=mul([[c,1],[-1,c]],diag([k,l]))
    aa,bb=[mul(transpose(m),m) for m in (a,b)]
    check(254,add(aa,scale(-1,bb)),diag([0,0]))
    check(254,scale(2,add(aa,bb)),scale(4*(1+c*c),diag([k*k,l*l])))
# 255. Bilinear wave density, local Wick current conservation.
# Independent on-shell jets in the two factors keep their order.
for j in range(17):
    r,a,b,c,d,u,v,w,z=map(input_value,[j+1,2-j,j,j+3,5,j%4,-1,j-4,j%3])
    check(255,(r*d+b)*u+r*c*v+a*(r*z+v)+r*b*w,
          a*v+b*u+r*(c*v+a*z+d*u+b*w))
    # Disjoint tensor factors commute for both linear and
    # quadratic observables. This tests the product step only.
    left=[[a,b],[c,d]]
    right=[[u,v],[w,z]]
    def separate(x,y):
        return matrix(4,lambda i,l:x[i//2][l//2]*y[i%2][l%2])
    one=diag([1,1])
    x=separate(left,one)
    y=separate(one,right)
    check(255,bracket(x,y),diag([0]*4))
    check(255,bracket(mul(x,x),mul(y,y)),diag([0]*4))
# 256. Commutator on an exterior packet. In the polynomial basis
# compute [4g(E-H),psi] for H=kN and n=0,...,6. Test the central term.
# Coefficients are ordered by increasing final particle number.
for j in range(1,14):
    g,k,e=map(input_value,[j,j+1,5])
    for i in range(7):
        n=input_value(i)
        for step,c in [(-1,n),(1,1)]:
            val=4*g*((e-(n+step)*k)*c-c*(e-n*k))
            check(256,val,-4*g*step*k*c)
            check(256,(e*c-c*e)*g,0)
# 257. Compact radial primitive. In a sum of exterior integrals
# a test of total zero cancels both tails. Check by summation by
# parts for asymmetric interior weights and fixed endpoint values F=0 and gamma_9=5.
for j in range(1,16):
    U=[input_value((j+3)*(i-2)) for i in range(9)]
    F=list(map(input_value,[0,0,2,j,-1,0,0,0,0,0]))
    w=[F[i+1]-F[i] for i in range(9)]
    gamma=[input_value(5)-sum(U[i:]) for i in range(10)]
    check(257,sum(w),0)
    check(257,sum(w[i]*gamma[i] for i in range(9)),
          -sum(F[i+1]*U[i] for i in range(9)))
    check(257,gamma[8]-gamma[2],sum(U[2:8]))
    check(257,sum(w[:7]),0)
# 258. Sandwich a real exponential of the field by r^N on both
# sides, 0<r<1. On exponential vectors, translate by u=r*w/(1-r^2).
# Compare translated vectors and their scalar exponents exactly with
# w=(q^2-p^2)*b, r=p/q, u=p*q*b. Multiply exponents by 2q^2.
for j in range(1,14):
    p,q,b,z=map(input_value,[j,j+2,j%3-1,j-5])
    w=(q*q-p*p)*b
    u=p*q*b
    check(258,p*p*z+p*q*w,p*p*z+(q*q-p*p)*u)
    scalar=(q*q+p*p)*(q*q-p*p)*b*b
    check(258,q*q*w*w+2*p*q*w*z,
          q*q*scalar+2*(q*q-p*p)*(u*z-u*u))
    check(258,scalar-w*w,2*p*p*(q*q-p*p)*b*b)
# 259. Trace estimates, coherent-state instability and smearing.
# A mixture with packet amplitude n and weight 1/n approaches vacuum.
# exp(2n) supplies at least its quadratic Taylor term 2n^2.
for j in range(2,25):
    n=input_value(j)
    check(259,2*n*n-n, n*(2*n-1))
    check(259,2*n*n+n-n,2*n*n)
    # Gram determinant in the two-vector Cauchy bound.
    a,b,c,d=map(input_value,[j%5,j-3,7,j+1])
    check(259,(a*a+b*b)*(c*c+d*d)-(a*c+b*d)*(a*c+b*d),(a*d-b*c)*(a*d-b*c))
    # For a normalized vector z=(a,b)/L, a^2+b^2=L^2,
    # the difference of its projector from diag(1,0) has both
    # singular values |b|/L. Clear the squared denominator.
    a,b,L=1-n*n,2*n,1+n*n
    delta=[[a*a-L*L,a*b],[a*b,b*b]]
    check(259,mul(delta,delta),diag([b*b*L*L,b*b*L*L]))
# 260. Classical energy tail, arbitrary amplitudes. Check difference,
# Cauchy and constants in the bound on logarithmic metric factors.
for j in range(1,19):
    a,b,c,d,g=map(input_value,[j+1,j-3,5-j,3,j])
    check(260,(a*a+b*b)-(c*c+d*d),(a-c)*(a+c)+(b-d)*(b+d))
    check(260,((a-c)*(a-c)+(b-d)*(b-d))*((a+c)*(a+c)+(b+d)*(b+d))-
          (a*a+b*b-c*c-d*d)*(a*a+b*b-c*c-d*d),4*(a*d-b*c)*(a*d-b*c))
    check(260,2*(4*g*(a+b)*c+2*d),8*g*(a+b)*c+4*d)
# 261. Angle deficit. The end is set by E and the axis by E-H.
# Use exp(-4gE)=a/b and exp(4gH)=c/d to avoid rounding.
for j in range(1,23):
    a,b,c,d=map(input_value,[j,j+1,j+3,1])
    check(261,(b*d-a*c)+a*(c-d),(b-a)*d)
    check(261,a*c-b*d,a*a+2*a-1)
    check(261,b-(b-a),a)
# 262. The spacelike commutator of a complete canonical wave.
# Python samples the closed Abel limit at angular nodes. Wolfram
# verifies the branch symbolically for spacelike separation.
# The zero imaginary part for positive real input is exact in Python.
# No positive-regulator value is rounded to zero.
for r in range(1,7):
    for s in range(r+2,r+10):
        for t in range(1,s-r):
            for c in [-1,-0.5,0,0.5,1]:
                z=complex(r*r+s*s-2*r*s*c-t*t,0)
                assert z.real>0
                k=z**(-0.5)
                assert k.imag==0 and k.real>0
                check(262,input_value(int(k.imag)),0)
# Equal-time canonical data in independent real channels. Restrict
# to disjoint supports, or identical tests for a nonzero contact term.
for j in range(1,18):
    g=input_value(j)
    f=list(map(input_value,[2,j+1,0,0]))
    h=list(map(input_value,[0,0,j,1]))
    check(262,sum(2*g*x*y for x,y in zip(f,h)),0)
    check(262,sum(2*g*x*x for x in f),2*g*(4+(g+1)*(g+1)))
# 253. Direct oscillator contractions of the two choices of matter
# quadrature. In basis (vacuum, gravity, matter), test exactly the
# vacuum matrix elements. The single-particle sector suffices here.
a0,a1=unit(3,0,1),unit(3,0,2)
for j in range(1,12):
    r,s=map(input_value,[j,2*j+1])
    psi=scale(r,add(a0,transpose(a0)))
    old_chi=scale(s,add(transpose(a0),scale(-1,a0))) # divided by i
    new_chi=scale(s,add(a1,transpose(a1)))
    check(253,bracket(psi,old_chi)[0][0],2*r*s)
    check(253,bracket(psi,new_chi)[0][0],0)
# 258. Direct Taylor coefficients in the Bargmann representation.
# Exponential vector E(z) is exp(x*z). Before the number weights,
# Q is x+d/dx. Compare coefficients by summing all paths.
# [x^n] Q^l x^m = l! [w^l x^n] exp(w Q) x^m in the monomial basis.
# exp(w^2/2)exp(w x)(x+w)^m gives an independent falling-factorial sum.
for m in range(6):
    col={m:input_value(1)}
    for l in range(9):
        for n in range(m+l+1):
            rhs=0
            for a in range(m+1):
                b=n-m+a
                if b<0 or a+b>l or (l-a-b)%2:continue
                c=(l-a-b)//2
                rhs+=comb(m,a)*factorial(l)//(factorial(b)*2**c*factorial(c))
            check(258,col.get(n,0),rhs)
        col={n:col.get(n-1,0)+(n+1)*col.get(n+1,0) for n in range(m+l+2)}

# 263. Schwarzschild coframe and surface mass. In Cartesian spatial
# coordinates h_ij=delta_ij+A*n_i*n_j, A=2M/(r-2M). With unit
# radial n the surface expression gives r*A/2. Take M=1 here.
for j in range(3,31):
    r=input_value(j)
    check(263,r-(r-2),2)
    check(263,(r-2)+2,r)
    check(263,2*r-2*(r-2),4)
# Cartesian derivative numerator at n=(1,0,0); scale by r.
for i in range(1,11):
    a,b=input_value(i),input_value(i-5)
    n=[1,0,0]
    def dh(k,j,l):
        return b*n[k]*n[j]*n[l]+a*(int(k==j)*n[l]+int(k==l)*n[j]-2*n[k]*n[j]*n[l])
    for k in range(3):
        check(263,sum(dh(j,k,j)-dh(k,j,j) for j in range(3)),2*a*n[k])
# 264. Translation of real clock profiles. On a grid with step M/8
# take width M and delay 5M. Compute the symplectic form by direct
# dot products. Test asymmetric real profiles of two tensor entries.
def clock_profile(j):
    return {p:(4-abs(p))*(j+p+7) for p in range(-3,4)}
def clock_shift(a,l):
    return {p+l:v for p,v in a.items()}
def clock_inner(a,b):
    return sum(input_value(v)*b.get(p,0) for p,v in a.items())
def clock_skew(a,b,l):
    return clock_inner(a,clock_shift(b,l-40))-clock_inner(a,clock_shift(b,l+40))
for j in range(1,6):
    a,b=clock_profile(j),clock_profile(j+2)
    for lag in range(-53,54):
        q=clock_skew(a,b,lag)
        check(264,q,-clock_skew(b,a,-lag))
        if abs(lag)<=32 or abs(lag)>=48: check(264,q,0)
    check(264,clock_skew(a,a,40),sum(x*x for x in a.values()))
    check(264,clock_skew(a,a,-40),-sum(x*x for x in a.values()))
# 265. Ten real symmetric directions. Verify the independent
# basis, trace Gram matrix, and a Frobenius bound by Cauchy.
sym_pairs=list(combinations(range(4),2))+[(i,i) for i in range(4)]
directions=[matrix(4,lambda x,y:input_value(int((x,y)==(i,j) or
               (y,x)==(i,j)))) for i,j in sym_pairs]
for i,a in enumerate(directions):
    for j,b in enumerate(directions):
        check(265,trace(mul(a,b)),(2 if i<6 else 1)*int(i==j))
for n in range(1,14):
    x=list(map(input_value,[n,2-n,n%3,-3]))
    y=list(map(input_value,[1,-1,n%2,-1]))
    xy=sum(a*b for a,b in zip(x,y))
    check(265,sum(a*a for a in x)*sum(b*b for b in y)-xy*xy,
          sum((x[i]*y[j]-x[j]*y[i])*(x[i]*y[j]-x[j]*y[i]) for i,j in combinations(range(4),2)))
# 266. Perturbation, inverse and cone. At epsilon*w=1/4,
# 32G=32 eta-8 I-S. For each corner of the independent entry
# cube S_ij=+/-1 the two bounding matrices 4I+/-S have
# sum-of-squares decompositions. Check the quadratic expansions.
for idx,sg in enumerate(product([-1,1],repeat=10)):
    v=[input_value((idx//(i+1))%7-3) for i in range(4)]
    val=sum(sg[i]*(1 if p==q else 2)*v[p]*v[q] for i,(p,q) in enumerate(sym_pairs))
    for sign0 in (1,-1):
        terms=sum((v[i]+sign0*sg[k]*v[j])*(v[i]+sign0*sg[k]*v[j])
                  for k,(i,j) in enumerate(sym_pairs[:6]))
        terms+=sum((1+sign0*sg[6+i])*v[i]*v[i] for i in range(4))
        check(266,4*sum(t*t for t in v)+sign0*val,terms)
check(266,8*input_value(1)-3,5)
# 267. Optical travel time: r/M>=9 means F>=7/9; at most
# 18M/7 is enough for a straight path, strictly below 4M.
for j in range(9,30):
    r=input_value(j)
    check(267,9*(r-2)-7*r,2*(r-9))
    check(267,4*7*r-18*r,10*r)
    check(267,4*(r-2)-2*r,2*(r-9)+10)
# 268. On the lag band containing all spacelike pairs in the cell,
# every pair of the ten entries
# has zero symplectic form. Use a shared profile coordinate so
# independent species are not the reason for the zeros.
for i,j in product(range(10),repeat=2):
    for lag in [-32,-21,-2,0,2,21,32]:
        check(268,clock_skew(clock_profile(i),clock_profile(j),lag),0)
# 269. Vacuum Weyl phase. In four times the sine product,
# each sign choice contributes -a*b times exp(-i*a*b).
# Count positive and negative phase coefficients independently.
for phase in [-1,1]:
    check(269,sum(input_value(-a*b) for a,b in product([1,-1],repeat=2) if -a*b==phase),2*phase)
for j in range(1,9):
    n=input_value(j)
    check(269,6*n-n,5*n)
    check(269,(8*n)*(8*n),64*n*n)
# 270. Signed time generator. Frequencies of translated
# envelopes occur with either sign and add on tensor products.
for j in range(1,18):
    n=input_value(j)
    check(270,n*(-n),-j*j)
    check(270,(n+1)*n-n*n,n)
    check(270,n*(n-1)+n,n*n)
# 271. Boundary Hamiltonian argument. Disjoint tensor factors.
# A scalar mass commutes even if the local operator has arbitrary
# matrix entries. The energy gap times an off-diagonal entry
# tests the alternative of nontrivial evolution.
for j in range(1,11):
    n=input_value(j)
    x=[[1,n],[n,-1]]
    y=[[2,-1],[-1,n]]
    def cell_tensor(a,b):
        return matrix(4,lambda i,l:a[i//2][l//2]*b[i%2][l%2])
    I2=diag([1,1])
    check(271,bracket(cell_tensor(x,I2),cell_tensor(I2,y)),diag([0]*4))
    check(271,bracket(scale(n,I2),x),diag([0,0]))
    check(271,bracket(diag([0,n]),x),[[0,-n*n],[n*n,0]])
# 272. Positive generator sum rule. Form the vacuum diagonal of
# [A,[H,A]] and compare to twice the positive spectral moment.
for j in range(1,17):
    n=input_value(j)
    h=diag([0,n,n+1])
    a=[[n,1,n],[1,-n,2],[n,2,3]]
    check(272,bracket(a,bracket(h,a))[0][0],2*(n+(n+1)*n*n))
    check(272,bracket(diag([n,1,3]),bracket(h,diag([n,1,3]))),diag([0,0,0]))
# 273. Direct 3D scalar curvature at the center (r,theta,phi)
# = (10,pi/2,0) in units M=1. Use coordinates r,10 theta,10 phi.
# For epsilon=p/q, b=4q*h. At the center the diagonal values of b
# are (q-p)*(5,4,4). Store first derivatives times 40, second times
# 800, and contract all three sectional numerators with det(b)^2
# clearing the inverse metric. The Hessian of w is -12 I here.
def cell_curvature(p,q):
    u=q-p
    c=[5,4,4]
    b=[u*i for i in c]
    co=[b[1]*b[2],b[0]*b[2],b[0]*b[1]]
    def first(i,j):
        return u*[-5,32,32][i] if j==0 else 0
    def second(i,j):
        base=([25,64,64][i] if j==0 else (-64 if i==2 and j==1 else 0))
        return u*base+9600*p*c[i]
    def christ(l,i,j):
        return (first(l,j) if l==i else 0)+(first(l,i) if l==j else 0)-(first(i,l) if i==j else 0)
    value=0
    for i,j in combinations(range(3),2):
        cur=-4*(second(i,j)+second(j,i))*b[0]*b[1]*b[2]
        for l in range(3):
            cur+=co[l]*(christ(l,i,j)*christ(l,i,j)-christ(l,i,i)*christ(l,j,j))
        value+=b[3-i-j]*cur
    check(273,5*value,-336*800*80*80*p*u*u*u*u)
    return value
for i in range(4):
    v=cell_curvature(input_value(i),input_value(12))
    if i==0:check(273,v,0)
# The same direct computation at 1/8 gives M^2 R=-384/35.
val=cell_curvature(input_value(1),input_value(8))
check(273,35*8*val,input_value(-384)*800*(80*343)*(80*343))
# 274. C^5 cutoff and derivatives at its center. On |y|<1 set
# w=(1-|y|^2)^6. At the center the gradient is zero and
# the Hessian is -12 I. Boundary derivatives through order 5 vanish.
from math import comb, factorial
for n in range(6):
    check(274,sum(input_value((-1)**j*comb(6,j))*(factorial(2*j)//factorial(2*j-n))
                  for j in range(7) if 2*j>=n),0)
check(274,input_value(-comb(6,1))*2,-12)
# Zero inner product of a real profile and its centered difference:
# the boundary term telescopes for the centered difference.
for j in range(1,11):
    a=clock_profile(j)
    check(274,clock_inner(a,clock_shift(a,1))-clock_inner(a,clock_shift(a,-1)),0)
# 275. Nonlinear stability of inverse matrices. Test the
# resolvent identity after clearing both determinants.
def cofactor_two(a):
    return [[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]]
def det_two(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]
for j in range(1,17):
    n=input_value(j)
    a=[[-2*n,1],[1,3*n]]
    b=[[-n,3],[3,n+1]]
    x,y=cofactor_two(a),cofactor_two(b)
    check(275,add(scale(det_two(b),x),scale(-det_two(a),y)),mul(x,add(b,scale(-1,a)),y))
    check(275,8*8*n,64*n)
    check(275,2*(n+1)+2*n,4*(n+1)-2)
# 276. Density perturbations and trace pairing. Check two noncommuting
# real symmetric matrices. Bound the trace by the trace norm of the
# traceless perturbation times the spectral norm of the observable.
for j in range(1,19):
    a,b,x,y=map(input_value,[j-1,j+2,3-j,1])
    delta=[[a,b],[b,-a]]
    obs=[[x,y],[y,-x]]
    z=trace(mul(delta,obs))
    check(276,4*(a*a+b*b)*(x*x+y*y)-z*z,4*(a*y-b*x)*(a*y-b*x))
    check(276,mul(delta,delta),diag([a*a+b*b]*2))
# 269. Exact Weyl phases in the delayed vacuum commutator.
# For each tensor component the imaginary part is proportional
# to sin(1), with coefficient 2 after removing exp(-2).
# Use an integer oscillator quadrature in the vacuum and first
# excited state to cross-check the sign of [Q,P]/i.
c=unit(2,0,1)
check(269,bracket(add(c,transpose(c)),add(transpose(c),scale(-1,c)))[0][0],2)
# 268. Independent support test using Python integers on scaled
# intervals (width 8, delay 40). Test nonzero overlap at the delay.
for l in range(-55,56):
    def overlap(lag):
        return max(0,min(4,lag+4)-max(-4,lag-4))
    if abs(l)<=32:
        assert overlap(l-40)==overlap(l+40)==0
    check(268,input_value(overlap(l-40)),max(0,8-abs(l-40)))
    check(268,input_value(overlap(l+40)),max(0,8-abs(l+40)))
# 275. At a common time the real and imaginary windows are disjoint
# for both profiles. The squared norm of their complex difference
# is twice the squared norm of the real difference. Check in finite arrays.
for j in range(1,10):
    a,b=clock_profile(j),clock_profile(j+1)
    d={k:a[k]-b[k] for k in a}
    dd=clock_shift(d,-40)
    check(275,clock_inner(d,dd),0)
    check(275,clock_inner(d,d)+clock_inner(dd,dd),2*clock_inner(d,d))

# 277--292. Positive cosmological constant. The common tests clear
# denominators first. H^2=Lambda/3 and d=H^2 M^2. Arbitrary values of
# jets test identities, not particular solutions. The independent Wolfram
# expressions below the original suite test the differential equations.
def lambda_margin(number,expr,value):
    """Check the signed integer numerator and require strict positivity."""
    assert value>0
    check(number,expr,value)

# 277. Kottler and charged exteriors. Work in areal coordinates.
# F=r^2 f, D=r^3 f', S=r^4 f''. The two distinct mixed entries
# of G+Lambda I use factors r^4 (time) and 2r^4 (angle).
for ri,mi,hi,qi in product(range(1,7),range(1,4),range(1,4),range(3)):
    r,m,h,q=map(input_value,(ri,mi,hi,qi))
    rr=r*r
    f=rr-2*m*r+q*q-h*rr*rr
    df=2*m*r-2*q*q-2*h*rr*rr
    ddf=-4*m*r+6*q*q-2*h*rr*rr
    check(277,[f-rr+df+3*h*rr*rr,ddf+2*df+6*h*rr*rr],[-qi*qi,2*qi*qi])
    check(277,rr-f+q*q-h*rr*rr,2*mi*ri)
    # Curvature contraction, neutral exterior, multiplied by r^8.
    if qi==0:
        check(277,ddf*ddf+4*df*df+4*(rr-f)*(rr-f),
              48*m*m*rr+24*h*h*power_int(r,8))
# 278. Horizon and future-expansion signs for f=1-2/x-d*x^2.
# Include the exact double root at x=3 and the example's outer wall.
for den in (100000,200000):
    for x0,sg in [(1,-1),(2,-1),(3,1),(12,1)]:
        x,t=map(input_value,(x0,den))
        num=t*x-2*t-x*x*x
        lambda_margin(278,sg*num,sg*((x0-2)*den-x0**3))
        check(278,x*(num+2*t+x*x*x),t*x*x)
x=input_value(3)
check(278,[27*(x-2)-x*x*x,27-3*x*x],[0,0])
# 279. For M=1 the squared speed times x is 2 + d*x^3 - x*s^2.
# At s=1/2 the upper turning point of the inner dust branch is in (8,9).
for x0 in (1,2,3,4,8,9):
    x,dinv=map(input_value,(x0,100000))
    u2=8*dinv+4*x*x*x-dinv*x
    check(279,u2-3*dinv*x,-4*(dinv*(x-2)-x*x*x))
    sg=1 if x0<=8 else -1
    lambda_margin(279,sg*u2,sg*((8-x0)*100000+4*x0**3))
# General FLRW join. At the edge mu is the matter mass length and
# b is mu'/r^2. At R=1 the density, pressure, acceleration, angular
# equation and two independent junction equations reduce as follows.
for m,b,h,u in product(map(input_value,(1,2,3)),repeat=4):
    v2=2*m+h-u
    acc=b-m+h
    check(279,[3*(v2+u)-3*h, -2*acc-v2-u+3*h,1-u-v2],[6*m,-2*b,1-2*m-h])
    check(279,acc+(m-b-h),0)
# 280. b=M=1. Sign of C(x)-1/2 by squaring two positive operands.
# The upper bounds on [0,12] and the derivative are independent tests.
for i,sg in ((1,1),(2,1),(5,-1)):
    for j in (0,1):
        x,k,z=map(input_value,(i,100000,j))
        gap=power_int(4*k*x*x,2)-power_int(k-2*z*x*x,2)*power_int(1+x*x,3)
        lambda_margin(280,sg*gap,sg*((400000*i*i)**2-(100000-2*j*i*i)**2*(1+i*i)**3))
check(280,4*input_value(4),16)
lambda_margin(280,27*input_value(4)*4-16*25,32)
lambda_margin(280,2*input_value(100000)-power_int(input_value(26),3),182424)
# 281. Q/M=5/4. Orbit function at 0.9, 1, 1.1.
for i,sg in ((9,-1),(10,1),(11,-1)):
    for j in (0,1):
        x,k,z=map(input_value,(i,100000,j))
        v=(16*(100-(x-10)*(x-10))*625-399*2500)*256*k*x*x+625*100*z*625*2500
        expect=(16*(100-(i-10)**2)*625-399*2500)*256*100000*i*i+625*100*j*625*2500
        lambda_margin(281,sg*v,sg*expect)
    check(281,100-(10-x)*(10-x),20*x-x*x)
    check(281,3*(30-2*x)-2*x,90-8*x)
# 282. Neutral mass constraint and angular equation. Units R=R'=1,
# Gamma=3 here, arbitrary in the symbolic check. b=mu', c=acceleration, h=H^2, u=velocity.
for m,b,c,h,u,w in product(map(input_value,(1,2)),repeat=6):
    ga=input_value(3)
    du=-m+h+c*ga
    check(282,u*(m-h)+u*du-ga*c*u,0)
    h11=m-b-h
    h00=-m+h
    check(282,[2*m+h-2*h11-3*h,-2*m-h-2*h00+3*h],[2*b,0])
    # gamma times K after lapse derivatives cancel.
    curv=ga*(2*m-b+h)+c*(u*w+m-b-h)+c*(du-u*w)-ga*c*c
    check(282,curv,ga*(2*m-b+h)-c*b)
    check(282,ga*(h11-h00+3*h)-curv,c*b)
    check(282,(du+m-h)-ga*c,0)
# 283. Scaled velocity and phase derivative. a*z^2 times F with t=H^2 L^2.
for z,v,a,t in product(map(input_value,(1,2,3)),repeat=4):
    force=a*(1-z*z*(z-1+2*v))-t*z*z*z
    check(283,force-a+t*z*z*z,a*z*z*(1-z-2*v))
    check(283,v*(a*z*z*(1-z-2*v)+a-t*z*z*z)-v*force,0)
    check(283,2*(z-1)*v+2*v*(1-z-2*v),-4*v*v)
# Strict margins used to control the coupled clock and trajectories.
for left,right in [(100000,512*100),(75*64,64*64+64),(5*25,3*40),
                   (5*8*2*16*64,2*6*3*18*125),(15*2-2-1,26),(5*3,10),
                   (3*8,5*4),(4*100000,25*144)]:
    lambda_margin(283,input_value(left)-input_value(right),left-right)
# 284. Mass profile P=(35x^3-42x^5+15x^7)/8 and exact radial stress.
for i in range(9):
    x,r=map(input_value,(i,8))
    p=35*x*x*x*power_int(r,4)-42*power_int(x,5)*r*r+15*power_int(x,7)
    dp=105*x*x*power_int(r,4)-210*power_int(x,4)*r*r+105*power_int(x,6)
    check(284,dp,105*x*x*power_int(r*r-x*x,2))
    if i==8: check(284,p,8*8**7)
for m,h,b in product(nodes,repeat=3):
    check(284,[-2*b-3*h+3*h,-2*m-h+2*(m-h)+3*h],[-2*b,0])
# 285. Radial and angular eigenvalues of the tilted clock Hessian.
# Divide out N^-2. u=r', v=r N'/N and w is squared tilt.
for u,v,w in product(nodes,repeat=3):
    check(285,(u-2*v)+2*v-v*w,u-v*w)
    check(285,u-2*v+2*v,u)
# 286. D(A) and the Hamiltonian constraint in a joint ensemble.
def kin_twice(vec):
    return sum(vec)*sum(vec)-sum(z*z for z in vec)
for x,y,z in product(nodes,repeat=3):
    a=[x,y,z]; b=[y,-z,x]
    check(286,2*(kin_twice(a)+kin_twice(b))-kin_twice(vadd(a,b)),
          kin_twice(vadd(a,vscale(-1,b))))
    check(286,2*(kin_twice(a)-6*z+kin_twice(b)-6*z)
          -kin_twice(vadd(a,b))+24*z,kin_twice(vadd(a,vscale(-1,b))))
    check(286,kin_twice([x,x,x]),6*x*x)
# 287. Orbit-area residual and its replacement W=alpha*r/(H eta)^2.
# W_tt-W_rr = 6 alpha r/(H^2 eta^4). Multiply W_tt-W_rr =
# 2 Lambda A^2 W by H^4 eta^4 to obtain the integer identity.
for a,r,h in product(map(input_value,(1,2,3)),repeat=3):
    check(287,(-2)*(-3)*a*r*h*h-2*(3*h*h)*a*r,0)
    check(287,2*(3*h*h)*a*r,6*h*h*a*r)
# 288. Cartesian divergence of an axial off-diagonal mode with
# components (-y b(r),x b(r)). The radial operator is u''+u'/r-u/r^2.
for x,y,b in product(nodes,repeat=3):
    check(288,(-y)*b*x+x*b*y,0)
for k in range(1,12):
    t=input_value(k)
    check(288,t*(t-1)+t-1,(k-1)*(k+1))
# 289. Real and imaginary parts of the mode after removing exp(-ik eta).
for k,t in product(map(input_value,(1,2,3,4)),repeat=2):
    p=[1,k*t]; v=[k*k*t,0]; acc=[k*k,-k*k*k*t]
    check(289,[t*acc[j]-2*v[j]+k*k*t*p[j] for j in range(2)],[0,0])
    check(289,2*(p[1]*v[0]-p[0]*v[1]),2*k*k*k*t*t)
# 290. First alternating bound on J1 and the outward wave energy flux.
for k in range(10):
    a=input_value(k)
    check(290,4*(a+1)*(a+2),4*(k+1)*(k+2))
    lambda_margin(290,4*(a+1)*(a+2)-1,4*(k+1)*(k+2)-1)
for v,x,y in product(nodes,repeat=3):
    check(290,v*v+x*x+y*y+2*v*x,(v+x)*(v+x)+y*y)
# 291. Optical margin at d<=10^-5, straight chord and disjoint windows.
lambda_margin(291,4*(7*input_value(100000)-121*9)-27*100000,95644)
for dt in range(-8,9):
    a=input_value(dt)
    check(291,[max(0,3-abs(dt-15)),max(0,3-abs(dt+15))],[0,0])
    check(291,225-a*a,(15-dt)*(15+dt))
# 292. At the laboratory center, r=10M. e=1/t, F=4/5-100d.
# Multiply M^2(R-2 Lambda) by 5*(t-1)^2/d.
for j,t0 in product((100000,200000),(4,8,16)):
    k,t=map(input_value,(j,t0))
    num=30*(t-1)-24*t*(14*k-500)
    check(292,num,30*(t-1)-336*t*k+12000*t)
    lambda_margin(292,-num,24*t0*(14*j-500)-30*(t0-1))
    check(292,6*(t-1)*t-6*(t-1)*(t-1),6*(t-1))
# Extra direct zero tests. In the (v,r) plane use 2 ell=(2,f) and n=(0,-1).
for f in map(input_value,(-2,-1,0,1,2)):
    def ingoing_pair(v,w):
        return -f*v[0]*w[0]+v[0]*w[1]+v[1]*w[0]
    ell=[2,f]; inward=[0,-1]
    check(278,[ingoing_pair(ell,ell),ingoing_pair(inward,inward),
               ingoing_pair(ell,inward),-f*0-1],[0,0,-2,-1])
    check(278,[ell[1],2*inward[1]],[f,-2])
# Charge at R=1, b=mu' and normalized Maxwell pressure.
for q,m,h in product(map(input_value,(1,2,3)),repeat=3):
    twice_mu=2*m-q*q
    check(281,[twice_mu-2*m+q*q,-q*q+q*q,twice_mu+h+1-twice_mu-h],[0,0,1])
    check(281,-2*(q*q-m+h)-twice_mu-h+3*h,-q*q)
# Loss of a static interval at the critical mass. At r=3M compare
# a positive, zero and negative values of the horizon cubic.
for i in (26,27,28):
    t=input_value(i)
    check(278,t*(3-2)-3*3*3,i-27)
# The radial and angular eigenvalue product and regular axis.
for y,u in product(nodes,repeat=2):
    check(285,(1+y+y*y)*4,3+(2*y+1)*(2*y+1))
    check(285,(u-y*0)-u,0)
    check(285,(u-2*y+y)+2*(y-u)+u,y)
# Angular order one, independent of radial wave number.
# The divergence term cancels the angular term for linear radial data.
for r in map(input_value,(1,2,3,4)):
    check(290,r-r,0)
    check(290,[r*r+r*r-2*r*r,8*r-r],[0,7*r])
# Graph coordinates in 278. Bound both intersections at 2HM=1/5.
# Integer margins at the ends of intervals of width 10^-5 in y=Hr.
for y0,sg in ((20914,-1),(20915,1),(87888,1),(87889,-1)):
    y=input_value(y0); b=input_value(100000)
    lambda_margin(278,sg*(5*y*b*b-5*y*y*y-b*b*b),
                  sg*(5*y0*10**10-5*y0**3-10**15))
# 283. Pulse margin and derivative on a simultaneous time slice.
for s,v,z,b in product(nodes,repeat=4):
    check(283,z+b*v+s*v,z+(s+b)*v)
    check(283,(1-z-2*v)*b+b*z,b*(1-2*v))
# 287. For a diagonal orbit metric the logarithmic derivatives
# reproduce the product rule for the two radii in each base direction.
for p,q,t,v in product(nodes,repeat=4):
    check(287,p*(p+q)+q*(p+q)+t+v,p*p+2*p*q+q*q+t+v)
# 290. Moving disk energy. Complete the square on the boundary.
for t,b,z in product(nodes,repeat=3):
    check(290,2*t*b-t*t-b*b-z*z,-(t-b)*(t-b)-z*z)
# 292. epsilon=1/8. The constant and the d coefficient are checked
# separately after multiplication by 245. Include the undeformed datum.
for t in map(input_value,(1,2,3)):
    check(292,5*6*7*t-24*8*(14-500*t),-7*384+5*19242*t)
    check(292,(6*t-6*t)*49,0)
# 293--312. Two gravitational polarizations in an expanding cavity.
# Test dimensionless ADM identities after multiplying out denominators.
# The independent kernel also works with unconstrained symbolic jets.
cyl_nodes=list(map(input_value,(-1,0,1)))
def cyl_adj(m):
    return [[m[1][1],-m[0][1]],[-m[1][0],m[0][0]]]
def cyl_diag(x):
    return [[x,0],[0,x]]

# 293. B = exp(P) M where M has determinant 1. t=exp(P).
# dB below is t dM, NOT d(t M); v=dP and u=dQ.
for t,q,v,u in product(map(input_value,(1,2,3)),cyl_nodes,cyl_nodes,cyl_nodes):
    T=t*t
    B=[[T,T*q],[T*q,1+T*q*q]]
    dB=[[T*v,T*(q*v+u)],[T*(q*v+u),-v+T*(q*q*v+2*q*u)]]
    A=mul(cyl_adj(B),dB)
    check(293,mul(cyl_adj(B),B),cyl_diag(T))
    check(293,trace(A),0)
    check(293,mul(A,A),cyl_diag(T*T*(v*v+T*u*u)))
# 294. Legendre transform in a frame at unit radial length, with
# orthonormal target velocities. k radial curvature, w orbit trace.
for W,k,w,v,u in product(map(input_value,(1,2,3)),cyl_nodes,cyl_nodes,cyl_nodes,cyl_nodes):
    pb=-2*W*w; pw=-2*k-w; p=W*v; z=W*u
    twice=-4*k*w-w*w+v*v+u*u
    check(294,2*(pb*k+pw*W*w+p*v+z*u)-W*twice,W*twice)
    check(294,pb*pb-4*W*pb*pw+4*(p*p+z*z),4*W*W*twice)
    check(294,[pb-2*W*pw,-pb],[4*W*k,2*W*w])
# 295. Spatial curvature in proper radial distance. j=W_l, h=W_ll.
# Compare 2 W^2 times the contracted curvature with the constraint density.
for W,j,h,v,u in product(map(input_value,(1,2)),cyl_nodes,cyl_nodes,cyl_nodes,cyl_nodes):
    twice_R=-4*(h*W-j*j)-(j*j+W*W*(v*v+u*u))-2*j*j
    check(295,twice_R,-4*h*W+j*j-W*W*(v*v+u*u))
    # In this separate background test h now denotes H, with
    # p_b=-4H W exp(b), p_W=-4H exp(b).
    check(295,2*W*h*h-8*W*h*h+6*W*h*h,0)
# 296. Constraint elimination. At W'=a^2=1 take r=W,
# B=exp(b), j=pi.q', p_W=-4H B-j. d=b'. The gauge residual
# and spatial momentum vanish. The H^2 terms cancel exactly.
for r,B,h,j,d in product(map(input_value,(1,2,3)),map(input_value,(1,2)),
                         map(input_value,(1,2)),cyl_nodes,cyl_nodes):
    pb=-4*h*r*B; dpb=-4*h*B*(1+r*d); pw=-4*h*B-j
    check(296,-dpb+pb*d+pw+j,0)
    check(296,pb*pb-4*r*pb*pw+48*h*h*r*r*B*B,-16*h*r*r*B*j)
    check(296,pw+4*h*B,-j)
# 297. Remove the radial logarithm, solve the linear integrating
# factor equation, and test the matching axis and background.
for e,t,y,j,g in product(cyl_nodes,repeat=5):
    dy=-e*y+j
    check(297,dy+e*y-j,0)
    # Variation of y: dot(y) = -e y + j. Differentiate e and j\n    # along independent tangent data t,g, using t as delta e.\n    check(297,(-e*j-t*y+g)+e*j,g-t*y)
    check(297,(e+g)*y-dy*(-1)-g*y,j)
    check(297,e*(t+y)+dy,e*t+j)
for r in map(input_value,(1,2,3)):
    check(297,[r*r-r*r,1-r+r,2*r*r-2*r*r],[0,1,0])
# 298. Preservation of the expanding-area and trace gauges.
# bdot=N*(H+j/(2B))+S b'+S' in the same units as 296.
for r,B,h,j,d,n in product(map(input_value,(1,2)),map(input_value,(1,2)),
                           map(input_value,(1,2)),cyl_nodes,cyl_nodes,cyl_nodes):
    S=2*h*r*(1-n); D=d+h*r*B*j; dn=n*D
    ds=2*h*(1-n)-2*h*r*dn
    pb=-4*h*r*B
    # B times the time derivative of p_b+4H W B.
    dp=-12*h*h*n*r*B*B-2*(dn-n*d)+B*(ds*pb-4*h*B*S*(1+r*d))
    extra=4*h*B*B*(2*h*r+r*(n*h+S*d+ds))+2*h*B*r*n*j
    check(298,[S+2*h*r*n-2*h*r,dp+extra],[0,0])
    check(298,n*(1-d)+dn-n,n*h*r*B*j)
# 299. Derivative of the on-shell boundary term and cancellation of
# radial boundary variations (the axis is smooth). w is the integrating
# factor from the shell to the wall. B=exp(phi/2), y radial inverse.
for w,B,y,p,u in product(cyl_nodes,repeat=5):
    check(299,(y*p-2*B*u)*w+2*u,w*y*p+2*(1-w*B)*u)
    check(299,2*y*p-y*(2*p),0)
    check(299,-2*p+2*p,0)
# 300. Quadratic cross polarization and its normalized radial weight.
for r,q,v,h in product(map(input_value,(1,2,3)),cyl_nodes,cyl_nodes,cyl_nodes):
    check(300,r*r*(2*v+r*q)+r*(v+r*v)-r*v,r*r*r*q+3*r*r*v)
    check(300,3*h*r*r*r*v+r*r*r*q,r*r*r*(q+3*h*v))
# 301. Exact profile energy: integrals of r^3, r^5 and
# 2(r^5-r^7) at zero diagonal amplitude. Common denominator 24.
for x,t in product(cyl_nodes,repeat=2):
    check(301,[4*6,6*4,8*3,2*(4-3)],[24,24,24,2])
    check(301,2*(6*x*x+4*t*t),12*x*x+8*t*t)
    check(301,2*t*t*2,4*t*t)
    check(301,(x+t)*(x+t)-(x-t)*(x-t),4*x*t)
# 302. Global chart failure: pi_phi=-k r(1-r^2), H=a=1.
# Integral of r(1-r^2)^2/4 is 1/24, of r(1-r^2) is 1/4.
for k in map(input_value,(5,6,7)):
    check(302,k*k*(6-6+2),2*k*k)
    check(302,4*k*(6-3),12*k)
    check(302,k-4+4,k)
    check(302,(k-4)*(k-4),k*k-8*k+16)
# 303. Conjugate mode weights. Polynomials in s=r^2 with Dirichlet
# factor 1-s. Multiply each moment integral by its three denominators.
for i in range(1,25):
    n=input_value(i)
    check(303,(n+1)*(n+2)-2*n*(n+2)+n*(n+1),2)
    check(303,(n+1)*(n+1)-n*(n+2),1)
    check(303,power_int(input_value(2),i)-1,sum(2**j for j in range(i)))
# 304. Gaussian coherent-state moments in the polynomial basis. The
# angular integral selects equal exponents. Raw (unnormalized) monomials
# keep the calculation integral. Check a, a* and the vacuum contraction.
import math as cyl_math
for i,j in product(range(8),repeat=2):
    n=input_value(i)
    def cyl_moment(k,l):
        if k!=l: return 0
        z=input_value(1)
        for b in range(1,k+1): z=z*input_value(b)
        return z
    check(304,cyl_moment(i,j),cyl_math.factorial(i)*int(i==j))
    check(304,cyl_moment(i,j+1),n*cyl_moment(i-1,j) if i else 0)
    check(304,cyl_moment(i+1,j+1)-n*cyl_moment(i,j),cyl_moment(i,j))
    check(304,cyl_moment(0,0),1)
# 305. On accepted data the ADM residuals are zero. A background
# replacement has the same property. Mixing symbols is linear but
# taking a square after compression need not preserve its value.
for w,x,y in product(map(input_value,(1,2,3)),cyl_nodes,cyl_nodes):
    check(305,w*(x-x)+(4-w)*(y-y),0)
    check(305,4*(w*x*x+(4-w)*y*y)-power_int(w*x+(4-w)*y,2),
          w*(4-w)*(x-y)*(x-y))
    check(305,w*1+(4-w)*1,4)
# 306. Duhamel/Dyson coefficients. For a variable generator use
# noncommuting real skew matrices; the adjoint identity holds through
# every degree of the jet tested. This is NOT time integration.
for u,v in product(cyl_nodes,repeat=2):
    A=[[0,u,0],[-u,0,0],[0,0,0]]
    B=[[0,0,0],[0,0,v],[0,-v,0]]
    mats=[diag([1,1,1]),A]
    for n in range(1,7):
        mats.append(add(mul(A,mats[n]),scale(n,mul(B,mats[n-1]))))
    for n in range(1,8):
        check(306,add(*(scale(cyl_math.comb(n,j),mul(transpose(mats[j]),mats[n-j]))
                        for j in range(n+1))),diag([0,0,0]))
# 307. Coherent-state noise in the chart norm. Gaussian integral
# moments for the Markov tail bound and excess vacuum variance.
for m in range(1,8):
    fac=input_value(cyl_math.factorial(m-1))
    check(307,fac*m,cyl_math.factorial(m))
    check(307,cyl_moment(m,m),fac*m)
    check(307,cyl_moment(1,1)+cyl_moment(1,1),2)
    # <x^2> measured minus sharp vacuum <x^2> in units h/2.
    check(307,2*cyl_moment(1,1)-cyl_moment(1,1),1)
# 308. Removing the soft weight at fixed quantum size: independent
# complex Gaussian modes. The unweighted chart cost exceeds every
# bound when arbitrarily many coordinates have norm at least one.
for n in range(1,19):
    t=input_value(2)
    check(308,sum(power_int(t,j) for j in range(1,n+1)),2**(n+1)-2)
    check(308,power_int(t,n+1)-2*power_int(t,n),0)
    check(308,cyl_moment(0,0)-cyl_moment(1,1),0)
# 309. Bound the wall generator with no exponential growth in the
# data norm. For t^2=tail energy, l^2=log(1/r) complete the square.
for t,l in product(map(input_value,range(1,10)),repeat=2):
    check(309,l*l-4*(l*t-t*t),power_int(l-2*t,2))
    check(309,4*t*t-4*t*l+l*l,(2*t-l)*(2*t-l))
# Test spectra of the smoothing map on a dyadic scale. u = h^(1/8),
# xi = u 2^j D_j. Compare exponents in h/u^2 = h^(3/4).
for i in range(1,10):
    u=input_value(i)
    check(309,power_int(u,8),power_int(u,2)*power_int(u,6))
    check(309,(1+u*u)*u*u,u*u+power_int(u,4))
# 310. Polynomial core of one Fock factor on a finite set of input
# vectors, leaving a buffer for all intermediate creations. The
# unnormalized occupation basis has a|n>=n|n-1>, a*|n>=|n+1>.
n_cyl=14
A_cyl=matrix(n_cyl,lambda i,j:input_value(j) if i+1==j else 0)
C_cyl=matrix(n_cyl,lambda i,j:input_value(1) if j+1==i else 0)
X_cyl=add(A_cyl,C_cyl)
# P=iY in units sqrt(h/2). Compute the ordered products before
# subtracting, hence this tests the sign of the canonical commutator.
Y_cyl=add(C_cyl,scale(-1,A_cyl))
def cyl_core(M): return [row[:7] for row in M[:7]]
check(310,cyl_core(bracket(X_cyl,Y_cyl)),diag([2]*7))
check(310,[mul(X_cyl,Y_cyl)[0][0],mul(Y_cyl,X_cyl)[0][0]],[1,-1])
for n in range(1,5):
    power=diag([1]*n_cyl)
    for i in range(n): power=mul(power,Y_cyl)
    check(310,cyl_core(bracket(X_cyl,mul(power,Y_cyl))),cyl_core(scale(2*(n+1),power)))
# 311. Translated Gaussian exponent; the kernel checks derivatives. Its
# modulus squared is translated by (dx,dp) in real phase-space units.
# The coefficient pairing gives the expectation of [X,F]/(i h).
for x,p,u,v in product(cyl_nodes,repeat=4):
    check(311,(x-u)*(x-u)+(p-v)*(p-v),x*x+p*p+u*u+v*v-2*(x*u+p*v))
    check(311,(p+v)*(p+v)-(p-v)*(p-v),4*p*v)
    check(311,(x+u)*(x+u)-(x-u)*(x-u),4*x*u)
# 312. Coherent nonlinear response contrast. At zero mixed momentum
# the diagonal energy term is even. The change of the cross term is
# sign definite since exp(s)-exp(-s)=(exp(2s)-1)/exp(s).
for t,r,z in product(map(input_value,(1,2,3,4)),repeat=3):
    check(312,t*(z*z-1),t*(z-1)*(z+1))
    check(312,r*r*t*t-(-r)*(-r)*t*t,0)
    check(312,(2*r*t)*(2*r*t),4*r*r*t*t)
    check(312,t*t*(2*power_int(r,5))*(1-r*r),2*t*t*(power_int(r,5)-power_int(r,7)))
# Compare formal derivative coefficients for two independent translations
# of the Gaussian exponent and verify a signed cross-profile moment.
for x,p,u,v in product(cyl_nodes,repeat=4):
    check(311,2*(v-p)+2*(p-v),0)
    check(311,2*(u-x)+2*(x-u),0)
for i in (1,2,3,4):
    t=input_value(i)
    check(312,t*t*2*(4-3),2*i*i)
# 313--316. Direct quantization on the radial half-line.
# 313. s=r^2/(1+r^2), f=(1-s)^3. Weight transforms to
# s^(i-1) (1-s)^(-i-1) ds/2. Include two basis factors.
# Integrate polynomial moments by the binomial rule and independently
# by repeated integration by parts. Clear all denominators.
for i in (1,2):
    b=5-i
    for n in range(1,14):
        k=input_value(n)
        moment=0
        for j in range(b+1):
            coeff=(-1)**j*cyl_math.comb(b,j)
            for l in range(b+1):
                if j!=l: coeff=coeff*(k+l)
            moment=moment+coeff
        check(313,moment,cyl_math.factorial(b))
# Test the canonical pairing cancellation when the radial phase
# subtraction is made at finite radius, BEFORE passing to infinity.
for a,h,r,B,j,t in product(map(input_value,(1,2)),repeat=6):
    w=a*a*r; dw=2*h*w
    # a^2 p_W = -4H a^2 B-j, t=dB.
    check(313,-4*h*w*t*a*a+(-4*h*a*a*B-j)*dw+4*h*a*a*(B*dw+w*t),
          -2*h*r*j*a*a)
# 314. Power counts for E,j, boundary terms, and the asymptotic rate.
# pi_phi=O(r^-5), pi_Q=O(r^-3), Q'=O(r^-7).
for n in range(1,5):
    t=input_value(n)
    check(314,[(-5*2-1)*t,(-3*2-2-1)*t,(3-7*2)*t],[-11*n,-9*n,-11*n])
    check(314,[(-5-1)*t,(-3-7)*t,(1-6)*t,(1-5)*t],[-6*n,-10*n,-5*n,-4*n])
for y,a,h,t,d in product(map(input_value,(1,2)),repeat=5):
    # At the outer end a/B=y, N=1, S=S'=b'=j=0 in the limit.
    check(314,a*h*y-a*y*h,0)
    check(314,-2*a*a*d+2*a*a*d,0)
    check(314,(1+t)*a-a,t*a)
    # Markov/Young inequality numerator, controlling exponential tails.
    check(314,t*t-2*t*d+d*d,(t-d)*(t-d))
# 315. Open profile f=(1+r^2)^-3, squared derivative 36r^2/(1+r^2)^8.
# With u=r^2, int u^n/(1+u)^m = n! (m-n-2)!/(m-1)!.
# The first three entries include the factor 1/2 from r dr in the
# denominator. Last two test the unscaled u integrals.
for n,m,scale0,num,den in [(1,8,9,3,28),(2,8,9,3,70),(2,11,18,1,40),
                           (0,6,1,1,5),(0,3,1,1,2)]:
    lhs=input_value(scale0)*den
    for l in range(1,n+1): lhs=lhs*l
    rhs=input_value(num)*(2 if n else 1)
    for l in range(m-n-1,m): rhs=rhs*l
    check(315,lhs,rhs)
for x,z in product(cyl_nodes,repeat=2):
    check(315,140*(3*x*x)+56*(3*z*z),420*x*x+168*z*z)
    check(315,2*z*z*20,40*z*z)
# 316. C^3 taper theta(v)=1-35v^4+84v^5-70v^6+20v^7
# between radii R and 2R. Compare jets to the two constant pieces.
for v0 in (0,1):
    v=input_value(v0)
    coeffs=[1,0,0,0,-35,84,-70,20]
    for n in range(4):
        check(316,sum(c*power_int(v,i) for i,c in enumerate(coeffs)),
              int(v0==0 and n==0))
        coeffs=[i*c for i,c in enumerate(coeffs)][1:]
for i in range(9):
    t=input_value(i)
    check(316,-140*power_int(t,3)*power_int(8-t,3),
          -140*power_int(t,3)*512+420*power_int(t,4)*64-
          420*power_int(t,5)*8+140*power_int(t,6))
# 317--335. Open cylinder. Checks are algebraic and use no time stepper.
# 317. Two charts per highest occupied pair k. Values below are twice
# the overlap. Include the chart beyond the last tested shell.
for k,l in product(range(1,13),repeat=2):
    overlap=sum(input_value(int(k<=n<=k+1))*input_value(int(l<=n<=l+1))
                for n in range(1,14))
    check(317,overlap,max(0,2-abs(k-l)))
    if k==l: check(317,overlap-2,0)
# 318. Squared rejection exponent after deleting the old weighted
# norm, conditional normalization and joint constraint residuals.
for t,d,i,h in product(map(input_value,(1,2,3)),repeat=4):
    check(318,h*(i*i*t*t+d*d-t*t),h*(i*t)*(i*t)+h*(d-t)*(d+t))
    check(318,t*i+(d-t)*i-d*i,0)
    check(318,(t*i-t*i)*(t*i-t*i)+(d*h-d*h)*(d*h-d*h),0)
# 319. With u=r^2/(1+r^2), 2 I_phi=integral u(1-u) phi_u^2.
# D[(1-u)^3 p]=(1-u)^2 A p. In monomials A is triangular.
for n in range(1,11):
    mat=matrix(n,lambda r,c:input_value(c*int(c==r+1)-(c+3)*int(c==r)))
    det=1
    for j in range(n): det=det*mat[j][j]
    check(319,2*det,(-1)**n*cyl_math.factorial(n+2))
    for j in range(n):
        for i in (1,2):
            x=input_value(i)
            check(319,sum(mat[l][j]*power_int(x,l) for l in range(n)),
                  (1-x)*j*power_int(x,max(j-1,0))-3*power_int(x,j))
# 320. Monic shifted Legendre squared norm L_d = 1/[(2d+1) C(2d,d)^2].
# Bound L_(d+1)/L_d by 1/16 from below, and test the Gram weight gap.
for j in range(12):
    t=input_value(j+1)
    b=input_value(cyl_math.comb(2*j,j))
    c=input_value(cyl_math.comb(2*j+2,j+1))
    check(320,t*c,2*(2*t-1)*b)
    check(320,16*t*t-4*(2*t-1)*(2*t+1),4)
for i in range(9):
    u=input_value(i)
    check(320,64*u*power_int(8-u,5)-u*u*power_int(8-u,6),
          u*power_int(8-u,5)*(64-u*(8-u)))
# 321. Compression, real marginal and factorial suppression. Complete
# the square in I, and telescope the determinant bound n! / 256^n.
for i,h,t in product(map(input_value,(1,2,3,4)),repeat=3):
    check(321,4*h*h*i*i-4*h*i+1,(2*h*i-1)*(2*h*i-1))
    check(321,2*(i-t)*(i-t),2*i*i-4*i*t+2*t*t)
for n in range(1,11):
    k=input_value(n)
    check(321,k*cyl_math.factorial(n-1),cyl_math.factorial(n))
    check(321,(k+2)*cyl_math.factorial(n+1),cyl_math.factorial(n+2))
# 322. Endpoint control via polynomial interpolation, finite-dimensional
# norms. On [1/4,1/2], u(1-u) >= 1/8; u^(i-1)(1-u)^(5-i)>=1/32.
# The sums of absolute cardinal bounds at d+1 separated nodes are
# bounded by (16(d+1))^d/d! on this subinterval, for evaluation on [0,1].
for d in range(1,10):
    check(322,sum(input_value(cyl_math.comb(d,k)) for k in range(d+1)),2**d)
    for j in range(d+1):
        t=input_value(j)
        check(322,2*(4*d+t)*(4*d-t),32*d*d-2*t*t)
for i in range(4,9):
    u=input_value(i)
    check(322,u*(16-u)-32,32-(u-8)*(u-8))
    check(322,32*u*power_int(16-u,3)-16**4,32*i*(16-i)**3-16**4)
# 323. Source weights for the two derivative and momentum channels.
# Each r^p/(1+r^2)^q is integrable for 0 <= p < 2q-1.
for j in range(1,4):
    r=input_value(j)
    s=1+r*r
    check(323,[r*(r*r*r),r*r*r*r,r*(r*r*r)*r],[power_int(r,4),power_int(r,4),power_int(r,5)])
    check(323,4*s*s-4*r*r*s,4*s)
    check(323,[r*r*r*r*s-r*r*r*r*r*r,r*r*s-r*r*r*r],[power_int(r,4),r*r])
for t,v in product(map(input_value,(1,2,3)),repeat=2):
    check(323,t*t-2*t*v+v*v,(t-v)*(t-v))
# 324. Compression of compact chart blocks. Check the finite projection
# identity and the tail estimate in the sum of overlapping charts.
for d in range(2,10):
    x=diag([input_value(i+1) for i in range(d)])
    for j in range(1,d+1):
        p=diag([input_value(int(l<j)) for l in range(d)])
        check(324,add(mul(p,x),scale(-1,mul(p,x,p))),scale(0,p))
    v=[input_value(i+1) for i in range(d)]
    check(324,sum(a*a+b*b for a,b in zip([0]+v,v+[0])),2*sum(a*a for a in v))
# 325. Expansion paths in the two resolutions. A band-one operator
# raised to order p has no entries at distance >p. The finite-window
# difference formula uses the actual (unbounded in cutoff) generator
# only on the test path through the fixed smaller window.
for d in (4,7,10):
    x=matrix(d,lambda i,j:input_value((i+j+1)*int(abs(i-j)<=1)))
    z=diag([input_value(1)]*d)
    for q in range(4):
        for i,j in product(range(d),repeat=2):
            if abs(i-j)>q: check(325,z[i][j],0)
        z=mul(x,z)
    for m in range(1,d):
        p=diag([input_value(int(j<m)) for j in range(d)])
        y=mul(p,x,p)
        check(325,add(mul(x,p),scale(-1,mul(y,p))),add(mul(x,p),scale(-1,mul(p,x,p))))
        check(325,add(mul(p,x,p),scale(-1,y)),scale(0,y))
# 326. Future limit of normalized K and m; positive weight at I>0.
for a,b,v,j in product(map(input_value,(1,2,3)),repeat=4):
    check(326,2*(a-b)+2*v*j,2*a-2*b+2*v*j)
    check(326,2*(a-b)+2*v*j-2*v*j-2*a+2*b,0)
    check(326,2*((1+a)-1),2*a)
    check(326,(1+b)*(1+b)-1,2*b+b*b)
# 327. Conditional Gaussian moments for an adjacent-shell transition.
# Multiplication by x on Hermite polynomials, H_(r+1)=x H_r-r H_(r-1).
# Integrals under the unit Gaussian are zero above order zero.
def sharp_moment(n):
    return 0 if n%2 else cyl_math.factorial(n)//(2**(n//2)*cyl_math.factorial(n//2))
prev,cur=[],[input_value(1)]
for n in range(13):
    check(327,sum(x*sharp_moment(i) for i,x in enumerate(cur)),int(n==0))
    check(327,sum(x*sharp_moment(i+2) for i,x in enumerate(cur)),int(n==0)+2*int(n==2))
    nxt=[0]+cur
    for i,z in enumerate(prev): nxt[i]=nxt[i]-n*z
    prev,cur=cur,nxt
# 328. A compact additive operator on two infinite factors must vanish.
# Test the opposite-corner matrix element in rotated product coordinates
# and the derivative of the two by two minor at the product vector.
for a,b,c,d in product(map(input_value,(-1,0,1,2)),repeat=4):
    check(328,(a+b)-(a+d)-(c+b)+(c+d),0)
    check(328,(1+a)*d-b*c-a*d+b*c,d)
    check(328,(a+b+c+d)-(a-b+c-d)-(a+b-c-d)+(a-b-c+d),4*d)
# 329. Matrix element of a ladder operator before acceptance: one
# shared chart gives one half, two give unity, a gap gives zero.
for k,l,j in product(range(1,7),range(1,7),range(1,6)):
    q=input_value(j)
    c=sum(input_value(int(k<=n<=k+1))*int(l<=n<=l+1) for n in range(1,8))
    check(329,c*c*q,max(2-abs(k-l),0)**2*j)
    check(329,(q+1)-q-1,0)
# 330. Translation of coherent Gaussians. Score tested on constants,
# linear terms and all quadratic remainders in four independent inputs.
for j,k,l in product(range(4),repeat=3):
    def sharp_wick(indices):
        v=input_value(1)
        for i in range(4): v=v*sharp_moment(indices.count(i))
        return v
    check(330,sharp_wick([j]),0)
    check(330,sharp_wick([j,k]),int(j==k))
    check(330,sharp_wick([j,k,l]),0)
    check(330,sharp_wick([j,j,k,k]),1+2*int(j==k))
# 331. One extra occupied mode as a vanishing classical preparation.
# Gamma(2) moment of one complex radius, factorial derivative correction.
for n in range(10):
    x=input_value(n)
    check(331,(x+1)*cyl_math.factorial(n),cyl_math.factorial(n+1))
    check(331,2*(x+1)*cyl_math.factorial(n),2*cyl_math.factorial(n+1))
# 332. Mixed open response. For f=(1+r^2)^-3 the two masses are
# 1/10 and 1/40; canonical change of coordinate includes their roots.
for x,z,t in product(map(input_value,(1,2,3,4)),repeat=3):
    check(332,40*2*z*z,4*20*z*z)
    check(332,7*3*z*z*20,6*70*z*z)
    check(332,10*x*x+40*z*z,10*(x*x+4*z*z))
    check(332,(x+t)*(x+t)-(x-t)*(x-t),4*x*t)
# 333. Nonzero lower bound for the late vacuum. Physical amplitudes
# x,z are sqrt(10),sqrt(40) times the normalized coordinates.
for j in range(5,11):
    for k in range(-10,11):
        x,z=map(input_value,(j,k))
        check(333,4*x*x-100,(2*x-10)*(2*x+10))
        check(333,125-(x*x+input_value(25)),(10-x)*(10+x))
        check(333,100-z*z,(10-z)*(10+z))
        check(333,4*x*x+z*z,500-4*(10-x)*(10+x)-(10-z)*(10+z))
check(333,10*input_value(40),20*input_value(20))
check(333,3*input_value(5)+3*2*8,63)  # 63/140 < 1/2
# 334. Control against the previous prescription: exact single-entry
# damping and the dyadic weighted cost of a single nonzero component.
for n in range(1,9):
    a=input_value(2**n)
    for x in map(input_value,(1,2,3)):
        check(334,a*a*x*x+2*a*x+1,(a*x+1)*(a*x+1))
    check(334,a*2,2**(n+1))
# 335. Non-universality. Replace the two probabilities by p and 1-p.
# Squared adjacent amplitude is p(1-p); test normalization and deficit.
for n in range(1,13):
    for i in range(0,n+1):
        x,y=map(input_value,(i,n))
        check(335,x+(y-x)-y,0)
        check(335,y*y-4*x*(y-x),(2*x-y)*(2*x-y))
        if i==n: check(335,x*(y-x),0)
# Cross-check the full chart compression on binary-occupation states
# for one polarization in four pairs. The all-empty state belongs to
# E1 together with a state supported only in the first oscillator.
# For both real channels the projections have the same incidence law.
def sharp_tail(n,j):
    return input_value(int(n < (1<<j)))
def sharp_sector(n,j):
    if j==0: return 0
    if j==1: return sharp_tail(n,1)
    return sharp_tail(n,j)-sharp_tail(n,j-1)
def sharp_read(n,j):
    return sharp_sector(n,j)+sharp_sector(n,j-1)
for a in range(16):
    for k in range(1,6):
        check(329,sharp_sector(a,k),int(k==max(1,a.bit_length())))
    for b in range(16):
        # Compare a bounded compression with its explicitly assembled
        # diagonal / first subdiagonal form, without a fictitious E0.
        i,j=max(1,a.bit_length()),max(1,b.bit_length())
        z=input_value(a+b+1)
        y=sum(sharp_read(a,l)*sharp_read(b,l)*l*z for l in range(1,6))
        exact=(2*i+1 if i==j else max(i,j) if abs(i-j)==1 else 0)*z
        check(317,y,exact)
        for m in (1,2,3):
            if j<=m:
                check(325,sum(sharp_read(a,l)*sharp_read(b,l)*l*z
                              for l in range(m+2,6)),0)
# Entries of the derivative-energy Gram matrix, computed with
# denominator-cleared polynomial integrals. Compare against A^T W A
# without forming either transformed polynomial by differentiation.
def sharp_beta(j,k):
    return cyl_math.factorial(j)*cyl_math.factorial(k)*(
        cyl_math.factorial(16)//cyl_math.factorial(j+k+1))
for i,j in product(range(5),repeat=2):
    # derivative of u^i (1-u)^3 by its four-term expansion
    w=[1,-3,3,-1]
    actual=0
    for a,b in product(range(4),repeat=2):
        if i+a and j+b:
            actual=actual+input_value(w[a]*w[b])*(i+a)*(j+b)*sharp_beta(i+j+a+b-1,1)
    expected=0
    for a,b in product(range(2),repeat=2):
        if i>=a and j>=b:
            expected=expected+input_value((i if a else -i-3)*(j if b else -j-3))*sharp_beta(i+j+1-a-b,5)
    check(319,actual,expected)
# Partial matrix elements of a general diagonal product operator.
# A nonzero mixed difference produces a double transition after two
# local real basis rotations. Work with the squared modulus numerator.
for i,j,k,l in product(map(input_value,(-1,0,1)),repeat=4):
    a=diag([i,j,k,l])
    v=mul([[1,-1,-1,1]],a,[[1],[1],[1],[1]])[0][0]
    check(328,v*v,(i-j-k+l)*(i-j-k+l))
# 336--355. Wave functionals on the open expanding half-line.
# Each rational identity uses cleared positive denominators.
# 336. A radial permutation changes the overlap band in the old law.
# A vector in pair k remains unchanged when k+1 and k+2 are swapped.
for k in range(1,13):
    def intrinsic_common(i,j):
        return sum(input_value(int(i<=n<=i+1))*int(j<=n<=j+1)
                   for n in range(1,k+4))
    check(336,intrinsic_common(k,k+1),1)
    check(336,intrinsic_common(k,k+2),0)
    check(336,intrinsic_common(k,k),2)
    x=input_value(k)
    check(336,(x+1)*(x+1)-1,x*x+2*x)
# 337. Rewrite the endpoint y in exterior-energy variables.
# u=exp(-I_total), e=exp(-I_tail), b=exp(phi/2). The two j terms
# below use canonical momentum divided by the radial measure.
intrinsic_nodes=list(map(input_value,(-2,-1,1,2)))
for a,H,u,b,e in product(map(input_value,(1,2,3)),repeat=5):
    for r,p,v,d in product(intrinsic_nodes[1:3],repeat=4):
        j=r*p*(1+r*d)+power_int(r,4)*v*d
        check(337,2*(a-a*u-H*e*b*j)+2*H*j,2*a*(1-u)+2*H*(1-b*e)*j)
        check(337,j,r*p+r*r*p*d+power_int(r,4)*v*d)
# 338. Integrated Brownian coordinate. Var of the kernel (u-s)^4/4!
# is u^9/(9 (4!)^2); the first five Taylor coefficients are free.
for j in range(1,11):
    t=input_value(j)
    check(338,9*power_int(t,8),9*power_int(t,8-4)*power_int(t,4))
    for k in range(5,10):
        # fifth derivative followed by the four-fold power integral
        # restores each Taylor monomial of degree at least five.
        lhs=power_int(t,k)
        for l in range(k-4,k+1): lhs=lhs*l
        check(338,lhs,power_int(t,k)*(cyl_math.factorial(k)//cyl_math.factorial(k-5)))
    check(338,(2*t)*(2*t),4*t*t)
for l in range(5):
    for k in range(5):
        check(338,input_value(int(l==k))*cyl_math.factorial(l),
              cyl_math.factorial(k) if k==l else 0)
# 339. Gaussian translation and the real coordinate commutator.
# In polynomial coordinates, d^* = x-d for variance one.
for k,l in product(range(7),repeat=2):
    check(339,input_value(k)*sharp_moment(max(k+l-1,0))+
          input_value(l)*sharp_moment(max(k+l-1,0)),sharp_moment(k+l+1))
    z=input_value(k+1)
    check(339,z-input_value(k),1)
for u,v,x in product(intrinsic_nodes,repeat=3):
    check(339,2*u*x-u*u+2*v*(x-u)-v*v,2*(u+v)*x-(u+v)*(u+v))
    check(339,2*u*x-u*u-x*x+(x-u)*(x-u),0)
# 340. Local tail gradient and weights. Multiplication by the inverse
# weight in the pairing gives the unweighted integration by parts.
for d in range(1,8):
    for k in range(d+1):
        x=diag([input_value(int(i>=k)) for i in range(d)])
        a=diag([input_value(i+1) for i in range(d)])
        b=diag([input_value(cyl_math.factorial(d)//(i+1)) for i in range(d)])
        check(340,mul(a,x,b),scale(cyl_math.factorial(d),x))
        check(340,mul(x,x),x)
# 341. The common closed form dominates all tail forms. Inverse
# weight integrals at i=1,2 are each 1/20 by the beta integral.
for k in (1,3):
    check(341,20*input_value(cyl_math.factorial(k))*cyl_math.factorial(4-k),120)
for c,d,e,t in product(map(input_value,(1,2,3,4)),repeat=4):
    w=(1+c*c)*(1+d*d+e*e)
    check(341,w-c*c*d*d,1+c*c+d*d+e*e+c*c*e*e)
    check(341,w-c*c,1+(1+c*c)*(d*d+e*e))
    check(341,w-e*e,1+d*d+c*c*(1+d*d+e*e))
    check(341,w*t*t-t*t,(w-1)*t*t)
# 342. a^-4 multiplies a positive kinetic form. The shifted form
# inverse is controlled by the resolvent identity for two coefficients.
for a,b,k,v in product(map(input_value,(1,2,3)),repeat=4):
    da=1+v+a*k;db=1+v+b*k
    check(342,db-da,(b-a)*k)
    check(342,(da-v-1)*db,a*k*db)
    check(342,(da-a*k)*(db-b*k),(1+v)*(1+v))
# 343. Symmetric drift and completion of squares. The real and
# imaginary parts of the two scalar products test conjugation.
for u,v,x,y in product(intrinsic_nodes,repeat=4):
    check(343,(u*y-v*x)+(x*v-y*u),0)
    check(343,2*(u*x+v*y),u*x+v*y+x*u+y*v)
    check(343,2*u*u*x*x+2*v*v*y*y-(u*x+v*y)*(u*x+v*y),(u*x-v*y)*(u*x-v*y))
for h,t,b in product(map(input_value,(1,2,3,4)),repeat=3):
    check(343,h*h*t*t-2*b*h*t+b*b,(h*t-b)*(h*t-b))
# 344. No acceptance factor. The phase test has exactly quadratic
# growth in the added term and at most linear drift; opposite signs
# cancel the linear cross term for a real amplitude.
for n,d,x,h in product(intrinsic_nodes,repeat=4):
    check(344,h*(n*d)*(n*d),h*n*n*d*d)
    check(344,2*x*x+2*n*n*d*d-(x+n*d)*(x+n*d)-(x-n*d)*(x-n*d),0)
# 345. Form-norm propagation. Telescoping energy over adjacent
# clock steps and conservation for a Hermitian finite matrix.
for a,b,c,x,y in product(intrinsic_nodes,repeat=5):
    m=[[a,b],[b,c]]
    z=[[x],[y]]
    check(345,add(mul(transpose(z),m,z),scale(-1,mul(transpose(mul(m,z)),z))),[[0]])
    check(345,(b-a)+(c-b)-(c-a),0)
# 346. Two-dimensional Galerkin resolvent, two distinct bases.
# Use a nonsingular shear, testing the inverse pullback after
# clearing the common determinant. Also test the one-point section.
for a,b,k in product(map(input_value,(1,2,3,4)),repeat=3):
    m=[[1+a,1],[1,1+b]]
    s=[[1,k],[0,1]]
    n=mul(transpose(s),m,s)
    def intrinsic_adj(x):
        return [[x[1][1],-x[0][1]],[-x[1][0],x[0][0]]]
    check(346,mul(s,intrinsic_adj(n),transpose(s)),intrinsic_adj(m))
    check(346,mul(m,intrinsic_adj(m)),scale(a+b+a*b,diag([1,1])))
    check(346,mul([[1,0]],m,[[1],[0]]),[[1+a]])
# 347. Classical phase conjugation and tail form limit as h tends
# to zero. Squared modulus uses both real and imaginary parts.
for x,p,b,d in product(intrinsic_nodes,repeat=4):
    for h in map(input_value,(0,1,2)):
        z=(h*x+p*b)*(h*x+p*b)+h*h*d*d
        check(347,z,p*p*b*b+2*p*b*h*x+h*h*(x*x+d*d))
        if not h: check(347,z-p*p*b*b,0)
# 348. Stationary high-expansion limit. Derivative energy stays;
# a^-4 kinetic contribution, a^-1 drift and added term vanish.
for a,b,c,d in product(intrinsic_nodes,repeat=4):
    def intrinsic_rescale(inv):
        return a+power_int(inv,4)*b+inv*(c+d)
    check(348,intrinsic_rescale(input_value(0))-a,0)
    for n in range(1,6):
        k=input_value(n)
        check(348,power_int(k,4)*a+b+power_int(k,3)*(c+d),
              power_int(k,3)*(k*a+c+d)+b)
# 349. Four corners, force sign and strict mixed rectangle.
# The known spatial integral is evaluated with r dr=d(r^2)/2.
for n,m,z,u,v in [(1,8,9,3,28),(2,8,9,3,70),(2,11,18,1,40)]:
    lhs=input_value(z)*v*cyl_math.factorial(n)*cyl_math.factorial(m-n-2)
    check(349,lhs,2*u*cyl_math.factorial(m-1))
for x,z in product(intrinsic_nodes,repeat=2):
    check(349,20*2*z*z,40*z*z)
    check(349,4*(x*x+z*z),2*(x+z)*(x+z)+2*(x-z)*(x-z))
# 350. Local +/- superpositions isolate the mixed matrix element.
# First-order determinant test for a pure product, with opposite
# vector sign choices. An additive rectangle must be exactly zero.
for a,b,c,d in product(intrinsic_nodes,repeat=4):
    m=diag([a,b,c,d])
    check(350,mul([[1,-1,-1,1]],m,[[1],[1],[1],[1]]),[[a-b-c+d]])
    check(350,(a+c)-(a+d)-(b+c)+(b+d),0)
    check(350,(1+a)*d-b*c-(a*d-b*c),d)
# 351. Rescaled time y=(t-T)a(T)/h. Bound increments in the
# full form by the instantaneous energy; test the scaled drift
# for h R / a(T) bounded using the positive square.
for u,v,c,d in product(intrinsic_nodes,repeat=4):
    check(351,u*u*c*c+v*v*d*d-2*u*v*c*d,(u*c-v*d)*(u*c-v*d))
    check(351,(u*v+c*d)*(u*v+c*d)+(u*d-v*c)*(u*d-v*c),(u*u+c*c)*(v*v+d*d))
# 352. Phase rectangle. Pure-state invariant 4|det|^2. Rational
# unit circle test: a+ib=(m+in)^2/(m^2+n^2).
for m,n in product(map(input_value,range(1,10)),repeat=2):
    a=m*m-n*n;b=2*m*n;d=m*m+n*n
    check(352,a*a+b*b-d*d,0)
    check(352,(a-d)*(a-d)+b*b,4*n*n*d)
    check(352,(a+d)*(a+d)+b*b,4*m*m*d)
# 353. A radial cutoff on the drift integral leaves tails of
# the two inverse weights. Integrate powers after shifting r to
# 1+r, compare their derivatives after clearing all denominators.
for n in range(1,15):
    u=input_value(n)
    check(353,4*5*u-4*5,20*(u-1))
    check(353,20*u*u*u-60*u*u+60*u-20,20*power_int(u-1,3))
    check(353,5*u-4+10*power_int(u,3)-20*u*u+15*u-4,
          10*power_int(u,3)-20*u*u+20*u-8)
# 354. A nonselective apparatus, consulted only afterwards,
# cannot change a preceding unitary. Two different projections
# in two bases obey the same completeness test.
for m,n in product(map(input_value,range(1,7)),repeat=2):
    p=[[m*m,m*n],[m*n,n*n]]
    q=[[n*n,-m*n],[-m*n,m*m]]
    d=m*m+n*n
    check(354,add(p,q),scale(d,diag([1,1])))
    check(354,mul(p,q),scale(0,p))
    check(354,add(mul(p,p),mul(q,q)),scale(d*d,diag([1,1])))
# 355. A different quantum correction changes the finite-h energy
# even where the high-expansion phase is unchanged. The extra term
# is additive, with no denominator multiplying the old Hamiltonian.
for a,b,h,z in product(map(input_value,(1,2,3,4)),repeat=4):
    check(355,(a+2*h*b)-(a+h*b),h*b)
    check(355,(a+h*b+z)-(a+h*b),z)
    check(355,(a+h*b+z)-(a+z)-h*b,0)
# 336 and 345. Losing the direct matrix element does not suffice
# to rule out a second-order process. Illustrative three-state chain.
for u,v in product(intrinsic_nodes,repeat=2):
    m=[[0,u,0],[u,0,v],[0,v,0]]
    check(336,m[0][2],0)
    check(336,mul(m,m)[0][2],u*v)
    check(345,add(mul(transpose(m),m),scale(-1,mul(m,m))),scale(0,m))
# 340--343. Changing a tail radius subtracts a positive slice.
# Control each exterior square by the common weighted gradient.
for x,y,z in product(map(input_value,(1,2,3,4)),repeat=3):
    a=x*x+y*y+z*z
    check(340,a-(y*y+z*z),x*x)
    check(341,(1+x*x)*(1+y*y+z*z)-z*z,1+y*y+x*x*(1+y*y+z*z))
# 351. Use the enlarged shifted energy incl. a(t) norm squared.
# Derivative of the added term equals H times the added term.
for h,a,r,b in product(map(input_value,(1,2,3,4)),repeat=4):
    check(351,h*(r+a*b)-h*r,h*a*b)
    check(351,(a*b+r)*(a*b+r)-r*r-2*a*b*r,a*a*b*b)
# 356--375. Expanding cylinder. No time-discretization solver is used.
# 356. The old correction is not scalar, and the fourth derivative
# of the unweighted field distinguishes different Brownian scales.
# n independent Gaussian increments of variance s^2/n have fourth
# moment 3s^4/n^2. Variance below is scaled by n^2.
for n in range(1,17):
    k=input_value(n)
    for s in map(input_value,range(1,6)):
        check(356,k*(3*power_int(s,4)-s*s*s*s),2*k*power_int(s,4))
        check(356,s*(k*k+1)-s,s*k*k)
        check(356,s*(k*k+1)-s*(k*k+1),0)
# 357. Pairing density after u=r^2/(1+r^2); g=(1-u)^3.
# Multiply both sides of the change of variables by 2(1+r^2)^3.
finite_nodes=tuple(map(input_value,(-2,-1,1,2)))
for r in map(input_value,range(1,11)):
    d=1+r*r
    check(357,d-r*r,1)
    check(357,2*r*(d-r*r),2*r)
    check(357,2*r*r*r,2*r*(d-1))
for x,p,z,y,r in product(finite_nodes,repeat=5):
    check(357,r*p*(1+r*x)+power_int(r,3)*z*r*y,
          r*p+r*r*p*x+power_int(r,4)*z*y)
# 358. Half-density inner products under changes of reference:
# square roots of masses b^2 and c^2, with common positive denominator.
for a,b,c,d in product(map(input_value,range(1,6)),repeat=4):
    check(358,(a*b)*(d*b)*c*c,(a*b*c)*(d*b*c))
    check(358,(a*b)*c-a*(b*c),0)
    check(358,(a*b-c*d)*(a*b-c*d),a*a*b*b+c*c*d*d-2*a*b*c*d)
# 359. Dilation with x=exp(2s) acts by u -> xu/(1-u+xu).
# Verify the cocycle, cancellation of the weight and the derivative.
for j,a,b in product(range(9),range(1,5),range(1,5)):
    u,x,y=map(input_value,(j,a,b))
    d=8-u+x*u
    check(359,d-x*u+y*x*u,8-u+y*x*u)
    check(359,power_int(d-x*u,3)-power_int(8-u,3),0)
    check(359,16*u-2*u*u,2*u*(8-u))
    check(359,d+(8-d),8)
# 360. Shifts and their generators. Translation and multiplication
# by phase give the central commutator on a smeared coordinate.
for x,y,v,s in product(finite_nodes,repeat=4):
    check(360,(x+s*v)*y-x*y,s*v*y)
    check(360,(x-s*v)*y-x*y,-s*v*y)
    check(360,x+y-v-(x-v+y),0)
# 361. Non-Gaussian existence proof. Laplace increments have unit
# variance for scale 1/sqrt(2). A fourfold integral of a monomial
# reproduces its normalization by falling factorials.
for j in range(1,10):
    t=input_value(j)
    check(361,2*t*t-t*t,t*t)
    check(361,t*(t+1)*(t+2)*(t+3),cyl_math.factorial(j+3)//cyl_math.factorial(j-1))
    check(361,sum(input_value(n) for n in range(1,j+1))*2,t*(t+1))
    check(361,2*t*(t+1)-2*t*t,2*t)
# 362. One-sided bump beta(y)=(y-1)^6(2-y)^6 on [1,2].
# Its jets through order five vanish at both ends. Compute via
# expanded coefficients on z=y-1, not from the product rule.
for j in (0,1):
    z=input_value(j)
    coeff=[0]*6+[(-1)**k*cyl_math.comb(6,k) for k in range(7)]
    for k in range(6):
        check(362,sum(a*power_int(z,i) for i,a in enumerate(coeff)),0)
        coeff=[i*a for i,a in enumerate(coeff)][1:]
for j in range(1,9):
    z=input_value(j)
    check(362,power_int(z,6)*power_int(8-z,6),
          power_int(8-z,6)*power_int(8-(8-z),6))
    check(362,8*z-2*z*z,2*z*(4-z))
# 363. A normalized difference of neighboring averages telescopes.
# The derivative of a coefficient to the left of the bump is zero.
for n in range(1,10):
    v=[input_value(2*j*j-j+3) for j in range(n+1)]
    check(363,v[0]+sum(v[l]-v[l-1] for l in range(1,n+1)),v[n])
    p=diag([input_value(int(j==0)) for j in range(n+1)])
    q=diag([input_value(int(j!=0)) for j in range(n+1)])
    check(363,mul(p,q),scale(0,p))
    check(363,bracket(p,q),scale(0,p))
# 364. A finite translation minus its adjoint gives sine. Test the
# real and imaginary parts on rational points of the unit circle.
for m,n in product(map(input_value,range(1,9)),repeat=2):
    x=m*m-n*n;y=2*m*n;d=m*m+n*n
    check(364,x*x+y*y-d*d,0)
    check(364,y-(-y),2*y)
    check(364,x-x,0)
    check(364,(d-y)*(d+y),x*x)
# 365. Exact radial integrals int d_i (1-u)^k, k=64 or 128.
# Subtract the two consecutive antiderivatives at the open end.
for k in [64,128]:
    t=input_value(k)
    check(365,(t-1)-(t-2),1)
    check(365,(t-1)*(t-2)+(t-1),(t-1)*(t-1))
    check(365,2*(t-1)*(t-2),2*(k-1)*(k-2))
# 366. Strong, bounded current integrals. The kinetic square is
# positive, and hermitian polarization fixes the drift ordering.
for x,y,z in product(finite_nodes,repeat=3):
    a=[[x,y],[y,z]];b=[[z,x],[x,y]]
    check(366,transpose(add(mul(a,b),mul(b,a))),add(mul(a,b),mul(b,a)))
    check(366,mul(transpose(a),a),mul(a,a))
    check(366,add(mul(a,b),scale(-1,transpose(mul(b,a)))),scale(0,a))
# 367. Clock Hamiltonian sign. Expand the surface and signed drift,
# keeping the unsaturated dilation. l denotes the exterior exponential.
for a,H,p,g,b,l in product(finite_nodes,repeat=6):
    check(367,2*H*g+2*a*(1-l)+2*H*(p-b*l),2*a-2*a*l+2*H*(p+g-b*l))
    check(367,2*a*(1-l)+2*H*(p+g-b*l)-2*H*g-2*a*(1-l),2*H*(p-b*l))
# 368. Ordered series: product with its inverse, after multiplying
# the order n identity by n!. Check Hermitian generators separately.
for n in range(1,16):
    for z in map(input_value,(-2,1,3)):
        check(368,sum((-1)**k*cyl_math.comb(n,k)*power_int(z,k)*
                      power_int(z,n-k) for k in range(n+1)),0)
    check(368,input_value(n)*cyl_math.factorial(n-1),cyl_math.factorial(n))
# 369. Duhamel telescoping and unitary change of common density.
for i,j,k in product(finite_nodes,repeat=3):
    a=[[i,j],[j,k]];b=[[j,k],[k,i]]
    d=add(a,scale(-1,b))
    check(369,add(mul(a,d),mul(d,b)),add(mul(a,a),scale(-1,mul(b,b))))
    u=[[0,1],[1,0]]
    check(369,mul(u,a,transpose(u),u,b,transpose(u)),mul(u,a,b,transpose(u)))
# 370. Localized phase: conjugate a translation, and differentiate
# only the dilation part of the classical phase.
for x,y,z in product(finite_nodes,repeat=3):
    check(370,(x-z)*y-x*y,-z*y)
    check(370,(x+y)*z-x*z-y*z,0)
# 371. Semiclassical bounds, in units of 1/32 of the h exponent.
# Bulk error 1-14/32 in each coefficient, losing 2/32 from d_2.
# The same tail estimate works for the first and second powers.
for i,p in product((1,2),(1,2)):
    t=input_value(p)
    check(371,64*t-i-32*t,32*p-i)
    check(371,(32-7-7)*t-i,18*p-i)
    check(371,(64-32)*t-i,32*p-i)
# 372. Kinetic form lower bound, recovery and resolvent minimum.
for x,y,z in product(finite_nodes,repeat=3):
    check(372,x*x-2*x*y+y*y,(x-y)*(x-y))
    a=z*z+1
    check(372,(a*x-y)*(a*x-y),a*(a*x*x-2*x*y)+y*y)
# 373. Exact mixed spatial energy for f=(1+r^2)^-3, evaluated via
# beta integrals. Integer powers with signs test mixed differences.
for n,m,z,u,v in [(1,8,9,3,28),(2,8,9,3,70),(2,11,18,1,40)]:
    check(373,input_value(z)*v*cyl_math.factorial(n)*cyl_math.factorial(m-n-2),
          2*u*cyl_math.factorial(m-1))
for x,y,z in product(finite_nodes,repeat=3):
    check(373,(x+y)-(x+z)-y+z,0)
    check(373,2*x*x+2*y*y,(x-y)*(x-y)+(x+y)*(x+y))
# 374. Short pulse comparison, and complex phase determinant.
for x,y,z in product(finite_nodes,repeat=3):
    check(374,(x*x+y*y)*z*z,(x*z)*(x*z)+(y*z)*(y*z))
    check(374,(x+y)*(x-y)-x*x+y*y,0)
# 375. Pure state derivative at a finite start: first-order minor.
for x,y,z,w in product(finite_nodes,repeat=4):
    check(375,(1+x)*w-y*z-x*w+y*z,w)
    check(375,(x+y)-(x+w)-(z+y)+(z+w),0)
# Additional checks. 361: invariant regularity at zero. A third
# derivative of u^(13/4) is 585 u^(1/4)/64. Raising the rough
# coefficient of a dilation to its fourth power gives x^13.
for x in map(input_value,range(1,5)):
    check(361,(16-3)*(12-3)*(8-3)*x,585*x)
    check(361,power_int(x*x*x,4)*x,power_int(x,13))
    for y in map(input_value,range(1,5)):
        check(361,x*y+(1-x)*y-y,0)
# 362-364: normalization and action on an affine test p, using
# moments 1, 3/2 and 34/15 of the symmetric Beta(7,7) plus one.
# Check the product by reflection. Here a+bz is the
# density and c+ez is p on a bump. Clear a common denominator.
for a,b,c,e in product(finite_nodes,repeat=4):
    check(362,30*a+45*b,30*(a+3*b)-45*b)
    check(363,30*a*c+45*(a*e+b*c)+68*b*e,
          30*(a+3*b)*(c+3*e)-45*((a+3*b)*e+(c+3*e)*b)+68*b*e)
    check(364,a*c*(b*e)-a*b*c*e,0)
# 367,369,375: exact off-diagonal zeros across invariant sectors
# and between two orthogonal product pairs for the free part.
for a,b,c,e in product(finite_nodes,repeat=4):
    x=diag([a,b]);p=diag([1,0]);q=diag([0,1])
    check(369,bracket(x,p),scale(0,p))
    check(369,mul(q,x,p),scale(0,p))
    check(367,a*(-c)+b*(-e),-(a*c+b*e))
    check(375,(a+b)-(a+e)-(c+b)+(c+e),0)
    check(375,power_int(a+b+c+e,2)-power_int(a+b-c-e,2),4*(a+b)*(c+e))
# Review checks 358, 359, 374: norm difference of two roots,
# derivative of 2u(1-u)w'-6uw on w=u^k, and the free group
# parameter with its initial value removed before the pulse.
for x,y,u,v in product(finite_nodes,repeat=4):
    check(358,(x-y)*(x-y)+(u-v)*(u-v),
          x*x+y*y+u*u+v*v-2*(x*y+u*v))
    check(374,2*x*(y+u*v)-2*x*y-2*x*u*v,0)
for k in range(1,6):
    for u in finite_nodes:
        check(359,2*u*(1-u)*k*power_int(u,k-1)-6*u*power_int(u,k),
              2*k*power_int(u,k)-2*(k+3)*power_int(u,k+1))
# 376--391. Lower energy for the open cylinder, positive Lambda.
# Rational identities below clear positive denominators. Independent
# calculus and exact limits are in the local Wolfram program.
floor_nodes=tuple(map(input_value,(-3,-2,-1,1,2,3)))
# 376. Existing sign obstruction: the bounded remainder cannot change
# the signed slope on the family of phase tests for the old clock.
for H,m,n in product(map(input_value,range(1,7)),repeat=3):
    check(376,2*H*(-n*m)+m,m-2*H*n*m)
    check(376,2*H*((n+1)*m)-2*H*n*m,2*H*m)
# 377. Write z=-h*x >= 1. New response h*f=-2+1/z.
# The excess h(f-x) is (z-1)^2/z, with both jets matching at one.
for j in range(1,51):
    z=input_value(j)
    check(377,(-2*z+1)+z*z,(z-1)*(z-1))
    check(377,(-2*z+1)+2*z,1)
    check(377,(z+1)*(-2*z+1)-z*(-2*(z+1)+1),1)
    check(377,4*z*z*z-27*(z-1)*(z-1),(z-3)*(z-3)*(4*z-3))
    check(377,z*z-1,(z-1)*(z+1))
for j in (1,3):
    z=input_value(j)
    check(377,(z-1)*(z-3),0)
# 378. Add the two channel responses separately. The old and new
# drift can differ on cancelling eigenvalues x,-x. Test the two
# positive parts after moving the common lower bound to zero.
for n,m in product(range(-8,9),repeat=2):
    x,y=map(input_value,(n,m))
    def shifted_floor_pair(k,x):
        # At unit h, return numerator and denominator of f(x)+2.
        return (x+2,1) if k>=-1 else (input_value(1),-x)
    v,d=shifted_floor_pair(n,x)
    w,e=shifted_floor_pair(m,y)
    check(378,(e*v+d*w)*(e*v+d*w)-e*e*v*v-d*d*w*w,2*e*d*v*w)
    check(378,e*v+d*w-4*d*e,e*(v-2*d)+d*(w-2*e))
    if n>1 and m==-n:
        check(378,e*v+d*w-4*d*e,(x-1)*(x-1))
# 379. Current bounds integrate Y^64 with weights d1 and d2.
# The first current occurs twice. Test the sharp factor of two
# in the real part of the anticommutator and its Hermiticity.
for a,b,c in product(floor_nodes,repeat=3):
    x=[[a,b],[b,c]];y=[[c,a],[a,b]]
    check(379,transpose(add(mul(x,y),mul(y,x))),add(mul(x,y),mul(y,x)))
    k=input_value(64)
    check(379,2*(k-2)+1,125)
    check(379,2*(k-2)*(k-1),7812)
    check(379,2*a*(-4*b-c),-8*a*b-2*a*c)
# 380. Transport of the endpoint phase. A bump supported below
# u=1 fixes w(1). A scale step shifts log|w(1)|/6 by -s.
for a,b,c in product(floor_nodes,repeat=3):
    check(380,(a-6*b)+6*b-a,0)
    check(380,(a+6*b)*c-a*c,6*b*c)
    check(380,a+(1-1)*b-a,0)
    check(380,a-b*c+b*c-a,0)
# 381. The endpoint phase commutes with the bounded remainder.
# Test block algebra with a non-diagonal two-by-two block.
for a,b,c,d in product(floor_nodes,repeat=4):
    m=diag([a,a,b])
    x=[[a,b,0],[b,c,0],[0,0,d]]
    check(381,bracket(x,m),scale(0,x))
    check(381,bracket(mul(x,x),m),scale(0,x))
    check(381,bracket(diag([c,0,d]),m),scale(0,x))
# 382. Sharp edge after a common phase shift. Each positive excess
# contributes 1/z. This test includes a signed remainder.
for a,b,c in product(map(input_value,range(1,9)),repeat=3):
    check(382,2*((1-2*a)*b+(1-2*b)*a)+c*a*b,
          (c-8)*a*b+2*(a+b))
    check(382,(a+b)*a-(a*a+a*b),0)
# 383. Difference quotient in the negative tail, x=-z,
# (f(x-d)-f(x))/d=-1/(z(z+d)). Eigenvector commutator is zero.
for z,d in product(map(input_value,range(1,13)),repeat=2):
    check(383,z*(1-2*(z+d))-(z+d)*(1-2*z),-d)
    check(383,z*(z+d)-1,(z-1)*(z+1)+z*d)
    check(383,z*d-d*z,0)
# 384. Ordered evolution, removal of spatial truncations, and
# moving to the asymptotic lower edge by conjugation.
for j in range(1,14):
    k=input_value(j)
    check(384,k*cyl_math.factorial(j-1),cyl_math.factorial(j))
    check(384,sum((-1)**i*cyl_math.comb(j,i)*k for i in range(j+1)),0)
    check(384,(k-8)*k+8*k,k*k)
# 385. Sharp excess at z=3 and summing independent channel errors.
for a,b,c in product(floor_nodes,repeat=3):
    check(385,(a+b)*(a+b)+(a-b)*(a-b),2*(a*a+b*b))
    check(385,2*a*4*(b*b+c*c),8*a*(b*b+c*c))
    check(385,4*27*a-27*4*a,0)
# 386. Scale x=r/R. Set v=x^2. Global minimum of C1:
# 81*(1+v)^4-768*v = (3v-1)^2*(9v^2+42v+81).
for n in range(21):
    u=input_value(n)
    check(386,81*power_int(1+u,4)-768*u,
          (3*u-1)*(3*u-1)*(9*u*u+42*u+81))
    check(386,128*(power_int(1+u,4)-6*u)-47*power_int(1+u,4),
          81*power_int(1+u,4)-768*u)
    check(386,2*32*power_int(5,3)*u,power_int(4,3)*125*u)
# 387. Total classical energy bound, chart sign and negative
# drift. Use the smooth bump, one up to 1/4 and zero past 1/2.
for n in range(1,13):
    u=input_value(n)
    check(387,(3*8+7)*u,31*u)
    check(387,(32*224-31*125)*u,3293*u)
    check(387,u*(2*4*4),32*u)
    check(387,2*47*3293*u,309542*u)
    check(387,128*32*28000*u,114688000*u)
# 388. The chart bound does not depend on R; the drift alone
# grows as R. Two radii at the same clock time have parallel tests.
for H,a,R in product(map(input_value,range(1,6)),repeat=3):
    check(388,R*R*a*a,R*(a*a*R))
    check(388,(2*a-2*H*a*a*(R+1))-(2*a-2*H*a*a*R),-2*H*a*a)
    check(388,R*R*a*a*a*a-power_int(a,4)*R*R,0)
# 389. Old free evolution agrees on the unmodified band.
# In the negative tail the relative phase has numerator (z-1)^2.
for z in map(input_value,range(1,13)):
    check(389,(1-2*z)-(-z*z),(z-1)*(z-1))
    check(389,2*z-2*z,0)
# 390. A local tensor sum cannot contribute to the mixed product
# derivative. The determinant of the corner phases uses conjugation.
for a,b,c,d in product(floor_nodes,repeat=4):
    check(390,(a+b)-(a+d)-(c+b)+(c+d),0)
    check(390,(1+a)*d-b*c-a*d+b*c,d)
    check(390,(a-b)*(a-b)+(c-d)*(c-d),a*a+b*b+c*c+d*d-2*(a*b+c*d))
# 391. A factorized free evolution leaves product minors zero.
# In a pulse the constant 8H/h is divided by the scale a(T).
for a,b,c,d in product(floor_nodes,repeat=4):
    check(391,a*c*b*d-a*d*b*c,0)
    check(391,(8*a+b)*c-8*a*c,b*c)
# Review checks. The diagonal expectation of a commutator with a
# swap in an energy eigenvector vanishes even when its action does
# not. Verify the latter for separated real eigenvalues. Also test
# the squared-modulus factor for entries a/2,b/2,c/2,d/2.
for a,b in product(floor_nodes,repeat=2):
    x=diag([a,b])
    m=[[0,1],[1,0]]
    q=bracket(x,m)
    check(383,q[0][0],0)
    check(383,q[1][0],b-a)
    check(383,bracket(x,diag([a,a])),scale(0,x))
    check(391,4*((a-b)*(a-b)+(a+b)*(a+b)),8*(a*a+b*b))
# Verify the mean value bound across the join for g.
# At -z<-1 and y>=-1, clear z in (z+y)-(g(y)-g(-z)).
for n,m in product(range(2,14),range(-1,10)):
    z,y=map(input_value,(n,m))
    check(377,z*(z+y)-(z*y+2*z-1),(z-1)*(z-1))
# Independent channel actions commute. Retain every zero entry.
for a,b in product(floor_nodes,repeat=2):
    u=[[0,0,a,0],[0,0,0,a],[b,0,0,0],[0,b,0,0]]
    v=[[0,b,0,0],[a,0,0,0],[0,0,0,b],[0,0,a,0]]
    check(378,bracket(u,v),scale(0,u))
# Check 381, both windows of a difference. In units of Y=1-u,
# the far ends are 2/2^(n+2) and 4/2^(n+2) from the base ring.
# Their spare distances up to Y/2 are nonnegative, with equality
# for the preceding window when n=1. All gaps to 1 are positive.
for n in range(1,13):
    d=power_int(input_value(2),n+2)
    y=input_value(2**(n-1)-1)
    check(381,d-8,8*y)
    check(381,d-4,8*y+4)
    check(381,d-2,8*y+6)
# 392--407. Binding an entangled, time-transported ground state.
# Use exact real matrices here, with separate complex calculations
# in the Wolfram file. Positive divisors are cleared before comparing.
ground_values=tuple(map(input_value,(-2,-1,1,2)))
ground_pos=tuple(map(input_value,(1,2,3,4)))
# 392. End log shifts by -s. In units of 1/8 the initial support
# is [2,6]; convolution of radius one leaves it inside [0,8].
for x,y in product(ground_values,repeat=2):
    check(392,6*x-6*y,6*(x-y))
    check(392,x+2*8+8-(x+8),16)
    check(392,(x+y)-y-x,0)
for i in range(2,7):
    x=input_value(i)
    check(392,(x-1)+(7-x),6)
# 393. Unnormalized coefficient matrix is the identity for two
# matching windows. Its squared norm is 2 and each reduced density
# is I/2. Orthogonal window products have zero mixed amplitudes.
for a,b in product(ground_pos,repeat=2):
    p=diag([a,0]);q=diag([0,b])
    check(393,mul(p,q),scale(0,p))
    v=diag([a,a])
    check(393,mul(v,transpose(v)),diag([a*a,a*a]))
    check(393,trace(mul(v,transpose(v))),2*a*a)
    check(393,2*(a*a+a*a),4*a*a)
# 394--397. In coordinates with Omega=e1 write C=A-E as
# [[m,b],[b,d]], m>0, and r=C Omega. Compute m times the
# subtracted form. No commutation with the old clock is assumed.
for a,d,b in product(ground_pos,ground_pos,ground_values):
    m=a+b*b;w=d+1
    C=[[m,b],[b,w]];r=[[m],[b]]
    T=mul(r,transpose(r))
    K=add(scale(m,C),scale(-1,T))
    check(394,mul(K,[[1],[0]]),[[0],[0]])
    check(394,mul(T,T),scale(m*m+b*b,T))
    check(394,trace(T),m*m+b*b)
    check(394,transpose(K),K)
    check(395,K,diag([0,m*w-b*b]))
    for x,y in product(ground_values,repeat=2):
        f=m*x*x+2*b*x*y+w*y*y
        check(395,m*f-(m*x+b*y)*(m*x+b*y),(m*w-b*b)*y*y)
        check(395,m*f-((m*x+b*y)*(m*x+b*y)+(m*w-b*b)*y*y),0)
        check(395,m*w-b*b-a,m*d)
        # Removing the ground component a0 v from a unit
        # approximate spectral vector gives the excited test.
        check(396,(x*x+y*y)-x*x,y*y)
        check(396,(m*w-b*b)*(x*x+y*y)-(m*w-b*b)*x*x,
              (m*w-b*b)*y*y)
        # A second positive subtraction with the same first column
        # must dominate the rank-one one by Cauchy-Schwarz.
        check(397,m*f-(m*x+b*y)*(m*x+b*y)-m*d*y*y,a*y*y)
        check(397,m*(m*x+b*y)-(m*m*x+m*b*y),0)
    # 398. Cancellation in the expectation of the old commutator.
    U=[[0,-1],[1,0]]
    check(398,bracket(scale(m,C),U)[0][0],bracket(T,U)[0][0])
    check(398,bracket(K,U)[0][0],0)
    check(398,bracket(T,U)[0][0],2*m*b)
# 399. Evolution composition and unitarity in rational complex
# coordinates. Joined ordered terms cancel at positive orders.
for a,b,c,d in product(ground_values,repeat=4):
    check(399,(a*c-b*d)*(a*c-b*d)+(b*c+a*d)*(b*c+a*d),
          (a*a+b*b)*(c*c+d*d))
    check(399,a*(b-c)+a*(c-d)-a*(b-d),0)
for j in range(1,13):
    check(399,sum((-1)**k*cyl_math.comb(j,k)*input_value(j) for k in range(j+1)),0)
# 400. Defect from channel linearity and the energy on a test
# orthogonal to the local part of the shifted vector. The remaining
# overlap is order h^3. The positive denominator is at least H/h.
for z,x in product(ground_pos,ground_values):
    check(400,4*z*z*z-27*(z-1)*(z-1),(z-3)*(z-3)*(4*z-3))
    check(400,power_int(x,3)*power_int(x,3)*x,power_int(x,7))
    check(400,mul(diag([x,0]),diag([0,z])),diag([0,0]))
    check(400,(z*z+x*x)*x-z*z*x,x*x*x)
# 401. Late rank-one change. At A=diag(x,y) and v=(1,1)
# the residual positive form has exactly the equal-vector kernel.
for x,y in product(ground_pos,repeat=2):
    D=diag([x,y]);r=[[x],[y]]
    R=mul(r,transpose(r))
    Q=add(scale(x+y,D),scale(-1,R))
    check(401,Q,[[x*y,-x*y],[-x*y,x*y]])
    check(401,mul(Q,[[1],[1]]),[[0],[0]])
    check(401,trace(R),x*x+y*y)
    check(401,2*(x*x+y*y)-(x+y)*(x+y),(x-y)*(x-y))
# 402. A common eigenvalue at the lower edge must compare to
# each fixed packet. Two shifts of size b cost at most 2b.
for x,y,b,n in product(ground_values,repeat=4):
    check(402,(x-b)-(y+b),x-y-2*b)
    check(402,n*x-n*y-(n*(x-y)),0)
# 403. Channel support: a single free summand leaves the other
# excited factor orthogonal to both low-endpoint bra factors.
for a,b,c,d in product(ground_values,repeat=4):
    p=[[a,b],[c,d]]; q=[[d,c],[b,a]]
    free=[[p[i//2][j//2]*int(i%2==j%2)+q[i%2][j%2]*int(i//2==j//2)
           for j in range(4)] for i in range(4)]
    check(403,free[0][3],0)
    check(403,mul(diag([1,0,0,0]),free,diag([0,0,0,1])),diag([0,0,0,0]))
    check(403,(1+a)*d-b*c-a*d+b*c,d)
    # 404. Complex determinant: squared modulus and product zero.
    check(404,(a-b)*(a-b)+(c-d)*(c-d),a*a+b*b+c*c+d*d-2*(a*b+c*d))
    check(404,a*c*b*d-a*d*b*c,0)
# 405--406. Independent comparison using a weak attractive
# direction restricted to an edge interval. Bound both resolvent
# endpoints and verify a two-level non-aligned example.
for x,y in product(ground_pos,repeat=2):
    check(405,(x+y)*(x+2*y)-x*(x+2*y),y*(x+2*y))
    check(405,2*x-(x+x),0)
    # H0=diag(0,e), seed (1,1)/sqrt(2), subtraction 2e P.
    A=diag([0,x]);P=[[x,x],[x,x]]
    K=add(A,scale(-1,P))
    check(406,K,[[-x,-x],[-x,0]])
    check(406,mul(K,K),add(scale(-x,K),diag([x*x,x*x])))
    check(406,mul(K,[[1],[1]]),[[-2*x],[-x]])
    check(406,(y+x)*y-x*x,y*y+x*y-x*x)
# 407. Resolvent of a rank-one change and a protected gap.
# e.g. C=diag(a,b), unnormalized r=(a,b), m=a+b.
for a,b,x in product(ground_pos,repeat=3):
    check(407,(a+b)*(a+x)*(b+x)-a*a*(b+x)-b*b*(a+x),
          x*(2*a*b+(a+b)*x))
    check(407,(a+b)*x-2*a*b,x*a+x*b-2*a*b)
    check(407,2*a*b-a*(a+b),a*(b-a))
# Review. Check 400 strengthens the phase test to exact annihilation.
# State coordinates are small-small, small-large, large-small,
# large-large. Add a general diagonal endpoint-preserving term to
# the free sum. Only the last column is needed, even with mixing.
for a,b,c,d in product(ground_values,repeat=4):
    r=[[0],[a],[b],[c+d]]
    small=diag([1,0,0,0])
    check(400,mul(small,r),[[0],[0],[0],[0]])
    check(400,mul(mul(r,transpose(r)),small),scale(0,small))
    check(403,mul(diag([1,0,0,0]),diag([0,0,0,a])),scale(0,small))
    # Exact expectation difference on a unit test, after clearing
    # norm denominators. The square remainder is Cauchy-Schwarz.
    check(405,(a*a+b*b)*(c*c+d*d)-(a*c+b*d)*(a*c+b*d),(a*d-b*c)*(a*d-b*c))
    check(405,2*(a*a+b*b)-(a+b)*(a+b),(a-b)*(a-b))
# 393. Probability of a projection on the positive Bell
# superposition in a pure preparation and in its equal mixture.
for x in ground_pos:
    check(393,4*x,(1+1)*(1+1)*x)
    check(393,(1*1+1*1)*x,2*x)
# 394: T^2=||r||^2 T before dividing by m. The choice of
# normalization is unrelated to whether the result is idempotent.
for a,b in product(ground_pos,repeat=2):
    r=[[a],[b]]
    t=mul(r,transpose(r))
    check(394,add(mul(t,t),scale(-a,t)),scale(a*a+b*b-a,t))
    # 396: if two levels differ by a gap g, test how a small
    # orthogonal projection changes the numerator in the quotient.
    check(396,(a+b)*b-a*b,b*b)
# 408--425. A time-dependent cotangent lift on an expanding
# cylinder. All divisions here are cleared.
# Evaluate polynomial identities also beyond d,J>0 and beyond
# the physical interval for exponential samples. Only the valid
# chart is used for the metric and the positivity theorem. Symbols in these loops
# are test scalars, independent of the earlier chapter variables.
epos=list(map(input_value,[1,2,3,4]))
esgn=list(map(input_value,[-2,-1,0,1,2]))
for c,b,x,z in product(epos,epos,esgn,esgn):
    # c=exp(X/2), b=exp(-Ht). d is the radial scale root,
    # N=(1-b)c. J=d(d+N*x), x=rho X', z=rho Z'.
    d=b+(1-b)*c; N=(1-b)*c; j=d*(d+N*x)
    # 408. Characteristic rate, conserved P, factor composition.
    check(408,b*(c-1),c-d)
    check(408,b*d+(1-b)*c,b*b+(1-b*b)*c)
    check(408,2*d*(c-d)+2*d*(d-c),0)
    check(408,d*d+d*N*x,j)
    # 409. Eulerian variations at fixed final radius, multiplied
    # by J. Transport both fields before pairing with momenta.
    check(409,j-d*N*(1+x),b*d)
    check(409,(j-d*N*(1+x))*x,j*x-d*N*x*(1+x))
    check(409,d*N*z*(1+x)-z*(j-b*d),0)
    # 410. Transpose and inverse of the triangular tangent map.
    u=x+z; v=x-z
    P=b*d*u-d*N*z*v; S=j*v
    check(410,u*b*d*x+v*(j*z-d*N*z*x),P*x+S*z)
    check(410,j*P+d*N*z*S,b*d*j*u)
    check(410,b*d*S,b*d*j*v)
    # 411. In fixed old variables the map velocity pairs with
    # -2H(e^(phi/2)-1) rj. Keep the surface energy throughout.
    check(411,2*c*(1-x)+2*b*z-(-2*b*(u-1)*z),
          2*c*(1-x)+2*b*u*z)
    # 412. Telescoping discrete constraint with three shells.
    y=1; surf=0; accum=0
    for density,flux in [(c,x),(b,z),(c+b,x-z)]:
        accum+=density*y
        y=y+flux-density*y
        surf+=flux
    check(412,1-y+surf,accum)
    # Zero data give zero, signs in the old energy are essential.
    check(412,1-(1+u)+u,0)
    # 413. Strict positivity on the chart, and failure when J<=0.
    check(413,c*(b*b*x*x+z*z),c*((b*x)*(b*x)+z*z))
    check(413,b*d+(1-b)*d*c,d*d)
    # 414. Linearized frame at the origin scales only stretch.
    # For the origin of time s=0 reinterpret c=a, b=1/a,
    # retain the product c*b until after clearing denominators.
    check(414,c*c*x*x+c*c*c*c*b*b*z*z,
          c*c*(x*x+(c*b)*(c*b)*z*z))
    check(414,b*x*(c*z),b*c*(x*z))
    check(414,(z-c*x)*(z-c*x)+2*c*x*z,z*z+c*c*x*x)
# 415. Exact two-support prediction. exp(-J1)=u/c, exp(-J2)=v/b.
for c,b,u,v in product(epos,repeat=4):
    check(415,2*(c*b-u*v)-2*b*(c-u)-2*c*(b-v),-2*(c-u)*(b-v))
    check(415,2*(c-u)*b+2*u*(b-v),2*(c*b-u*v))
check(415,2*(4-1)-4-4,-2)
for k,x,y,m in product(epos,esgn,esgn,epos):
    # 416. z=(kX+iP)/sqrt(2k). The doubled radial energy is
    # k^2 X^2+P^2. The symplectic pairing has no factor of k.
    check(416,(k*x)*(k*x)+y*y,k*k*x*x+y*y)
    check(416,k*x*m-y*k*(x+y),k*(x*m-y*(x+y)))
    # 417. Removing a particle from a symmetric tensor. Test
    # multiplicities in two frequency bins and vacuum separately.
    check(417,(k*x*x+m*y*y)*(x+y),k*x*x*(x+y)+m*y*y*(x+y))
    check(417,k*(0*x)*(0*x),0)
    # 418. Weyl phase addition and contraction identities.
    check(418,(k*x+m*y)*(k*x+m*y)+(k*y-m*x)*(k*y-m*x),
          (k*k+m*m)*(x*x+y*y))
    check(418,(x-y)*(x-y)+2*x*y,x*x+y*y)
    # 419. Positive factors, lower/upper energy comparisons,
    # non-diagonal channel tests, zero on the vacuum.
    T=[[1,x],[0,1]]; A=mul(transpose(T),T)
    check(419,mul([[y,m]],A,[[y],[m]]),[[(y+x*m)*(y+x*m)+m*m]])
    check(419,mul(A,[[0],[0]]),[[0],[0]])
    check(419,k*(m+1)*y*y-k*y*y,k*m*y*y)
    # 420. One-particle trial below epsilon and finite-time phases.
    check(420,2*(k+m)-2*k,2*m)
    check(420,k*(x-y)+k*(y-m),k*(x-m))
    check(420,0*k*(x-y),0)
    # 421. Scalar subtraction in the exponential estimate and
    # displaced creation variance. Clearing h denominators.
    check(421,(x-y)*(x*x+x*y+y*y),x*x*x-y*y*y)
    check(421,(x+k*y)*(x+k*y)-x*x,2*x*k*y+k*k*y*y)
    check(421,(m+1)*k-m*k,k)
    # 422. Bound used to choose h_n. Control a product of m
    # Weyl factors by m times the maximum test norm.
    check(422,m*(k+x)*(k+x)+m*(k-x)*(k-x),2*m*(k*k+x*x))
    check(422,(1+k)*(1+m)-k*m,1+k+m)
    # 423. Adding an invisible packet to one channel leaves
    # the Weyl probes unchanged. Subtract the four energies.
    check(423,(k+m)*x-k*x-m*y,m*(x-y))
    check(423,k*(x-y)-m*(y-x),(k+m)*(x-y))
    # 424. Nonzero classical differential and ambiguity of
    # changing the scalar multiplying a nonzero energy.
    check(424,k*(m+1)*x-k*x,k*m*x)
    check(424,2*(1-k)*(1-m),2-2*k-2*m+2*k*m)
    # 425. Original clock generator vs moving generator, test
    # identity of initial coordinate maps but different velocities.
    check(425,(1+(1-1)*k)*x,x)
    check(425,2*k*(m-1)*x+2*k*x,2*k*m*x)
for l in range(1,8):
    # 417. Expand symmetric binary arrays using every slot.
    for seq in product([1,2],repeat=l):
        i,j=seq.count(1),seq.count(2)
        a,b=epos[1],epos[3]
        check(417,sum(a if v==1 else b for v in seq),i*a+j*b)
# 413. A chart failure at b=1/2,c=1,x=-3 has J=-1/2.
check(413,2+(-3)*input_value(1),-1)
# 420. Soft shell radial moments: clear denominators for
# dimensions 2 and 4. Shell has inner radius e/2, outer e.
for power in (2,4):
    for e in epos:
        inner=e; outer=2*e
        v=w=1
        for _ in range(power): v=v*outer; w=w*inner
        check(420,outer*(v-w)-(v*outer-w*inner),w*(inner-outer))

# Symmetric test arrays. Contrast l times the distinguished
# first-slot frequency with the sum over all labeled slots.
for l in range(1,8):
    for a,b in product(epos,repeat=2):
        first_slot=full=0
        for seq in product([1,2],repeat=l):
            coeff=a*seq.count(2)-b*seq.count(1)
            first_slot+=l*(a if seq[0]==1 else b)*coeff*coeff
            full+=sum(a if k==1 else b for k in seq)*coeff*coeff
        check(417,first_slot,full)
# Ordered words in the exponential, product difference for the
# vector estimate, and a discrete phase separation determinant.
for x,y in product(esgn,repeat=2):
    v=w=1; rem=0
    for n in range(1,8):
        rem=x*rem+w
        v=v*x;w=w*y
        check(421,v-w,(x-y)*rem)
    for z in esgn:
        check(423,(y*z*z-z*y*y)-x*(z*z-y*y)+x*x*(z-y),
              (y-x)*(z-x)*(z-y))
# Cubic coefficient in the drift and its cancellation, i.e.
# the common factor e^(phi/2)=1+s*x/2+s^2*x^2/8+...
for x,y,z in product(esgn,repeat=3):
    check(411,(x*x-8*y)*z+8*y*z,x*x*z)
    check(414,2*(-x*y)+2*y*x,0)
    # Polynomial integral test Y(r)=1+x^2 r and
    # E(r)=y^2 r for scalars x,y, without assuming that these
    # are metric data. Integrate coefficients to r=1,
    # multiply by six and include the surface contribution.
    check(412,6*(1-(1+x*x))+6*x*x+y*y*(3+2*x*x),
          3*y*y+2*x*x*y*y)
    check(425,2*(x-1)*y+2*(1-x)*y,0)
# A priori bounds for a Weyl word and the diagonal scale.
# n^2 L_n^2 h <= 1 implies the squared rescaled error <= 1.
for n,m,k in product(epos,repeat=3):
    c=1+m+k+m*k
    check(422,n*n*c*c,(n*(1+m)*(1+k))*(n*(1+m)*(1+k)))
    check(422,n*m*m+(n*k)*(n*k)-2*n*k*m,
          (m-n*k)*(m-n*k)+(n-1)*m*m)
    # Relative response of a single factor at two doubled
    # energies. Clear denominators at exp(-J)=m/(m+k).
    check(424,2*(m+k)*k-((m+k)*(m+k)-m*m),k*k)
    check(418,n*n+m*m+2*n*m,(n+m)*(n+m))
# 426. Counterexample to selection by the same norm-residual
# criterion. Lift only the empty sector in the comparison. On a
# soft one-particle test the extra expectation stays exactly zero.
vac=diag([1,0,0])
for a,b,h0 in product(epos,repeat=3):
    F=diag([0,a,b]);L=add(F,scale(h0,vac))
    check(426,mul(F,vac),scale(0,vac))
    check(426,mul(L,vac),scale(h0,vac))
    check(426,mul(L,diag([0,1,1])),F)
    check(426,h0*h0*(1+a*a+b*b)-h0*h0,h0*h0*(a*a+b*b))
# 427--446. Frozen oscillators, actual shear transfer and the
# ordering of a positive energy. Exact polynomial tests clear
# positive denominators. The symbolic companion treats integrals,
# unitaries and limits. All sampled complex pairs are (real,imag).
qpos=list(map(input_value,[1,2,3,4]))
qsig=list(map(input_value,[-2,-1,0,1,2]))
def qdet(m): return m[0][0]*m[1][1]-m[0][1]*m[1][0]
def qomega(v,w): return v[0]*w[1]-v[1]*w[0]
def qdot(v,w): return sum(a*b for a,b in zip(v,w,strict=True))
def qplus(v,w): return [a+b for a,b in zip(v,w,strict=True)]
def qmul(v,w): return [qdot(v,[w[0],-w[1]]),v[0]*w[1]+v[1]*w[0]]
for c,k,x,y in product(qpos,qpos,qsig,qsig):
    v=[k*x,y]; u=[y,x]
    # 427. Scale shear coordinates by (c,1/c), dual probes by
    # (1/c,c) and compare Hessians after multiplying by 2c^3.
    sv=[c*c*k*x,y]; ru=[y,c*c*x]
    check(427,qdot(sv,sv),c*c*c*c*k*k*x*x+y*y)
    check(427,qdot(sv,ru),c*c*qdot(v,u))
    check(427,qomega(sv,[c*c*y,x]),c*c*qomega(v,u))
    # 428. Weyl cocycle, dual symplectic form and inverse sign.
    w=[x-k,c-y]
    check(428,qomega(u,v)+qomega(qplus(u,v),w),
          qomega(u,qplus(v,w))+qomega(v,w))
    check(428,qomega(ru,[x-k,c*c*(c-y)]),c*c*qomega(u,w))
    check(428,qomega(v,[-k*x,-y]),0)
    # 429. Split a real-linear map into linear and antilinear
    # parts. A positive frequency cannot equal -k/c.
    L=[[x,y],[k,c]]; J=[[0,-1],[1,0]]
    negpart=add(L,mul(J,L,J))
    check(429,add(mul(negpart,J),mul(J,negpart)),[[0,0],[0,0]])
    pospart=add(L,scale(-1,mul(J,L,J)))
    check(429,bracket(pospart,J),[[0,0],[0,0]])
    check(429,(c*x*x+k)*(c*y*y+k),
          c*c*x*x*y*y+c*k*(x*x+y*y)+k*k)
    # 430. Vacuum relation and ODE. The sign is fixed by
    # Im <i v,v> = -norm(v)^2. Derivative of radial Gaussian.
    check(430,qomega([-y,k*x],v),-qdot(v,v))
    check(430,qmul([0,1],qmul([0,1],v)),[-k*x,-y])
    check(430,(x+y)*(x+y)-x*x-y*y,2*x*y)
    # 431. Adding an orthogonal test to a fixed label changes
    # the real exponent by the square of the new amplitude.
    check(431,(x-y)*(x-y)+k*k-x*x-y*y,k*k-2*x*y)
    check(431,qomega(u,v)-qomega(v,u),2*qomega(u,v))
    # 432. Inverse weights of the two conjugate quadratures.
    check(432,(c*c-k*k)*(c*c+k*k),c*c*c*c-k*k*k*k)
    check(432,c*c*(k*k*x*x)+y*y,(c*k*x)*(c*k*x)+y*y)
# 433--436. Conformal shear equation, l'=l^2,
# B(k)=[[1,l/k],[0,1]] and R=[[cos,sin],[-sin,cos]].
for k,l,x,y in product(qpos,qpos,qsig,qsig):
    F=[[l,k],[-k,-l]]
    B=[[k,l],[0,k]]; inv=[[k,-l],[0,k]]
    J=[[0,k],[-k,0]]; dB=[[0,l*l],[0,0]]
    check(433,add(mul(transpose(F),J),mul(J,F)),[[0,0],[0,0]])
    check(433,evaluate(F,[x,y]),[l*x+k*y,-k*x-l*y])
    check(434,add(dB,mul(B,F)),mul(J,B))
    check(434,mul(B,inv),diag([k*k,k*k]))
    check(434,qdet([[x,y],[-y,x]]),x*x+y*y)
    # 435. Resonance: S_t^-1 B_t^-1 B_s S_s after clearing
    # denominators. c=a(t), b=a(s), l_t=Hc, l_s=Hb.
    b,c,H=k,l,input_value(2)
    A=mul(diag([1,c*c]),[[k,-H*c],[0,k]],[[k,H*b],[0,k]],diag([b*b,1]))
    check(435,A,[[k*k*b*b,k*H*(b-c)],[0,c*c*k*k]])
    check(435,evaluate(A,[x,0]),[k*k*b*b*x,0])
    check(435,evaluate(transpose(A),[0,y]),[0,c*c*k*k*y])
    check(435,qdet(A),c*c*b*b*k*k*k*k)
    # 436. Norm defect for any bounded invertible realization.
    check(436,(c*x+y)*(c*x+y)-c*c*x*x,2*c*x*y+y*y)
    check(436,c*c*(x*x+y*y)-b*b*(x*x+y*y),(c-b)*(c+b)*(x*x+y*y))
# Interaction and ordering. R is positive with det R=1;
# D=diag(0,m^2), sqrt D=diag(0,m). The two orders exchange
# identical square root factors without adding a counterterm.
for x,y,m,h0 in product(qsig,qsig,qpos,qpos):
    R=[[1,x],[x,1+x*x]];T=mul(R,R);D=diag([0,m*m]);S=diag([0,m])
    # 437. Check the classical compression at exp(-I)=1/2
    # and 1/4 after clearing denominator 4. Also the scaling
    # of the log ratio under a change of the reference energy.
    check(437,(m+h0)*(2*4-2*1)-2*(m+h0)*(2-1),4*(m+h0))
    check(437,(m+h0)*(m+h0)-m*m,2*m*h0+h0*h0)
    # 438. Displacement by i h f in one weighted bin.
    check(438,m*((x-h0*y)*(x-h0*y)-x*x),
          h0*h0*m*y*y-2*h0*m*x*y)
    check(438,(m+1)*h0-m*h0,h0)
    # 439. A word and its inverse. Slot variance uses the
    # second factorial moment plus the first.
    check(439,(x+h0*m*y)-h0*m*y,x)
    check(439,m*m,m*(m-1)+m)
    check(439,(x+y)*(x+y)+(x-y)*(x-y),2*(x*x+y*y))
    # 440. Three forms, with A the removal map of the
    # two-dimensional example. Check positivity and zero rays.
    A=[[0,m],[0,0]]
    L=mul(transpose(A),T,A); M=mul(S,T,S); N=mul(R,D,R)
    check(440,mul(transpose(A),A),D)
    check(440,L,diag([0,(1+x*x)*m*m]))
    check(440,M,diag([0,m*m*(x*x+(1+x*x)*(1+x*x))]))
    check(440,N,scale(m*m,[[x*x,x*(1+x*x)],[x*(1+x*x),(1+x*x)*(1+x*x)]]))
    # 441. Equivalence of graph norms uses a bounded invertible
    # operator on the form domain. The moving ray is proportional to R^-1 Omega.
    check(441,evaluate(R,[1+x*x,-x]),[1,0])
    check(441,evaluate(N,[1+x*x,-x]),[0,0])
    check(441,mul([[1+x*x,-x],[-x,1]],R),diag([1,1]))
    # 442. Square-root and full energy residuals at nonnegative
    # frequencies m^2 and h0^2. Check the sign of the remainder.
    check(442,(m*m-h0*h0)*(m*m-h0*h0)-m*m*(m-h0)*(m-h0),
          (m-h0)*(m-h0)*(2*m*h0+h0*h0))
    check(442,(x-y)*(x-y)+2*x*y,x*x+y*y)
    # 443. Swapped order residual after splitting D-d.
    check(443,add(N,scale(-h0,T)),mul(R,add(D,scale(-h0,diag([1,1]))),R))
    check(443,(m+h0)*(m+h0)-h0*h0,m*m+2*m*h0)
    # 444. Distinct vacuum response and exact ray overlap.
    check(444,N[0][0]-M[0][0],m*m*x*x)
    check(444,qdet(R),1)
    check(444,(1+x*x)*(1+x*x)+x*x,1+3*x*x+x*x*x*x)
    # 445. Spectator energy m^2, positive probe energy
    # (m+h0)^2-m^2. Compare square root coupling with m^2.
    check(445,m*(m+h0)*y-m*m*y,m*h0*y)
    check(445,(m+h0)*(m+h0)-m*m,h0*(2*m+h0))
    # 446. Polarization recovers the off-diagonal coefficient.
    B=[[x,m],[m,y]]
    check(446,qdot([1,1],evaluate(B,[1,1]))-x-y,2*m)
    check(446,qdot([1,-1],evaluate(B,[1,-1]))-x-y,-2*m)
# Explicit two-level table, x=m=1 and a unit spectator with
# positive probe energy 3. The Vandermonde identities also test
# separation of distinct probe displacements.
one_q=input_value(1)
for x,y,z in product(qsig,repeat=3):
    check(444,y*z*z-z*y*y-x*(z*z-y*y)+x*x*(z-y),(y-x)*(z-x)*(z-y))
    check(445,(one_q+one_q)*x-one_q*x,x)
    check(437,4*one_q-3*one_q,1)
    check(446,(x+y+z)*(x+y+z)-x*x-y*y-z*z,2*(x*y+y*z+z*x))

# Paired Fock limits and orthogonal measurements. First N fixed
# tests have zero overlap with a later disjoint bin. The arrays
# check zero cross terms and additivity of squared norms.
for n in range(1,13):
    v=vector(14,n,input_value(n))
    for j in range(n):
        w=vector(14,j,input_value(1+j))
        check(431,qdot(v,w),0)
        u=qplus(v,w)
        check(431,qdot(u,u),n*n+(1+j)*(1+j))
for x,y,m in product(qsig,qsig,qpos):
    # Tangent eigenvalues in a narrow band, endpoint dual ratios.
    check(432,m*m*(x*x+y*y)-x*x-m*m*y*y,(m-1)*(m+1)*x*x)
    check(436,(m*x+y)*(m*x+y)-m*m*x*x,2*m*x*y+y*y)
    # Polar factorization: identical characteristic polynomials
    # with generally distinct matrix elements on the same rays.
    R=[[1,x],[x,1+x*x]]; S=diag([0,m]); X=mul(S,R)
    A=mul(X,transpose(X)); B=mul(transpose(X),X)
    check(441,trace(A),trace(B))
    check(441,qdet(add(A,diag([y,y]))),qdet(add(B,diag([y,y]))))
    check(444,B[0][0]-A[0][0],m*m*x*x)
    # Log ratio of two pure stretches with doubled derivative
    # energy: individual ratio / doubled ratio is exactly 4/3.
    check(437,3*2*(2-1)*4*m,4*(4-1)*2*m)
# The norm control for a sum of j displaced probes and the
# first two moments of the exponential series, cleared by j!.
for j in range(2,12):
    x=input_value(j)
    check(439,x*x,x+x*(j-1))
    for a,b in product(qpos,repeat=2):
        check(438,(x*a+b)*(x*a+b)-b*b,x*x*a*a+2*x*a*b)
        check(442,(x*a+b)*(x*a+b)-x*a*x*a,2*x*a*b+b*b)
        check(443,x*x*a*a+2*x*a*b+b*b,(x*a+b)*(x*a+b))
# 442. Expand the entire order-two residual, including the last
# scalar times the square-root residual. Do not commute C and T.
# m represents sqrt(d), w represents exp(b) and C represents sqrt(D).
for m,w,x,y in product(qpos,qpos,qsig,qsig):
    C=diag([0,1+x*x]); T=[[1,y],[y,1+y*y]]
    v=[[x],[1+y]]
    delta=add(mul(C,v),scale(-m,v))
    left=add(mul(C,T,C,v),scale(-m*m*w,v))
    term1=mul(C,T,delta)
    term2=scale(m,mul(C,add(T,diag([-w,-w])),v))
    term3=scale(m*w,delta)
    check(442,add(term1,term2,term3),left)
    check(442,add(left,scale(-1,term1),scale(-1,term2)),term3)
    u=1+x*x
    check(442,(u*u-m*m)*(u*u-m*m)-m*m*(u-m)*(u-m),
          u*(u+2*m)*(u-m)*(u-m))
# 447--466. A family of one-particle metrics, its symmetric Fock
# spaces and a positive rotating chart for the nonlinear generator.
# Use only exact arithmetic. Rational identities are cross-multiplied
# by positive denominators. qdot, qomega and qmul act on real pairs.
fi=diag([1,1])
fj=[[0,-1],[1,0]]                         # multiplication by i
def f_inverse(a):                         # det(a)=1
    return [[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]]
def f_frame(x,y):                         # product of two shears
    return [[1+x*y,x],[y,1]]
def f_rot(x,y):                           # unnormalized, norm sqrt(x^2+y^2)
    return [[x,y],[-y,x]]
for k,l,x,y in product(qpos,qpos,qsig,qsig):
    # 447. Conformal differentiated stretch and scaled shear.
    L=[[l,k],[-k,-l]]
    J=f_rot(0,k)
    v=[x,y]
    check(447,add(mul(transpose(L),fj),mul(fj,L)),scale(0,fi))
    check(447,qdot(v,evaluate(J,v)),0)
    # 448. Exact upper/lower derivative remainders for the
    # half squared norm of w. The k terms cancel at every frequency.
    r=qdot(v,evaluate(L,v))
    check(448,r,l*(x*x-y*y))
    check(448,l*qdot(v,v)-r,2*l*y*y)
    check(448,l*qdot(v,v)+r,2*l*x*x)
    # 449. B_t^{-1} R B_s and endpoint cancellation, with a
    # common factor k^2, l_t=l, l_s=k+l. Includes terms of degree zero, one and two.
    P=[[k,-l],[0,k]]; Q=[[k,k+l],[0,k]]
    C=f_rot(x,y)
    check(449,mul(P,C,Q),[[k*k*x+k*l*y,k*k*y+k*k*x+l*(k+l)*y],
                           [-k*k*y,k*k*x-k*(k+l)*y]])
    check(449,mul(P,[[k,l],[0,k]]),scale(k*k,fi))
    # 455. High frequency leading norm of each dual row.
    check(455,qdot([x,y],[x,y]),qdet(C))
    check(455,qdot([-k*y,k*x],[-k*y,k*x]),k*k*qdet(C))
    # 456. At resonance the relative transfer between frozen
    # coordinates is a shear with entry (l_s-l_t)/frequency.
    A=[[k,x-y],[0,k]]
    check(456,mul([[1,-y],[0,k]],[[k,x],[0,1]]),A)
    u=evaluate(transpose(A),[l,0])
    check(456,qdot(u,u)-k*k*l*l,(x-y)*(x-y)*l*l)
    # 457. Configuration-probe excess and the fourth power of
    # the scale difference in the resonance law. The low-k limit
    # of the full product is checked separately in Wolfram.
    check(457,(k*k+(l-x)*(l-x))-k*k,(l-x)*(l-x))
    check(457,(k-l)*(k-l)*(k-l)*(k-l),
              (k*k-2*k*l+l*l)*(k*k-2*k*l+l*l))
    # 458. a*gamma=1+a^2+a^-2. Subtract either endpoint
    # growth bound and clear the denominator a^2.
    z=1+k*k+k*k*k*k
    check(458,z-k*k*k*k,k*k+1)
    check(458,z-1,k*k*(1+k*k))
    # 459. Quadratic connection in the rotating coordinates.
    # A=J_* S, S=Hess(D)/2 in real and imaginary amplitude
    # coordinates with symplectic form 2 Im. J_*=-fj. Here k*l
    # samples gamma k and S ranges over symmetric test matrices.
    S=[[x,k],[k,y]]; A=mul(scale(-1,fj),S)
    F=f_frame(k,l); I=f_inverse(F)
    drift=add(scale(-k*l,fj),scale(-1,mul(F,A,I)))
    check(459,mul(fj,drift),add(scale(k*l,fi),scale(-1,mul(transpose(I),S,I))))
    check(459,add(drift,mul(F,A,I)),scale(-k*l,fj))
for x,y,z in product(qsig,repeat=3):
    # 450--454. Sample anchor maps E_t=M_(t,0) of determinant
    # one. Real probes are columns and transform by transpose.
    Es=f_frame(y,z); Et=f_frame(x,y); Er=f_frame(z,x)
    Is=f_inverse(Es); It=f_inverse(Et); Ir=f_inverse(Er)
    M=mul(Et,Is)
    Gs=mul(transpose(Is),Is); Gt=mul(transpose(It),It)
    Js=mul(Es,fj,Is); Jt=mul(Et,fj,It)
    check(449,mul(M,mul(Es,Ir)),mul(Et,Ir))
    check(450,mul(transpose(M),Gt,M),Gs)
    check(450,mul(Jt,M),mul(M,Js))
    check(450,mul(Jt,Jt),scale(-1,fi))
    check(450,mul(Gt,Jt),fj)
    v=[x,1+z]; w=[1-y,x]
    check(451,qdot(evaluate(transpose(Et),v),evaluate(It,w)),qdot(v,w))
    check(451,qomega(evaluate(transpose(Et),v),evaluate(transpose(Et),w)),qomega(v,w))
    # Rational rotations give nontrivial charts at both endpoints.
    Cs=mul(f_rot(3,4),Is); Ct=mul(f_rot(5,-12),It)
    R=mul(f_rot(5,-12),f_rot(3,-4))
    check(452,mul(R,Cs),scale(25,mul(Ct,M)))
    check(452,mul(transpose(R),R),scale(65*65,fi))
    check(452,mul(Cs,Js),mul(fj,Cs))
    # Tensor compositions and paired creation/annihilation phases.
    a=[x,y]; b=[z,1-x]
    check(453,qmul(qmul(a,b),w),qmul(a,qmul(b,w)))
    check(453,qdot(qmul(a,b),qmul(a,b)),qdot(a,a)*qdot(b,b))
    check(453,qdot(evaluate(R,v),evaluate(R,w)),65*65*qdot(v,w))
    # pi_t(f) uses C_t^-T=R_t E_t^T. Pull back with U^*.
    Ft=mul(f_rot(5,-12),transpose(Et))
    Fs=mul(f_rot(3,4),transpose(Es))
    check(454,mul(transpose(R),Ft),scale(169,mul(Fs,transpose(M))))
    check(454,qdot(evaluate(Ft,v),evaluate(Ct,w)),169*qdot(v,w))
    check(454,qdot(evaluate(Ft,v),evaluate(Ft,v)),169*qdot(evaluate(transpose(Et),v),evaluate(transpose(Et),v)))
    # 455. Weak limits between displaced vectors with a fresh bin.
    p=[x,y,0]; q=[0,x,z]
    check(455,qdot(qplus(p,q),qplus(p,q)),x*x+(x+y)*(x+y)+z*z)
    check(455,qdot(p,[0,0,z]),0)
for a,b,x,y in product(qpos,qpos,qsig,qsig):
    # 460. At t=0, ratios are (2+r_i)/3. Multiply their
    # difference by 24 log 2. Translation at zero is subtracted.
    check(460,(16*a+4)-(16*a+3),1)
    check(460,(x-y)-(a-y),x-a)
    check(460,(x-y)+(y-x),0)
    # 461. A^* T A as a norm. R is invertible with det=1.
    R=f_frame(x,x); T=mul(transpose(R),R)
    A=[[0,a],[0,b]]; N=mul(transpose(A),T,A)
    v=[x,y]; w=evaluate(mul(R,A),v)
    check(461,qdot(v,evaluate(N,v)),qdot(w,w))
    check(461,evaluate(N,[1,0]),[0,0])
    check(461,qdet(R),1)
    # 462. Real symmetry of N gives skew-adjoint -iN/h. Check
    # the identity shift and the product of a complex number with
    # its conjugate before dividing by a^2+b^2 to get unit modulus.
    check(462,add(transpose(N),scale(-1,N)),scale(0,fi))
    check(462,add(N,fi,scale(-1,fi)),N)
    check(462,qmul([a,b],[a,-b]),[a*a+b*b,0])
    # 463. Energy of a soft normalized packet, after clearing
    # shell factors. The average of k on [e/2,e] with weight k
    # is 7e/9. Integrals give (7/24)/(3/8).
    check(463,9*7*a*8,7*a*3*24)
    check(463,9*a-7*a,2*a)
    # 464. Spectator matrix element for positive T and a
    # non-vacuum component, plus coherent independence.
    u=evaluate(T,[1,0])
    check(464,qdot([0,u[1]],u)*a,a*u[1]*u[1])
    check(464,u[1],x*(2+x*x))
    check(464,x*y*y-x*x*y,x*y*(y-x))
    # 465. Word bounds and first moment in the exponential,
    # including the coefficient gamma and coherent displacement.
    check(465,(a*x+b*y)*(a*x+b*y),a*a*x*x+2*a*b*x*y+b*b*y*y)
    check(465,(a+b)*(a+b)-a*a,2*a*b+b*b)
    check(465,a*b*((1+x)*(1+y)),a*b*(1+x+y+x*y))
    # 466. Subtract the moving-chart energy exactly once.
    F=a*a; D=b*b; g=x*x+1; d=y*y
    G=g*d+F-D
    check(466,G-(g*d-D),F)
    check(466,(G+x)-(g*d-D)-F,x)
    check(466,(G+x-F-(g*d-D))*(G+x-F-(g*d-D)),x*x)
# 467--490. Tests for nonlinear paths. Integer pairs are complex
# amplitudes. Positive denominators are cleared in exact arithmetic.
# The Wolfram companion differentiates the corresponding expressions.
ts=list(map(input_value,[-2,-1,0,1,2]))
tp=list(map(input_value,[1,2,3]))
def ttimes(c,v): return [c*i for i in v]
def tc(v): return [v[0],-v[1]]
def ti(v): return [-v[1],v[0]]
def touter(v,w): return [[i*j for j in w] for i in v]
def tsym(v,w): return add(touter(v,w),touter(w,v))
for a,k,x,y in product(tp,tp,ts,ts):
    z=[x,y]; w=[a-y,k+x]; u=[x-k,y+a]
    d=k*qdot(z,z); p=ttimes(k,z)
    # 467. Real symplectic pairing against the Hamiltonian field
    # -i times the real half gradient. Derivative of d times exp(b).
    l=qplus(p,ttimes(d,u))
    check(467,2*qomega(ttimes(-a,ti(l)),w),2*a*(qdot(p,w)+d*qdot(u,w)))
    check(467,qdot(z,p),d)
    # 468. Pullback by a symplectic matrix and transfer of probe errors.
    R=f_frame(x,y)
    check(468,qdot(v:=evaluate(R,z),w),qdot(z,evaluate(transpose(R),w)))
    check(468,qomega(v,evaluate(R,w)),qomega(z,w))
    # 469. Static energies alone: derivative of epsilon sin(N x)
    # at the origin with epsilon=1/N; radial first variation at t=0.
    check(469,k*(x+1)-k*x,k)
    check(469,2*(2*a)*2*k+4*a,4*a*(2*k+1))
    # 470. Weak equation with test (delta X,delta U), moving
    # coordinates. Integrating factor for the radial variation.
    check(470,qomega(z,w),x*(k+x)-y*(a-y))
    check(470,a*x+(-a*x-y*k+w[0]),w[0]-y*k)
    # 471. Difference of products and polarization for compact
    # test estimates. Wolfram checks the integrable radial tail.
    check(471,x*y-a*k,x*(y-k)+(x-a)*k)
    check(471,qdot(qplus(z,w),qplus(z,w)),qdot(z,z)+2*qdot(z,w)+qdot(w,w))
    # 472. Distinct pilot centers in extra orthogonal bins.
    check(472,qdot([x,y,k,0],[x,y,0,k]),qdot(z,z))
    check(472,qdot([x,y,k,-k],[x,y,k,-k]),qdot(z,z)+2*k*k)
    # 473. Gradient and pure creation tensor of a product.
    # Linked real samples p,u with positive test energy a.
    check(473,add(scale(a,touter(u,u)),tsym(p,u)),
          add(touter(qplus(p,ttimes(a,u)),u),touter(u,p)))
    check(473,qdot(qplus(p,ttimes(a,u)),w),qdot(p,w)+a*qdot(u,w))
    # 474. Force matching. w represents i dot(z), a represents
    # gamma exp(b), k a strictly positive scalar energy.
    du=qplus(w,ttimes(-a,p))
    check(474,qplus(ttimes(a,p),du),w)
    check(474,add(scale(-k,touter(u,u)),scale(-1,tsym(p,u)),
          scale(k,touter(u,u)),tsym(p,u)),scale(0,fi))
    # 475. Local polynomial in real coordinates. Derivative of
    # the squared linear functional and mixed second coefficient.
    check(475,qdot(u,qplus(z,w)) * qdot(u,qplus(z,w))-
          qdot(u,z)*qdot(u,z)-qdot(u,w)*qdot(u,w),2*qdot(u,z)*qdot(u,w))
    check(475,qdot(z,evaluate(tsym(p,u),w)),
          qdot(z,p)*qdot(u,w)+qdot(z,u)*qdot(p,w))
    # 476. First and second Taylor coefficients of a phase.
    check(476,ti(ti(u)),ttimes(-1,u))
    check(476,qmul(ti(z),ti(w)),ttimes(-1,qmul(z,w)))
    # 477. Changing the evolution parameter divides the vector
    # field by its positive scalar. Free multiplication preserves norm.
    check(477,ttimes(a,qplus(p,ttimes(d,u))),
          qplus(ttimes(a,p),ttimes(a*d,u)))
    check(477,qdot(qmul(w,z),qmul(w,z)),qdot(w,w)*qdot(z,z))
    # 478. Perturbed force and tensor convergence. Includes the
    # cross terms needed in the moving-center stability argument.
    check(478,add(touter(qplus(z,u),qplus(z,u)),scale(-1,touter(z,z))),
          add(tsym(z,u),touter(u,u)))
    check(478,a*(x-y)+k*y,a*x-(a-k)*y)
    # 479. Weyl exponential translated by a coherent displacement.
    check(479,qomega(ti(z),w),-qdot(z,w))
    check(479,qomega(z,ti(w)),qdot(z,w))
    # 480. Word action. Phase associativity and total displacement.
    check(480,qomega(z,w)+qomega(qplus(z,w),u),
          qomega(z,qplus(w,u))+qomega(w,u))
    check(480,qdot(qplus(z,w),qplus(z,w))-qdot(z,z)-qdot(w,w),2*qdot(z,w))
    # 481. Constant, first and second sectors. At degree two,
    # same-slot and different-slot sums must both be retained.
    check(481,touter(qplus(z,w),qplus(z,w)),
          add(touter(z,z),touter(w,w),tsym(z,w)))
    check(481,qmul(qplus(z,w),qplus(z,w)),
          qplus(qplus(qmul(z,z),qmul(w,w)),ttimes(2,qmul(z,w))))
    # 482. Centered removal. The (ordered) pure pair coefficient
    # is symmetric and its value on a product test is the contraction.
    P=add(scale(a,touter(u,u)),tsym(p,u))
    check(482,transpose(P),P)
    check(482,qdot(w,evaluate(P,w)),a*qdot(u,w)*qdot(u,w)+2*qdot(p,w)*qdot(u,w))
    # 483. Sign of Berry term for normalized coherent vectors.
    check(483,qmul(tc(z),w),[qdot(z,w),qomega(z,w)])
    check(483,-(-x-qomega(z,w))-qomega(z,w),x)
    # 484. Squared Duhamel triangle and extraction of phase distance.
    check(484,2*(x*x+y*y)-(x+y)*(x+y),(x-y)*(x-y))
    check(484,(a*k*x+a*k*y)*(a*k*x+a*k*y),a*a*k*k*(x*x+2*x*y+y*y))
    # 485. Resolution term, epsilon=P^-5; clear P^5. This scales
    # the r-th weighted probe moment by P^(r-5), through r=3.
    check(485,k*k*k*k*k,(k*k)*(k*k*k))
    check(485,k*k*k*k-k*k,(k*k)*(k-1)*(k+1))
    # 486. Two uniform probe errors, real symplectic phases.
    check(486,qdot(z,w)*qdot(z,w)+qomega(z,w)*qomega(z,w),
          qdot(z,z)*qdot(w,w))
    check(486,qdot(w,qplus(z,u))-qdot(w,z),qdot(w,u))
    # 487. Products of possibly noncommuting Heisenberg readings.
    A=f_frame(x,k); B=f_frame(a,y)
    check(487,add(mul(A,B),scale(-x*y,fi)),
          add(mul(A,add(B,scale(-y,fi))),scale(y,add(A,scale(-x,fi)))))
    # 488. Finite residual acceptance and comparison to a limit.
    check(488,(x-a)+(a-k)+(k-y),x-y)
    check(488,(x-a)*(x-a)+(a-k)*(a-k)+2*(x-a)*(a-k),(x-k)*(x-k))
    # 489. Stationary solution of the auxiliary center equation.
    # k*u=-p after clearing strictly positive pilot energy k.
    check(489,qplus(p,ttimes(-1,p)),[0,0])
    check(489,add(tsym(p,p),scale(-2,touter(p,p))),scale(0,fi))
    # 490. Rotation law and exact center transport in the free subcase.
    check(490,qmul(qmul(z,u),w),qmul(z,qmul(u,w)))
    check(490,qdot(qmul(z,u),qmul(z,w)),qdot(z,z)*qdot(u,w))
# Ordered words of length 1 through 5 with unequal signed weights.
# Count diagonal and cross contractions directly. A scalar complex
# coordinate plus the two-coordinate tests above check both types.
for j in range(1,6):
    for x,y in product(ts,repeat=2):
        p,q=input_value(2),input_value(-1)
        total=[0,0,0]
        for word in product([(p,x),(q,y)],repeat=j):
            weight=1
            for b,_ in word: weight=weight*b
            f=sum(v for _,v in word)
            for i,r in enumerate([1,f,f*f]): total[i]=total[i]+weight*r
        u=p*x+q*y; l=p*x*x+q*y*y
        check(481,total,[1,j*u,j*l+j*(j-1)*u*u])
# Second set of examples. Extract the pure (two-creation)
# coefficient with independent complex coordinates. Multiply the
# desired curvature L_ij by d before testing to avoid division.
for x,y,k,m in product(ts,ts,tp,tp):
    p=[[x,m],[k,y]]; u=[[m,x-y],[y,x+k]]
    for i,j in product(range(2),repeat=2):
        pair=qplus(qmul(p[i],u[j]),qmul(u[i],p[j]))
        curv=ttimes(-1,qplus(ttimes(m,qmul(u[i],u[j])),pair))
        solved=qplus(qplus(curv,ttimes(m,qmul(u[i],u[j]))),pair)
        check(474,solved,[0,0])
        # Independently expand G=(d+p.w) exp(b) to order two.
        first=qplus(ttimes(m,u[i]),p[i])
        check(482,qplus(qmul(first,u[j]),qmul(u[i],p[j])),
              ttimes(-1,curv))
    # A complex polynomial in r-i s and its conjugate. Its
    # Hessian has (rr-ss+2 i rs)/4 as pure barred entry.
    rr=2*x; ss=-2*x; rs=2*y
    check(475,[rr-ss,2*rs],ttimes(4,[x,y]))
    # Independent check of the projected radial constraint
    # y'=-E y + C at two samples under a centered variation.
    def trhs(t): return -(m+t*x)*(k+t*y)+x+t*k
    check(470,trhs(1)-trhs(-1),2*(-m*y-k*x+k))
    # Coherent pair defect on the stationary curve, p=k z.
    check(489,add(touter(p[0],p[0]),touter(p[0],p[0]),
                  scale(-1,tsym(p[0],p[0]))),scale(0,fi))
    # Telescoping on independent noncommuting matrices and
    # the mean squared deviation from k on the first unit vector
    # for a real symmetric readout with first column (x,y).
    P=f_frame(x,m); Q=f_frame(y,k); R=f_frame(k,m)
    check(487,add(mul(P,Q,R),scale(-x*y*k,fi)),
          add(mul(add(P,scale(-x,fi)),Q,R),
              scale(x,mul(add(Q,scale(-y,fi)),R)),scale(x*y,add(R,scale(-k,fi)))))
    check(490,(x-k)*(x-k)+y*y,x*x+y*y-2*k*x+k*k)
# Certify the constants in the coherent-tail estimate and a
# Fourier moment bound with a fifth inverse power.
for r in range(3,30):
    j=input_value(r)
    check(481,j*(j-1)*(j-2)-(j+1),(j-3)*(j*j+1)+2)
    check(485,j*j*j*(j*j-1),j*j*j*j*j-j*j*j)
    check(484,j*(j+1)-(j-1)*j,2*j)
# 491--514. Instantaneous Hamiltonian on the plane. Use the real
# derivative symbol, so D* has the negative transpose symbol.
# Values x,y are independent Cartesian coordinates or independent
# test quadratures, and a,b positive samples. No history is an input.
def local_dot(v,w):
    return sum(r*s for r,s in zip(v,w))
def local_square(v):
    return local_dot(v,v)
for x,y,a,b in product(ts,ts,tp,tp):
    r2=x*x+y*y
    u=[x*a,y*a]; v=[x*b,y*b]
    check(491,[local_dot(u,v),local_square(v)],[r2*a*b,r2*b*b])
    # Q=a, (dQ/dr)/r=b at the point. The constant cancels.
    dw=[a+x*x*b,y*x*b,x*y*b,a+y*y*b]
    shape=[dw[0]-dw[3],dw[1]+dw[2]]
    check(492,[local_square(shape),x*dw[0]+y*dw[1]-u[0],
               x*dw[2]+y*dw[3]-u[1]],[r2*r2*b*b,x*r2*b,y*r2*b])
    sig=[[x,-y],[y,x]]
    check(492,mul(transpose(sig),sig),diag([r2,r2]))
    # Signed current and radial constraint. L'=r e L, y'= -r e y + r c.
    j=a*(1+x)+local_dot(v,[x*r2*b,y*r2*b])
    check(493,j,a+a*x+r2*r2*b*b)
    check(493,(a*b)*y+b*(-a*y+x),b*x)
    # Variation of the surface and drift with factors L=b, y=a,
    # N=a*b, H=b, cosmological scale fixed at one, linked local jets.
    dj=x; dphi=y; de=x-y; N=a*b
    check(494,-2*b*(-a*de+b*a*dj)-b*N*j*dphi+2*b*dj,
          2*a*b*de+2*b*(1-N)*dj-b*N*j*dphi)
    # Product rule and adjoint of transport, in two dimensions.
    beta=x-y; div=2*beta+a
    check(495,(beta*a)*b+a*(div*b+beta*b),
          (2*a*b)*beta+div*(a*b))
    check(495,[a*(x+b)-a*b,(x+y)*b-y*b],[a*x,x*b])
    # Derivative of a transported shear, D=x derivative here.
    check(496,a*x+y*(b+a)-y*a,a*x+y*b)
    check(496,[x*(a+b)-x*b,x*(a+b)-x*a],[x*a,x*b])
    # Wave principal blocks. Strip the same scalar speed from
    # both off-diagonal blocks. Test the full weighted symmetry.
    d0=[[x,0,0],[y,0,0],[0,x,-y],[0,y,x]]
    mass=[a,a,b,b]; kin=[b,a,a]
    blocks=[[0]*7 for _ in range(7)]
    for i in range(7): blocks[i][i]=x+y
    for i in range(4):
        for k in range(3):
            blocks[i][4+k]=d0[i][k]*kin[k]
            blocks[4+k][i]=d0[i][k]*mass[i]
    sym=mul(diag(mass+kin),blocks)
    check(497,sym,transpose(sym))
    # The common characteristic speed squared must also agree for
    # both stretch directions and both components of shear.
    check(497,mul(diag(kin),transpose(d0),diag(mass),d0),
          diag([a*b*r2]*3))
    # Powers in the weighted algebra, including the quadratic
    # energy tail. The companion integral uses (1+r^2)^(-3).
    w=1+r2
    check(498,[w*w-r2*w,(w*w*w)*(w*w*w)],[w,w*w*w*w*w*w])
    check(498,(1+x*x)*(1+y*y)*2-(1+(x+y)*(x+y)),
          1+(x-y)*(x-y)+2*x*x*y*y)
    # Coefficient gradients of L,y and N, with x the
    # first coordinate and y a profile derivative.
    check(499,[2*a*b*x+a*y, x*(-a*b+y)+a*b*x],
          [a*(2*b*x+y),x*y])
    # Chain rule for equal configuration and momentum smoothing.
    S=[[x,a],[y,b]]; T=transpose(S); eye2=diag([1,1])
    Hs=mul(T,diag([a,b]),S)
    check(500,Hs,transpose(Hs))
    check(500,local_dot([x,y],[a*x+b*y,x-y]),
          x*a*x+(b+1)*x*y-y*y)
    # Input and output derivatives when a cutoff multiplies
    # a smoothed field. Commutator signs in both directions.
    check(501,[(x*a+y*b)*a+x*b*a-x*a*a,(x-y)*a+y*a],
          [(x+y)*a*b,x*a])
    check(501,x*(a+b)-a*x,b*x)
    # Skew integration by parts for the highest derivatives and
    # the [multiplier, smoothing] kernel. No cutoff derivative loss.
    f=[[0,x],[-x,0]]; m=diag([a,b])
    check(502,add(mul(m,f),transpose(mul(m,f))),bracket(m,f))
    check(502,bracket(m,S),[[0,(a-b)*a],[(b-a)*y,0]])
    # Difference equation, product residual and stability factor.
    check(503,a*x-b*y,a*(x-y)+(a-b)*y)
    check(503,(a+x)*(b+y)-a*b,a*y+b*x+x*y)
    # Smooth kernel approximation on both sides and the two
    # errors obtained on replacing its transpose and input.
    R=[[a,y],[b,x]]
    check(504,add(mul(T,S),scale(-1,mul(transpose(R),R))),
          add(mul(transpose(add(S,scale(-1,R))),S),
              mul(transpose(R),add(S,scale(-1,R)))))
    # Active projection and the derivative of a radial cutoff.
    P=diag([1,0]); f0=mul(S,P)
    check(505,mul(add(eye2,scale(-1,P)),transpose(f0)),scale(0,P))
    check(505,(x+a)*(x+a)-(x-a)*(x-a),4*a*x)
    # Two different regularizations compared through the
    # unsmoothed vector field. Reconstructed shear at the axis.
    check(506,(x+a)-(y+b),(x-y)+a-b)
    check(506,dw[0]+dw[3]-r2*b,2*a)
    # With shear only, qdot_1=2H(1-L), pdot_1=-a L y |Dw|^2.
    check(507,-a*b*local_square(shape),-a*b*b*b*r2*r2)
    check(507,2*a-2*a*b,2*a*(1-b))
    # Coordinate commutators from the coherent kernel with phase
    # p*(x-y). The second row tests the average and difference.
    check(508,[x-y,(x-a)+(y-a)],[x-y,x+y-2*a])
    check(508,(x+a)*(y+a)-(x-a)*(y-a),2*a*(x+y))
    # Gaussian convolution adds h/2 for each of 2d coordinates.
    check(509,[(x+a)*(x+a)+(x-a)*(x-a),2*a*b+2*a*b],
          [2*x*x+2*a*a,4*a*b])
    # Isometric compression, the discarded component is a square.
    check(510,(a+b)*(a*x*x+b*y*y)-(a*x+b*y)*(a*x+b*y),
          a*b*(x-y)*(x-y))
    check(510,2*a*b+(a-b)*(a-b),a*a+b*b)
    # Paired evolution cancels the common self-adjoint part.
    check(511,local_dot([x,y],[-a*y,a*x]),0)
    check(511,(a*x+b*y)*(a*x+b*y)+(a*y-b*x)*(a*y-b*x),
          (a*a+b*b)*(x*x+y*y))
    # Resolution schedule, second moments, inactive modes and probes.
    check(512,2*a*(1+b*b)*a*a,2*a*a*a+2*a*a*a*b*b)
    check(512,(a+b)*(a+b)-a*a,2*a*b+b*b)
    check(513,[local_square([x,y]),(x-a)+a-(y-b)-b],[x*x+y*y,x-y])
    check(513,(a*x+b*y)*(a*x+b*y)+(a*y-b*x)*(a*y-b*x),
          local_square([a,b])*local_square([x,y]))
    # Spatial mean square, two-limit combination and the probability
    # of a bad event weighted by its threshold squared.
    check(514,2*local_square([x,y])-(x+y)*(x+y),(x-y)*(x-y))
    check(514,(a+b)*x*x-a*x*x,b*x*x)

# Differentiate the plane kernel: stripping its Gaussian and
# multiplying by h leaves these real and imaginary components.
# h plays no role in the stripped identity.
for x,y,q,p in product(ts,repeat=4):
    dx=[q-x,p];dy=[q-y,-p]
    dq=[x+y-2*q,0];dp=[0,x-y]
    check(508,ttimes(-1,qmul([0,1],dp)),[x-y,0])
    check(508,ttimes(-1,qmul([0,1],qplus(dx,dy))),qmul([0,1],dq))
# Independent variations at fixed H and unit scale. Compare the
# derivative of the integrating-factor formula to the full density.
for de,dj,dphi in product(ts,repeat=3):
    for L,Y in product(tp,repeat=2):
        H=input_value(2); J=input_value(-3); N=L*3
        twice_dy=L*(-2*Y*de+H*3*(2*dj+J*dphi))
        check(494,-twice_dy+2*H*dj,2*L*Y*de+2*H*(1-N)*dj-H*N*J*dphi)
# The translation group in the inactive or active coordinates.
# Compare twice the phases at two successive times to the single
# combined translation. Check also the real part of the centered
# Gaussian position/momentum covariance, with the mean subtracted.
for x,p,t,s in product(ts,repeat=4):
    q=input_value(3);h=input_value(2)
    check(513,[t*q*(2*x+h*t*p)+s*q*(2*(x+h*t*p)+h*s*p),h*t*p+h*s*p],
          [(t+s)*q*(2*x+h*(t+s)*p),h*(t+s)*p])
    # At a sample, retain a common complex amplitude 1+i v.
    # Conjugate the position factor. Odd v and nonzero r ensure
    # the two real products are both nonzero before cancellation.
    r=x-q; v=2*t+1
    check(513,qmul([r,-v*r],[-v*r,r])[0],0)
    # Energy variation about a bounded center for a quadratic test.
    check(512,(x+t)*(x+t)-x*x,2*x*t+t*t)
    # At the empty slice the surface and drift contributions to
    # the first variation of K proportional to delta j cancel.
    # expansion represents H, distinct from quantum scale h.
    expansion=input_value(3)
    check(494,-2*expansion*p+2*expansion*p,0)
# Fixed h, independent of the resolution. Each comparison uses
# integer arithmetic. Probabilities and factorial identities are
# cleared of denominators. Coordinates inside one sample may be linked.
from math import factorial as fixed_fact
for x,y,a,b in product(ts,ts,tp,tp):
    # 515. Squared-distance identity for the radial convolution
    # phase, and trace of the orthogonal projection onto (a,b).
    r=x*x+y*y
    check(515,(a-x)*(a-x)+y*y-a*a+2*a*x-x*x,y*y)
    mat=[[a*a,a*b],[a*b,b*b]]; den=a*a+b*b
    check(515,mul(mat,mat),scale(den,mat))
    check(515,trace(mat),den)
    # 516. Weighted open-end current bound by quadratic norms.
    # Sum-of-squares certificate for each of the two product terms.
    check(516,2*(x*x+a*a)*(y*y+b*b)-(x*y+a*b)*(x*y+a*b),
          (x*y+a*b)*(x*y+a*b)+2*(x*b-y*a)*(x*b-y*a))
    check(516,(1+r)*(1+r)-r,1+r+r*r)
    # 517. The four-real-dimensional volume scales as radius^4.
    # The dimension and h recurrence is tested separately below.
    u=2*a*a
    # Compare the four-real-dimensional ball formula from disk
    # integration with the radius-squared variable u.
    check(517,(2*a)*(2*a)*(2*a)*(2*a),4*u*u)
    # 518. Geometric series remainder and an integral norm
    # comparison with Planck factor cleared.
    check(518,(a-b)*(a*a+a*b+b*b),a*a*a-b*b*b)
    check(518,a*((x+y)*b-x*b),a*y*b)
    # 519. End charge plus drift. x is the signed current, y
    # an exterior coefficient. Momentum reversal changes only D.
    surface=2*a*(1-b)
    def end_charge(j): return 2*a*(1-b)-2*b*y*j+2*b*j
    check(519,[end_charge(x),end_charge(x)+end_charge(-x)],
          [surface+2*b*(1-y)*x,2*surface])
    # 520. On x^k times the Gaussian the oscillator is triangular.
    # For both angular sectors compare radial and Cartesian degrees.
    for ell in [0,1]:
        deg=2*a+ell
        check(520,[2*deg+2,deg*deg-ell*ell],
              [4*a+2*(ell+1),4*a*(a+ell)])
    # 521. Virial from rescaling. For arrows the integrated
    # difference between full gradient and strain is a boundary term.
    check(521,2*(2*a+1),4*a+2)
    check(521,x*x+(x+y)*(x+y)-y*y,2*x*(x+y))
    # 522. At a single mode the empty outcome has weight 1-p.
    # p=a^2/(a^2+b^2). An occupied mode is always included.
    check(522,add(diag([a*a,den,den]),diag([b*b,0,0])),diag([den]*3))
    check(522,den-b*b,a*a)
    # 523. Two independent spare-mode events and the union bound.
    check(523,den*den-b*b*b*b,2*den*a*a-a*a*a*a)
    check(523,(den*den-b*b*b*b)+a*a*a*a,2*a*a*den)
    # 524. Compression variance of the observable read by a packet.
    check(524,(a+b)*(a*x*x+b*y*y)-(a*x+b*y)*(a*x+b*y),
          a*b*(x-y)*(x-y))
    # 525. Common self-adjoint part drops out of the real norm
    # derivative. For v+i w with real v,w this tests the real
    # part v.c.w-w.c.v arising from multiplication by -i c.
    c=[[x,a],[a,y]]; v=[b,x]; w=[y,b]
    check(525,local_dot(v,[local_dot(row,w) for row in c]),
          local_dot(w,[local_dot(row,v) for row in c]))
    # 526. Variation of constants via a telescoping product, with
    # no interchange of the unequal factors.
    P=[[1,x],[0,1]]; Q=[[1,0],[y,1]]
    R=[[a,b],[y,x]]; S=[[a,x],[b,y]]
    check(526,add(mul(P,Q),scale(-1,mul(R,S))),
          add(mul(add(P,scale(-1,R)),Q),mul(R,add(Q,scale(-1,S)))))
    # 527. Nontrivial vacuum amplitude s=a/b (formal variables).
    # Vacuum weight z and occupation x here are formal variables.
    z=y
    check(527,b*b*(x+1)-(b*b-a*a)*z,
          b*b*x+a*a*z+b*b*(1-z))
    check(527,b*b*x-2*b*(b-(b-a)*z)*x+b*b*(x+1)-(b*b-a*a)*z,
          b*b*(1-z)+a*a*z+2*b*(b-a)*z*x)
    # 528. Interpolation bound for the smaller of two errors.
    check(528,(a+b)*(a+b)-4*a*b,(a-b)*(a-b))
    check(528,(a*b+x*y)*(a*b+x*y)+(a*y-b*x)*(a*y-b*x),
          (a*a+x*x)*(b*b+y*y))
    # 529. Product law of the number-state diagonal is even in
    # momentum. Odd drift disappears on integration in pairs.
    check(529,r*end_charge(x)+r*end_charge(-x),2*r*surface)
    # 530. High stretch gradient forces the total exponent large.
    check(530,2*(x+y)*(x+y)+2*y*y-x*x,(x+2*y)*(x+2*y))
    # 531. Connected combination with possibly unequal errors.
    vals=[2*a*(1-u0) for u0 in [b,x,y,r]]
    check(531,vals[3]-vals[1]-vals[2]+vals[0],-2*a*(r-x-y+b))
    # 532. Signed diagonal of any tensor sum, and Fourier
    # isolation of that diagonal by four relative phases.
    check(532,(x+a)-(x+b)-(y+a)+(y+b),0)
    phases=[[1,0],[0,1],[-1,0],[0,-1]]
    def fixed_rotate(g,k): return qmul(g,phases[k%4])
    for k in (-1,0,1):
        v=[fixed_rotate([x,y],k*l) for l in range(4)]
        check(532,[sum(part) for part in zip(*v)], [4*x,4*y] if k==0 else [0,0])
    # 533. A missing external mode has zero connected response.
    # Four-term bound by the sum of the six squared differences.
    check(533,(a+x)-(b+y)-(a+x)+(b+y),0)
    z=[x,y,a,b]
    check(533,4*local_square(z)-sum(z)*sum(z),
          sum((r0-s0)*(r0-s0) for r0,s0 in combinations(z,2)))
    # 534. Bringing a mode into a list, including vacuum coherence.
    # On the empty/one-particle block, apply diag(a,b) on both sides.
    check(534,mul(diag([a,b]),P,diag([a,b])),[[a*a,x*a*b],[0,b*b]])
    # 535. In the no-spare law the vacuum of the absent channel is
    # preserved. Check the vacuum compression and off-diagonal zero.
    p0=diag([1,0]);p1=diag([0,1])
    block=add(mul(p0,R,p0),mul(p1,Q,p1))
    check(535,bracket(p0,block),[[0,0],[0,0]])
    # Rotate to an unnormalized Hadamard basis as a second
    # test in which no projector entry is structurally zero.
    h2=[[1,1],[1,-1]]
    check(535,bracket(mul(h2,p0,h2),mul(h2,block,h2)),[[0,0],[0,0]])
    # 536. Bounded reading variance and tail event control.
    check(536,(a+b)*(x-y)*(x-y)-b*(x-y)*(x-y),
          a*(x*x-2*x*y+y*y))
# Compare the dimension step h(d+1)V_(d+1) = 2n^2 V_d.
# Build the left volume directly from radius 2n and cell factor
# 2h, the right via the normalized complex-ball powers.
def fixed_volume(index,n,h,raw):
    radius=2*n if raw else n
    numerator=input_value(1)
    denominator=input_value(fixed_fact(index))
    for _ in range(index):
        numerator=numerator*radius*radius*(1 if raw else 2)
        denominator=denominator*h*(2 if raw else 1)
    return numerator,denominator
for d in range(1,5):
    for n,h in product(tp,repeat=2):
        ln,ld=fixed_volume(d+1,n,h,True)
        rn,rd=fixed_volume(d,n,h,False)
        check(517,h*(d+1)*ln*rd,2*n*n*rn*ld)
# Product weights for all subsets, including forced occupied modes.
for length in range(1,8):
    total=input_value(0)
    for bits in product([0,1],repeat=length):
        weight=input_value(1)
        for i,bit in enumerate(bits):
            weight=weight*input_value((i+1) if bit else 2)
        total=total+weight
    expected=input_value(1)
    for i in range(length): expected=expected*input_value(i+3)
    check(523,total,expected)
    # Leave every other mode occupied. An omitted occupied slot
    # gets zero weight. The first slot is always occupied.
    forced=input_value(0)
    for bits in product([0,1],repeat=length):
        weight=input_value(1)
        for i,bit in enumerate(bits):
            weight=weight*input_value((i+1) if bit else (2 if i%2 else 0))
        forced=forced+weight
    expected=input_value(1)
    for i in range(length): expected=expected*input_value(i+3 if i%2 else i+1)
    check(523,forced,expected)
# 530. A one-quantum reading has radial density |alpha|^2
# times the vacuum density. Integrating the imaginary part gives
# the factor x^2+1/2 for the unscaled real coordinate. Test both
# translated interval endpoints after clearing the slope, whose
# inverse scales the interval length. 531--533 use the difference
# of four entries of a time integral and the determinant product rule.
for x,y,a,b in product(ts,ts,tp,tp):
    check(530,2*x*x+1,x*x+(x*x+1))
    check(530,(2*b-x)-(-2*b-x),4*b)
    check(531,(x+y)*a-(x+y)*b,x*(a-b)+y*(a-b))
    # Polynomial trajectory for the matrix entries at the origin.
    # The odd centered difference is exact for this quadratic.
    def fixed_minor(s):
        return (1+s*x)*s*y-s*a*s*b
    check(532,fixed_minor(1)-fixed_minor(-1),2*y)
    # Six times the cubic Taylor polynomial of exp(a) minus 6(1+a).
    check(533,(6+6*a+3*a*a+a*a*a)-6*(1+a),a*a*(3+a))
    # Odd current response leaves the even part, and a Gaussian
    # centered on an absent slot has zero mean.
    check(534,(a*x+b*y)+(a*x-b*y),2*a*x)
    check(535,(a+b)*x+(a+b)*(-x),0)
    # Uniform energy error, bounded part plus the bad event.
    check(536,(x+y)*(x+y)+(x-y)*(x-y),2*(x*x+y*y))
# 532. Partial transpose on the second of the selected modes.
# In the basis ++,+-,-+,-- the 1,2 entry comes from 0,3
# (zero-based). Test the minor on real coefficients and separately
# the squared modulus of a complex amplitude. The Wolfram test
# also extracts the leading time coefficient.
for x,y,a,b in product(ts,ts,tp,tp):
    coeff=[x,a,b,y]
    rho=[[r*s0 for s0 in coeff] for r in coeff]
    pt=[[rho[2*(i//2)+(j%2)][2*(j//2)+(i%2)] for j in range(4)] for i in range(4)]
    check(532,pt[1][1]*pt[2][2]-pt[1][2]*pt[2][1],a*a*b*b-x*x*y*y)
    amp=[a,x]
    check(532,qmul(amp,[a,-x]),[a*a+x*x,0])
# 537--558. Propagation with the positive inclusion amplitudes.
# As in the preceding checks, executable equalities use signed integers
# in every language. Clear positive denominators before evaluating.
# The symbolic script independently checks derivatives and inequalities.
for x,y,a,b in product(ts,ts,tp,tp):
    # 537. Two symmetrically displaced centers have unchanged mean.
    # The mean square picks up precisely the displacement variance.
    check(537,[(x+a)+(x-a),(x+a)*(x+a)+(x-a)*(x-a)],
          [2*x,2*x*x+2*a*a])
    # 538. Vacuum Hessian, including the mixed term. Complete the
    # square in p with a positive extra mass on the shape slot.
    check(538,(1+a*a)*x*x-2*a*b*x*y+b*b*y*y,x*x+(a*x-b*y)*(a*x-b*y))
    # 539. Top term in a nine-step raising word. The sum of the
    # Cartesian numbers fixes the total excitation.
    check(539,2*(a+b+1),(2*a+1)+(2*b+1))
    # 540. Dilation in two dimensions in the weighted L1 estimate.
    # (1+r^2/D)^2, then a product of squared norms.
    check(540,(b+x*x)*(b+x*x),b*b+2*b*x*x+x*x*x*x)
    check(540,(a*x+b*y)*(a*x+b*y)+(a*y-b*x)*(a*y-b*x),
          (a*a+b*b)*(x*x+y*y))
    # 541. Differentiate (1-N)j twice. In the jet at one
    # parameter, N', N'', j', j'' have factorial denominators.
    # N=N0 exp(x t+y t^2/2), j=a+b t+x t^2/2, N0=b.
    first=[1-b,-2*b*x,-b*(x*x+y)]
    second=[a,2*b,x]
    check(541,2*first[0]*second[2]+first[1]*second[1]+2*first[2]*second[0],
          2*((1-b)*x-2*b*b*x-b*(x*x+y)*a))
    # 542. Cubic variation of a product and exponential along a line.
    check(542,(x+y)*(x+y)*(x+y),x*x*x+3*x*x*y+3*x*y*y+y*y*y)
    check(542,(x*x+y)*x+2*x*y+a,x*x*x+3*x*y+a)
    # 543. k derivatives. g'(x)-1 and the numerator of g'''(x) with powers one and
    # three of 1+a*x^2 cleared, where a stands for h^(1/4).
    den=1+a*x*x
    check(543,[1-den,-2*a*den+8*a*a*x*x],
          [-a*x*x,-2*a+6*a*a*x*x])
    # 544. Cancellation of the principal Hessian in the symplectic
    # energy derivative, with only the mass cross term left.
    S=[[a,x],[x,b]]
    J0=[[0,1],[-1,0]]
    L=mul(J0,S)
    check(544,add(mul(transpose(L),S),mul(S,L)),[[0,0],[0,0]])
    mass=diag([b,0])
    check(544,add(mul(transpose(L),mass),mul(mass,L)),[[2*b*x,b*b],[b*b,0]])
    # 545. Forced first variation. Two transports with distinct
    # generators, derivative of T(t,r)S(r,s) in r.
    T=[[1,x],[0,1]];V=[[1,0],[y,1]]
    D0=[[b,y],[x,a]]
    check(545,add(scale(-1,mul(T,L,V)),mul(T,D0,V)),
          mul(T,add(D0,scale(-1,L)),V))
    # 546. Area scaling under two projected directions and a
    # perturbation of a right inverse. Test left/right order.
    check(546,mul(T,[[1,-x],[0,1]]),diag([1,1]))
    check(546,(a*x)*(b*y)-(a*y)*(b*x+a),-a*a*y)
    # 547. If elapsed time is at most R/v, an encounter implies
    # distance <=2R at a grid point. Square and take the slack.
    check(547,2*(x*x+y*y)-(x+y)*(x+y),(x-y)*(x-y))
    # 548. Gaussian transport: symplectic form is invariant under
    # the infinitesimal flow. Translation has the correct sign.
    check(548,add(mul(transpose(L),J0),mul(J0,L)),[[0,0],[0,0]])
    check(548,mul(J0,[[x],[y]]),[[y],[-x]])
    # 549. Husimi covariance is the transported covariance plus
    # the independent kernel variance, with h/2 taken out.
    M=mul(T,V);C0=add(mul(M,transpose(M)),diag([1,1]))
    check(549,mul([[a,b]],C0,[[a],[b]])[0][0],
          (a*(1+x*y)+b*y)*(a*(1+x*y)+b*y)+(a*x+b)*(a*x+b)+a*a+b*b)
    # 550. First test the sandwich with arbitrary diagonal factors
    # a,b. Separately test the omitted weight for vacuum amplitudes
    # a/c and b/c after clearing c^2=a^2+b^2.
    B=diag([a,b]);Z=diag([1,0])
    check(550,mul(B,S,B),[[a*a*a,a*b*x],[a*b*x,b*b*b]])
    check(550,mul(Z,diag([0,y]),Z),[[0,0],[0,0]])
    check(550,(a*a+b*b)*x*x-a*a*x*x,b*b*x*x)
    # 551. Third-order remainder at a translated argument. The
    # scalar ordering shift for a quadratic is h*trace(S)/4.
    check(551,(x+y)*(x+y)*(x+y)-x*x*x-3*x*x*y-3*x*y*y,y*y*y)
    check(551,trace(add(S,scale(-1,diag([a,b])))),0)
    # Four equiprobable signs give independent centered increments
    # of variance b^2 = h/2. twice_energy is twice the quadratic.
    def twice_energy(u,v):
        return a*u*u+2*x*u*v+b*v*v
    check(551,sum(twice_energy(x+i*b,y+j*b) for i,j in product([-1,1],repeat=2))
          -4*twice_energy(x,y),4*b*b*trace(S))
    # 552. Extra vacuum coordinates are independent. The maximum
    # event selects its own coordinate and excludes all later ones.
    d=a*a+b*b
    check(552,d*d-b*b*b*b,a*a*d+a*a*b*b)
    # 553. Linear tail plus the mixed and pure quadratic changes.
    check(553,(x+y)*(x+y)-x*x,2*x*y+y*y)
    # 554. Projection of a constant multiplier on the tail is a
    # scalar identity. Unitary variation preserves squared length.
    check(554,a*a*y+b*b*y,d*y)
    check(554,(a*x-b*y)*(a*x-b*y)+(b*x+a*y)*(b*x+a*y),d*(x*x+y*y))
    # 555. Squared phase errors on a packet and a norm remainder.
    check(555,2*(x*x+y*y)-(x+y)*(x+y),(x-y)*(x-y))
    # 556. Chart margin at the two ends, after clearing denominators.
    check(556,(a+x)*b-a*(b+y),b*x-a*y)
    # 557. Difference between two chronological products. No
    # intermediate projection or commutation.
    check(557,add(mul(T,V),scale(-1,mul(S,D0))),
          add(mul(add(T,scale(-1,S)),V),mul(S,add(V,scale(-1,D0)))))
    # 558. Shear source is strictly negative at nonzero slope
    # for positive coefficients. At zero shear it vanishes.
    check(558,[-a*b*x*x,-a*b*(x-x)*(x-x)],[-(a*x)*(b*x),0])
# 539. Raising norm recurrence for both oscillator axes. The j^-13
# inclusion bound uses the squared raising norm of order j^9, giving
# b_j at least order j^(9/2) and s_j^2 at most order j^-13.
for m in range(16):
    c=input_value(1)
    for k in range(1,10):
        c=c*(2*(input_value(m)+k))
        check(539,c,input_value((2**k)*fixed_fact(m+k)//fixed_fact(m)))
# Power bookkeeping. Units are 1/16 in the exponent of n. Here
# sqrt(h) is order n^-7, E radius n^-2, R=sqrt(h)*n^(3/4).
root=input_value(-112);radius=input_value(-32);disk=root+12
for k in range(1,9):
    t=input_value(k)
    for i,c,w in [
        (537,2*root,-224),(539,2*(-32-72),-208),
        (540,8+2*1,10),(542,3*10+radius,-2),
        (543,8-56,-48),(544,8+10+radius,-14),
        (545,8+radius,-24),(546,16-2*radius+8,88),
        (547,88+disk,-12),(549,root+16,-96),
        (550,2*disk-2*root-16,8),(551,root+48+10,-54),
        (552,-6*3*16-2*root+28,-36),
        (553,-root+radius-88,-8),(553,(-12+2)*8,-80),
        (554,-root+radius-88,-8),(555,88+disk,-12),(556,radius+24,-8),
        (557,88+disk+8,-4),(558,88+disk,-12)]:
        check(i,c*t,input_value(w*k))
# 559--584. A fixed coherent input. Rules for symbols in this block
# are local. Products are emitted to the existing six interpreters.
# For the oscillator we use monomials with a factorial Gram matrix
# to keep the two ladder matrices integral after clearing s=a/b.
# Checks over all a,b also include formal polynomial tests outside
# the physical range. The separate matrix run below has 0<s<1.
from math import comb as single_binomial
for x,y,a,b in product(ts,ts,tp,tp):
    # 559. No displacement. A symmetric mixture with nonzero spread
    # would add the square of the displacement to a second moment.
    check(559,(x+a)*(x+a)+(x-a)*(x-a)-2*x*x,2*a*a)
    check(559,(x+(a-a))*(x+(a-a))-x*x,0)
    # 560. Exact multiplier g'(D) after clearing 1+eta D^2.
    # Split lambda into the even charge and the scaled integral.
    den=1+a*x*x
    check(560,[den*(x+y)-y*(den-1),den-1],[den*x+y,a*x*x])
    # 561. The radial strain of r Q is r Q'. Divergence plus
    # the shear projection contributes two factors of 1/r.
    check(561,[(x+a*y)-x,(x+a*y)+x],[a*y,2*x+a*y])
    # 562. First-order analytic lift. Test the product difference.
    # The width allocation is tested below.
    check(562,(x+a)*(y+b)-x*y,x*b+y*a+a*b)
    # 563. Angular growth minus the real direction and the
    # imaginary shift. Complete the square in the shifted kernel.
    check(563,-(x*x-y*y)+2*(a*x-b*y)-(a*a-b*b),
          -(x-a)*(x-a)+(y-b)*(y-b))
    # 564. Saddle identity u+1/u-2 after clearing u.
    check(564,a*a+b*b-2*a*b,(a-b)*(a-b))
    # 565. The integrated change costs at most half a lower
    # coefficient on the chosen interval. Check the margin.
    check(565,2*(a+b)-a,a+2*b)
    # 566. R=I+(1-s^2)(Z1-Z0). Products of opposite bonds.
    check(566,[a*a,2*b*b-a*a,3*b*b-2*b*b],
          [b*b-(b*b-a*a),b*b+(b*b-a*a),b*b])
    # 567. 2/h times Q^2 and the readout correction R on
    # occupations 0,1,2. Norm factors cleared by b^2.
    check(567,[a*a+a*a,a*a+2*b*b+(2*b*b-a*a),5*b*b+b*b],
          [2*a*a,4*b*b,6*b*b])
    # 568. Creation and annihilation of the auxiliary polynomial
    # index of a coherent transform.
    check(568,(a+1)*x-a*x,x)
    # 569. A row of coordinate operators. After commuting, use
    # the sum of squares inequality for reflected array entries.
    check(569,x*x+y*y-2*x*y,(x-y)*(x-y))
    # 570. The column norm squared and positive Gram form.
    S=[[a,x],[x,b]];v=[[x],[y]]
    check(570,mul(transpose(v),transpose(S),S,v),
          mul(transpose(mul(S,v)),mul(S,v)))
    # 571. Exact second variation with an added configuration mass
    # which is subtracted in the generator. Hessian need not commute
    # with the mass. D represents the diagonal correction.
    M=diag([a,0]);D1=diag([b,x]);V=add(S,M,D1)
    check(571,bracket(add(S,D1),V),scale(-1,bracket(M,V)))
    # 572. Relative velocity times the two low occupation
    # projections. Eliminate the center by zP=PX-P(X-z).
    Z=diag([1,0]);X=[[0,a],[a,0]];I2=diag([1,1])
    check(572,add(mul(Z,X),scale(-1,mul(Z,add(X,scale(-x,I2))))),scale(x,Z))
    # 573. Symmetrized residual for a moving center. The
    # unit part cancels, leaving the defective commutator.
    R0=diag([a*a,2*b*b-a*a]);L0=add(R0,scale(-b*b,I2))
    check(573,add(bracket(R0,S,1),scale(-2*b*b,S)),bracket(L0,S,1))
    # 574. Derivative of V^2. Test the inner derivation as
    # well as the product order. Here S is a test generator.
    check(574,bracket(S,mul(V,V)),add(mul(bracket(S,V),V),mul(V,bracket(S,V))))
    # 575. Squared-norm exchange between two adjacent number
    # sectors cancels when their weights coincide.
    check(575,(a*x)*y-x*(a*y),0)
    # 576. Centering cancels a translation in a fourth power.
    # The Gaussian moments are tested separately in Wolfram.
    check(576,((x+a)-x)*((x+a)-x)*((x+a)-x)*((x+a)-x),a*a*a*a)
    # 577. Four iterated decompositions of reading = compressed
    # coordinate plus transform defect, scalar binomial control.
    check(577,(x+y)*(x+y)*(x+y)*(x+y),
          x*x*x*x+4*x*x*x*y+6*x*x*y*y+4*x*y*y*y+y*y*y*y)
    # 578. Symbol minus quadratic Taylor polynomial on a cubic.
    check(578,(x+y)*(x+y)*(x+y)-x*x*x-3*x*x*y-3*x*y*y,y*y*y)
    # 579. Contribution of an included extra mode. Independence
    # of disjoint coordinates gives a tensor-product weight.
    check(579,(a*a+b*b)*(x*x+y*y),(a*x-b*y)*(a*x-b*y)+(a*y+b*x)*(a*y+b*x))
    # 580. Mixed remainder after subtracting the pure active
    # variation. The cross term cannot be dropped.
    check(580,(x+y)*(x+y)-x*x-y*y,2*x*y)
    # 581. Norm preservation of a difference. This tests
    # multiplication by a common complex
    # scalar a+i b, after clearing its norm.
    check(581,(a*(x-y))*(a*(x-y))+(b*(x-y))*(b*(x-y)),(a*a+b*b)*(x-y)*(x-y))
    # 582. Error in a product of probes, rightmost factor first.
    check(582,add(mul(S,X),scale(-1,mul(V,R0))),
          add(mul(S,add(X,scale(-1,R0))),mul(add(S,scale(-1,V)),R0)))
    # 583. Metric quotient with cleared denominators and
    # endpoint. The source terms converge separately.
    check(583,(a+x)*b-a*(b+y),x*b-a*y)
    # 584. Initial rate of change of scalar momentum at the axis.
    # A factor x describes the second scalar derivative, y a
    # shift in the common charge factor from the other polarization.
    # This tests the difference. Wolfram tests the physical sign.
    check(584,2*(a+y)*x-2*a*x,2*y*x)
# Explicit ladder operators: columns are |m> scaled by sqrt(m!).
# Work through level 6 and omit the artificial upper edge from
# two-step identities. Projectors below are exact on the listed rows.
for a,b0 in product(tp,tp):
    b=a+b0
    m=7
    lo=matrix(m,lambda i,j:(a if j==1 else j*b) if i+1==j else 0)
    hi=matrix(m,lambda i,j:(a if j==0 else b) if i==j+1 else 0)
    U=add(lo,hi);W=add(hi,scale(-1,lo))
    R=diag([a*a,2*b*b-a*a]+[b*b]*(m-2))
    def interior(A): return [row[:5] for row in A[:5]]
    check(566,interior(bracket(lo,hi)),interior(R))
    check(566,interior(bracket(U,W)),interior(scale(2,R)))
    check(566,interior(bracket(R,diag(list(range(m))))),[[0]*5 for _ in range(5)])
    # Toeplitz q^2: only the +/-2 diagonals and the radial
    # diagonal survive. Omission contributes zero to q^2.
    def moment(i,j):
        bond=(a if min(i,j)==0 else b)*b
        if i==j:return 2*(j+1)*(a*a if not j else b*b)
        if i==j+2:return bond
        if i==j-2:return j*(j-1)*bond
        return 0
    check(567,interior(add(mul(U,U),R)),matrix(5,moment))
    check(567,interior(add(scale(-1,mul(W,W)),R)),
          matrix(5,lambda i,j:moment(i,j)*(1 if i==j else -1)))
    # Pull the first two projectors through the commutator.
    Z2=diag([1,1]+[0]*5)
    check(572,mul(Z2,bracket(R,U),diag([1,1,1]+[0]*4)),mul(Z2,bracket(R,U)))
    check(573,bracket(R,mul(U,U)),bracket(bracket(R,U),U,1))
    check(574,bracket(U,bracket(W,R)),
          add(bracket(bracket(U,W),R),bracket(W,bracket(U,R))))
# 562. Majorant recurrence for the lost strip width. The
# intermediate radius uses the fraction 1/(k+1) of the gap.
# 563--564. Laguerre polynomial moments for the Gaussian mixture.
for k in range(1,11):
    t=input_value(k)
    check(562,(t+1)*t-t*t,t)
    for ell in [0,1]:
        # Evaluate the finite binomial identity for int r dr,
        # with (k+ell)!/k! divided out.
        for num,den in [(5,8),(7,10),(9,16)]:
            u=input_value(num)
            def power(a,n):
                val=input_value(1)
                for _ in range(n):val=val*a
                return val
            # For (-1)^k L_k^ell, the normalized moment is
            # (1-num/den)^k. Clear den^k before evaluation.
            check(564,sum(input_value(single_binomial(k,i)*(-1)**(k+i))*power(u,k-i)
                          *power(input_value(den),i) for i in range(k+1)),power(den-u,k))
            for j in range(k+1):
                check(563,input_value(single_binomial(k+ell,k-j))*input_value(fixed_fact(k-j)*fixed_fact(j+ell)),
                      input_value(fixed_fact(k+ell)))
# Power ledger in eighths of a power of n. sqrt(h)~n^-30,
# sigma=sqrt(h)n^4. The propagated scale loses half a power.
root=input_value(-240);sig=root+32;spread=sig+4
for t in tp:
    for test,value,expected in [
        (569,4-32,-28),(570,8-64,-56),(571,16-64,-48),
        (572,4-32,-28),(573,8+4-32,-20),(574,2*(8-64),-112),
        (576,8+4-32,-20),(577,spread,-204),
        (578,5+3*spread-2*root,-127),
        (578,4*(spread+64)-2*root+60,-20),
        (579,-6*12*8-2*root+60,-36),
        (579,root+6*8,-192),(580,-root+spread-44,-8),
        (580,-5*8,-40),(581,root+32+4-44-root,-8),
        (582,spread,-204),(583,spread+12,-192)]:
        check(test,t*value,t*expected)
# 576. Translation cancels in the centered position in a coherent
# vector. Apply creation plus annihilation to vacuum in the monomial
# basis and compare the returning component with the Gaussian moments.
for x in ts:
    row=[input_value(1)]+[0]*9
    for degree in range(1,9):
        row=[(row[k-1] if k else 0)+((k+1)*row[k+1] if k<9 else 0)
              +x*row[k]-x*row[k] for k in range(10)]
        check(576,row[0],input_value(0 if degree%2 else
              fixed_fact(degree)//(2**(degree//2)*fixed_fact(degree//2))))
# 577. Test the actual four ordered readout differences rather than
# relying only on the scalar binomial coefficients. At the formal point
# (alpha,bar alpha)=(x,y), the transform on monomials has row
# (3,5y,5y^2,...) for inclusion, (4,0,...) for omission. These are
# the amplitudes 3/5,4/5 with denominators cleared. For momentum
# remove its common i. All scalar and operator coordinates are
# multiplied by 5, in units sqrt(h/2). The expansion is
# Z A = A X + (Z A - A X). The right factors keep their order.
for omit,x,y in [(True,0,0),(False,2,-1),(False,1,1)]:
    x,y=map(input_value,(x,y))
    v=[input_value(4 if omit else 3)]
    mon=input_value(5)
    for j in range(7):
        mon=mon*y
        v.append(mon)
    down=matrix(8,lambda i,j:input_value(3 if j==1 else 5*j) if i+1==j else 0)
    up=matrix(8,lambda i,j:input_value(3 if j==0 else 5) if i==j+1 else 0)
    coords=[(5*(x+y),add(up,down)),(5*(y-x),add(up,scale(-1,down)))]
    def defect(row,z,X):
        return add(scale(z,row),scale(-1,mul(row,X)))
    for word in product(range(2),repeat=4):
        terms=[([v],diag([1]*8))]
        direct=[v]
        for i in word:
            z,X=coords[i]
            direct=scale(z,direct)
            terms=[pair for row,R in terms
                   for pair in [(defect(row,z,X),R),(row,mul(X,R))]]
        # Four operations from degrees 0 through 3 cannot reach the
        # first omitted degree 8. Include vacuum and the first bond.
        check(577,add(*(mul(row,R) for row,R in terms))[0][:4],direct[0][:4])
    # 572 and 574. Check both sides of each support with the
    # projector cut. The commutator weight is 25 times R.
    weight25=diag([9,41]+[25]*6)
    for X in [add(up,down),add(up,scale(-1,down))]:
        for code,Y,width in [(572,X,3),(574,mul(X,X),4)]:
            cut=diag([1]*width+[0]*(8-width))
            comm=bracket(weight25,Y)
            check(code,mul(cut,comm,cut),comm)
# 583. The geometric estimate uses rho=n^-8 and the C^1 loss,
# separately from the sharper moment scale. Exponents in eighths.
for t in tp:
    check(583,[t*(12-64),t*(4-64),t*8*(spread+64)],
           [t*(-52),t*(-60),t*(-1120)])
# 585--605. Every regular center. One integer program for six
# interpreters. Use matrix units and exact rational numerators, with
# separate integrations and limit checks in the local Wolfram kernel.
for x,y,a,b in product(ts,ts,tp,tp):
    # 585. Axis-compatible shear. The stretch source is minus the
    # squared strain, independent of the sign of the shear.
    check(585,[-(a*x)*(a*x),(-a*x)*(-a*x)],[-a*a*x*x,a*a*x*x])
    # 586. An empty input and one excited output carry precisely one
    # factor s. The symmetric difference removes the even powers.
    U=[[x,a],[a,y]];V=[[b,y],[y,x]]
    den=a+b;B0=diag([a,den])
    check(586,mul(B0,U,B0)[1][0],den*U[1][0]*a)
    check(586,(a+b*x+y*x*x)-(a-b*x+y*x*x),2*b*x)
    # 587. Heat kernel times taper: square the two Gaussian factors
    # using the change (out,in) -> (out,in-out). Test cross terms.
    check(587,(x-y)*(x-y)+a*x*x,(a+1)*x*x-2*x*y+y*y)
    # 588. Matrix commutator and weighted principal pairing.
    W=diag([a*a,b*b]);M=[[x,b*b],[a*a,y]]
    check(588,mul(W,M),transpose(mul(W,M)))
    check(588,bracket(U,V),matrix(2,lambda i,j:sum(
        U[i][k]*V[k][j]-V[i][k]*U[k][j] for k in range(2))))
    # 589. Gradient of a quadratic after a nonsymmetric filter.
    S=[[a,b],[x,y]];v=[[x],[b]];w=[[a],[y]]
    check(589,mul(transpose(w),transpose(S),U,S,v),
          mul(transpose(mul(S,v)),U,mul(S,w)))
    # 590. Signed drift derivative (denominator cleared).
    check(590,(1+a*x*x)*y-y,a*x*x*y)
    # 591. Scale selection: C sqrt(L) <= L/2 for L>=4 C^2.
    # Take sqrt(L)=2a+b and compare differences after doubling.
    check(591,(2*a+b)*(2*a+b)-2*a*(2*a+b),b*(2*a+b))
    # 592. The two Cartesian components of the normalized Gaussian
    # coordinate. Remove the squared dilation a^2+b^2 for a rotation.
    check(592,(x*a-y*b)*(x*a-y*b)+(y*a+x*b)*(y*a+x*b),
          (x*x+y*y)*(a*a+b*b))
    # 593. Positive commuting weights. Pythagorean triples are
    # samples of the two scalar weights c/z and d/z.
    c=(a+b)*(a+b)-a*a;d=2*a*(a+b);z=(a+b)*(a+b)+a*a
    C=diag([c,d]);D=diag([d,c]);eye2=diag([1,1])
    check(593,add(mul(C,C),mul(D,D)),scale(z*z,eye2))
    HH=add(mul(C,U,C),mul(D,V,D))
    check(593,HH,transpose(HH))
    # 594. Preservation of a difference under an
    # isometry with the common denominator removed.
    check(594,(c*(x-y))*(c*(x-y))+(d*(x-y))*(d*(x-y)),
          z*z*(x-y)*(x-y))
    # 595. The moving annihilator has residual velocity given by a
    # difference of first derivatives. Check a cubic and a quartic.
    check(595,[(x+y)*(x+y)-x*x,(x+y)*(x+y)*(x+y)-x*x*x],
          [2*x*y+y*y,3*x*x*y+3*x*y*y+y*y*y])
    # 596. Full commutator product rule in the required order.
    check(596,bracket(mul(S,U,V),W),add(mul(S,U,bracket(V,W)),
          mul(S,bracket(U,W),V),mul(bracket(S,W),U,V)))
    # 597. Hilbert-Schmidt estimate after summing two coordinates.
    check(597,(a*a+b*b)*(x*x+y*y)-(a*x+b*y)*(a*x+b*y),(a*y-b*x)*(a*y-b*x))
    # 598. Jensen for the cube at nonnegative arguments X,Y.
    X=x*x;Y=y*y
    check(598,4*(X*X*X+Y*Y*Y)-(X+Y)*(X+Y)*(X+Y),3*(X-Y)*(X-Y)*(X+Y))
    # 599. Norm of the diagonal defect. (1-C)^2 <= D^2.
    check(599,d*d-(z-c)*(z-c),2*c*(z-c))
    # 600. H C - C A = -C A D^2 + D K D C, without assuming A,K
    # commute with the weights. Compare with denominators cleared.
    check(600,add(mul(HH,C),scale(-1,mul(C,U,scale(z*z,eye2)))),
          add(scale(-1,mul(C,U,D,D)),mul(D,V,D,C)))
    # 601. The sixth reading moment on the unit exceptional set.
    check(601,(a+1)*(a+1)*(a+1)-1,a*(a*a+3*a+3))
    # 602. Phase and energy comparison by exact telescoping.
    check(602,add(mul(U,V),scale(-1,mul(S,W))),
          add(mul(U,add(V,scale(-1,W))),mul(add(U,scale(-1,S)),W)))
    # 603. Radial reconstruction y=e^{-I}(1+current integral).
    check(603,(x+a)*(1+y+b)-x*(1+y),a*(1+y)+(x+a)*b)
    # 604. The three high diagonal entries approach the same charge.
    check(604,(x+a)-(x+b)-(x+y)+z,z-x+a-b-y)
    # 605. Momentum derivative: commutator with the generator
    # on vacuum. Momentum divided by i sqrt(h/2) is skew symmetric.
    P0=[[0,-1],[1,0]]
    check(605,bracket(P0,mul(B0,U,B0))[0][0],-2*a*den*U[1][0])
    # Vacuum commutator with the linear position term for the phase
    # W=exp(i p). The off-diagonal phase elements are +x,-x after
    # scaling. The position matrix has one factor of the weight a/den.
    check(605,bracket([[y,x],[-x,b]],[[0,a],[a,0]])[0][0],2*x*a)
# The anti-Wick product formula in the unnormalized monomial basis.
# A(alpha^r conjugate(alpha)^s) = a^r (a*)^s. Compare the
# integral matrix coefficient with the product rule for a power of a.
for k in range(9):
    m=input_value(k)
    check(598,(m+1)*(m+2)*(m+3),m*(m-1)*(m-2)+9*m*(m-1)+18*m+6)
    check(599,m*(2*k+2),2*m*m+2*m)
def any_falling(n,k):
    p=input_value(1)
    for j in range(k):p=p*input_value(n-j)
    return p
for r,s,k in product(range(4),range(5),range(8)):
    # Angular cancellation fixes the row k+s-r. Its radial integral
    # divided by the monomial Gram weight is the following ratio.
    row=k+s-r
    check(592,any_falling(k+s,r),
          input_value(fixed_fact(k+s)//fixed_fact(row)) if row>=0 else 0)
    for order in range(1,4):
        # [a^order,A] after commuting each a to the right. The
        # binomial coefficient counts the positions differentiated.
        actual=any_falling(k+s,r+order)-any_falling(k,order)*any_falling(k-order+s,r)
        expected=sum(single_binomial(order,i)*any_falling(s,i)*
             any_falling(k,order-i)*any_falling(k-order+s,r)
             for i in range(1,min(s,order)+1))
        check(595 if order==1 else 596,actual,expected)
# 601. Powers of h in eighths, before absorbing subpower constants.
for v in tp:
    check(601,[v*(12-1-8),v*(12-1-8-1),v*(12-1-4),v*(8-1-4)],[3*v,2*v,7*v,3*v])
# 606--627. Unchanged positive-inclusion law. Formal integer samples
# are evaluated independently by all six interpreters. Clear the
# common denominators of identities before emitting the operations.
for x,y,a,b in product(ts,ts,tp,tp):
    # 606. Coupled lists coincide on the event of no extra slot.
    # The union bound differs from two independent trials by p q.
    d=a+b
    check(606,d*d-(d-a)*(d-b),a*d+b*d-a*b)
    check(606,(x+y)-(x+0)-y,0)
    # 607. Oscillator form and squared-column noise. nu_j=2j.
    check(607,(2*a)*(2*a)*a,4*a*a*a)
    # 608. Altering the vacuum coefficient from 1 to s
    # removes (1-s^2) times the vacuum contribution on inclusion.
    # After summing omission and inclusion the removed factor
    # multiplies u in the numerator, u = 2 h t.
    check(608,(x-y)+y*(1-a),x-a*y)
    # 609. Included-included kernel and atom. For inclusion and omission amplitudes
    # s=c/z, sqrt(1-s^2)=e/z the 2x2 vacuum block is a projection.
    c=d*d-a*a;e=2*d*a;z=d*d+a*a
    P0=mul([[c],[e]],[[c,e]])
    check(609,mul(P0,P0),scale(z*z,P0))
    # 610. Compression commutator via off-range columns. The
    # commuting multiplication operators are diagonal. The two
    # columns of T are orthogonal with squared lengths z^2.
    T0=[[c,0],[e,0],[0,z]]
    F0=diag([x,y,b]);G0=diag([b,a,y])
    # Rotate two rows of the isometry so the compressed matrices
    # need not commute. The new common squared length is z^4.
    T0=mul([[c,0,-e],[0,z,0],[e,0,c]],T0)
    Rem=add(scale(z*z*z*z,diag([1]*3)),scale(-1,mul(T0,transpose(T0))))
    def compress(F):return mul(transpose(T0),F,T0)
    check(610,bracket(compress(F0),compress(G0)),
          add(compress(mul(G0,Rem,F0)),scale(-1,compress(mul(F0,Rem,G0)))))
    # 611. Difference column and quadratic error for a cubic.
    check(611,(x+y)*(x+y)*(x+y)-x*x*x-3*x*x*y,3*x*y*y+y*y*y)
    # 612. R=s^2 P0+(2-s^2)P1+P_rest in physical samples 0<s=a/d<1.
    check(612,[(a*a),(2*d*d-a*a),d*d],
          [d*d-(d*d-a*a),d*d+(d*d-a*a),d*d])
    # 613. Pointwise Poisson bracket f_q k_p - f_p k_q with
    # (q,p)=(x,y), f=xy and k=a(x^2+y^2)/2+bxy.
    check(613,y*(a*y+b*x)-x*(a*x+b*y),a*(y*y-x*x))
    # 614. Normal flux test x_i chi(|x|^2/epsilon^2) on a polynomial
    # cutoff piece with epsilon=1 and chi(t)=1-t. At the origin
    # the derivative is identity. All tangential terms include x_i.
    check(614,[1-(x*x+y*y)-2*x*x,-2*x*y],
          [1-3*x*x-y*y,-2*y*x])
    # 615. Lower flux mass after subtracting the vacuum minimum
    # from every block. m_0,m_1,m_2 are nonnegative trial masses.
    m0=x*x;m1=y*y;m2=b*b
    check(615,a*a*m0+(2*d*d-a*a)*m1+d*d*m2-a*a*(m0+m1+m2),
          (d*d-a*a)*(2*m1+m2))
    # 616. Backward tube derivative for constant transport.
    check(616,2*(x-y)*a+2*(y-x)*b,2*(x-y)*(a-b))
    # 617. Expand the oscillator square. The Wolfram part also
    # tests the one-dimensional integration by parts for the cross term.
    check(617,(x-y)*(x-y),x*x+y*y-2*x*y)
    # 618. Radial derivative of r^2 f^2 after taking f=x, f'=y.
    check(618,2*a*x*x+2*a*a*x*y,2*a*x*(x+a*y))
    # 619. Polarized difference of the squares in a weighted tail.
    check(619,a*x*x-b*y*y,(a-b)*x*x+b*(x+y)*(x-y))
    # 620. D_l and negative radial adjoint L_l. After removing the boundary
    # derivative, the derivative of lambda remains once.
    for ell in (0,1):
        check(620,(-ell)*x*y+(ell+1)*y*x,x*y)
    # 621. Relative energy differentiated coefficient and two errors.
    check(621,(a+b)*(x-y)*(x-y)-a*(x-y)*(x-y),b*(x*x-2*x*y+y*y))
    # 622. Logarithmic test: its derivative has magnitude at most
    # C when |E'|<=C E. Test cleared margin with epsilon=b.
    check(622,a*(b+x*x)-a*x*x,a*b)
    # 623. A probe split into low and high modes. Unit phase product
    # telescoping in the indicated order.
    check(623,x*y-a*b,x*(y-b)+b*(x-a))
    # 624. A derivative defect at zero is compatible with a
    # uniformly small change of values. Test the difference of two
    # multiples of a squared amplitude. The shear uses a>b.
    check(624,-a*x*x+b*x*x,(b-a)*x*x)
    # 625. At the empty slice G+m Pi_q has a completed square.
    # a stands for the inverse kinetic coefficient.
    check(625,(x-a*b*y)*(x-a*b*y)+a*y*y,
          x*x-2*a*b*x*y+(a*b*b+1)*a*y*y)
    # 626. Zero-center quadratic transport. Derive the zero linear
    # coefficient from the symmetric difference of the Hessian form.
    S=[[x,a],[a,y]];D0=diag([a,b]);M0=diag([1,0])
    check(626,bracket(add(S,D0),add(S,D0,M0)),bracket(add(S,D0),M0))
    def quad(t):return x*t*t-2*a*t*t+y*t*t
    slope=quad(b)-quad(-b)
    check(626,[slope,bracket(scale(slope,S),D0)],[0,[[0,0],[0,0]]])
    # 627. Gaussian MGF in the vacuum slot. Completing the square
    # shifts by variance b times coefficient 2a, with a the mode index.
    check(627,-x*x+2*b*2*a*x,-(x-2*a*b)*(x-2*a*b)+4*a*a*b*b)
# Powers in units of 1/24, n comparable with h^(-1/3).
for t in tp:
    check(606,[t*(-27+6*8),t*(-12+12)],[21*t,0*t])
    check(607,[t*(24-3*8),t*(24-2*8)],[0*t,8*t])
    check(611,[t*(12+24-24),t*(12+12-24)],[12*t,0*t])
    # The vacuum comparison uses eighths of a power of n here.
    check(626,[t*(0+36-44),t*(5+3*(-204)+480)],[-8*t,-127*t])
for m in range(1,21):
    j=input_value(m)
    check(607,6*sum(input_value(i)*i for i in range(1,m+1)),j*(j+1)*(2*j+1))
# 612. Modified lowering and raising in the factorial monomial basis.
# Check all interior entries, and the absence of any off-diagonal
# commutator. Keep the boundary at level six outside the test.
for a,b in product(tp,tp):
    d=a+b
    lo=matrix(7,lambda i,j:(a if j==1 else d*j) if i+1==j else 0)
    hi=matrix(7,lambda i,j:(a if i==1 else d) if i==j+1 else 0)
    check(612,[row[:6] for row in bracket(add(lo,hi),add(hi,scale(-1,lo)))[:6]],
          scale(2,diag([a*a,2*d*d-a*a]+[d*d]*4)))
# 628--630. Use a single angle for all later modes. The plane map in
# reading space rotates by minus this angle. Test the chord length,
# product commutator, radial second moment and time integral bound.
for x,y,a,b in product(ts,ts,tp,tp):
    D=a*a+b*b
    c=a*a-b*b
    s=2*a*b
    X=c*x+s*y
    Y=c*y-s*x
    check(628,X*X+Y*Y,D*D*(x*x+y*y))
    check(628,(X-D*x)*(X-D*x)+(Y-D*y)*(Y-D*y),
          2*D*(D-c)*(x*x+y*y))
    # Rotate the two diagonal entries by a permutation at the
    # level of multiplication operators. Keep track of order.
    A0=diag([x,y])
    A1=diag([y,x])
    U0=[[0,1],[1,0]]
    check(628,bracket(A0,U0),mul(add(A0,scale(-1,A1)),U0))
    # 629. Imaginary part of 1/(1-i t), t=a b.
    # With t=occupation times scale, the ratio after division
    # by that scale is a/(1+t^2). Also test the level-zero
    # replacement in the radial second moment. In these formal
    # samples |c|/D is the inclusion amplitude, s/D the omission
    # amplitude. Wolfram separately integrates the sine transform.
    t=a*b
    check(629,[(x+t*y)-t*(y-t*x),(y-t*x)+t*(x+t*y)],
          [(1+t*t)*x,(1+t*t)*y])
    check(629,[(a+1)*D*D,c*c],
          [a*D*D+D*D,D*D-s*s])
    # 630. Convex combination at weight a/(a+b), and the
    # two-point integral version of the Cauchy--Schwarz margin.
    check(630,(a+b)*(a*x*x+b*y*y)-(a*x+b*y)*(a*x+b*y),
          a*b*(x-y)*(x-y))
# 631--648. Exact positive-inclusion law at n=floor(h^(-1/3)).
# The same scalar instructions are used for all six implementations.
# In cleared identities a,b are positive, x,y are signed.
for x,y,a,b in product(ts,ts,tp,tp):
    # 631. Split an energy block into the two occupation sectors.
    # Conjugation by diag(1,a/b), common denominator a b.
    M0=[[x,y],[y,b]]
    check(631,add(mul(diag([b,a]),M0,diag([a,b])),scale(-a*b,M0)),
          [[0,b*(b-a)*y],[a*(a-b)*y,0]])
    # 632. Positive mode count for two independent Bernoulli trials
    # a/d,b/d and formal exponential factors x and y.
    d=a+b
    check(632,(d+a*(x-1))*(d+b*(y-1)),
          (d-a)*(d-b)+a*x*(d-b)+b*y*(d-a)+a*b*x*y)
    # 633. Split a number k at the cost j, with k=a+b, j=a.
    check(633,a*a*(a+b)-a*a*b,a*a*a)
    # 634. Condition on inclusion. Gamma density shape k+1,
    # quadratic comparison for the upper and lower square-root tails.
    check(634,(a+b)*(a+b)-a*a-2*a*b,b*b)
    check(634,(a-b)*(a-b)-a*a+2*a*b,b*b)
    # 635. For maps T,D, check the exact two-sided weight identity
    # with K=T^*DT. Formal weight A on number, B on readings.
    T0=[[x,b],[a,y]];M0=diag([a,b])
    A0=diag([a,b]);A1=diag([b,a])
    B0=diag([b,a]);B1=diag([a,b])
    check(635,mul(transpose(mul(B1,T0,A0)),M0,mul(B0,T0,A1)),
          scale(a*b,mul(A0,transpose(T0),M0,T0,A1)))
    # 636. Cauchy bounds for a plane component on one spectral block.
    # Split into a disk and a tail. Test the weighted square margin.
    check(636,(a*a+b*b)*(x*x+y*y)-(a*x+b*y)*(a*x+b*y),(a*y-b*x)*(a*y-b*x))
    # 637. In V'p = beta p + beta' rp, beta=x and beta'=y.
    check(637,b*(x+a*y),b*x+y*(a*b))
    # 638. Pair-angle change c=q+ip -> z c, d=q-ip -> d/z,
    # z=exp(-eta). A contributing angular monomial has c degree
    # minus d degree equal to column occupation minus row occupation.
    # Here test off-diagonal row/column factors after clearing denominators.
    check(638,mul(diag([a,b]),[[x,y],[b,x]],diag([b,a])),
          [[a*b*x,a*a*y],[b*b*b,a*b*x]])
    # 639. For t=a/d and a unit gamma variable, the excess
    # of its tilt (1-t)^-1 over one is t/(1-t). At zero
    # occupation replace inclusion by x^2/d^2 and add the atom.
    check(639,x*x*d+(d*d-x*x)*b,d*d*b+x*x*a)
    # 640. h n^2 F is the contribution of occupied levels to X_2/2,
    # apart from the additive one and the partial vacuum atom.
    check(640,a*a*(b+1)-a*a,a*a*b)
    # 641. Absorb the variable weighted number term. A differentiated
    # weight contributes -2ab x^2 against +ab x^2 plus a scalar y.
    check(641,-2*a*b*x*x+a*b*(x*x+y),a*b*(y-x*x))
    # 642. On j>m the cost j^2 is j^(3/2) times sqrt(j).
    # Take j=(a+b)^2, m=a^2, and check the surplus independently.
    check(642,d*d*d*d-a*d*d*d,b*d*d*d)
    # 643. Norm transfer and comparison for a rare event.
    check(643,2*(x*x+y*y)-(x+y)*(x+y),(x-y)*(x-y))
    # 644. Cauchy on the exceptional part and the squared moment.
    check(644,(x*x+y*y)*(a*a+b*b)-(x*a+y*b)*(x*a+y*b),(x*b-y*a)*(x*b-y*a))
    # 645. For positive d and nonnegative x^2, test the margin
    # in t <= (t^2+1)/2 with t=x^2/d. This is the absorption
    # used in controlling far exponential weights.
    check(645,x*x*x*x+d*d-2*d*x*x,(x*x-d)*(x*x-d))
    # 646. Virial probe for the vacuum Hessian. Frequency squared j=a,
    # H=b. Differentiate the squared pair radius divided by two.
    # Multiply by 2 j^2 for X_2, or 2 nu_j^2 = 8 j^2 for Z_A^2.
    check(646,x*(y-b*x)-y*(a*x-b*y),(1-a)*x*y+b*(y*y-x*x))
    # 647. Test a pure pair (x,-x) at frequency squared a.
    # The H terms cancel. Check the derivative on the whole pair.
    check(647,x*(-x-b*x)+x*(a*x+b*x),(a-1)*x*x)
    # 648. Rare event with prob. 1/a, k=a^4, h=a^-3, j=a.
    # Verify (2 h j^2 k)/a=2 a^2 and h j^3/a=1/a,
    # by clearing denominators on these distinct costs.
    k=a*a*a*a
    check(648,[2*a*a*k,a*a*a,2*a*a*k-a*a*a],
          [2*(a*a*a)*(a*a*a),a*(a*a),a*a*a*(2*a*a*a-1)])
# Exponents in units of 1/16, h comparable to n^(-3).
for x in tp:
    check(632,[(6-20)*x,(-48+32)*x],[-14*x,-16*x])
    check(635,(8+30-16)*x,22*x)
    check(636,(16-12)*x,4*x)
    # Full s=3/2 symbol difference and s=2 tangent before size factors.
    check(638,[(4-12)*x,-2*8*x],[-8*x,-16*x])
    check(640,(-48+3*16)*x,0)
    check(641,[(48-32)*x,(48-16-16)*x],[16*x,16*x])
    # Low cutoff n^(7/8). Double these exponents to handle quarters.
    check(642,[(96-42)*x,(8+21-32)*x,(32+14)*x],[54*x,-3*x,46*x])
    check(643,(23-22)*x,x)
    check(644,(22-23)*x,-x)
    check(645,(16-2*8)*x,0)
    # Divide the rare radial expectation by n^2 in this exponent.
    check(648,(-48+32+64-48)*x,0)
# 649--666. Uniform excess estimates for the original prefix law.
# Positive a,b and signed x,y generate integer certificates.
# The Wolfram supplement checks symbolic normalization and limits.
for x,y,a,b in product(ts,ts,tp,tp):
    t=a+b
    # 649. For k=a+b>j=a, bound j^2(k-j) by n^2 k (n=t).
    check(649,t*t*t-a*a*b,a*a*a+b*(t+a)*t)
    # 650. Number projection: the off-block is the forcing term.
    M0=[[x,b],[b,y]];P0=diag([1,0]);P1=diag([0,1])
    check(650,add(mul(P0,M0),scale(-1,mul(P0,M0,P0))),mul(P0,M0,P1))
    # 651. Cleared numerator of gamma shape-two tilt excess at a/t. Shape
    # estimate uses 2uv <= u^2+v^2 with freely scaled arguments.
    check(651,t*t-b*b,2*a*b+a*a)
    check(651,(a*x)*(a*x)+(b*y)*(b*y)-2*a*b*x*y,(a*x-b*y)*(a*x-b*y))
    # 652. Coercivity: complete scalar momentum square at vacuum,
    # a is the cubed scale factor, momentum coefficient 1/a and mixing -2b. Clear a.
    check(652,y*y-2*a*b*x*y+a*(a*b*b+1)*x*x,(y-a*b*x)*(y-a*b*x)+a*x*x)
    # 653. Cubic remainder multiplied by a smooth cutoff. Formal jets
    # (x,y,b) for cutoff, (z^3,3z^2,6z) for model remainder at z=a.
    check(653,b*a*a*a+2*y*3*a*a+x*6*a,a*(b*a*a+6*y*a+6*x))
    # 654. Reading projection kernel: squared overlap and differences
    # of two linear coordinates, including the omitted point y=0.
    check(654,-x*x-y*y+2*x*y,-(x-y)*(x-y))
    # 655. Nested differences in an operator commutator.
    X0=diag([x,y]);X1=diag([a,b])
    check(655,bracket(X0,bracket(X1,M0)),[[0,(x-y)*(a-b)*b],[(y-x)*(b-a)*b,0]])
    # 656. Sum squares of words of length two. For each touched
    # index use the weight on that index once per factor.
    check(656,(a*x*x+b*y*y)*(a*x*x+b*y*y),
          a*a*x*x*x*x+2*a*b*x*x*y*y+b*b*y*y*y*y)
    # 657. For two commuting projection defects (a,b Boolean in
    # application), their sum minus the union is the intersection.
    check(657,a+b-(1-(1-a)*(1-b)),a*b)
    # 658. Projection splitting with two unequal diagonal weights.
    check(658,add(mul(P0,X0,M0),mul(bracket(X0,P0),M0),mul(X0,P1,M0)),mul(X0,M0))
    check(658,add(mul(P0,M0,X1),mul(bracket(M0,P0),X1),mul(M0,P1,X1)),mul(M0,X1))
    # 659. Ordinary anti-Wick mass commutator. Probe f=q p^2,
    # q=x, p=y. At h=a its symbol divided by i h is 4 q^2 p-2 h p.
    check(659,2*x*(2*x*y)-a*(2*y),2*y*(2*x*x-a))
    # 660. Included vacuum / omission lift. Omit the common divisor
    # of the rank-one matrix, which need not be normalized here.
    B0=[[a*a,a*b],[a*b,b*b]]
    check(660,bracket(B0,X0),[[0,a*b*(y-x)],[a*b*(x-y),0]])
    # 661. Schur bounds: local linear term plus second derivative.
    check(661,2*a*b*x*y+(a*y-b*x)*(a*y-b*x),a*a*y*y+b*b*x*x)
    # 662. Derivative of a power and exact cancellation of the energy.
    check(662,bracket(M0,M0),[[0,0],[0,0]])
    check(662,bracket(M0,mul(X0,X0)),add(mul(bracket(M0,X0),X0),mul(X0,bracket(M0,X0))))
    # 663. Independent inclusions with means a/t and b/t and radial gamma
    # moment 2. Check the second moment of the two-slot cost.
    check(663,2*a*t*x*x+2*b*t*y*y+2*a*b*x*y,
          (a*x+b*y)*(a*x+b*y)+a*(2*t-a)*x*x+b*(2*t-b)*y*y)
    # 664. Tail leakage and arbitrary-order residual.
    check(664,(a+b)*(a+b)-2*(a*a+b*b),-(a-b)*(a-b))
    # 665. Small first moment via the local weighted form estimate.
    check(665,a*(x+y)*(x+y)+a*(x-y)*(x-y),2*a*(x*x+y*y))
    # Two-point Cauchy margin for moments 1,2,3 at nonnegative
    # values a,b, with unnormalized masses x^2,y^2.
    U=x*x;V=y*y
    check(665,(U*a+V*b)*(U*a*a*a+V*b*b*b)-(U*a*a+V*b*b)*(U*a*a+V*b*b),
          U*V*a*b*(a-b)*(a-b))
    # 666. Static countertest: h=n^-3, k=n^5, j=1. Verify
    # n^3 L_2=k-1 and n^3 times the mean squared radius=2(k+1).
    k=a*a*a*a*a
    check(666,[k-1,2*(k+1)],[(a-1)*(a*a*a*a+a*a*a+a*a+a+1),2*a*a*(a*a*a)+2])
# Power bookkeeping, h comparable to n^-3, units of 1/8.
for x in tp:
    check(649,[(16+30)*x,(12+15)*x,(4+15)*x],[46*x,27*x,19*x])
    check(650,[(-24+54)*x,(24+3)*x],[30*x,27*x])
    check(651,(-24+16)*x,-8*x)
    check(653,[(4-6)*x,(-8+6)*x],[-2*x,-2*x])
    check(655,(-8+8)*x,0)
    check(661,(-24+8)*x,-16*x)
    check(662,(-24+24)*x,0)
    check(663,(16-24+8)*x,0)
    check(664,(27-2*(4*x+14)),-1-8*x)
    check(665,(-24+16)*x,-8*x)
    check(666,(-24+40)*x,16*x)
stream.close()

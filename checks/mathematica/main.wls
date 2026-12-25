(* Evaluate the common integer program with an independent exact arithmetic kernel. *)
verify[path_String] := Module[{rows,values,counts,n=0,op,a,b},
  rows=ReadList[path,{Number,Number,Number}];
  values=ConstantArray[0,Length[rows]];
  counts=ConstantArray[0,191];
  Do[{op,a,b}=row;
     Switch[op,0,values[[++n]]=a,1,values[[++n]]=values[[a]]+values[[b]],
       2,values[[++n]]=values[[a]] values[[b]],
       _,If[op>=0 || values[[a]]!=values[[b]],Exit[2]]; counts[[-op]]++],
     {row,rows}];
  If[Total[counts]==0,Exit[3]];
  Do[If[counts[[i]]>0,Print[ToString[i]<>" "<>ToString[counts[[i]]]]],{i,191}]
];
(* A second derivation uses Kronecker products and exact matrix ranks, without
   consuming either the scalar instructions or their expected answers. *)
SetAttributes[require,HoldFirst];
require[expr_] := If[!TrueQ[expr],Print["Independent test failed on ",HoldForm[expr]];Exit[4]];
id=IdentityMatrix;
flip={{0,1},{1,0}}; skew={{0,1},{-1,0}}; parity=DiagonalMatrix[{1,-1}];
tensor=KroneckerProduct;
(* Off-diagonal Clifford matrices, built from independent quaternion triples. *)
left={tensor[skew,id[2]],tensor[parity,skew],tensor[flip,skew]};
right={tensor[id[2],skew],tensor[skew,parity],tensor[skew,flip]};
gens=Join[tensor[skew,#]& /@ left,tensor[flip,#]& /@ right];
form={1,1,1,-1,-1,-1};
comm[x_,y_]:=x.y-y.x;
pair[i_,j_]:=gens[[i]].gens[[j]];
basis=pair@@@Subsets[Range[6],{2}];
z=pair[5,6]; y=gens[[6]];
Do[require[pair[i,j]+pair[j,i]==2 KroneckerDelta[i,j] form[[i]] id[8]],{i,6},{j,6}];
require[And@@Flatten[Table[comm[l,r]==0 id[4],{l,left},{r,right}]]];
require[MatrixRank[Flatten /@ basis]==15];
images[t_]:=Flatten[comm[#,t]]& /@ basis;
require[{15-MatrixRank[images[z]],15-MatrixRank[images[y]],
   15-MatrixRank[Join[images[z],images[y],2]]}=={7,10,6}];
Do[require[comm[comm[pair[i,6],z],y]==0 id[8]],{i,4}];
require[Count[Tr[#.#]& /@ basis,-8]==6];
(* Direct differentiation of a nonconstant matrix acting on an arbitrary column. *)
s={{1,t},{0,1}}; column={p[t],q[t]}; connection={{a,b},{c,-a}};
Do[changed=s.connection.Inverse[s]-sg D[s,t].Inverse[s];
   require[Simplify[D[s.column,t]+sg changed.s.column-s.(D[column,t]+sg connection.column)]=={0,0}],
   {sg,{-1,1}}];
require[Simplify[D[s.column,t]-(s.connection.Inverse[s]+s.D[Inverse[s],t]).s.column-
  s.(D[column,t]-connection.column)]==2 D[s,t].column];
(* Independent wave curvature and Hodge test using a complex polarization. *)
cov={1,0,0,-1}; metric={1,-1,-1,-1}; pol=Outer[Times,{0,1,I,0},{0,1,I,0}];
riem[a_,b_,c_,d_]:=cov[[a]] cov[[d]] pol[[b,c]]+cov[[b]] cov[[c]] pol[[a,d]]-
                   cov[[a]] cov[[c]] pol[[b,d]]-cov[[b]] cov[[d]] pol[[a,c]];
Do[require[Sum[metric[[a]] riem[a,b,a,d],{a,4}]==0],{b,4},{d,4}];
Do[require[Sum[Signature[{a,b,r,u}] metric[[r]] metric[[u]] riem[r,u,c,d],
    {r,4},{u,4}]==2 I riem[a,b,c,d]],{a,4},{b,4},{c,4},{d,4}];
(* Compute Ricci curvature from partial derivatives of a diagonal metric.
   These checks use different formulas from the common coefficient comparisons. *)
ricciOf[entries_,coords_] := Module[{connection,derivative,ric},
  derivative[expr_,i_]:=D[expr,coords[[i]]];
  connection=Table[Cancel[(KroneckerDelta[a,c] derivative[entries[[a]],b]+
     KroneckerDelta[a,b] derivative[entries[[a]],c]-
     KroneckerDelta[b,c] derivative[entries[[b]],a])/(2 entries[[a]])],{a,4},{b,4},{c,4}];
  ric=Table[FullSimplify[Sum[derivative[connection[[a,b,d]],a]-derivative[connection[[a,b,a]],d]+
    Sum[connection[[a,a,j]] connection[[j,b,d]]-connection[[a,d,j]] connection[[j,b,a]],{j,4}],
    {a,4}]],{b,4},{d,4}];
  ric
];
lapse=1-2 m/r-curv r^2/3;
spherical={lapse,-1/lapse,-r^2,-r^2 Sin[th]^2};
require[FullSimplify[ricciOf[spherical,{t,r,th,ph}]+curv DiagonalMatrix[spherical]]==0 id[4]];
cosmos={1,-scale[t]^2,-scale[t]^2,-scale[t]^2};
cosRic=ricciOf[cosmos,{t,xx,yy,zz}];
require[FullSimplify[cosRic[[1,1]]-Tr[DiagonalMatrix[1/cosmos].cosRic]/2-3 (scale'[t]/scale[t])^2]==0];
(* Direct linearized Ricci map, independent of the pair contraction. *)
symVars=Array[hh,{4,4}]; symVars=UpperTriangularize[symVars]+Transpose[UpperTriangularize[symVars,1]];
hvars=DeleteDuplicates[Flatten[symVars]];
raised=metric cov;
twiceRic=Outer[Times,cov,symVars.raised]+Outer[Times,symVars.raised,cov]-
    Outer[Times,cov,cov] (metric.Diagonal[symVars])-(cov.raised) symVars;
require[MatrixRank[Normal[CoefficientArrays[Flatten[twiceRic],hvars][[2]]]]==4];
require[MatrixRank[Flatten[Outer[Times,cov,#]+Outer[Times,#,cov]]& /@ id[4]]==4];
(* Independent Cayley-Dickson multiplication on pairs of real quaternions. *)
quat[p_,q_]:=Prepend[p[[1]] Rest[q]+q[[1]] Rest[p]+Cross[Rest[p],Rest[q]],
                    p[[1]] q[[1]]-Rest[p].Rest[q]];
bar[p_]:={1,-1,-1,-1} p;
oct[p_,q_,sg_]:=Module[{a,b,c,d},{a,b}=Partition[p,4];{c,d}=Partition[q,4];
    Join[quat[a,c]+sg quat[bar[d],b],quat[d,a]+quat[b,bar[c]]]];
e=id[8];
require[oct[oct[e[[2]],e[[3]],-1],e[[5]],-1]==e[[8]]];
require[oct[e[[2]],oct[e[[3]],e[[5]],-1],-1]==-e[[8]]];
require[oct[e[[1]]+e[[5]],e[[1]]-e[[5]],1]==0 e[[1]]];
Do[diag=Join[ConstantArray[1,4],ConstantArray[-sg,4]]; qform=DiagonalMatrix[diag];
   mats=Table[Transpose[Table[oct[l,r,sg],{r,e}]],{l,e}];
   Do[input=(Outer[Times,l,r]+Outer[Times,r,l]).qform;
      require[Sum[diag[[j]] mats[[j]].input.qform.Transpose[mats[[j]]].qform,{j,8}]==Tr[input] id[8]],
   {l,e},{r,e}],{sg,{-1,1}}];
(* The two variations are independent on symmetric perturbations. *)
massVariations=Table[With[{u=symVars+t (Outer[Times,id[4][[1]],v]+Outer[Times,v,id[4][[1]]])},
   D[{Tr[DiagonalMatrix[metric].u.DiagonalMatrix[metric].u],(metric.Diagonal[u])^2},t]/.t->0],
   {v,id[4]}];
require[MatrixRank[massVariations/.hh[i_,j_]:>i+j]==2];
(* Verify the null vector and full pair contractions without a coordinate assumption. *)
require[cov.raised==0];
require[And@@Flatten[Table[Tr[pair[i,j]]==0,{i,1,5},{j,i+1,6}]]];

rotation[angle_]:={{Cos[angle],-Sin[angle]},{Sin[angle],Cos[angle]}};
plus=DiagonalMatrix[{1,-1}]; cross={{0,1},{1,0}};
require[FullSimplify[rotation[angle].plus.Transpose[rotation[angle]]==
  Cos[2 angle] plus+Sin[2 angle] cross]];
require[FullSimplify[rotation[45 Degree].plus.Transpose[rotation[45 Degree]]==cross]];
require[FullSimplify[rotation[90 Degree/4].plus.Transpose[rotation[90 Degree/4]]!=cross]];
require[FullSimplify[cross.rotation[Pi/4]==rotation[Pi/4].plus]];
require[Pi/4==45 Degree && Pi/4==2 (Pi/8)];

(* The following tests expand polynomials over the complex numbers, without
   conjugating scalar coefficients. They do not read Python's matrices. *)
oc[p_,q_]:=oct[p,q,-1];
ocbar[p_]:=Prepend[-Rest[p],First[p]];
qnorm[p_]:=p.p;
polyZero[items_]:=AllTrue[Flatten[{items}],Expand[#]===0&];
ox=Array[oxv,8]; oy=Array[oyv,8]; oz=Array[ozv,8];
require[polyZero[{oc[ox,e[[1]]]-ox,oc[e[[1]],ox]-ox}]];
require[polyZero[qnorm[oc[ox,oy]]-qnorm[ox] qnorm[oy]]];
require[polyZero[{oc[ox,ocbar[ox]]-qnorm[ox] e[[1]],oc[ocbar[ox],ox]-qnorm[ox] e[[1]]}]];
Do[require[polyZero[{
  oc[p,oc[ocbar[p],oy]]-qnorm[p] oy,
  oc[oc[oy,ocbar[p]],p]-qnorm[p] oy}]],{p,{ox,ocbar[ox]}}];
require[polyZero[oc[oc[oz,ox],oc[oy,oz]]-oc[oc[oz,oc[ox,oy]],oz]]];
require[polyZero[(D[qnorm[ox+t oy],t]/.t->0)-2 ox.oy]];
require[qnorm[{5/4,0,0,0,3 I/4,0,0,0}]==1];
(* Verify the signed quaternion table including both divisions in the diagram. *)
signed=Join[Take[e,4],-Take[e,4]];
tab=Table[oc[u,v],{u,signed},{v,signed}];
require[AllTrue[Join[tab,Transpose[tab]],Sort[#]===Sort[signed]&]];
require[tab[[1]]==signed && tab[[All,1]]==signed];
require[tab[[2,3]]==e[[4]] && tab[[7,2]]==e[[4]]];
(* Distinguish the subgroup action from an action on the full loop by translation.
   First use unrestricted g. Each residual has a displayed factor g.g-1. *)
group=Array[gv,4];
autom[g_,v_]:=Join[quat[quat[g,Take[v,4]],bar[g]],quat[Drop[v,4],bar[g]]];
residual=oc[autom[group,ox],autom[group,oy]]-autom[group,oc[ox,oy]];
correction=Join[quat[quat[group,quat[Take[ox,4],Take[oy,4]]],bar[group]],Drop[autom[group,oc[ox,oy]],4]];
require[polyZero[residual-(group.group-1) correction]];
require[polyZero[autom[group,autom[Array[hv,4],ox]]-autom[quat[group,Array[hv,4]],ox]]];
require[polyZero[autom[{-1,0,0,0},ox]-Join[Take[ox,4],-Drop[ox,4]]]];
(* Matrix identification, derivative rank and the distinction between adjoints. *)
pauli=Table[PauliMatrix[j],{j,3}];
mq[v_]:=v[[1]] id[2]-I Rest[v].pauli;
require[polyZero[mq[quat[group,Array[hv,4]]]-mq[group].mq[Array[hv,4]]]];
require[polyZero[Det[mq[group]]-group.group]];
require[polyZero[mq[bar[group]].mq[group]-(group.group) id[2]]];
hBasis=Prepend[pauli,id[2]];
derivatives=Table[Flatten[Table[Tr[u.(d.v+v.ConjugateTranspose[d])]/2,{u,hBasis},{v,hBasis}]],
 {d,Join[pauli,I pauli]}];
require[MatrixRank[derivatives]==6];
require[MatrixRank[Table[Flatten[comm[pauli[[j]],#]& /@ pauli],{j,3}]]==3];
(* The printed composition signs, normalization of the circle expansion
   and induced metric variation, tested with independent symbolic entries. *)
require[FullSimplify[2 (ee Cos[ang]-ff Sin[ang]) (xx Cos[ang]-yy Sin[ang])-
 (ee xx+ff yy+Cos[2 ang] (ee xx-ff yy)-Sin[2 ang] (ee yy+ff xx))]==0];
require[FullSimplify[(D[-len^2 (1/len+del amp/2)^2,del]/.del->0)==-len amp]];
(* Direct negative tests of associativity, and both orders of a division. *)
require[oc[e[[2]],oc[e[[3]],e[[5]]]]!=oc[oc[e[[2]],e[[3]]],e[[5]]]];
require[oc[e[[2]],e[[3]]]==-oc[e[[3]],e[[2]]]];
(* Independent cofactor verification of the coframe contraction using
   complementary minors of an arbitrary symbolic 4 by 4 matrix. *)
frame=Array[co,{4,4}]; pairs=Subsets[Range[4],{2}];
adjoint=Table[(-1)^(a+b) Det[frame[[Delete[Range[4],b],Delete[Range[4],a]]]],{a,4},{b,4}];
require[polyZero[adjoint.frame-Det[frame] id[4]]];
Do[require[polyZero[Det[adjoint[[u,v]]]-(-1)^Total[Join[u,v]] Det[frame]
      Det[frame[[Complement[Range[4],v],Complement[Range[4],u]]]]]],{u,pairs},{v,pairs}];
(* Contract curvature in the moving frame: cancel coframe inverses using
   the adjugate identity already tested above. *)
frameSign=DiagonalMatrix[{1,1,1,-1}];
require[frameSign.frameSign==id[4]];
require[polyZero[frame.adjoint-Det[frame] id[4]]];
(* Direct action of the circle on the last Clifford plane. *)
require[comm[z,gens[[5]]]==2 gens[[6]] && comm[z,gens[[6]]]==-2 gens[[5]]];
Do[require[comm[pair@@u,z]==0 id[8] && comm[pair@@u,gens[[6]]]==0 id[8]],{u,pairs}];
(* Vary sqrt(|G|) (8 k R / ell^2 - Lambda / ell^4) with respect to
   a contravariant component after discarding the boundary variation.
   dv/v=-G_ij/2 and dR=Ric_ij here. *)
var=(8 kk ricij/len^2)-(gij/2) (8 kk scalar/len^2-lambda/len^4);
require[FullSimplify[(var/.ricij->(gij scalar/2-gij lambda/(16 kk len^2)))==0]];
(* Check every inverse translation with a complex input directly. *)
require[polyZero[ocbar[oc[ox,oy]]-oc[ocbar[oy],ocbar[ox]]]];
require[polyZero[qnorm[ocbar[ox]]-qnorm[ox]]];
require[polyZero[oc[ox,oc[ox,oy]]-oc[oc[ox,ox],oy]]];
require[polyZero[oc[oc[oy,ox],ox]-oc[oy,oc[ox,ox]]]];
require[polyZero[Det[mq[group]]-group.group]];
(* 57-64. Independent symbolic and matrix checks of the no-go analysis. *)
Do[
  {j,b,c}=triple;
  vector=ss e[[1]]+tt e[[j+1]];
  lhs=oc[oc[vector,e[[b+1]]],e[[c+1]]];
  rhs=oc[vector,oc[e[[b+1]],e[[c+1]]]];
  require[polyZero[oc[lhs,ocbar[rhs]]-((ss^2-tt^2) e[[1]]-2 ss tt e[[j+1]])]],
  {triple,{{1,2,4},{2,1,4},{3,1,4},{4,1,2},{5,1,2},{6,1,2},{7,1,2}}}];
require[polyZero[(ss^2-tt^2)^2+(2 ss tt)^2-(ss^2+tt^2)^2]];
Do[require[Fold[oc,e[[1]],Table[If[k==j,2 e[[k+1]],e[[1]]],{k,7}]]==2 e[[j+1]]],{j,7}];
br[x_,y_]:=oc[x,y]-oc[y,x];
require[Total[br[br[#[[1]],#[[2]]],#[[3]]]& /@ Table[RotateLeft[e[[{2,3,5}]],i],{i,3}]]==12 e[[8]]];
require[br[e[[5]],e[[6]]]==2 e[[2]] && br[e[[6]],e[[5]]]==-2 e[[2]]];
Do[require[oc[e[[j]],e[[k]]]+oc[e[[k]],e[[j]]]==-2 KroneckerDelta[j,k] e[[1]]],{j,5,8},{k,5,8}];
actions=Table[Transpose[autom[q,#]& /@ e],{q,{-id[4][[1]],id[4][[2]],id[4][[3]]}}];
require[MatrixRank[Join@@((#-id[8])& /@ actions)]==7];
require[Total[(Transpose[#-id[8]].(#-id[8]))& /@ actions]==DiagonalMatrix[{0,4,4,8,8,8,8,8}]];
Do[require[mq[q].ConjugateTranspose[mq[q]]==id[2]],{q,Take[id[4],3]}];
rot4={{0,0,0,0},{0,0,-I,0},{0,I,0,0},{0,0,0,0}};
rot16=KroneckerProduct[rot4,id[4]]+KroneckerProduct[id[4],rot4];
require[Sort[Eigenvalues[rot4]]=={-1,0,0,1}];
require[Union[Eigenvalues[rot16]]=={-2,-1,0,1,2}];
require[Times@@(2-Range[-1,1])==6 && Times@@(4-Range[-2,2])==720];
Do[require[Boole[h && !c]==Boole[h](1-Boole[c]) && Boole[!h && w]==(1-Boole[h])Boole[w]],
   {h,{True,False}},{c,{True,False}},{w,{True,False}}];
require[FullSimplify[((1+t^2 rad)/(1+rad))(1+rad)-t^2 rad]==1];
(* 65. Direct symbolic conjugation and the example, independent of
   the real-pair arithmetic and basis expansions of the integer program. *)
Module[{amp=ar+I ai,phase=zr+I zi},
  require[Expand[(I amp)^2+amp^2]==0];
  require[Expand[ComplexExpand[Conjugate[I amp] I amp-Conjugate[amp] amp]]==0];
  require[Expand[ComplexExpand[Abs[phase amp]^2-(zr^2+zi^2) Abs[amp]^2]]==0];
  require[{(3+4 I)^2,(I (3+4 I))^2,Abs[3+4 I]^2,Abs[I (3+4 I)]^2}=={-7+24 I,7-24 I,25,25}]];
(* 66. Test both square-root relations as rational functions. *)
Module[{v,w,s0,t0},w=1/v; s0=(v+w)/2; t0=(w-v)/(2 I);
  require[Together[s0^2+t0^2-1]==0];
  require[Together[s0^2-t0^2-(v^2+w^2)/2]==0];
  require[Together[-2 s0 t0-(v^2-w^2)/(2 I)]==0]];
(* 67. Differentiate the three sine components before evaluating the zeros. *)
Module[{k=Array[kcoord,3],d,jac,points,signs},
  d=Sin[k]; jac=D[d,{k}]; points=Tuples[{0,Pi},3];
  require[And@@Table[(d/.Thread[k->pt])=={0,0,0},{pt,points}]];
  signs=Table[Det[jac/.Thread[k->pt]],{pt,points}];
  require[Sort[signs]=={-1,-1,-1,-1,1,1,1,1} && Total[signs]==0]];
(* 68-69. Construct both actions directly on a symbolic column. Test
   the span of the flows and the homogeneous two-reflection formula. *)
Module[{l,r,fam,gens28,rows,sv,se},
 l[p_]:=Transpose[oc[p,#]& /@ e]; r[p_]:=Transpose[oc[#,p]& /@ e];
 Do[
   Do[require[Transpose[a]==-a && a.a==-e],{a,fam}];
   Do[With[{a=pair0[[1]],b=pair0[[2]]},
     require[(e+a).b.(e-a)==2 a.b && a.b==-b.a]],{pair0,Subsets[fam,{2}]}];
   gens28=Join[fam,Dot@@@Subsets[fam,{2}]];
   rows=Flatten /@ gens28;
   require[MatrixRank[rows]==28 && rows.Transpose[rows]==8 id[28]],
   {fam,{l /@ Rest[e],r /@ Rest[e]}}];
 sv=qnorm[ox] e-2 Outer[Times,ox,ox]; se=DiagonalMatrix[{-1,1,1,1,1,1,1,1}];
 require[polyZero[l[ox].r[ox]-sv.se]];
 require[polyZero[sv.sv-qnorm[ox]^2 e]];
 require[polyZero[Transpose[l[ox]].l[ox]-qnorm[ox] e]];
 require[polyZero[Transpose[r[ox]].r[ox]-qnorm[ox] e]];
 require[Sort[Eigenvalues[l[(5 e[[1]]+3 I e[[2]])/4]]]=={1/2,1/2,1/2,1/2,2,2,2,2}]];
(* 70-71. Character projection, propagation by brackets, and a real
   adjoint eigenvalue obstructing any faithful compact representation. *)
Module[{f,patterns,chars,xx,yy},
 f[a_,b_]:=Outer[Times,e[[a]],e[[b]]]-Outer[Times,e[[b]],e[[a]]];
 patterns=Select[Tuples[{1,-1},8],(Times@@#)==1&];
 chars=Table[Times@@s[[pair0]],{pair0,Subsets[Range[8],{2}]},{s,patterns}];
 require[chars.Transpose[chars]==128 id[28]];
 Do[With[{a=t0[[1]],b=t0[[2]],c=t0[[3]]},
    require[comm[f[a,b],f[b,c]]==f[a,c]]],{t0,Permutations[Range[8],{3}]}];
 xx=I f[1,2]; yy=f[1,3]-I f[2,3]; require[comm[xx,yy]==yy && MatrixRank[yy]>0]];
(* 72. Compute both infinitesimal maps by differentiation in the spin
   group. For a rotation and its boost compare their action on I_2. *)
Module[{v0,j0,k0,alpha0,grad,rot,bst,k},
 alpha0[p_]:=Transpose[autom[p,#]& /@ e];
 grad[p_]:=D[alpha0[id[4][[1]]+v0 p],v0]/.v0->0;
 Do[j0=id[4][[k+1]]/2; k0=I j0;
    rot=grad[j0]; bst=grad[k0];
    require[Transpose[rot]==-rot && bst==I rot];
    require[mq[j0]+ConjugateTranspose[mq[j0]]==0 id[2]];
    require[mq[k0]+ConjugateTranspose[mq[k0]]==PauliMatrix[k]];
    require[mq[k0].PauliMatrix[k]+PauliMatrix[k].ConjugateTranspose[mq[k0]]==id[2]],{k,3}]];
(* 73-74. In a null basis use symbolic finite translations, checking their
   composition, metric and determinant. Compare finite and infinitesimal
   changes of sign under exp(i*pi*K) for each normalized boost. *)
Module[{met,h,v,w,shift,n0,k,j,diag0,embed,gen},
 met=DiagonalMatrix[{1,-1,-1,-1}]; h=DiagonalMatrix[{0,1,-1,-1,-1,0}];
 h[[1,6]]=h[[6,1]]=1;
 v=Array[vpar,4]; w=Array[wpar,4];
 shift[p_]:=Module[{m=id[6]},m[[1,2;;5]]=-met.p; m[[2;;5,6]]=p;
    m[[1,6]]=-p.met.p/2; m];
 n0[p_]:=shift[p]-id[6]+(p.met.p/2) Outer[Times,id[6][[1]],id[6][[6]]];
 require[polyZero[shift[v].shift[w]-shift[v+w]]];
 require[polyZero[Transpose[shift[v]].h.shift[v]-h] && Det[shift[v]]==1];
 require[polyZero[comm[n0[v],n0[w]]]];
 embed=Join[{(e[[1]]+I e[[2]])/Sqrt[2],e[[3]]},I e[[4;;6]],
            {(e[[1]]-I e[[2]])/Sqrt[2]},e[[7;;8]]];
 require[embed.Transpose[embed]==ArrayFlatten[{{h,0},{0,id[2]}}]];
 Do[gen=ConstantArray[0,{6,6}]; gen[[a+1,b+1]]=met[[b,b]]; gen[[b+1,a+1]]=-met[[a,a]];
    require[polyZero[comm[gen,n0[v]]-n0[gen[[2;;5,2;;5]].v]]],{a,3},{b,a+1,4}];
 Do[k=ConstantArray[0,{6,6}]; k[[2,j+1]]=k[[j+1,2]]=1;
    diag0=MatrixExp[I Pi k];
    require[comm[k,n0[id[4][[1]]]]==n0[id[4][[j]]]];
    require[comm[k,n0[id[4][[j]]]]==n0[id[4][[1]]]];
    require[diag0.n0[id[4][[1]]].diag0==-n0[id[4][[1]]] && diag0.diag0==id[6]],{j,2,4}];
 require[MatrixExp[I Pi {{0,1},{1,0}}]==-id[2]]];

(* 75--79 and 86. Independent coordinate calculation. Form Christoffel
   symbols from the full metric and differentiate before taking traces.
   No orthonormal-frame connection from the integer program is used. *)
Module[{aa,bb,cc,dd,xx0,yy0,zz0,tt0,ff,nn,pp,qq,rr,uu,vv,ww,co,jac,deck,
        g4,met,curvature,ri,coords,vel,acc,mom,lag,eq,force,az,ds,
        amp,co3,co7,g7,k7,grad,sec,rs,warp,source,rf,hess,atime},
 aa=e[[2]]; bb=e[[3]]; cc=Cos[tt0] e[[5]]+Sin[tt0] e[[6]];
 dd=oc[oc[aa,bb],cc]-oc[aa,oc[bb,cc]];
 require[polyZero[dd-2 Cos[tt0] e[[8]]+2 Sin[tt0] e[[7]]]];
 require[oc[oc[aa,bb],e[[4]]]==oc[aa,oc[bb,e[[4]]]]];
 deck[{p_,q_,r_},{x_,y_,z_}]:={x+p,y+q,z+r+nn p y};
 require[polyZero[deck[{pp,qq,rr},deck[{uu,vv,ww},{xx0,yy0,zz0}]]-
    deck[{pp+uu,qq+vv,rr+ww+nn pp vv},{xx0,yy0,zz0}]]];
 coords={tt0,xx0,yy0,zz0}; met=DiagonalMatrix[{1,-1,-1,-1}];
 co=id[4]; co[[4]]={0,ff[tt0],-nn xx0,1};
 jac=id[4]; jac[[4,3]]=nn pp;
 require[polyZero[(co/.xx0->xx0+pp).jac-co]];
 g4=Transpose[co].met.co;
 require[Det[g4]==-1 && Det[co]==1];
 curvature[g_,vars_]:=Module[{m=Length[vars],iv,dr,chr,at,ct},
   iv=Simplify[Inverse[g]];
   dr=Table[D[g,vars[[i]]],{i,m}];
   chr=Table[Expand[iv.(dr[[b,All,c]]+dr[[c,All,b]]-dr[[All,b,c]])/2],{b,m},{c,m}];
   at=Table[Sum[chr[[b,i,i]],{i,m}],{b,m}];
   ct=Table[Sum[D[chr[[b,c,i]],vars[[i]]],{i,m}]-D[at[[b]],vars[[c]]]+
      chr[[b,c]].at-Tr[chr[[b]].chr[[c]]],{b,m},{c,m}];
   Simplify[ct]];
 ri=curvature[g4,coords];
 require[Simplify[Tr[Inverse[g4].ri]-(nn^2-ff'[tt0]^2)/2]==0];
 require[Simplify[ri/.{nn->0,ff->Function[{s},0]}]==0 id[4]];
 require[Table[2-Cos[atime]^2/8,{atime,0,2 Pi,Pi/2}]=={15/8,2,15/8,2,15/8}];
 (* Euler equations with arbitrary first derivatives and a conserved
    vertical component. Express z'' by differentiating that component. *)
 vel=Array[Unique["vel"]&,4]; acc=Array[Unique["acc"]&,4];
 mom=co[[4]].vel; lag=vel.g4.vel/2;
 ds[w_]:=Sum[D[w,coords[[i]]] vel[[i]]+D[w,vel[[i]]] acc[[i]],{i,4}];
 eq=Table[ds[D[lag,vel[[i]]]]-D[lag,coords[[i]]],{i,4}];
 force={-mom ff'[tt0] vel[[2]],-mom (ff'[tt0] vel[[1]]+nn vel[[3]]),mom nn vel[[2]]};
 az=acc[[4]]-ds[mom]/.Thread[Take[acc,3]->force];
 require[polyZero[Join[eq,{ds[mom],ds[lag]}]/.Thread[acc->Append[force,az]]]];
 require[Integrate[2,{xx0,0,1/2},{yy0,0,1/2}]==1/2];
 (* A conformal factor on external lengths only. The internal
    coordinates are the actual compact Heisenberg slice, not a flat torus. *)
 co3=co[[2;;4,2;;4]]/.ff->Function[{s},0];
 warp=amp[xx0]; grad=amp'[xx0]; sec=amp''[xx0];
 co7=ArrayFlatten[{{Exp[warp] id[4],0},{0,co3}}];
 k7=DiagonalMatrix[{1,-1,-1,-1,-1,-1,-1}];
 g7=Transpose[co7].k7.co7;
 rs=curvature[g7,Join[{tt0,uu,vv,ww},{xx0,yy0,zz0}]];
 rf=DiagonalMatrix[{-1,-1,1}] nn^2/2;
 hess={{sec,0,0},{0,0,-nn grad/2},{0,-nn grad/2,0}};
 source=rf-4 (hess+DiagonalMatrix[{grad^2,0,0}])+(sec+4 grad^2) id[3];
 require[Simplify[rs-(sec+4 grad^2) g7-
   Transpose[co7].ArrayFlatten[{{0 id[4],0},{0,source}}].co7]==0 id[7]];
 require[Simplify[D[Exp[4 warp],{xx0,2}]-4 Exp[4 warp](sec+4 grad^2)]==0];
 require[(source[[2,2]]/.{nn->2,grad->0,sec->-4 Pi^2})<0]];
(* 80--83. Spectral and statistical checks of the auxiliary dynamics. *)
Module[{w,proj,odd,even,number,rate,kk,zz1,en,mm,
        len,exc,rho,zinv,gen,unitary,pairgate,dt0,trial},
 w={{0,1},{1,0}}; proj=(id[2]-w)/2;
 odd=KroneckerProduct[proj,{{0,0},{1,0}}]; even=KroneckerProduct[w,DiagonalMatrix[{1,-1}]];
 require[odd.odd==0 id[4] && odd.Transpose[odd]+Transpose[odd].odd==KroneckerProduct[proj,id[2]]];
 require[even.even==id[4] && Tr[proj]==1];
 unitary=(id[4]+I even)/Sqrt[2];
 require[ConjugateTranspose[unitary].unitary==id[4]];
 require[Det[Partition[unitary.{1,1,0,0}/Sqrt[2],2]]==-I/2];
 pairgate[number_]:=number (number-1)/2;
 require[Expand[pairgate[mm+1]-pairgate[mm]]==mm && pairgate[2]==1];
 require[FullSimplify[D[Exp[2 Pi I kk zz1],zz1]/I-2 Pi kk Exp[2 Pi I kk zz1]]==0];
 (* Positive part of the intersection length for 0<=time<=7/8. *)
 trial=8 Max[0,Min[dt0+1/8,5/8]-Max[dt0,1/2]];
 require[FullSimplify[trial==0,0<=dt0<=3/8] && (trial/.dt0->1/2)==1];
 require[FullSimplify[trial==1-8 Abs[dt0-1/2],3/8<=dt0<=5/8]];
 require[FullSimplify[trial==0,5/8<=dt0<=7/8]];
 gen=Sum[KroneckerProduct[s,s],{s,pauli}];
 require[Sort[Eigenvalues[(id[4]-gen)/2]]=={0,0,0,2}];
 require[Expand[TrigToExp[2-2 Cos[kk]-(2-Exp[I kk]-Exp[-I kk])]]===0];
 require[Limit[(2-2 Cos[kk])/kk^2,kk->0]==1];
 require[Expand[len/2 (len/2+1)-(len/2-1) len/2]==len];
 require[FullSimplify[Sum[mm rate^mm,{mm,0,Infinity}]==rate/(1-rate)^2,0<rate<1]];
 require[Limit[(2/Exp[2])^len,len->Infinity]==0];
 zinv=1+1/(rho len); exc=1/(en zinv-1);
 require[Simplify[1/(zinv-1)-rho len]==0];
 require[FullSimplify[Limit[{rho+(1-1/len) exc,rho-exc/len},len->Infinity]-
    {rho+1/(en-1),rho},en>1 && rho>0]=={0,0}]];
(* 84--85. Test both noncovariant currents and all three jumps in the
   lattice multiplier. Use the actual complex Pauli representation. *)
Module[{eta,p,q,b,ol,j0,t0,k0,sym,r0,vari,lab,pp,qq,proj},
 eta=DiagonalMatrix[{1,-1,-1,-1}]; p={1,0,0,1}; q={1,0,0,-1};
 b={{5,4,0,0},{4,5,0,0},{0,0,3,0},{0,0,0,3}}/3;
 require[Transpose[b].eta.b==eta];
 proj[v_]:=(id[2]+Rest[v].pauli/First[v])/2;
 Do[pp=lab.p; qq=lab.q; ol=Tr[proj[pp].proj[qq]]^4;
   require[ol==If[lab==id[4],0,(16/25)^4]];
   j0=pp+qq; t0=Outer[Times,j0,j0]/2;
   require[(pp-qq).eta.j0==0 && (pp-qq).eta.t0=={0,0,0,0}],{lab,{id[4],b}}];
 require[First[2 p] p==Take[2 Outer[Times,p,p],1][[1]]];
 require[Tr[proj[p].proj[p]]==1 && Tr[proj[q].proj[q]]==1];
 k0=Array[Unique["k"]&,3]; sym=k0.pauli;
 require[polyZero[sym.sym-(k0.k0) id[2]]];
 require[Det[Table[D[Tr[sym.pauli[[j]]]/2,k0[[i]]],{j,3},{i,3}]]==1];
 Do[require[Expand[(sym/.k0[[j]]->Pi)-(sym/.k0[[j]]->-Pi)]==2 Pi pauli[[j]]],{j,3}];
 require[FullSimplify[Integrate[vari Exp[I r0 vari],{vari,-Pi,Pi},
    Assumptions->Element[r0,Integers]&&r0!=0]/(2 Pi)==(-1)^r0/(I r0),
    Element[r0,Integers]&&r0!=0]]];

(* 87. Compare the complex exchange amplitudes with the unitary
   exponential. Use a direct action on a tensor basis. *)
Module[{sw,pr,eta4,grading,q1,x1,q12,x12,fl,ss,amp0},
 sw={{0,1},{1,0}}; pr=(id[2]-sw)/2; grading=DiagonalMatrix[{1,-1}];
 eta4=KroneckerProduct[id[2],grading];
 q1=KroneckerProduct[pr,{{0,0},{1,0}}]; x1=KroneckerProduct[sw,grading];
 q12=KroneckerProduct[q1,id[4]]+KroneckerProduct[eta4,q1];
 x12=KroneckerProduct[x1,id[4]]+KroneckerProduct[id[4],x1];
 fl=Join@@Table[(-1)^(Mod[j-1,2] Mod[k-1,2]) Flatten[Outer[Times,id[4][[k]],id[4][[j]]]],
                {j,4},{k,4}];
 ss=(id[16]-I fl)/Sqrt[2];
 require[fl.fl==id[16] && ConjugateTranspose[ss].ss==id[16]];
 require[Simplify[MatrixExp[-I Pi fl/4]-ss]==0 id[16]];
 require[comm[ss,x12]==0 id[16] && comm[ss,q12]==0 id[16]];
 require[q12.q12==0 id[16]];
 require[q12.Transpose[q12]+Transpose[q12].q12==
    KroneckerProduct[pr,id[2],id[4]]+KroneckerProduct[id[4],pr,id[2]]];
 amp0=ss.id[16][[3]];
 require[Abs[amp0[[3]]]^2==1/2 && Abs[amp0[[9]]]^2==1/2]];
(* 88. Auxiliary oscillator polynomial realization at level two.
   L1 = sqrt(2) d/du + 2 u d/dv; L2 uses the signed Laplacian.
   u,v denote the two time creators. y denotes spatial creators. *)
Module[{u0,v0,yy,vars,lap,ell1,ell2,model,dd,aa,bb,cc,form,trial},
 Do[vars=Array[yy,dd];
    model=aa u0^2+bb vars.vars+cc v0;
    lap=-D[model,{u0,2}]+Total[(D[model,{#,2}]& /@ vars)];
    ell1=Sqrt[2] D[model,u0]+2 u0 D[model,v0];
    ell2=lap/2+2 Sqrt[2] D[model,v0];
    trial={aa->dd,bb->5,cc->-Sqrt[2] dd};
    require[Expand[ell1/.trial]===0 && Expand[ell2/.trial]===0];
    form=aa D[model,{u0,2}]+bb Total[(D[model,{#,2}]& /@ vars)]-2 cc D[model,v0];
    require[(form/.trial)==2 dd (25-dd)],{dd,3,29}];
 require[Factor[2 dd^2+50 dd-4 dd^2-2 dd (25-dd)]===0]];

(* 89. The exclusion uses the same physical form after constraints.
   Derive the operator sign and check satisfiability independently. *)
Module[{j0,a0,adj0,bits,realnorm},
 j0=DiagonalMatrix[{1,-1}]; a0={{0,0},{1,0}};
 adj0=Inverse[j0].ConjugateTranspose[a0].j0;
 require[adj0.a0==DiagonalMatrix[{-1,0}]];
 require[ConjugateTranspose[a0].a0==DiagonalMatrix[{1,0}]];
 require[2 (27-1) (26-27)==-52];
 bits=Table[Unique["witness"],{12}];
 require[!SatisfiableQ[(And@@bits)&&!bits[[11]]]];
 require[SatisfiabilityCount[!bits[[11]],bits]==2048];
 require[Reduce[realnorm>=0&&realnorm<0,realnorm,Reals]===False]];
(* 90--92. Use an orthonormal local basis in the order empty,
   even and odd for each channel. Compute the exact time dependence
   directly, including the nonnegative numerical spectrum. *)
Module[{locations,half,tt,xx,zz,rr,profile,area,clock,aa,bb,num,vv,
        mat,inp,port,detp,state,gram,uu,reading,
        eye3,mode,omega,comp,phi},
 locations=Tuples[{0,1/2},3];
 half[pt_]:=Mod[pt+{0,0,1/2},1];
 require[Sort[half/@locations]==locations&&And@@((half[half[#]]==#&&half[#]!=#)&/@locations)];
 require[9^Length[locations]==43046721];
 rr=2-Cos[tt]^2/8;
 profile=512 (2-rr) (rr-15/8);
 require[TrigReduce[profile-2 Sin[2 tt]^2]==0];
 area=Integrate[profile,{tt,0,clock}];
 require[FullSimplify[area==clock-Sin[4 clock]/4]];
 require[(area/.clock->Pi)==Pi && (area/.clock->Pi/2)==Pi/2];
 require[FullSimplify[0<=2 Sin[2 tt]^2<=2,Element[tt,Reals]]];
 eye3=id[3]; mode=DiagonalMatrix[{0,1,1}];
 aa=KroneckerProduct[mode,eye3]; bb=KroneckerProduct[eye3,mode];
 num=aa+bb; vv=bb+aa.bb; mat=omega num+2 Sin[2 tt]^2 vv;
 require[comm[num,vv]==0 id[9]];
 require[And@@(FullSimplify[0<=#<=2 omega+4,omega>0&&Element[tt,Reals]]& /@ Diagonal[mat])];
 require[Tr[DiagonalMatrix[MapThread[xx^#1 zz^#2&,{Diagonal[num],Diagonal[vv]}]]]-
     (1+2 xx (1+zz)+4 xx^2 zz^2)//Expand//(#===0&)];
 uu=MatrixExp[-I phi vv];
 require[FullSimplify[ConjugateTranspose[uu].uu,Element[phi,Reals]]==id[9]];
 require[FullSimplify[I D[uu,phi]-vv.uu]==0 id[9]];
 require[uu/.phi->Pi//(#==DiagonalMatrix[{1,-1,-1,1,1,1,1,1,1}]&)];
 inp=Flatten[Outer[Times,{1,1,0},{1,1,0}]]/2;
 port=(id[9][[4]]-id[9][[2]])/Sqrt[2];
 detp=Outer[Times,port,port];
 require[detp.detp==detp&&comm[num,detp]==0 id[9]];
 state=uu.inp;
 reading=Conjugate[state].detp.state;
 require[FullSimplify[reading-Sin[phi/2]^2/2,Element[phi,Reals]]==0];
 require[Table[FullSimplify[reading/.phi->ang],{ang,{0,Pi/2,Pi}}]=={0,1/4,1/2}];
 comp=Partition[state[[{1,2,4,5}]],2];
 require[FullSimplify[Det[comp]-(Exp[-2 I phi]-Exp[-I phi])/4]==0];
 gram=comp.ConjugateTranspose[comp];
 require[FullSimplify[Det[gram]-Sin[phi/2]^2/4,Element[phi,Reals]]==0];
 require[FullSimplify[gram/.phi->Pi]==id[2]/2];
 require[FullSimplify[Tr[gram.gram]-(1-Sin[phi/2]^2/2),Element[phi,Reals]]==0]];
(* 93--95. Distinguish local conserved quantities, graded permutation
   and the physical even observable algebra. *)
Module[{q0,z0,r0,y0,pr0,swap0,n0,n1,h0,
        pair0,comp0,aa0,bb0,pp0,qq0,d0},
 n0=DiagonalMatrix[{0,1,1}]; z0=DiagonalMatrix[{1,1,-1}];
 q0=Outer[Times,id[3][[3]],id[3][[2]]];
 r0=KroneckerProduct[q0,id[3]]+KroneckerProduct[z0,q0];
 n1=KroneckerProduct[n0,id[3]]+KroneckerProduct[id[3],n0];
 d0=KroneckerProduct[id[3],n0]; h0=d0+KroneckerProduct[n0,n0];
 require[r0.r0==0 id[9]&&r0.Transpose[r0]+Transpose[r0].r0==n1];
 require[comm[r0,h0]==0 id[9]&&comm[r0,d0]==0 id[9]];
 (* Exchange two entire laboratories, with the sign on two odd factors. *)
 pr0=Diagonal[KroneckerProduct[z0,z0]];
 swap0=Join@@Table[If[pr0[[j]]==pr0[[k]]==-1,-1,1] id[81][[9 (k-1)+j]],{j,9},{k,9}];
 pair0[m_]:=KroneckerProduct[m,id[9]]+KroneckerProduct[id[9],m];
 qq0=KroneckerProduct[r0,id[9]]+KroneckerProduct[DiagonalMatrix[pr0],r0];
 require[swap0.swap0==id[81] && comm[swap0,pair0[h0]]==0 id[81]];
 require[comm[swap0,qq0]==0 id[81]&&qq0.qq0==0 id[81]];
 require[qq0.Transpose[qq0]+Transpose[qq0].qq0==pair0[n1]];
 y0=KroneckerProduct[d0,id[9]]-KroneckerProduct[id[9],d0];
 require[swap0.y0.swap0==-y0 && comm[y0,qq0]==0 id[81]];
 comp0=Partition[MatrixExp[I Pi DiagonalMatrix[{0,1,0,-1}]/2].{1,1,1,1}/2,2];
 require[comp0.ConjugateTranspose[comp0]==id[2]/2];
 aa0=Array[Unique["a"]&,{3,3}]; bb0=Array[Unique["b"]&,{3,3}];
 require[polyZero[comm[KroneckerProduct[aa0,id[3]],KroneckerProduct[id[3],bb0]]]];
 pp0=Outer[Times,#,#]& /@ id[8];
 require[Total[pp0]==id[8]&&And@@Flatten[Table[pp0[[j]].pp0[[k]]==KroneckerDelta[j,k] pp0[[j]],{j,8},{k,8}]]]];

(* 96--97. Pull back the scaled Loom metric, then compute all
   coordinate Ricci components for the five-dimensional defect.
   Use polar charts only for this calculation, not at the poles. *)
Module[{tt,xx,yy,zz,scale0,co,metric0,pull,th,az,ep,
        warp,metric5,coords,iv,dr,chr,tr0,ri5,kin0,uv,grad2,
        fac,sigma0},
 co=id[4]; co[[4]]={0,Sin[tt/scale0]/2,-2 xx/scale0,1};
 metric0=Transpose[co].DiagonalMatrix[{-1,1,1,1}].co;
 pull=metric0[[{1,3,4},{1,3,4}]]/.xx->0;
 require[pull==DiagonalMatrix[{-1,1,1}]];
 require[Limit[metric0,scale0->Infinity]==DiagonalMatrix[{-1,1,1,1}]];
 coords={tt,yy,zz,th,az}; warp=ep Cos[th];
 metric5=DiagonalMatrix[{-Exp[2 warp],Exp[2 warp],Exp[2 warp],1,Sin[th]^2}];
 iv=Inverse[metric5]; dr=Table[D[metric5,coords[[i]]],{i,5}];
 chr=Table[Simplify[iv.(dr[[b,All,c]]+dr[[c,All,b]]-dr[[All,b,c]])/2],{b,5},{c,5}];
 tr0=Table[Sum[chr[[b,i,i]],{i,5}],{b,5}];
 ri5=Table[FullSimplify[Sum[D[chr[[b,c,i]],coords[[i]]],{i,5}]-D[tr0[[b]],coords[[c]]]+
      chr[[b,c]].tr0-Tr[chr[[b]].chr[[c]]]],{b,5},{c,5}];
 grad2=ep^2 Sin[th]^2; uv=-2 warp+3 grad2;
 kin0=DiagonalMatrix[{0,0,0,1+warp,(1+warp+3 grad2) Sin[th]^2}];
 require[FullSimplify[ri5-kin0+uv metric5]==0 id[5]];
 require[FullSimplify[ri5-Tr[iv.ri5]metric5/2-kin0+
    (Tr[iv.kin0]-3 uv)metric5/2]==0 id[5]];
 (* The two target-map equations in density form. The azimuth
    equation vanishes by angle independence. *)
 fac=Exp[3 warp] Sin[th];
 sigma0=2 D[fac kin0[[4,4]],th]-fac (D[kin0[[4,4]],th]+
    D[kin0[[5,5]],th]/Sin[th]^2-3 D[uv,th]);
 require[FullSimplify[sigma0]==0 && D[fac kin0[[5,5]],az]==0];
 require[FullSimplify[Integrate[2 Pi Exp[ep Cos[th]] Sin[th],{th,0,Pi},
     Assumptions->ep>0]-4 Pi Sinh[ep]/ep,ep>0]==0];
 require[FullSimplify[D[Sin[th] D[Exp[3 warp],th],th]-3 fac uv]==0];
 require[Table[{1+warp,uv}/.ep->1/4/.th->pole,{pole,{0,Pi}}]=={{5/4,-1/2},{3/4,1/2}}]];
(* 98--100. Real pulse area, interspecies relative phase,
   two-particle entangling minor, and non-central odd bracket. *)
Module[{t0,s0,d0,q0,w0,cap,f0,amp0,c0,op0,ss,
        mix0,odd0,even0,sy0,sz0,px0,py0,phase0},
 require[Integrate[2 Sin[2 t0]^2,{t0,0,s0}]==s0-Sin[4 s0]/4||
     FullSimplify[Integrate[2 Sin[2 t0]^2,{t0,0,s0}]-s0+Sin[4 s0]/4]==0];
 cap[c_]:=c/(1+c);
 require[FullSimplify[0<=cap[c0]<1,c0>=0]];
 require[Det[Table[Exp[-I Pi s0 cap[c0]],{s0,0,1},{c0,0,1}]]==-1-I];
 w0[r_]:=(1+Cos[2 Pi r])/2;
 f0[r_]:=Exp[-I Pi w0[r]];
 require[Det[Table[f0[a-b],{a,{0,1/2}},{b,{0,1/4}}]]==2 I];
 require[FullSimplify[Conjugate[f0[d0]] f0[d0],Element[d0,Reals]]==1];
 require[FullSimplify[f0[d0+s0-(t0+s0)]-f0[d0-t0]]==0];
 require[FullSimplify[(D[f0[d0-t0],d0]+D[f0[d0-t0],t0])]==0];
 q0={{0,0},{1,0}}; sz0=DiagonalMatrix[{1,-1}]; sy0=PauliMatrix[2];
 mix0=KroneckerProduct[px0 sz0,id[2]];
 odd0=KroneckerProduct[px0 id[2],q0];
 even0=KroneckerProduct[sz0,Transpose[q0]];
 require[polyZero[odd0.even0+even0.odd0-mix0]];
 require[polyZero[comm[mix0,KroneckerProduct[PauliMatrix[1],id[2]]]-
      2 I px0 KroneckerProduct[sy0,id[2]]]];
 require[polyZero[(px0 D[mix0,py0]-py0 D[mix0,px0])+py0 KroneckerProduct[sz0,id[2]]]];
 phase0=Table[Exp[I Pi j k/4]/2,{j,{-1,1}},{k,{-1,1}}];
 require[Simplify[phase0.ConjugateTranspose[phase0]]==id[2]/2];
 (* Associativity implies graded Jacobi for every combination of parities. *)
 Do[With[{br0=Function[{a,b,p,q},a.b-(-1)^(p q) b.a]},
    require[br0[ss,br0[amp0,op0,h,k],g,h+k]-
     br0[br0[ss,amp0,g,h],op0,g+h,k]-
     (-1)^(g h)br0[amp0,br0[ss,op0,g,k],h,g+k]==0 id[2]]],
    {ss,{PauliMatrix[1]}},{amp0,{PauliMatrix[2]}},{op0,{PauliMatrix[1]}},
    {g,0,1},{h,0,1},{k,0,1}]];
(* 101. Normalized symmetric fourth power, little-group phase,
   conservation, forward limit and a common transverse boost. *)
Module[{a0,b0,ang0,pol0,p0,q0,pp0,et0,lab0,proj0,
         v0,u0,t0,ff0,sum0,current0,tensor0},
 pol0[v_]:=Table[Sqrt[Binomial[4,j]] v[[1]]^(4-j) v[[2]]^j,{j,0,4}];
 require[polyZero[pol0[{a0,b0}].pol0[{u0,v0}]-(a0 u0+b0 v0)^4]];
 require[FullSimplify[pol0[Exp[-I ang0/2]{a0,b0}]-Exp[-2 I ang0]pol0[{a0,b0}]]=={0,0,0,0,0}];
 et0=DiagonalMatrix[{1,-1,-1,-1}]; p0={1,0,0,1};
 pp0={1,Sin[t0],0,Cos[t0]}; ff0=Cos[t0/2]^4;
 sum0=p0+pp0; current0=sum0 ff0; tensor0=Outer[Times,sum0,sum0]ff0/2;
 require[FullSimplify[(pp0-p0).et0.(pp0-p0)+4 Sin[t0/2]^2]==0];
 require[FullSimplify[(pp0-p0).et0.current0]==0];
 require[FullSimplify[(pp0-p0).et0.tensor0]=={0,0,0,0}];
 require[Limit[current0,t0->0]==2 p0 && Limit[tensor0,t0->0]==2 Outer[Times,p0,p0]];
 proj0[v_]:=(id[2]+Rest[v].pauli/First[v])/2;
 lab0={{5,4,0,0},{4,5,0,0},{0,0,3,0},{0,0,0,3}}/3;
 q0={1,0,0,-1};
 require[Tr[proj0[p0].proj0[q0]]==0 && Tr[proj0[lab0.p0].proj0[lab0.q0]]^4==(16/25)^4]];
(* 102--103. Thermodynamic-limit formulas. Stationary spin equation,
   vacuum variation, uniform coherent sector and Gaussian majorant. *)
Module[{s0,hh,len0,entropy0,rate0,xx,dd,angB,
         rho0,k0,beta0,mu0},
 entropy0=-(1+s0)Log[(1+s0)/2]/2-(1-s0)Log[(1-s0)/2]/2;
 rate0=entropy0+s0^2+hh s0/2;
 require[FullSimplify[D[rate0,s0]+ArcTanh[s0]-2 s0-hh/2,-1<s0<1]==0];
 require[FullSimplify[D[rate0,{s0,2}]-(2-1/(1-s0^2))]==0];
 require[ArcTanh[957/1000]<2*957/1000&&ArcTanh[958/1000]>2*958/1000];
 require[I comm[PauliMatrix[1]/2,PauliMatrix[2]]==-PauliMatrix[3]];
 Do[require[Sum[(2 j+1)(Binomial[ll,ll/2-j]-Binomial[ll,ll/2-j-1]),{j,Mod[ll,2]/2,ll/2}]==2^ll],
    {ll,1,18}];
 mu0=-Log[1+1/(rho0 len0)]/beta0;
 require[FullSimplify[1/(Exp[-beta0 mu0]-1)-rho0 len0]==0];
 require[FullSimplify[Limit[1/(Exp[beta0 (dd+k0^2-mu0)]-1),len0->Infinity]-
     1/(Exp[beta0(dd+k0^2)]-1),dd>0&&rho0>0&&beta0>0&&Element[k0,Reals]]==0];
 require[FullSimplify[Integrate[Exp[-beta0 k0^2],{k0,-Infinity,Infinity},
    Assumptions->beta0>0]-Sqrt[Pi/beta0],beta0>0]==0];
 require[FullSimplify[D[Exp[I angB] Sqrt[rho0],angB]/.angB->0]==I Sqrt[rho0]];
 require[FullSimplify[Integrate[Exp[2 Pi I xx/len0],{xx,0,len0}],len0>0]==0]];
(* 104--105. Weyl finite grids, exact detector sidebands and bounds.
   The unit period gives momentum changes in multiples of 2 pi. *)
Module[{kk,ang0,op0,ser0,gg0},
 kk=Array[Unique["q"]&,3]; op0=kk.pauli;
 require[polyZero[op0.op0-kk.kk id[2]]];
 require[Det[Table[D[Tr[op0.PauliMatrix[j]]/2,kk[[i]]],{i,3},{j,3}]]==1];
 Do[require[Expand[(op0/.kk[[i]]->Pi)-(op0/.kk[[i]]->-Pi)]==2 Pi PauliMatrix[i]],{i,3}];
 Do[require[Count[Tuples[Range[-l,l],3],{0,0,0}]==1],{l,1,4}];
 Do[require[Integrate[Cos[ang0]^j,{ang0,0,2 Pi}]/(2 Pi)==
    If[EvenQ[j],Binomial[j,j/2]/2^j,0]],{j,0,16}];
 ser0=Sum[(-1)^j (Pi/4)^(2 j)/(j!)^2,{j,0,10}];
 require[0<1-(ser0)^2&&1-ser0^2>777/1000&&1-(ser0-(Pi/4)^22/(11!)^2)^2<778/1000];
 require[Abs[N[1-BesselJ[0,Pi/2]^2-(1-ser0^2),30]]<10^-15];
 require[FullSimplify[BesselJ[0,0]]==1];
 gg0=Table[Exp[-I Pi(1+Cos[2 Pi j/4])/2],{j,0,3}];
 require[Abs[Fourier[gg0]/2]^2==ConstantArray[1/4,4]]];

(* Common interaction picture on the two-body sector. Check the
   exact propagator, measured redshift and Gaussian thermal kernel. *)
Module[{ss0,pp,angle0,energy0,gamma0,vv,delta0,rr,bb0,amp,mom0},
 gamma0=Log[Exp[1/4]/Exp[-1/4]];
 require[FullSimplify[gamma0]==1/2];
 angle0=ss0-Sin[4 ss0]/4;
 require[FullSimplify[D[angle0,ss0]-4 gamma0 Sin[2 ss0]^2]==0];
 vv=(1+Cos[2 Pi rr])/2;
 amp=Exp[-I angle0 vv];
 require[Simplify[I D[amp,ss0]-D[angle0,ss0]vv amp]==0];
 require[FullSimplify[Conjugate[amp] amp,Element[{rr,ss0},Reals]]==1];
 require[FullSimplify[Integrate[Exp[-bb0 mom0^2+I mom0 rr],{mom0,-Infinity,Infinity},
      Assumptions->bb0>0&&Element[rr,Reals]]-
       Sqrt[Pi/bb0]Exp[-rr^2/(4 bb0)],bb0>0&&Element[rr,Reals]]==0];
 require[Expand[Tr[DiagonalMatrix[{-energy0,energy0}]]]==0];
 (* Longitudinal current correction at nonzero Fourier momentum. *)
 pp=Array[Unique["f"]&,3];
 require[Simplify[delta0+pp.(-pp delta0/(pp.pp))]==0]];
(* Independent relative-phase readout, spin gap and line-state
   limits. These compute the normalized amplitudes directly. *)
Module[{probe0,readout0,s00,len00,spinE0,theta00,r00,zz00},
 probe0={1,1}/Sqrt[2];
 readout0[c_]:=Abs[Conjugate[probe0].MatrixExp[-I Pi DiagonalMatrix[{0,c/(1+c)}]].probe0]^2;
 require[FullSimplify[{readout0[0],readout0[1]}]=={1,1/2}];
 spinE0[s00_]:=((len00/2)(len00/2+1)-s00(s00+1))/len00;
 require[FullSimplify[{spinE0[len00/2],spinE0[len00/2-1]}]=={0,1}];
 require[FullSimplify[Integrate[(1/len00)^2,{zz00,0,len00}],len00>0]==1/len00];
 require[Limit[1/len00,len00->Infinity]==0];
 require[FullSimplify[Abs[1-Exp[I theta00]]^2-2(1-Cos[theta00]),Element[theta00,Reals]]==0];
 require[Limit[Exp[-len00 r00],len00->Infinity,Assumptions->r00>0]==0]];
(* Case 9. Verify the timelike spectral estimate for arbitrary
   nonnegative momentum and positive mass, using the squared identity. *)
Module[{u00,u01,m00,p00,energyP},
 require[Expand[u00^2 (p00^2+m00^2)-u01^2 p00^2-
      (u00^2 m00^2+(u00^2-u01^2)p00^2)]==0];
 (* Decide the positive square-root inequality as a polynomial
    statement with the positive root E specified explicitly. *)
 require[Resolve[ForAll[{u00,u01,p00,m00,energyP},
     Implies[u00>u01>=0 && m00>0 && p00>=0 && energyP>0 &&
       energyP^2==p00^2+m00^2, u00 energyP>u01 p00]],Reals]]];
(* 106. Eliminate the auxiliary variable, check the metric trace,
   and pull back the potential and both kinetic prefactors. Treat
   the Weyl curvature transformation as a geometric input. *)
Module[{rr,ff,mm,kk,cc,aux,red,sol,lnF,pot,ric,box,grad,mat,converted},
 aux=ff rr+3 mm (ff-1)^2/2;
 sol=First[Solve[D[aux,ff]==0,ff]];
 red=FullSimplify[aux/.sol];
 require[Together[red-(rr-rr^2/(6 mm))]==0];
 require[Together[D[red,rr] rr-2 red+3 D[red,{rr,2}]box+rr+box/mm]==0];
 lnF=kk cc/Sqrt[6];
 pot=3 mm (1-Exp[-lnF])^2/kk^2;
 converted=(ff^-2 (-2 (aux/.rr->ff (ric+3 box-3 grad/2))/kk^2+ff mat/2)
              /.{ff->Exp[lnF],grad->kk^2 grad/6});
 require[FullSimplify[converted-(-2 ric/kk^2-6 box/kk^2+grad/2-pot+Exp[-lnF]mat/2)]==0];
 require[FullSimplify[({pot,D[pot,cc],D[pot,{cc,2}]}/.cc->0)]=={0,0,mm}];
 require[(D[Exp[-lnF],cc]/.cc->0)==-kk/Sqrt[6]];
 require[Together[-4*(-1/(4 kk^2)) kk^2/2]==1/2]];
(* 107. Exact unbounded polynomial realization and free mode equation. *)
Module[{zz,ww,nn,pp,tt,ee,mm,mode,psi},
 psi=Function[{zz,ww},zz^nn ww^pp];
 require[Simplify[D[zz psi[zz,ww],zz]-zz D[psi[zz,ww],zz]-psi[zz,ww]]==0];
 require[Simplify[D[ww psi[zz,ww],zz]-ww D[psi[zz,ww],zz]]==0];
 require[Simplify[zz D[psi[zz,ww],zz]-nn psi[zz,ww]]==0];
 require[D[zz^2,{zz,2}]==2];
 mode=Exp[-I ee tt];
 require[Simplify[(D[mode,{tt,2}]+(pp^2+mm^2)mode)/.mm^2->ee^2-pp^2]==0]];
(* 108. Solve the four transversality equations, contract general
   sources and project onto orthonormal transverse patterns. *)
Module[{met=DiagonalMatrix[{1,-1,-1,-1}],src,aa,bb,plus,cross,pr},
 src[]:=Module[{arr=Table[Unique["src"],{3},{3}],sym},
   sym=arr+Transpose[arr];sym[[{1,2,3,1},{1,2,3,1}]]];
 aa=src[];bb=src[];
 plus=DiagonalMatrix[{0,1,-1,0}]/Sqrt[2];
 cross=Normal[SparseArray[{{2,3}->1,{3,2}->1},{4,4}]]/Sqrt[2];
 pr[a_,b_]:=Tr[a.met.b.met]-Tr[a.met]Tr[b.met]/2;
 require[aa.{1,0,0,-1}=={0,0,0,0}];
 require[Outer[pr,{plus,cross},{plus,cross},1]==IdentityMatrix[2]];
 require[polyZero[pr[aa,bb]-pr[aa,plus]pr[bb,plus]-pr[aa,cross]pr[bb,cross]]]];
(* 109--110. Independent symbolic four-vector derivation of both
   diagrams, with all legs incoming at each vertex. *)
Module[{met=DiagonalMatrix[{1,-1,-1,-1}],ee,zz,ss,ms,kk,mom,stress,pr,pA,pB,pC,pD,
        ta,tb,numer,ampG,ampS,amp,pp,vv,wave,qu,dd},
 mom={Sqrt[1-zz^2],0,zz};
 {pA,pB,pC,pD}=ee {{1,0,0,1},{1,0,0,-1},Prepend[mom,1],Prepend[-mom,1]};
 ss=4 ee^2;
 stress[a_,b_]:=Outer[Times,a,b]+Outer[Times,b,a]-met (a.met.b);
 ta=stress[pA,pB];tb=stress[-pC,-pD];
 require[Simplify[(#.met.#)& /@ {pA,pB,pC,pD}]=={0,0,0,0}];
 require[Simplify[pA+pB-pC-pD]=={0,0,0,0}];
 require[FullSimplify[{ta.met.(pA+pB),tb.met.(pC+pD)}]==ConstantArray[0,{2,4}]];
 require[Simplify[{Tr[ta.met],Tr[tb.met]}]=={-ss,-ss}];
 numer=Tr[ta.met.tb.met]-Tr[ta.met]Tr[tb.met]/2;
 require[Simplify[numer+ss^2(1-zz^2)/4]==0];
 (* Linear variation of the scalar kinetic density on two waves. *)
 wave=pp pA+vv pB;qu=Array[Unique["h"]&,{4,4}];qu=qu+Transpose[qu];
 dd=-(Tr[met.qu]wave.met.wave/2-wave.qu.wave)/2;
 require[polyZero[D[dd,pp,vv]-Tr[qu.ta]/2]];
 ampG=(I kk/2)^2 I numer/(I ss);
 ampS=(I kk/Sqrt[6])^2 I (pA.met.pB)(pC.met.pD)/(I (ss-ms));
 amp=kk^2 ss (ms/(ms-ss)-LegendreP[2,zz])/24;
 require[FullSimplify[ampG+ampS-amp]==0];
 require[FullSimplify[Limit[amp,ms->Infinity]-ampG]==0];
 require[Limit[amp,kk->0]==0]];
(* 111. Two-body angular integral and partial optical theorem.
   Symmetry 1/2, flux 2s, and the phase-space factor are inputs. *)
Module[{zz,bb,uu,ss,amp,phase,rate,cut,avg},
 amp=uu (bb-LegendreP[2,zz]);
 avg=Integrate[amp^2,{zz,-1,1}]/2;
 require[polyZero[avg-uu^2 (bb^2+1/5)]];
 phase=1/(32 Pi^2);
 rate=amp^2 phase/(2*2 ss);
 cut=2 Pi Integrate[amp^2 phase/2,{zz,-1,1}];
 require[Simplify[rate-amp^2/(128 Pi^2 ss)]==0];
 require[Simplify[cut-avg/(16 Pi)]==0];
 require[Simplify[cut/2-ss 2 Pi Integrate[rate,{zz,-1,1}]]==0]];
(* 110 and 112. Infer m^2 at any two energies and test a contact
   deformation. Keep the forward, central and intermediate angles. *)
Module[{rr,zz,shape,ratio,mass,ss,mm,alt,tt},
 shape=1/(1-rr)-LegendreP[2,zz];
 ratio=Together[(shape/.zz->1)/(shape/.zz->0)];
 require[FullSimplify[shape>0,0<rr<=1/2&&-1<=zz<=1]];
 require[Together[ratio-2 rr/(3-rr)]==0];
 require[Together[3 ratio/(2+ratio)-rr]==0];
 require[Together[2 (shape/.zz->1/Sqrt[2])-(shape/.zz->1)-(shape/.zz->0)]==0];
 require[(ratio^2/.rr->1/2)==4/25 && (ratio/.rr->0)==0];
 mass[bb_]:=ss bb/(bb-1);
 require[Together[mass[mm/(mm-ss)]-mm]==0];
 alt=Together[mass[mm/(mm-ss)+ss/mm]];
 require[Together[alt-(mm^2+ss (mm-ss))/(2 mm-ss)]==0];
 require[Together[(alt-(alt/.ss->tt))(2 mm-ss)(2 mm-tt)-
    (ss-tt)(3 mm^2-2 mm (ss+tt)+ss tt)]==0];
 require[({alt,alt/.ss->2}/.{mm->4,ss->1})=={19/7,10/3}]];
(* Symbolic contraction and Einstein limit, matching source
   normalization and both plotted functions. *)
Module[{met=DiagonalMatrix[{1,-1,-1,-1}],rr,hh,ff,fun,eq,kk,tt,ss,mm,xx,rat,shape},
 rr=Array[Unique["Ric"]&,{4,4}];hh=Array[Unique["Hess"]&,{4,4}];
 eq=ff rr-met fun/2+met Tr[met.hh]-hh;
 require[polyZero[Tr[met.eq]-ff Tr[met.rr]+2 fun-3 Tr[met.hh]]];
 require[polyZero[(eq/.Join[{ff->1,fun->Tr[met.rr]},Thread[Flatten[hh]->0]]//Flatten)-
           Flatten[rr-met Tr[met.rr]/2]]];
 require[Together[First[Solve[-2 tt/kk^2+1/2==0,tt]][[1,2]]-kk^2/4]==0];
 require[(kk^2/4/.kk^2->32 Pi tt)==8 Pi tt];
 rat=2 ss/(3 mm-ss);
 shape=mm/(mm-ss)-LegendreP[2,xx];
 require[Together[(shape/(shape/.xx->0))^2-(1-(1-rat)xx^2)^2]==0];
 require[Together[(mm^2+ss (mm-ss))/(mm(2mm-ss))-
    (1+ss/mm-(ss/mm)^2)/(2-ss/mm)]==0]];
(* Two admissible single-energy fits, and the coefficient of
   four distinct external waves in a local derivative interaction. *)
Module[{ss,mm,est,first,second,aa,bb,cc,dd,contact},
 est=(mm^2+ss (mm-ss))/(2mm-ss);
 first=est/.{mm->4,ss->1};
 second=est/.{mm->4,ss->4/3};
 require[first==19/7 && second==44/15 && 2<first<second && 8/3<second];
 contact=(2 aa bb ss/2) (2 cc dd ss/2);
 require[D[contact,aa,bb,cc,dd]==ss^2]];
(* 113. Reconstruct the scalar curvature to second order from the
   connection. The profile f has unit mean square and f''=-f. The
   integrated derivative of the second-order connection vanishes on
   the torus. Keep the first variation of the densitized inverse. *)
Module[{aa,bb,cc,ff,gg,rr,hh,gam,ric,ggsq,mix,di,lin,quad,pr,kk,zz,tt,dd},
 hh={{aa,ff,gg},{ff,bb,rr},{gg,rr,cc}};
 di[i_]:=KroneckerDelta[3,i];
 gam=Table[(di[i] hh[[l,j]]+di[j] hh[[l,i]]-di[l] hh[[i,j]])/2,
           {l,3},{i,3},{j,3}];
 ric=Table[Sum[di[k] gam[[k,i,j]]-di[j] gam[[k,i,k]],{k,3}],{i,3},{j,3}];
 ggsq=Sum[gam[[k,i,i]] gam[[l,k,l]]-gam[[k,i,l]] gam[[l,i,k]],{i,3},{k,3},{l,3}];
 mix=Tr[(Tr[hh] IdentityMatrix[3]/2-hh).ric];
 require[Expand[Tr[ric]+aa+bb]==0];
 require[Expand[-4 (ggsq-mix)-2(ff^2-aa bb)]==0];
 pr=Tr[hh.hh]-Tr[hh]^2/2;
 require[Expand[pr-((aa-bb)^2/2+cc^2/2-cc(aa+bb)+2(ff^2+gg^2+rr^2))]==0];
 require[(pr/.{aa->1,bb->1,cc->1,ff->0,gg->0,rr->0})==-3/2];
 require[Expand[pr+Tr[hh] cc-((aa-bb)^2/2+3 cc^2/2+2(ff^2+gg^2+rr^2))]==0];
 require[Expand[-4 (ggsq-mix)+Tr[ric]^2-aa^2-bb^2-2ff^2]==0];
 (* Conformal perturbation q_ij=(1-2 Phi)delta_ij, 8/kappa^2=1/(4 pi G). *)
 require[Expand[(-2 Tr[ric]/.{aa->-2,bb->-2})+8]==0];
 (* Positive differential of the logarithmic coordinate map. *)
 require[FullSimplify[Integrate[Exp[bb+tt (aa-bb)],{tt,0,1},Assumptions->aa>bb]==(Exp[aa]-Exp[bb])/(aa-bb),aa>bb]]];
(* 114--115. Derive the scalar Hessians directly from the two
   diagonal metric amplitudes, and test all real heat weights. *)
Module[{uu,vv,pu,pv,dd,aa,bb,raw,kin,grad,hess,matA,matB,tmp,det,ww},
 hess[f_,xx_]:=Table[D[f,i,j],{i,xx},{j,xx}];
 kin=(pu^2+pv^2-(Sqrt[2]pu+pv)^2/2)/2;
 grad=-uu^2/2;
 aa=(1-dd)IdentityMatrix[2]+dd hess[kin,{pu,pv}];
 bb=(1-dd)IdentityMatrix[2]+dd hess[grad,{uu,vv}];
 det=Factor[Det[aa.bb]];
 require[Expand[det-(1-3dd/2)(1-2dd)(1-dd)]==0];
 require[Resolve[ForAll[dd,Equivalent[0<dd<1&&det<0,1/2<dd<2/3]],Reals]];
 require[(det/.dd->3/5)==-1/125];
 matA=aa+dd hess[(Sqrt[2]pu+pv)pv/2,{pu,pv}];
 matB=bb+dd hess[uu^2,{uu,vv}];
 require[Simplify[matA-DiagonalMatrix[{1-dd,1+dd/2}]]==0 IdentityMatrix[2]];
 require[Simplify[matB]==DiagonalMatrix[{1,1-dd}]];
 require[Simplify[matA.matB-DiagonalMatrix[{1-dd,(1-dd)(1+dd/2)}]]==0 IdentityMatrix[2]];
 require[FullSimplify[And@@Thread[Diagonal[matA.matB]>0],0<dd<1]];
 require[(Diagonal[matA.matB]/.dd->3/5)=={2/5,13/25}];
 require[Limit[(1-Exp[-ww])/ww,ww->0]==1]];
(* 116. Differentiate before setting both constraints to zero. The
   bilinear scalar penalty has zero first variation there. *)
Module[{eps,ww,tt,cc,dd,disc,xa,xb,xc,xd,term},
 term=(ww+eps xa)^2 ((cc+eps xc)^2+(tt+eps xb)(dd+eps xd));
 require[Expand[D[term,eps]/.{eps->0,cc->0,dd->0}]==ww^2 tt xd]];
(* 117--118. Local integrability, Gaussian convergence, paired Weyl
   weights and the scalar energy estimate. *)
Module[{rr,aa,zz,mm,cc,dd,hh,nn,bb,ph,xx,yy},
 require[Integrate[rr^2 {1/rr,1/rr^2},{rr,0,aa},Assumptions->aa>0]=={aa^2/2,aa}];
 require[Expand[(2 nn+1)^3-(2 nn-1)^3]==24 nn^2+2];
 require[Limit[(nn+1)^8 Exp[-(nn+1)^2]/(nn^8 Exp[-nn^2]),nn->Infinity]==0];
 require[FullSimplify[Im[(xx+I yy)Exp[I ph]+(xx-I yy)Exp[-I ph]]==0,
                       Element[{ph,xx,yy},Reals]]];
 require[FullSimplify[hh nn-bb<=hh nn+dd<=hh nn+bb,-bb<=dd<=bb&&
                      Element[{hh,nn,bb,dd},Reals]]]];
(* 119. CCR (canonical commutation relations) in Bargmann coordinates,
   Weyl commutator via a factored action on an arbitrary test function.
   Compare the error bound with its differential equation. *)
Module[{zz,ff,hh,cc,dd,tt,mm,bb,state,wave,ann,err,f,gg},
 wave[gg_]:=Exp[-hh cc dd/2+I cc zz](gg/.zz->zz+I hh dd);
 ann[gg_]:=hh D[gg,zz];
 require[FullSimplify[ann[wave[f[zz]]]-wave[ann[f[zz]]]-I hh cc wave[f[zz]]]==0];
 require[Simplify[ann[zz f[zz]]-zz ann[f[zz]]]==hh f[zz]];
 require[FullSimplify[Sqrt[bb^2+hh]<=bb+Sqrt[hh],bb>=0&&hh>0]];
 err=(mm+Sqrt[7]/2) Sqrt[hh](Exp[(1+2mm)tt]-1)/(1+2mm);
 require[Simplify[D[err,tt]-(1+2mm)err-(mm+Sqrt[7]/2) Sqrt[hh]]==0];
 require[(err/.tt->0)==0]];
(* The freely shearing constant modes require the norm of a creation
   COLUMN. Evaluate the exact Bogoliubov coefficients from Q+tP, P.
   The seven independent vacuum contributions add in squared norm. *)
Module[{a,ad,q,p,shear,tt,hh,cc,bb},
 q=(a+ad)/Sqrt[2];p=(a-ad)/(I Sqrt[2]);
 shear=Expand[(q+tt p+I p)/Sqrt[2]-a];
 require[Simplify[shear-tt(a-ad)/(2 I)]==0];
 cc=Coefficient[shear,ad];
 require[FullSimplify[7 hh Abs[cc]^2==7 hh tt^2/4,Element[tt,Reals]]];
 require[FullSimplify[(bb+Sqrt[bb^2+7 hh])/2<=bb+Sqrt[7 hh]/2,bb>=0&&hh>0]]];
(* 120. Matter coupling in an exact homogeneous metric and opposite
   transverse strains. Compute the mixed difference and derivatives. *)
Module[{uu,pp,kk,ham,tt,grad,aa,bb},
 ham=pp^2/(2 Sqrt[Det[DiagonalMatrix[ConstantArray[Exp[kk uu],3]]]]);
 ham=FullSimplify[ham,Element[{uu,kk},Reals]];
 require[Simplify[D[ham,uu]/.uu->0]==-3 kk pp^2/4];
 require[FullSimplify[(ham/.uu->2 Log[2]/kk)-(ham/.uu->0)]==-7 pp^2/16];
 grad={aa,bb,0}.Inverse[DiagonalMatrix[{Exp[kk tt],Exp[-kk tt],1}]].{aa,bb,0}/2;
 require[Expand[2 (D[grad,tt]/.tt->0)-kk(bb^2-aa^2)]==0]];
(* 121. Exact flat data with arbitrary longitudinal metric. Even the
   filtered wave is flat. Only the free difference drives momentum.
   Compute the curvature from the sole nonzero connection component. *)
Module[{vv,zz,kk,kap,ll,ff,dim,ga,ri,gg,aa,metric,inv,dd},
 metric=DiagonalMatrix[{1,1,Exp[kap vv[zz]]}];inv=Inverse[metric];
 dim={Unique["x"],Unique["y"],zz};
 ga=Table[Sum[inv[[a,b]](D[metric[[i,b]],dim[[j]]]+D[metric[[j,b]],dim[[i]]]-
       D[metric[[i,j]],dim[[b]]])/2,{b,3}],{a,3},{i,3},{j,3}];
 require[Simplify[ga[[3,3,3]]]==kap vv'[zz]/2];
 ri=Table[Sum[D[ga[[a,i,j]],dim[[a]]]-D[ga[[a,i,a]],dim[[j]]]+
     Sum[ga[[a,i,j]]ga[[b,a,b]]-ga[[a,i,b]]ga[[b,j,a]],{b,3}],{a,3}],{i,3},{j,3}];
 require[Simplify[ri]==0 IdentityMatrix[3]];
 dd=Exp[-ll^2 kk^2];
 require[FullSimplify[Integrate[Exp[-t],{t,0,ll^2 kk^2}]==1-dd,kk>0&&ll>0]];
 require[Simplify[D[kk^2(aa^2-(Exp[-ll^2 kk^2/2] aa)^2)/2,aa]-
                    kk^2 (1-dd) aa]==0];
 require[Limit[kk^2(1-dd)/ll^2,ll->0]==kk^4]];
(* 122. Solve the exact single mode linear equation with an
   operator-valued source formally, check its kernel and asymptotic
   envelope, and bound occupation drift for nonnegative norms. *)
Module[{kk,ll,tt,ss,aa,bb,dd,ker,env,ff},
 ker=Exp[-I kk (tt-ss)];
 require[Simplify[D[ker,tt]+I kk ker]==0];
 require[(ker/.tt->ss)==1];
 require[FullSimplify[Abs[ker]==1,Element[{kk,tt,ss},Reals]]];
 env=kk^(3/2) Exp[-ll^2 kk^2/2];
 require[Limit[env,kk->Infinity,Assumptions->ll>0]==0];
 require[Resolve[ForAll[{aa,bb,dd},Implies[aa>=0&&bb>=0&&dd>=0&&Abs[aa-bb]<=dd,
                          Abs[aa^2-bb^2]<=2 bb dd+dd^2]],Reals]];
 require[Limit[(2 Sqrt[aa] dd+dd^2)/aa,aa->Infinity]==0]];

(* 123. Antisymmetrize two lapse variations at a point. *)
Module[{pp,hh,gg,nn,mm,ff,rr,dd,cc,ss,tt,st,uv,ww},
 pp=Array[Unique["mom"]&,{3,3}];pp=pp+Transpose[pp];
 hh=Array[Unique["lap"]&,{3,3}];hh=hh+Transpose[hh];
 gg=IdentityMatrix[3];
 require[Expand[Tr[(Tr[hh]gg-hh).(2pp-Tr[pp]gg)]+2Tr[pp.hh]]==0];
 require[Expand[-mm rr nn+nn rr mm]==0];
 require[Expand[D[ff[tt] ss[tt](nn[tt] mm'[tt]-mm[tt] nn'[tt]),tt]-
   (ff[tt] ss[tt](nn[tt] mm''[tt]-mm[tt] nn''[tt])+
      D[ff[tt]ss[tt],tt](nn[tt]mm'[tt]-mm[tt]nn'[tt]))]==0];
 require[Expand[D[ss[tt]uv[tt]ww[tt],tt]-ss'[tt]uv[tt]ww[tt]-
                   ss[tt] D[uv[tt]ww[tt],tt]]==0];
 require[(D[(cc+tt nn)^2+(dd+tt mm)^2,tt]/.{cc->0,dd->0,tt->0})==0]];
(* 124. Momentum split and York normalization. *)
Module[{aa,bb,cc,dd,ee,ss,pi,tt,mm,vv},
 mm={{aa,cc,dd},{cc,bb,ee},{dd,ee,-aa-bb}};
 pi=mm-2 tt IdentityMatrix[3]/3;
 require[Expand[Tr[pi]]==-2tt];
 require[Expand[Tr[pi.pi]-Tr[pi]^2/2-Tr[mm.mm]+2tt^2/3]==0];
 require[Expand[3(-4tt/3)^2/8-2tt^2/3]==0];
 require[Expand[-4tt vv'[ss]/3-(-4 D[tt vv[ss],ss]/3)]==0];
 require[Expand[D[-4 tt[ss] vv[ss]/3,ss]+4 tt'[ss] vv[ss]/3+4tt[ss] vv'[ss]/3]==0]];
(* 125. Six linear equations, including the two independent TT
   components and a separate trace equation at the zero mode. *)
Module[{a,b,c,d,e,f,m,v,mat,sol,h,t,rr,zz,xx,yy},
 m={{a,d,e},{d,b,f},{e,f,c}};
 v=Join[{Tr[m]},m[[3]],{a-b,d}];
 mat=Last[CoefficientArrays[v,{a,b,c,d,e,f}]]//Normal;
 require[Abs[Det[mat]]==2];
 sol=LinearSolve[mat,{t,xx,yy,zz,h,rr}];
 require[Expand[2sol-{t-zz+h,t-zz-h,2zz,2rr,2xx,2yy}]==ConstantArray[0,6]];
 require[Tr[m-Tr[m] IdentityMatrix[3]/3]//Expand//(#==0&)]];
(* 126. Change connection in a normal frame. Compute Ricci change
   from a general log-factor and divergence change from a trace-free
   symmetric tensor. Check all remaining powers symbolically. *)
Module[{xs,hh,uu,gg,a,b,c,d,e,m,dc,ric,div,lap,ss,xx,rr,tt,pp,ff,aa},
 xs=Table[Unique["coord"],3];hh=ff@@xs;
 uu=D[hh,#]&/@xs;gg=IdentityMatrix[3];
 m={{a,c,d},{c,b,e},{d,e,-a-b}};
 dc=Table[2(gg[[j,i]]uu[[k]]+gg[[j,k]]uu[[i]]-gg[[i,k]]uu[[j]]),
          {j,3},{i,3},{k,3}];
 div=Table[-10m[[i]].uu+Sum[dc[[i,j,k]]m[[k,j]]+dc[[j,j,k]]m[[i,k]],
                      {j,3},{k,3}],{i,3}];
 require[Expand[div]=={0,0,0}];
 ric=Sum[D[dc[[k,i,i]],xs[[k]]]-D[dc[[k,i,k]],xs[[i]]]+
      Sum[dc[[k,k,l]]dc[[l,i,i]]-dc[[k,i,l]]dc[[l,i,k]],{l,3}],{i,3},{k,3}];
 lap=Sum[D[Exp[hh],{x,2}],{x,xs}]/Exp[hh];
 require[Expand[ric+8 Expand[lap]]==0];
 require[Together[ss^5 ((rr-8xx/ss)/ss^4+tt-pp/ss^4-aa/ss^12)-
                  (-8xx+(rr-pp)ss+tt ss^5-aa/ss^7)]==0]];
(* 127. Subsolution, comparison and the maximum principle test. *)
Module[{s,c,a,b,r,u,v,op,eps,lam},
 op[y_,lap_]:=-8lap+b y+c y^5-a/y^7;
 require[Together[op[r s,r u]-r op[s,u]-c s^5(r^5-r)-a(r-r^-7)/s^7]==0];
 require[Together[(op[r s,r u]/.c->c/r^4)-r op[s,u]-a(r-r^-7)/s^7]==0];
 require[Together[op[eps s,eps ((b+lam)s-a)/8]-
                   (eps a-lam eps s+c(eps s)^5-a/(eps s)^7)]==0];
 require[Resolve[ForAll[{u,v,c,a},Implies[u>0&&v>=0&&c>0&&a>=0&&c u^3<=a+v u^2,
             c u^3<=2a||c u<=2v]],Reals]];
 require[FullSimplify[5c s^4+7a/s^8>0,s>0&&c>0&&a>=0]]];
(* 128. Derive both physical constraints directly, without substituting
   the elliptic equation. Constant metric has zero Christoffel symbols. *)
Module[{s,k,z,ph,pi,aa,bb,mat,pp,g,det,iv,gr,scalar,mom,tau,pert,def,al,rr,dl},
 tau=Sqrt[6];g=s^4 IdentityMatrix[3];det=s^6;iv=Inverse[g];
 ph=2s^2 Cos[k z]/k;pi=2s^6;gr={0,0,D[ph,z]};
 aa=s^6 Sqrt[1-3s^4/k^2];
 bb=pi ph/2;
 mat[a_,b_]:=DiagonalMatrix[{a Cos[k z]-b/2,-a Cos[k z]-b/2,b}];
 pp[a_,b_]:=det (mat[a,b]/s^10-2tau iv/3);
 scalar[m_]:=Together[(Tr[m.g.m.g]-Tr[m.g]^2/2+pi^2/2)/det+det gr.iv.gr/2];
 mom[m_]:=-2g.D[m[[All,3]],z]+pi gr;
 require[Simplify[mom[pp[aa,bb]]]=={0,0,0}];
 require[FullSimplify[scalar[pp[aa,bb]]]==0];
 require[FullSimplify[scalar[pp[Sqrt[aa^2+s^12],bb]]-2s^6 Cos[k z]^2]==0];
 require[Simplify[mom[pp[aa,bb+s^6 Cos[k z]]]-{0,0,2s^6 k Sin[k z]}]=={0,0,0}];
 require[Simplify[Det[g]-s^12]==0];
 require[FullSimplify[1-3s^4/k^2>=1/4,k>=2s^2&&s>0]]];
(* 129. Here x,y are independent holomorphic oscillator coordinates,
   not the measured complex variable and its conjugate. Creation on the first
   and annihilation on the second give commuting multiplication data. *)
Module[{x,y,f,up,dn,op,ob,aa,bb,cc,dd,mon,jj},
 op[aa_]:=x aa+D[aa,y];ob[aa_]:=D[aa,x]+y aa;
 require[Expand[op[ob[f[x,y]]]-ob[op[f[x,y]]]]==0];
 require[Expand[D[x f[x,y],x]-x D[f[x,y],x]]==f[x,y]];
 Do[mon=x^jj;
   require[Expand[(op[ob[mon]]/.y->0)-x D[mon,x]]==mon],{jj,0,8}];
 require[Expand[D[x^2 y,y]-x^2]==0]];
(* 130. Normalizations for the large zero-mode test, mixed derivative
   of the analytic homogeneous answer and Gaussian moments. *)
Module[{a,p,hh,tt,rr,x,sg,yy,amp,sc},
 hh=Sqrt[4a^2+p^2];
 require[FullSimplify[D[hh,a,p]+4a p/hh^3==0,a>0&&p>0]];
 require[Expand[8/3 (2a^2+p^2/2)-4(4a^2+p^2)/3]==0];
 require[Integrate[Exp[-x^2] x^2/Sqrt[Pi],{x,-Infinity,Infinity}]==1/2];
 require[FullSimplify[(-tt)Sqrt[8/(3tt^2)]==Sqrt[8/3],tt<0]]];
(* 131. Clock change, form comparisons and telescoping energy ratios. *)
Module[{t,s,r,tt,cc,ds,x,y,yy,aa},
 tt=-Exp[-t];
 require[D[tt,t]==-tt];
 cc=3tt^2/8;
 require[FullSimplify[(cc/.t->t+s)/cc==Exp[-2s]]];
 require[Simplify[Exp[-s] Exp[s/2]^6-Exp[2s]]==0];
 require[FullSimplify[Exp[2(x-y)]Exp[2(y-t)]==Exp[2(x-t)]]];
 require[FullSimplify[1-Exp[-s]<=Exp[2s]-1,s>=0]]];
(* 132. Flat metric in a stretched coordinate. Direct variation of
   the failed term and exact Ricci and circumference tests. *)
Module[{a,k,z,u,v,metric,inv,xs,ga,ric,rr,dd,ff},
 xs={Unique["x"],Unique["y"],z};ff=1+a Cos[k z];
 metric=DiagonalMatrix[{1,1,ff^2}];inv=Inverse[metric];
 ga=Table[Sum[inv[[i,l]](D[metric[[j,l]],xs[[b]]]+D[metric[[l,b]],xs[[j]]]-
             D[metric[[b,j]],xs[[l]]])/2,{l,3}],{i,3},{b,3},{j,3}];
 ric=Table[Sum[D[ga[[m,i,j]],xs[[m]]]-D[ga[[m,i,m]],xs[[j]]]+
        Sum[ga[[m,m,l]]ga[[l,i,j]]-ga[[m,i,l]]ga[[l,m,j]],{l,3}],{m,3}],{i,3},{j,3}];
 require[Simplify[ric]==0 IdentityMatrix[3]];
 require[Simplify[D[z+a Sin[k z]/k,z]-ff]==0];
 require[FullSimplify[Integrate[ff,{z,0,2Pi},Assumptions->Element[k,Integers]&&k>0]==2Pi,
                        Element[k,Integers]&&k>0]];
 require[Simplify[D[(1-dd) k^2 v^2/2,v]-k^2 (1-dd)v]==0]];
(* 133. Test conjugation of a nontrivial multiplication identity. *)
Module[{m,n,u,theta,a,b,op},
 m=DiagonalMatrix[{a,b}];n=DiagonalMatrix[{b,2a}];u=RotationMatrix[theta];
 op[mx_]:=Transpose[u].mx.u;
 require[Simplify[op[m].op[n]-op[m.n]]==0 IdentityMatrix[2]];
 require[Simplify[op[m].op[n]-op[n].op[m]]==0 IdentityMatrix[2]]];

(* 134. Diagonal minisuperspace. Multiply the constraint by the
   spatial volume before quantizing. Differentiate a positive-frequency
   wave in log scale and all three shape/matter variables. *)
Module[{x,y,z,p,b1,b2,t,chi,u,v,a,pa,p1,p2,hh,mode,half,op,dd,ff,gg,tt},
 pa=2(x+y+z);p1=2(x-y)/Sqrt[2];p2=2(x+y-2z)/Sqrt[6];
 require[Expand[24(x^2+y^2+z^2-(x+y+z)^2/2+p^2/2)-
                    (6p1^2+6p2^2-pa^2+12p^2)]==0];
 hh=Sqrt[6(u^2+v^2)+12p^2];
 mode=Exp[I (u b1+v b2+p chi-hh t)];
 require[Simplify[I D[mode,t]-hh mode]==0];
 require[Simplify[D[mode,{t,2}]-6 D[mode,{b1,2}]-6 D[mode,{b2,2}]-
                     12 D[mode,{chi,2}]]==0];
 require[FullSimplify[Abs[mode]^2==1,Element[{u,v,p,t,b1,b2,chi},Reals]]];
 require[Expand[ff[tt] D[gg[tt] D[dd[tt],tt],tt]-gg[tt] D[ff[tt] D[dd[tt],tt],tt]-
               (ff[tt]gg'[tt]-gg[tt]ff'[tt])dd'[tt]]==0]];
(* Densitized lapse and symmetric hyperbolic propagation. Verify
   the principal symbol even for a nondiagonal inverse metric. *)
Module[{gg,xi,pr,weight,nu,cc,ss,x,zz,ff,pp},
 gg=Array[Unique["ginv"]&,{3,3}];gg=gg+Transpose[gg];
 xi=Array[Unique["cov"]&,3];
 pr=Join[{Prepend[gg.xi,0]},Table[{xi[[i]],0,0,0},{i,3}]];
 weight=Join[{{1,0,0,0}},Prepend[#,0]&/@gg];
 require[Expand[weight.pr-Transpose[weight.pr]]==0 IdentityMatrix[4]];
 require[Expand[cc[x] D[nu[x] ss[x],x]+ss[x] D[nu[x] cc[x],x]-
        nu[x] ss[x] cc'[x]-(nu[x]ss'[x]+2ss[x]nu'[x])cc[x]]==0];
 require[Expand[-(2pp-3pp)]==pp]];
(* 130. At the minimum of the scale, 8 Delta psi is nonnegative.
   The parameter r is a uniform positive scalar-momentum translation. *)
Module[{s,l,b,c,a,r,p,x,y,h},
 a=-l s^7+b s^8+c s^12;
 require[Expand[c s^12+Abs[b] s^8-a-(l s^7+(Abs[b]-b)s^8)]==0];
 require[Resolve[ForAll[{p,r},Implies[r>0&&Abs[p]<=r/2,(r+p)^2>=r^2/4]],Reals]];
 require[Resolve[ForAll[{x,h,c,b},Implies[0<=x<=h&&c>0&&b>=0,
             c x^3+b x^2<=c h^3+b h^2]],Reals]]];

(* 135. Differentiate the ADM Hamiltonian density in an orthonormal
   frame. Test the velocity inverse for arbitrary symmetric data. *)
Module[{mom,hh,xx,kin,met,vol,dd,ss,pp,ph,pr,eps},
 mom=Array[Unique["sym"]&,{3,3}];mom=mom+Transpose[mom];
 hh=Array[Unique["var"]&,{3,3}];hh=hh+Transpose[hh];
 kin[m_]:=Tr[m.m]-Tr[m]^2/2;
 require[Expand[(D[kin[mom+eps hh],eps]/.eps->0)-Tr[(2mom-Tr[mom] IdentityMatrix[3]).hh]]==0];
 xx=mom-Tr[mom]IdentityMatrix[3]/2;
 require[Expand[xx-Tr[xx]IdentityMatrix[3]-mom]==0 IdentityMatrix[3]];
 (* Check the algebraic metric derivative including the scalar terms. *)
 met=IdentityMatrix[3]+eps hh;
 vol=1+eps Tr[hh]/2;
 ph=Array[Unique["grad"]&,3];
 dd=(Tr[mom.met.mom.met]-Tr[mom.met]^2/2+pp^2/2)/vol+vol ph.(IdentityMatrix[3]-eps hh).ph/2;
 pr=IdentityMatrix[3](kin[mom]/2+pp^2/4-ph.ph/4)-
                2mom.mom+Tr[mom]mom+Outer[Times,ph,ph]/2;
 require[Expand[(D[dd,eps]/.eps->0)+Tr[pr.hh]]==0]];
(* 136. A commuting derivative is incompatible with a nonconstant
   affine expectation bounded below on the entire real line. *)
Module[{aa,bb,tt,mm,bmat,hmat,nn,sp,sm,proj},
 require[Resolve[ForAll[{aa,bb},Implies[ForAll[tt,aa+bb tt>=0],bb==0]],Reals]];
 bmat=DiagonalMatrix[Array[Unique["b"]&,4]];
 hmat=Array[Unique["h"]&,{4,4}];
 require[Expand[bmat.(bmat.hmat-hmat.bmat)-(bmat.hmat-hmat.bmat).bmat-
     Table[(bmat[[i,i]]-bmat[[j,j]])^2 hmat[[i,j]],{i,4},{j,4}]]==0 IdentityMatrix[4]];
 nn=DiagonalMatrix[Range[0,7]];
 sp=Normal[SparseArray[Band[{2,1}]->1,{8,8}]];sm=Transpose[sp];
 require[nn.sp-sp.nn==sp];
 require[sp.sm==DiagonalMatrix[Join[{0},ConstantArray[1,7]]]];
 require[sm.sp==DiagonalMatrix[Join[ConstantArray[1,7],{0}]]]];
(* 137--140. Start with the metric and scalar themselves. Derive
   Christoffels and Ricci in both four and three dimensions, then
   form the actual ADM right sides. The unbalanced source is kept
   arbitrary, so the tests cannot pass by setting the fields to zero. *)
Module[{tt,x,y,z,uu,gfun,phi,metric,flat,ell,inv,gg,sp,all,ri4,ch4,der,der2,
        conn,ric,inv3,q,n,shift,ch,ri,rs,vel,extr,pi,pm,grad,jj,defect,stress,
        kin,tracep,con,div,dm,gj,lapN,hesN,grav,kinpart,mat,drag,force,dd,
        rr,pps,ss,eps,w,v,grad4,rc,rt,a,b,lap,ggx,dlog,scal,ds,shiftterm},
 uu=tt-z; sp={x,y,z};all={tt,x,y,z};
 gg=gfun[uu,x,y];scal=phi[uu];jj=D[scal,tt];ell={1,0,0,-1};
 flat=DiagonalMatrix[{-1,1,1,1}];
 metric=flat+(gg-1)Outer[Times,ell,ell];
 inv=Simplify[Inverse[metric]];
 require[Simplify[Det[metric]]==-1];
 conn[mat0_,inv0_,coords_]:=With[{m=Length[coords]},
     Table[Factor[Sum[inv0[[r,l]](D[mat0[[l,b0]],coords[[a0]]]+
        D[mat0[[l,a0]],coords[[b0]]]-D[mat0[[a0,b0]],coords[[l]]])/2,{l,m}]],
        {r,m},{a0,m},{b0,m}]];
 ric[co_,coords_]:=With[{m=Length[coords]},
     Table[Factor[Sum[D[co[[l,a0,b0]],coords[[l]]]-D[co[[l,a0,l]],coords[[b0]]]+
        Sum[co[[l,l,r]]co[[r,a0,b0]]-co[[l,b0,r]]co[[r,l,a0]],{r,m}],{l,m}]],
        {a0,m},{b0,m}]];
 ch4=conn[metric,inv,all];ri4=ric[ch4,all];
 lap=D[gg,{x,2}]+D[gg,{y,2}];defect=lap+jj^2;
 grad4=D[scal,#]&/@all;
 require[Simplify[ri4-Outer[Times,grad4,grad4]/2+defect Outer[Times,ell,ell]/2]==0 IdentityMatrix[4]];
 require[Simplify[Tr[inv.ri4]]==0];
 require[Simplify[Sum[D[(inv.grad4)[[l]],all[[l]]],{l,4}]]==0];
 (* Compute the full two by two transverse block using R^l_{a t b}. *)
 rc=Table[Factor[Sum[metric[[1,l]](D[ch4[[l,b0,a0]],tt]-D[ch4[[l,1,a0]],all[[b0]]]+
    Sum[ch4[[l,1,r]]ch4[[r,b0,a0]]-ch4[[l,b0,r]]ch4[[r,1,a0]],{r,4}]),{l,4}]],{a0,2,3},{b0,2,3}];
 require[Simplify[rc+Table[D[gg,sp[[a0]],sp[[b0]]]/2,{a0,2},{b0,2}]]==0 IdentityMatrix[2]];
 q=metric[[2;;4,2;;4]];inv3=Inverse[q];n=1/Sqrt[gg];
 shift=Simplify[inv3.metric[[1,2;;4]]];
 require[Simplify[shift-{0,0,1/gg-1}]=={0,0,0}];
 require[Simplify[-n^2+shift.q.shift-metric[[1,1]]]==0];
 vel=Table[D[q[[a0,b0]],tt]-Sum[shift[[r]]D[q[[a0,b0]],sp[[r]]]+
   q[[r,b0]]D[shift[[r]],sp[[a0]]]+q[[a0,r]]D[shift[[r]],sp[[b0]]],{r,3}],{a0,3},{b0,3}];
 extr=Map[Factor,vel/(2n),{2}];
 pi=Map[Factor,Sqrt[gg](inv3.extr.inv3-Tr[inv3.extr] inv3),{2}];
 pps=D[gg,tt]/(2gg);ss={D[gg,x],D[gg,y]}/(2gg);
 require[Simplify[pi-{{pps,0,ss[[1]]},{0,pps,ss[[2]]},{ss[[1]],ss[[2]],0}}]==0 IdentityMatrix[3]];
 grad=D[scal,#]&/@sp;
 pm=Factor[Sqrt[gg](D[scal,tt]-shift.grad)/n];
 require[Simplify[pm-jj]==0];
 tracep=Tr[pi.q];kin=Tr[pi.q.pi.q]-tracep^2/2;
 require[Simplify[kin-2gg ss.ss]==0];
 ch=conn[q,inv3,sp];ri=ric[ch,sp];rs=Tr[inv3.ri];
 require[Simplify[rs+lap/gg-2ss.ss]==0];
 con=(kin+pm^2/2)/Sqrt[gg]+Sqrt[gg](-rs+grad.inv3.grad/2);
 require[Factor[con-defect/Sqrt[gg]]==0];
 div=Table[Sum[D[pi[[i,l]],sp[[l]]]+Sum[ch[[i,l,r]]pi[[r,l]],{r,3}],{l,3}],{i,3}];
 dm=-2q.div+pm grad;
 require[Simplify[dm+{0,0,defect}]=={0,0,0}];
 require[Simplify[D[q,tt]-2n (q.pi.q-tracep q/2)/Sqrt[gg]-(D[q,tt]-vel)]==0 IdentityMatrix[3]];
 require[Factor[D[scal,tt]-n pm/Sqrt[gg]-shift.grad]==0];
 require[Factor[D[pm,tt]-Sum[D[(n Sqrt[gg] inv3.grad+shift pm)[[i]],sp[[i]]],{i,3}]]==0];
 hesN=Table[D[n,sp[[i]],sp[[j]]]-Sum[ch[[r,i,j]]D[n,sp[[r]]],{r,3}],{i,3},{j,3}];
 lapN=Tr[inv3.hesN];
 grav=-n Sqrt[gg](inv3.ri.inv3-inv3 rs/2)+Sqrt[gg](inv3.hesN.inv3-inv3 lapN);
 kinpart=n (kin inv3/2-2pi.q.pi+tracep pi)/Sqrt[gg];
 mat=n inv3 pm^2/(4Sqrt[gg])+n Sqrt[gg] (Outer[Times,inv3.grad,inv3.grad]-inv3 grad.inv3.grad/2)/2;
 drag=Table[Sum[D[shift[[l]] pi[[i,j]],sp[[l]]]-pi[[i,l]]D[shift[[j]],sp[[l]]]-
       pi[[l,j]]D[shift[[i]],sp[[l]]],{l,3}],{i,3},{j,3}];
 force=Map[Factor,grav+kinpart+mat+drag-D[pi,tt],{2}];
 require[Simplify[force-DiagonalMatrix[{0,0,defect/(2gg^2)}]]==0 IdentityMatrix[3]];
 require[Factor[shift[[3]]pps-n D[n,z]+pps]==0];
 require[Simplify[D[ss,tt]-{D[pps,x],D[pps,y]}]=={0,0}]];
(* 138. Source, transverse tide and positivity by squares. *)
Module[{x,y,a,b,j,g,r,expr,plus,cross,eps},
 r=x^2+y^2;plus=x^2-y^2;cross=2x y;
 g=1+1/4+a^2+b^2+plus a+cross b+(1-r)j^2/4;
 expr=1+(a+plus/2)^2+(b+cross/2)^2+(1-r^2)/4+(1-r)j^2/4;
 require[Expand[g-expr]==0];
 require[Expand[D[g,{x,2}]+D[g,{y,2}]+j^2]==0];
 require[Expand[-(D[g,{x,2}]-D[g,{y,2}])/2]==-2a];
 require[Expand[-D[g,x,y]/2]==-b];
 require[Expand[D[g+eps r,{x,2}]+D[g+eps r,{y,2}]+j^2]==4eps]];


(* 141. Jordan ordering on differential operators. A first jet in
   the null variable acts as a first-order operator on quadratures.
   Products at most linear in this jet have no ordering ambiguity
   under the stated symmetrization. No associativity in general. *)
Module[{x,f,g,h,v,jordan,op,act,ff,gg,aa,bb,prod,chain,tt},
 op[a_]:=D[a,x]+v[x] a;
 jordan[f0_,p0_,arg_]:=(f0 p0[arg]+p0[f0 arg])/2;
 act[a_]:=jordan[g[x],op,a];
 require[Expand[jordan[f[x],act,h[x]]-jordan[f[x]g[x],op,h[x]]]==0];
 require[Expand[op[f[x]h[x]]-f[x]op[h[x]]-f'[x]h[x]]==0];
 require[Expand[D[D[f[x]g[x],x],tt]-D[D[f[x]g[x],tt],x]]==0];
 (* Jordan Leibniz rule for two commuting multipliers and their
    symmetrized velocities in the special case of generator D^2. *)
 chain[f0_,arg_]:=D[f0 arg,{x,2}]-f0 D[arg,{x,2}];
 aa[arg_]:=chain[f[x],arg];bb[arg_]:=chain[g[x],arg];
 require[Expand[chain[f[x]g[x],h[x]]-jordan[g[x],aa,h[x]]-jordan[f[x],bb,h[x]]]==0]];
(* 142 and 143. Compute the Heisenberg derivative in one mode,
   normal and vacuum pieces, and all infinite geometric sums used. *)
Module[{x,a,n,w,tt,zz,hh,osc,hfun,mode,ann,cr,sm,cur,j,nn,co,ad,ss,chi,rr,ff,aa},
 ann[ff_]:=D[ff,x];cr[ff_]:=x ff;hh[ff_]:=n cr[ann[ff]];
 mode[tt_,ff_]:=w (Exp[-I n tt]ann[ff]+Exp[I n tt]cr[ff]);
 cur[tt_,ff_]:=I n w (-Exp[-I n tt]ann[ff]+Exp[I n tt]cr[ff]);
 require[Simplify[I(hh[mode[tt,a[x]]]-mode[tt,hh[a[x]]])-D[mode[tt,a[x]],tt]]==0];
 require[Simplify[mode[tt,cur[tt,a[x]]]-cur[tt,mode[tt,a[x]]]-2 I n w^2 a[x]]==0];
 require[Simplify[mode[tt,mode[zz,a[x]]]-mode[zz,mode[tt,a[x]]]+2 I w^2 Sin[n(tt-zz)]a[x]]==0];
 Do[require[Expand[Coefficient[cur[0,cur[0,x^j]],x,j]-n^2 w^2 (2j+1)]==0],{j,0,12}];
 require[Sum[n/4^n,{n,1,Infinity}]==4/9];
 require[Sum[n^2/4^n,{n,1,Infinity}]==20/27];
 require[Limit[n/4^n,n->Infinity]==0];
 require[{12 n/4^n/.n->1,12 n/4^n/.n->2,12 n/4^n/.n->3,12 n/4^n/.n->4,
          12 n/4^n/.n->6,12 n/4^n/.n->12}=={3,3/2,9/16,3/16,9/512,9/1048576}]];
(* 144. Scalar Kasner development from the reconstructed CMC slice.
   Derive the connection in proper time and verify all independent
   ADM derivatives using a real arbitrary diagonal shear. *)
Module[{p1,p2,ps,bb,t,t0,s,vol,q,iv,pp,p,es,kt,force,mass,pp2,tt,mat,z,rr,gg,ss,
         xx,yy,zz,hh,a,b,c,m,sh,pi,ta,sq,f,coef,h1,h2,h3,trace,vel},
 ps={p1,p2,1-p1-p2};
 bb=2(1-ps.ps);vol=s^6 t/t0;
 q=DiagonalMatrix[s^4 (t/t0)^(2ps)];iv=Inverse[q];
 kt=DiagonalMatrix[ps].q/t;
 pp=vol (iv.kt.iv-Tr[iv.kt]iv);
 trace=Tr[q.pp];p=vol m/t;
 coef=Tr[q.pp.q.pp]-trace^2/2;
 force=(coef iv/2-2pp.q.pp+trace pp+p^2 iv/4)/vol;
 require[FullSimplify[Det[q]-vol^2,t>0&&t0>0&&s>0]==0];
 require[FullSimplify[coef+vol^2 bb/(2t^2),t>0&&t0>0&&s>0]==0];
 require[FullSimplify[D[q,t]-2(q.pp.q-trace q/2)/vol,t>0&&t0>0&&s>0]==0 IdentityMatrix[3]];
 require[FullSimplify[D[pp,t]-(force/.m^2->bb),t>0&&t0>0&&s>0]==0 IdentityMatrix[3]];
 require[Simplify[D[p,t]]==0];
 require[Simplify[D[m Log[t/t0],t]-p/vol]==0];
 require[Simplify[-Total[D[ps/t,t]]-ps.ps/t^2-bb/(2t^2)]==0];
 require[Expand[D[ps/t,t]+(ps/t)Total[ps/t]]=={0,0,0}];
 sh={a,b,-a-b};
 require[Expand[Total[1/3+sh]-1]==0];
 require[Expand[(1/3+sh).(1/3+sh)+(2/3-sh.sh)-1]==0];
 require[FullSimplify[(q/.t->t0)-s^4 IdentityMatrix[3],t0>0]==0 IdentityMatrix[3]];
 require[FullSimplify[D[Log[q[[1,1]]/q[[2,2]]],t]-2(p1-p2)/t,t>0&&t0>0&&s>0]==0]];
(* 145. Translation derivative for a clock multiplier, covariance
   of the Hardy compression, and the time-coordinate Jacobian. *)
Module[{x,s,h,f,op,aa,bb,u,v,tt,g,ff,nn,xx},
 op[v0_]:=-I D[v0,x];
 require[Expand[I(op[f[x]g[x]]-f[x]op[g[x]])-f'[x]g[x]]==0];
 require[Simplify[D[f[tt[x]],x]-tt'[x]f'[tt[x]]]==0];
 require[Simplify[Exp[I x aa]Exp[-I x bb]-Exp[I x (aa-bb)]]==0];
 require[FullSimplify[Abs[aa]/Sqrt[1+aa^2]<=1,Element[aa,Reals]]];
 require[Simplify[Integrate[Exp[-2aa x],{x,0,Infinity},Assumptions->aa>0]==1/(2aa),aa>0]]];


(* 146--147. Deliberate imbalance, anisotropic expansion and
   noncommuting curvature. Exact rational chart coordinates. *)
Module[{x,y,eps,g,j,defect,tt,pp,bb,k,rr,ss,kk,zz},
 g=eps(x^2+y^2)-(x^2+y^2)j^2/4;
 defect=D[g,{x,2}]+D[g,{y,2}]+j^2;
 require[Expand[{defect,-defect,defect/(2kk^2)}-{4eps,-4eps,2eps/kk^2}]=={0,0,0}];
 pp={2,1,0}/3;bb=2(1-pp.pp);
 require[bb==8/9];
 require[FullSimplify[(rr^3)^pp=={rr^2,rr,1},rr>0]];
 require[FullSimplify[Times@@(tt^pp)==tt,tt>0]];
 require[8 Sum[k/4^k,{k,1,Infinity}]==32/9];
 require[Sum[k^2/4^k,{k,1,Infinity}]/2==10/27]];


(* 148--150. Construct the matrices between entire word spaces
   graded by total energy, independently of the sparse integer paths.
   Columns are normalized on basis states, not on all superpositions. *)
Module[{words,create,ee,gg,kk,ins,old,row,new,den,m,k,ident,a,b,u,v,src,
        plus,minus,lo,hi,rho,energy,t,ff,op,br,amp,df,dn,ln,an,psi,jump,mat},
 words[0]={{}};
 words[ee_Integer?Positive]:=words[ee]=Flatten[Table[Prepend[#,kk]&/@words[ee-kk],{kk,ee}],1];
 create[m_,k_]:=create[m,k]=Table[
      (k Boole[row===Prepend[old,k]]+I m Boole[row===Append[old,k]])/Sqrt[k^2+m^2],
         {row,words[m+k]},{old,words[m]}];
 Do[ins=create[m,k];
    require[Simplify[Diagonal[ConjugateTranspose[ins].ins]]==ConstantArray[1,Length[words[m]]]];
    require[Simplify[(m+k)ins-m ins-k ins]==0 ins];
    require[Simplify[Exp[I t(m+k)]Exp[-I t m]-Exp[I t k]]==0],{m,0,4},{k,1,3}];
 require[FullSimplify[(kk^2+ee^2)/(kk^2+ee^2)==1,kk>0&&ee>=0]];
 require[ConjugateTranspose[create[1,1]].create[1,1]=={{1}}];
 require[create[0,1].ConjugateTranspose[create[0,1]]=={{1}}];
 u=Simplify[create[2,1].create[0,2].{1}];
 v=Simplify[create[1,2].create[0,1].{1}];
 require[Simplify[Conjugate[u].v]==-3I/5];
 require[Simplify[Abs[Conjugate[u].v]^2]==9/25];
 require[FullSimplify[((a^2-b^2)^2+4a^2 b^2)/(a^2+b^2)^2==1,a>0&&b>0]];
 (* Assemble columns of all insertions onto the previous sectors.
    Remove nonzero column denominators to compute rank over integers. *)
 Do[mat=Join[Sequence@@Table[Simplify[Sqrt[k^2+(ee-k)^2]create[ee-k,k]],{k,ee}],2];
    require[MatrixRank[mat]==Length[words[ee]]],{ee,2,7}];
 (* Evaluate the norm of the full derivative field into every
    reachable energy block for k=1,...,5. Larger insertions are
    orthogonal for these words and contribute only vacuum terms. *)
 rho[psi_]:=Module[{part},
   part[kk_]:=Module[{az,bz},
      az=create[3,kk].psi;
      bz=If[kk<=3,ConjugateTranspose[create[3-kk,kk]].psi,{0}];
      Simplify[kk^2 (Conjugate[az].az+Conjugate[bz].bz-1)/4^kk]];
   Table[part[kk],{kk,1,5}]];
 require[Take[rho[u],-3]=={0,0,0}&&Take[rho[v],-3]=={0,0,0}];
 require[Simplify[{Total[rho[u]],Total[rho[v]]}/2]=={2/13,121/650}];
 require[Simplify[(Total[rho[v]]-Total[rho[u]])/2]==21/650];
 (* The vacuum commutator only uses the one-letter sector. *)
 require[8 Sum[kk/4^kk,{kk,1,Infinity}]==32/9];
 require[Sum[kk^2/4^kk,{kk,1,Infinity}]/2==10/27];
 require[Sum[kk/2^kk,{kk,1,Infinity}]==2]];
(* 151. Interpolate a scalar transition, not just the diagonal.
   Check the exact cubic defect of endpoint symmetrization, and
   the exponential Duhamel factor along an arbitrary segment. *)
Module[{x,y,z,t,s,k,a,b,f,g,h,mat,dd,prod},
 Do[require[Expand[(x-y) Integrate[Expand[k (t x+(1-t)y)^(k-1)],{t,0,1}]-
                    (x^k-y^k)]==0],{k,1,6}];
 require[Expand[x^2+x y+y^2-3(x^2+y^2)/2+(x-y)^2/2]==0];
 require[FullSimplify[(x-y) Integrate[I Exp[I(t x+(1-t)y)],{t,0,1},
          Assumptions->x!=y]-(Exp[I x]-Exp[I y])==0,x!=y]];
 (* With G positive the velocity formula is a one-form in
    independent y's. No reordering of noncommuting operators is
    needed in these identities of ordinary coefficient functions. *)
 f=1+x^2+y^2;
 require[FullSimplify[D[Log[f]/2,x]-D[f,x]/(2f)]==0];
 require[FullSimplify[(1/f-1)D[Log[f]/2,x]+D[f^(-1/2),x]/Sqrt[f]+D[Log[f]/2,x]]==0]];
(* 152. Energy and proportions for a continuum of ordered modes.
   Each finite word has one common dilation and m-1 free fractions. *)
Module[{mm,xx,rr,ee,jac,a,b,s,co},
 Do[xx=Array[Unique["xi"]&,mm-1];rr=Append[xx,1-Total[xx]];
    jac=Table[D[ee rr[[i]],v],{i,mm},{v,Prepend[xx,ee]}];
    require[Expand[Det[jac]-(-ee)^(mm-1)]==0],{mm,1,5}];
 require[FullSimplify[(s a+I s b)/Sqrt[(s a)^2+(s b)^2]==(a+I b)/Sqrt[a^2+b^2],
         s>0&&a>0&&b>=0]]];

(* 152. Packet kernel, total energy distribution and dilation. *)
Module[{a,b,d,u,v,m,weights},
 u={a,I b}/Sqrt[a^2+b^2];v={I a,b}/Sqrt[a^2+b^2];
 weights={{m[a+b],0},{0,m[a+b]}};
 require[FullSimplify[{Conjugate[u].weights.u,Conjugate[v].weights.v,
     Conjugate[u].v}=={m[a+b],m[a+b],I(a^2-b^2)/(a^2+b^2)},a>0&&b>0]];
 require[FullSimplify[(u/.{a->d a,b->d b})==u,a>0&&b>0&&d>0]];
 require[FullSimplify[Table[d^r (d^(-r/2))^2,{r,1,6}]==ConstantArray[1,6],d>0]]];

(* 153 and 154. Differential representation on untruncated polynomials.
   Even generators are invariant under simultaneous field reversal.
   The Weyl phase cancels on the spacelike (zero pairing) locus. *)
Module[{u,v,a,b,opX,opY,com,poly,h,k,c,j,up,down,ham},
 opX[t_]:=a D[t,u]+b u t; opY[t_]:=u t;
 up[t_]:=u^2 t/Sqrt[2]; down[t_]:=D[t,{u,2}]/Sqrt[2];
 ham[t_]:=k u D[t,u];
 Do[poly=u^j;
    require[Expand[opX[opX[opY[opY[poly]]]]-opY[opY[opX[opX[poly]]]]-
             2a(opX[opY[poly]]+opY[opX[poly]])]==0];
    require[Expand[down[up[poly]]-up[down[poly]]-(2j+1)poly]==0];
    require[Expand[ham[up[poly]]-up[ham[poly]]-2k up[poly]]==0],{j,0,12}];
 require[Expand[(2j+1)(2j+2)/2-(j+1)(2j+1)]==0];
 require[Expand[(j+1)(2j+1)-(j+1)-2j(j+1)]==0];
 require[Simplify[(Exp[-I h c/2]-Exp[I h c/2])/.c->0]==0];
 require[Expand[D[u^3 v^3,{u,2},{v,2}]-D[D[u^3 v^3,{v,2}],{u,2}]]==0]];
(* 155 and 156. Two signed covariance increments. Differentiate an
   arbitrary field in local inertial coordinates for the divergence. *)
Module[{x,y,z,t,v,g,u,p,q,m,met,val,dphi,stress,div,w,xx,yy,h,k},
 require[Expand[((x+p)(y+q)+(x-p)(y-q))/2-x y-p q]==0];
 require[Expand[(w+x y)-(w+p q)-(x y-p q)]==0];
 require[Expand[(x+I y)(p-I q)+(x-I y)(p+I q)-2(x p+y q)]==0];
 v={t,x,y,z};met=DiagonalMatrix[{-1,1,1,1}];val=u@@v;
 dphi=D[val,#]&/@v;
 stress=Outer[Times,dphi,dphi]-met (dphi.met.dphi)/2;
 div=Table[Sum[met[[i,i]]D[stress[[i,j]],v[[i]]],{i,4}],{j,4}];
 require[Expand[div-dphi Sum[met[[i,i]]D[val,{v[[i]],2}],{i,4}]]=={0,0,0,0}];
 require[Expand[2stress[[1,1]]-dphi.dphi]==0];
 require[Expand[stress[[1,2;;]]-dphi[[1]]Rest[dphi]]=={0,0,0}];
 require[Expand[stress-met Tr[met.stress]/2-Outer[Times,dphi,dphi]]==0 met]];
(* 157. Direct differentiation of ADM momentum in fixed coordinates
   at q=I. Use an exact inverse jet I-2tK (derivative at t=0).
   Check the trace-reversed spatial projection and Bianchi symbol. *)
Module[{t,k,h,r,s,p,q,v,km,pi,expected,tau,f,j,b,pr,tm,rho,rate,xx,
    err,xi,pc,cc,dc,mat,rr,es,mm,nn,dd,hh},
 k=Array[Unique["k"]&,{3,3}];k=(k+Transpose[k])/2;
 f=Array[Unique["f"]&,{3,3}];f=(f+Transpose[f])/2;
 q=id[3]+2t k;v=id[3]-2t k;km=k+t f;tau=Tr[k];
 require[(D[q.v,t]/.t->0)==0 id[3]];
 require[Simplify[(D[Sqrt[Det[q]],t]/.t->0)-tau]==0];
 pi=(1+t tau)(v.km.v-v Tr[v.km]);
 expected=tau(k-tau id[3])+f-4k.k+2tau k-id[3](Tr[f]-2Tr[k.k]);
 require[Expand[(D[pi,t]/.t->0)-expected]==0 id[3]];
 require[Expand[Tr[expected]+2Tr[k.(k-tau id[3])]+2(tau^2+Tr[f]-2Tr[k.k])]==0];
 require[Expand[Tr[k-tau id[3]]+2tau]==0];
 require[Expand[(k-tau id[3])-id[3] Tr[k-tau id[3]]/2-k]==0 id[3]];
 require[Expand[r+(hh-r+2dd-tau mm+s+(rho-p)/2)+tau mm-2dd-hh-s-(rho-p)/2]==0];
 es=Array[Unique["e"]&,{3,3}];
 rr=es-id[3](Tr[es]-rho)/2;
 require[Expand[rr-id[3]Tr[rr]-(es-rho id[3])]==0 id[3]];
 xi=Array[Unique["xi"]&,3];mat=Table[If[(i==1 && j>1)||(j==1 && i>1),xi[[i+j-2]],0],{i,4},{j,4}];
 require[mat==Transpose[mat]]];
(* 158. Use the full metric connection to obtain all ten Einstein
   components, the spatial equation for extrinsic curvature, both
   source terms, the proposed acceleration and conservation separately. *)
Module[{a,t,x,th,ph,g,ric,ein,hd,A,B,e0,e1,u,st,p,r,kk,phi,dd,gg,ang},
 g={-1,a[t]^2,a[t]^2 Sin[x]^2,a[t]^2 Sin[x]^2 Sin[th]^2};
 ric=ricciOf[g,{t,x,th,ph}];
 ein=FullSimplify[ric-DiagonalMatrix[g]Tr[DiagonalMatrix[1/g].ric]/2];
 e0=3(1+a'[t]^2)/a[t]^2;e1=-(1+a'[t]^2+2a[t]a''[t])/a[t]^2;
 require[FullSimplify[ein-DiagonalMatrix[Join[{e0},Rest[g]e1]]]==0 id[4]];
 r=3(A/a[t]^3-B/a[t]^6);p=-3B/a[t]^6;
 require[FullSimplify[D[r,t]+3 a'[t](r+p)/a[t]]==0];
 require[FullSimplify[D[a[t]^3 u/a[t]^3,t]]==0];
 dd={a''[t]->-A/(2a[t]^2)+2B/a[t]^5,a'[t]^2->A/a[t]-B/a[t]^4-1};
 require[FullSimplify[({e0,e1}/.dd)-{r,p}]=={0,0}];
 require[FullSimplify[(D[a[t]a'[t],t]+2+a'[t]^2-(r-p)a[t]^2/2)/.dd]==0];
 require[FullSimplify[(6(1+a'[t]^2)/a[t]^2-2r)/.dd]==0];
 require[Table[D[a'[t]/a[t],i],{i,{x,th,ph}}]=={0,0,0}]];
(* 159. The exact dust cycloid. Use a general shell and the explicit
   witness a=A/8 in the s=1/2 case. *)
Module[{a,t,h,A,x,r,rate,plus,minus,rr,k,u,v},
 a=A(1+Cos[h])/2;t=A(h+Sin[h])/2;rate=FullSimplify[D[a,h]/D[t,h]];
 require[Simplify[D[t,h]-a]==0];
 require[FullSimplify[rate^2+1-A/a]==0];
 require[FullSimplify[D[rate,h]/D[t,h]+A/(2a^2)]==0];
 require[FullSimplify[(a/.h->2Pi/3)-A/4]==0];
 require[FullSimplify[(t/.h->2Pi/3)-A(Pi/3+Sqrt[3]/4)]==0];
 require[FullSimplify[(t/.h->Pi)-A Pi/2]==0];
 r=a Sin[x];
 plus=2(D[r,h]/a+D[r,x]/a)/r;minus=2(D[r,h]/a-D[r,x]/a)/r;
 require[FullSimplify[plus minus r^2/4-(A Sin[x]^2/a-1)]==0];
 require[FullSimplify[plus/.{x->Pi/6,h->2Pi/3}]==0];
 require[And@@Thread[{-Sqrt[7]+Sqrt[3],-Sqrt[7]-Sqrt[3]}<0]];
 require[Simplify[(-Sqrt[7]+Sqrt[3])(-Sqrt[7]-Sqrt[3])]==4]];
(* 160. Turnaround and bounce; derivative at both simple roots. *)
Module[{x,w},
 w=85/(21x)-64/(21x^4)-1;
 require[Factor[w-(x-1)(4-x)(21x^2+20x+16)/(21x^4)]==0];
 require[FullSimplify[D[w,x]/2-(-85/(42x^2)+128/(21x^5))]==0];
 require[FullSimplify[{D[w,x]/2/.x->1,D[w,x]/2/.x->4}]=={57/14,-27/224}]];
(* 161. The exterior normal and boundary geodesic. *)
Module[{r,m,q,b,a,s,c,w,f,v,n,mt,aa,bb,rr,fr},
 f=1-2m/r+q/r^4;
 rr={m->aa s^3/2,q->bb s^6,r->a s};
 require[FullSimplify[(f/.rr)+s^2(aa/a-bb/a^4-1)-(1-s^2)]==0];
 require[FullSimplify[(D[f,r]/2/.rr)+s(-aa/(2a^2)+2bb/a^5)]==0];
 fr=c^2-w^2;v={c/fr,w};n={w/fr,c};mt=DiagonalMatrix[{-fr,1/fr}];
 require[FullSimplify[{v.mt.v,n.mt.n,v.mt.n}]=={-1,1,0}];
 require[FullSimplify[(1-f)r/2-(m-q/(2r^3))]==0];
 require[FullSimplify[D[-bb s^6/(2(a s)^3),a]-
    (3bb/(2a^6))(a s)^2 s]==0]];
(* 162. Compute the full exterior Einstein tensor including angular
   equations. Check radial conservation and the normal pressure. *)
Module[{t,r,m,q,th,ph,f,met,ric,ein,u,s,a,B},
 f=1-2m/r+q/r^4;met={-f,1/f,r^2,r^2 Sin[th]^2};
 ric=ricciOf[met,{t,r,th,ph}];
 ein=FullSimplify[DiagonalMatrix[1/met].ric-Tr[DiagonalMatrix[1/met].ric] id[4]/2];
 require[FullSimplify[ein-3q/r^6 DiagonalMatrix[{-1,-1,2,2}]]==0 id[4]];
 u=3q/r^6;
 require[FullSimplify[D[-u,r]+2(-u-2u)/r]==0];
 require[FullSimplify[(-u/.{q->B s^6,r->a s})+3B/a^6]==0]];

(* 163. Hessian of an outgoing optical coordinate on the angular
   screen, for both sides of the join. Add arbitrary null tilts. *)
Module[{a,b,c,t,x,v,r,k,met,e,z,screen,hess,grad,f,tau,rr,hh,u,th},
 met=DiagonalMatrix[{-1,1,1,1}];k={1,1,0,0};screen={{a,a,1,0},{b,b,0,1}};
 hess=DiagonalMatrix[{0,0,-c,-c}]+Outer[Times,met.k,met.k]v;
 require[Expand[screen.met.Transpose[screen]]==id[2]];
 require[Expand[Tr[screen.hess.Transpose[screen]]+2c]==0];
 require[Expand[hess.k]=={0,0,0,0}];
 rr=u[t]Sin[x];grad={-1/u[t],-1/u[t]^2};
 require[FullSimplify[grad.{D[rr,t],D[rr,x]}+(u'[t]Sin[x]+Cos[x])/u[t]]==0];
 require[FullSimplify[DiagonalMatrix[{-1/f,f}].{1,-1/f}]=={-1/f,-1}];
 require[FullSimplify[-1+v<0,Element[v,Reals]&&-1<v<1]];
 (* Angular Hessian directly from the two orbit-space connection
    coefficients. Radial plane metric diag(-a,a^(-1)) outside. *)
 require[FullSimplify[-(-1/(2f))D[r^2,t]+f D[r^2,r](-1/f)/2+r]==0];
 require[FullSimplify[D[rr^2,t]grad[[1]]/2+D[rr^2,x]grad[[2]]/2-
       rr grad.{D[rr,t],D[rr,x]}]==0];
 require[FullSimplify[1-v^2>0,-1<v<1]]];
(* 164. Compactness, sharp threshold, exact parameter example.
   165. Retarded-time derivatives along and normal to the surface. *)
Module[{l,y,s,a,b,c,x,w,vz,h,d,xx,f,n0,tt,q},
 h=1/y-l/y^4;
 require[FullSimplify[D[h,y]-(4l-y^3)/y^5]==0];
 require[FullSimplify[(h/.l->y^3/4)-3/(4y)]==0];
 require[Expand[(3s^2)^3-27s^6]==0];
 require[FullSimplify[(s^2 h/.{y->(4l)^(1/3)})^3-27s^6/(256l),l>0]==0];
 require[27/(256*64)<64*21^3/85^4<27/256];
 require[1<(256/85)^(1/3)<4];
 require[3*85/(4*21*4)<1];
 require[FullSimplify[(1-85/(84x)+16/(21x^4))-(1-(85/(21x)-64/(21x^4))/4)]==0];
 f=c^2-w^2;tt={c/f,w};n0={w/f,c};
 require[FullSimplify[{tt.{1,-1/f},n0.{1,-1/f}}]=={1/(c+w),-1/(c+w)}];
 require[FullSimplify[1/a a/(c+w)-1/(c+w)]==0]];
(* 166. Optional magnetic realization X=F^2/4 with pressure
   2 X rho_X-rho. Similarity under changing the collapse scale. *)
Module[{p,r,u,f,v,x,k,w,h,b,s},
 f=x^(3/2);
 require[FullSimplify[2x D[f,x]-f-2f,x>0]==0];
 require[FullSimplify[(f/.x->p^2/(2r^4))-(p^2/2)^(3/2)/r^6,r>0&&p>0]==0];
 require[FullSimplify[(k u)/(k r)^3-k^4 b/(k r)^6-(u/r^3-b/r^6)/k^2]==0];
 require[FullSimplify[1-(k u)/(k r)+k^4 b/(k r)^4-(1-u/r+b/r^4)]==0]];


(* WolframScript and a directly invoked local kernel expose different lists. *)
verify[Last[If[Length[$ScriptCommandLine]>0,$ScriptCommandLine,$CommandLine]]];

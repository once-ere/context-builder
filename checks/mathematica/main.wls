(* Evaluate the common integer program with an independent exact arithmetic kernel. *)
verify[path_String] := Module[{rows,values,counts,n=0,op,a,b},
  rows=ReadList[path,{Number,Number,Number}];
  values=ConstantArray[0,Length[rows]];
  counts=ConstantArray[0,666];
  Do[{op,a,b}=row;
     Switch[op,0,values[[++n]]=a,1,values[[++n]]=values[[a]]+values[[b]],
       2,values[[++n]]=values[[a]] values[[b]],
       _,If[op>=0 || values[[a]]!=values[[b]],Exit[2]]; counts[[-op]]++],
     {row,rows}];
  If[Total[counts]==0,Exit[3]];
  Do[If[counts[[i]]>0,Print[ToString[i]<>" "<>ToString[counts[[i]]]]],{i,666}]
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


(* 167. Future ingoing Eddington-Finkelstein chart, null normals
   with scalar product -1. Derive expansions by varying area. *)
Module[{r,m,f,g,l,n,exp},
 f=1-2m/r; g={{-f,1},{1,0}}; l={1,f/2}; n={0,-1};
 exp[k_]:=Together[k[[2]] D[4Pi r^2,r]/(4Pi r^2)];
 require[Simplify[{l.g.l,n.g.n,l.g.n}]=={0,0,-1}];
 require[Simplify[{exp[l],exp[n]}-{f/r,-2/r}]=={0,0}];
 require[Simplify[(exp[l] exp[n] r^2/2)-(2m/r-1)]==0];
 require[FullSimplify[exp[l]<0&&exp[n]<0,m>0&&0<r<2m]];
 require[Simplify[(r {exp[l],exp[n]}/.r->m)]=={-1,-2}]];
(* 168. Closed dust ball and its boundary geodesic. *)
Module[{x,t,a,k,r,w,y,z,s,m},
 a=k(1+Cos[t])/2;r=a Sin[x];w=D[a,t]/a;
 y=2(D[r,t]+D[r,x])/(a r); z=2(D[r,t]-D[r,x])/(a r);
 require[FullSimplify[(w^2+1)a-k]==0];
 require[FullSimplify[r^2 y z/4-k Sin[x]^2/a+1]==0];
 require[Simplify[{y r,z r}/.{x->Pi/6,t->2Pi/3}]=={0,-2Sqrt[3]}];
 require[Simplify[s^2(k/a-1)-(2m/(a s)-s^2)/.m->k s^3/2]==0];
 require[FullSimplify[{-Sqrt[7]+Sqrt[3],-Sqrt[7]-Sqrt[3]}.{1,1}<0]];
 require[FullSimplify[-Sqrt[7]+Sqrt[3]<0]]];
(* 169. Weighted shift on the orthonormal number basis. *)
Module[{n=7,phi,down,up,num,proj,u,v},
 phi[j_]:=j/(1+j^(2/3))^(3/2);
 down=Table[If[i==j-1,Sqrt[phi[j-1]],0],{i,n},{j,n}];
 up=Transpose[down]; num=DiagonalMatrix[Range[0,n-1]];proj=Take[id[n],n-1];
 require[Simplify[up.down]==DiagonalMatrix[Table[phi[j],{j,0,n-1}]]];
 require[Simplify[proj.comm[down,up].Transpose[proj]]==
    DiagonalMatrix[Table[phi[j+1]-phi[j],{j,0,n-2}]]];
 require[Simplify[comm[num,up]]==up];
 u=tensor[Take[down,3,3],id[3]];v=tensor[id[3],Take[up,3,3]];
 require[comm[u,v]==0 id[9]]];
(* 170. E(D), where D denotes bare mass per volume. Independent
   differentiation of the energy of a fixed eigenstate at changing V. *)
Module[{d,rho,x,v,n,mu,en,pr,cond},
 x=(d/rho)^(2/3); en=d/(1+x)^(3/2); pr=d D[en,d]-en;
 cond=d>0&&rho>0;
 require[FullSimplify[D[en,d]-(1+x)^(-5/2),cond]==0];
 require[FullSimplify[pr+en x/(1+x),cond]==0];
 require[FullSimplify[-D[v (en/.d->n mu/v),v]-(pr/.d->n mu/v),n>0&&v>0&&mu>0&&rho>0]==0];
 require[FullSimplify[Limit[en,d->Infinity],rho>0]==rho];
 require[FullSimplify[Limit[en/d,d->0,Direction->"FromAbove"],rho>0]==1]];
(* 171. General response law from the derivative of enclosed mass.
   Normalize 4 Pi G to one in these two derivative identities. *)
Module[{r,z,d,fun,m,u,pr,pt},
 d=z/r^3;m=r^3 fun[d]/3;u=D[m,r]/r^2;pr=-u;pt=-D[m,{r,2}]/(2r);
 require[Simplify[u-(fun[d]-d fun'[d])]==0];
 require[Simplify[pt+u+3 d^2 fun''[d]/2]==0];
 require[Simplify[D[pr,r]+2(pr-pt)/r]==0]];
(* 172. Evaluate all Einstein components, including the angular stress. *)
Module[{r,b,m,t,th,ph,d,f,u,pt,met,ric,ein,rho,base,x,cond},
 d=r^2+b^2; f=1-2m r^2/d^(3/2);
 u=6m b^2/d^(5/2);pt=u(3r^2-2b^2)/(2d);
 met={-f,1/f,r^2,r^2 Sin[th]^2};
 ric=ricciOf[met,{t,r,th,ph}];
 ein=DiagonalMatrix[1/met].ric;
 require[FullSimplify[ein-Tr[ein]id[4]/2-DiagonalMatrix[{-u,-u,pt,pt}]]==0 id[4]];
 require[Simplify[-D[u,r]+2(-u-pt)/r]==0];
 require[Simplify[u+pt-5r^2 u/(2d)]==0];
 base=6m/r^3;rho=6m/b^3;cond=r>0&&m>0&&b>0;
 x=(base/rho)^(2/3);
 require[FullSimplify[base/(1+x)^(3/2)-6m/d^(3/2),cond]==0];
 require[FullSimplify[base x/(1+x)^(5/2)-u,cond]==0]];
(* 173. Peak of compactness, smooth core and asymptotic mass. *)
Module[{r,b,m,c,q,z},
 c=2m r^2/(r^2+b^2)^(3/2);
 require[Simplify[D[c,r]-2m r(2b^2-r^2)/(r^2+b^2)^(5/2)]==0];
 require[FullSimplify[(c/.r->Sqrt[2] b)-4m/(3Sqrt[3]b),b>0]==0];
 require[FullSimplify[Limit[c/r^2,r->0],b>0]==2m/b^3];
 require[FullSimplify[Limit[r c,r->Infinity]]==2m];
 require[Simplify[1/(1-c)-1-c/(1-c)]==0];
 require[Expand[4(1+z)^3-27 z^2-(z-2)^2(4z+1)]==0]];
(* 174. Closed FLRW Einstein tensor at arbitrary scale, including
   spatial curvature. Project onto the comoving frame. *)
Module[{t,x,y,z,aa,a,d,r,b,m,s,c,w,g,v,ric,ein,u,p},
 a=aa[t];r=s a;d=r^2+b^2;c=2m r^2/d^(3/2);
 g={-1,a^2,a^2 Sin[x]^2,a^2 Sin[x]^2 Sin[y]^2};
 ric=ricciOf[g,{t,x,y,z}];v=DiagonalMatrix[1/g].ric;
 ein=FullSimplify[v-Tr[v]id[4]/2];
 u=6m/d^(3/2);p=-u b^2/d;
 w={aa'[t]^2->c/s^2-1,aa''[t]->m a(2b^2-r^2)/d^(5/2)};
 require[FullSimplify[(ein/.w)-DiagonalMatrix[{-u,p,p,p}]]==0 id[4]];
 require[FullSimplify[D[u,t]+3aa'[t](u+p)/a]==0];
 require[FullSimplify[D[r^3 u/6,t]+p r^2 D[r,t]/2]==0];
 require[Simplify[(a aa''[t]+aa'[t]^2+2+aa'[t]^2-a^2(u-p)/2)/.w]==0]];
(* 175. Normal stress and full junction equations. *)
Module[{r,c,v,f,vec,n,met,force,fp,en,u},
 f=c^2-v^2; vec={c/f,v};n={v/f,c};met=DiagonalMatrix[{-f,1/f}];
 require[Simplify[{vec.met.vec,vec.met.n,n.met.n}]=={-1,0,1}];
 require[Simplify[{vec.(-u met).n,n.(-u met).n}]=={0,-u}];
 force={-c fp v/f^2+fp vec[[1]]v/f,-fp/2+f fp vec[[1]]^2/2-fp v^2/(2f)};
 require[Simplify[force]=={0,0}]; require[Simplify[n[[2]]/r-c/r]==0]];
(* 176. Direct inequalities for the two roots and one late bounce. *)
Module[{cf,cm},
 cf[x_]:=2 x^2/(x^2+1)^(3/2);cm[x_]:=2 x^2/(x^2+1/4)^(3/2);
 require[FullSimplify[cf[1/4]<1/4<cf[1/2]&&cf[8]<1/4<cf[7]]];
 require[FullSimplify[1/4<cf[Sqrt[2]]<1]];
 require[FullSimplify[cm[1]>1&&cm[0]==0&&cm[10]<1/4]];
 require[Simplify[cm[1]-16/(5Sqrt[5])]==0]];
(* 177-179. Radial norm, retarded derivative, and compact surface test. *)
Module[{s,z,c,w,f,g,dv,n,k,met,screen,l,a,h,sk,hess,vel,alpha},
 require[Simplify[1-z^2 s^2-z^2(w-s^2)-(1-z^2 w)]==0];
 require[FullSimplify[1-z^2 w>0,0<z<=1&&0<w<1]];
 f=c^2-w^2;g={1,-1/f};dv={c/f,w};n={w/f,c};
 require[Simplify[{g.dv,g.n}]=={1/(c+w),-1/(c+w)}];
 require[Simplify[g.DiagonalMatrix[{-1/f,f}].g]==0];
 require[Simplify[alpha (g.n)(c+w)]== -alpha];
 met=DiagonalMatrix[{-1,1,1,1}];k={1,1,0,0};screen={{l,l,1,0},{a,a,0,1}};
 hess=DiagonalMatrix[{0,0,-h,-h}]+alpha Outer[Times,met.k,met.k];
 require[Simplify[screen.met.Transpose[screen]]==id[2]];
 require[Simplify[{hess.k,Tr[screen.hess.Transpose[screen]]}]=={{0,0,0,0},-2h}];
 sk=Array[aa0,{4,4}];require[Expand[Tr[screen.(sk-Transpose[sk]).Transpose[screen]]]==0];
 require[FullSimplify[vel-1<0,-1<vel<1]];
 require[FullSimplify[-2h-alpha<0,h>0&&alpha>0]]];
(* 180. Universal density scale or mass sector. *)
Module[{b,m,rho,gg,f,cond},
 cond=m>0&&rho>0&&gg>0;
 b=(3m/(4Pi gg rho))^(1/3);f=4m/(3Sqrt[3]b);
 require[FullSimplify[f^3-256 Pi gg rho m^2/(243Sqrt[3]),cond]==0];
 require[FullSimplify[(b/.rho->3/(4Pi gg m^2))-m,m>0&&gg>0]==0];
 require[FullSimplify[6m/(2m)^3-3/(4m^2)]==0]];
(* 181. Compressibility and the obstruction to a local refinement.
   The ratio of fixed-cap energies at d and 8d gives a strict gap. *)
Module[{d,u,h,p},
 u=d^(2/3);h=d/(1+u)^(3/2);p=d D[h,d]-h;
 require[FullSimplify[D[p,d]/D[h,d]+5u/(3(1+u)),d>0]==0];
 require[FullSimplify[D[h,{d,2}]/D[h,d]+5u/(3d(1+u)),d>0]==0];
 require[FullSimplify[8(h/.d->1)>(h/.d->8)]];
 require[FullSimplify[Limit[h,d->Infinity]]==1]];

(* 182. The shape of the occupation spectrum and the failure of
   additivity when the interior level uses a sum of occupations. *)
Module[{x,u,j,y,z,g,h,n,m,b,v,d},
 h[x_]:=1-x/2;g[j_]:=j h[u j];
 require[Expand[g[j+2]-2g[j+1]+g[j]]==-u];
 require[Expand[g[j]+u j^2/2]==j];
 require[MinValue[{2/5-y/2+y^3,y>=0},y]>0];
 require[Table[D[y^3,{y,z}]/.y->0,{z,0,2}]=={0,0,0}];
 (* A finite shift including the upper endpoint correction. *)
 b=Table[If[i+1==k,Sqrt[g[k-1]],0],{i,8},{k,8}];
 d=DiagonalMatrix[Range[0,7]];
 require[Simplify[comm[d,b]+b]==0 id[8]];
 require[Simplify[Transpose[b].b-DiagonalMatrix[g /@ Range[0,7]]]==0 id[8]];
 require[Simplify[comm[b,Transpose[b]]-DiagonalMatrix[Append[Table[g[j+1]-g[j],{j,0,6}],-g[7]]]]==0 id[8]];
 require[Expand[g[m+n]-g[m]-g[n]]==-m n u]];
(* 183. Density and pressure use the areal volume. The material
   volume differs by a fixed factor for the chosen closed ball. *)
Module[{x,r,v,m,q,g,p,d,rho,n,b,h,w,chi},
 x=q^2/(m r);v=4Pi r^3/3;d=m/(g v);rho=d (1-x/2);
 p=Simplify[-D[v rho,r]/D[v,r]];
 require[Simplify[p+q^2/(8Pi g r^4)]==0];
 require[Simplify[rho+3p-d(1-x)]==0];
 require[Simplify[D[p,r]/D[rho,r]+2x/(3(3-2x))]==0];
 require[Simplify[rho+p-d(1-2x/3)]==0];
 require[Simplify[D[rho,r]+3(rho+p)/r]==0];
 require[FullSimplify[Integrate[Sin[chi]^2,{chi,0,b}]-(b-Sin[b]Cos[b])/2]==0];
 h=n (1-b n^(1/3)/2);w=n D[h,n];
 require[Simplify[w-h+b n^(4/3)/6]==0];
 require[Simplify[n^2 D[h,{n,2}]/w+2b n^(1/3)/(3(3-2 b n^(1/3)))]==0]];
(* 184. Derive both angular components from the connection. The
   field convention is E=Q/r^2 with stress normalisation 1/(4 Pi G). *)
Module[{r,m,q,f,met,ric,v,th,t,ph,field,up,sq,em},
 f=1-2m/r+q^2/r^2;met={-f,1/f,r^2,r^2 Sin[th]^2};
 ric=ricciOf[met,{t,r,th,ph}];v=DiagonalMatrix[1/met].ric;
 field=Array[0&,{4,4}];field[[1,2]]=q/r^2;field[[2,1]]=-q/r^2;
 up=DiagonalMatrix[1/met].field.DiagonalMatrix[1/met];
 sq=Tr[up.Transpose[field]];em=2(up.Transpose[field]-id[4]sq/4);
 require[Simplify[D[r^2 up[[1,2]],r]]==0];
 require[FullSimplify[v-Tr[v]id[4]/2-em]==0 id[4]];
 require[FullSimplify[em-q^2/r^4 DiagonalMatrix[{-1,-1,1,1}]]==0 id[4]];
 require[Simplify[D[r(1-f)/2,r]-q^2/(2r^2)]==0]];
(* 185. All components of the interior equation. A second check
   substitutes the acceleration rather than differentiating at rest. *)
Module[{t,x,y,z,aa,a,r,m,q,s,c,g,ric,v,ein,u,p,w},
 a=aa[t];r=s a;c=2m/r-q^2/r^2;
 g={-1,a^2,a^2 Sin[x]^2,a^2 Sin[x]^2 Sin[y]^2};
 ric=ricciOf[g,{t,x,y,z}];v=DiagonalMatrix[1/g].ric;
 ein=FullSimplify[v-Tr[v]id[4]/2];
 u=6m/r^3-3q^2/r^4;p=-q^2/r^4;
 w={aa'[t]^2->c/s^2-1,aa''[t]->(-m/r^2+q^2/r^3)/s};
 require[FullSimplify[(ein/.w)-DiagonalMatrix[{-u,p,p,p}]]==0 id[4]];
 require[Simplify[D[u,t]+3aa'[t](u+p)/a]==0];
 require[Simplify[(a aa''[t]+aa'[t]^2+2+aa'[t]^2-a^2(u-p)/2)/.w]==0];
 require[Simplify[(D[s^2 aa'[t]^2+s^2-c,t])/.w]==0]];
(* 186. Moving charged edge. Check the tangent, normal, electric
   field and acceleration and the charge conservation law. *)
Module[{c,v,f,fp,t,n,g,r,q,m,u,z,force},
 f=c^2-v^2;fp=2m/r^2-2q^2/r^3;
 t={c/f,v};n={v/f,c};g=DiagonalMatrix[{-f,1/f}];
 u=q^2/r^4;
 require[Simplify[{t.g.t,n.g.n,t.g.n}]=={-1,1,0}];
 require[Simplify[{t.(-u g).n,n.(-u g).n}]=={0,-u}];
 require[Simplify[t.{{0,q/r^2},{-q/r^2,0}}.n-q/r^2]==0];
 force={-c fp v/f^2+fp t[[1]]v/f,-fp/2+f fp t[[1]]^2/2-fp v^2/(2f)};
 require[Simplify[force]=={0,0}];require[Simplify[n[[2]]/r-c/r]==0];
 require[Simplify[D[r^2(q/(4Pi r^2)),r]]==0]];
(* 187. Closed form of both expanding and contracting arcs.
   Differentiate in anomaly, which remains regular at either turn. *)
Module[{u,e,s,m,q2,r,dt,v,acc,b,h,f,z},
 q2=m^2(1-e^2)/s^2;r=m(1-e Cos[u])/s^2;dt=r/s;
 v=D[r,u]/dt;acc=D[v,u]/dt;
 require[FullSimplify[v^2-2m/r+q2/r^2+s^2]==0];
 require[FullSimplify[acc+m/r^2-q2/r^3]==0];
 require[Simplify[Integrate[dt,{u,0,2Pi}]-2Pi m/s^3]==0];
 require[FullSimplify[(q2/(m r)/.u->0)==1+e&& (q2/(m r)/.u->Pi)==1-e,0<=e<=1/10&&s>0&&m>0]];
 f=-m/z^2+m b/z^3;
 require[Simplify[(D[f,z]/.z->b)+m/b^3]==0];
 require[Simplify[(f/.z->b)]==0]];
(* 188. Second variation of the solid in a rest tetrad. Rank-one
   spatial gradients suffice by rotation. Keep independent velocities. *)
Module[{u,a,b,c,v,w,z,x,f,mat,det2,j1,j2,dlin,t2,coef,mu,h,dp},
 f=id[3]+u Outer[Times,{a,b,c},{1,0,0}];
 mat=f.Transpose[f]-u^2 Outer[Times,{v,w,z},{v,w,z}];
 det2=Det[mat];j1=D[det2,u]/.u->0;j2=D[det2,{u,2}]/.u->0;
 require[Simplify[j1/2-a]==0];
 require[Simplify[j2/4-j1^2/8+(v^2+w^2+z^2)/2]==0];
 dlin=D[mat,u]/.u->0;dlin=dlin-id[3]j1/3;
 t2=Tr[dlin.dlin];require[Simplify[t2-8a^2/3-2(b^2+c^2)]==0];
 coef=-h(j2/4-j1^2/8)-dp a^2/2-mu t2/4;
 require[Simplify[2coef-h(v^2+w^2+z^2)+(dp+4mu/3)a^2+mu(b^2+c^2)]==0]];
(* 189. Exact sound cone, kinetic sign and a threshold failure. *)
Module[{x,k,h,l,t,s,b},
 k=-2x/(3(3-2x));h=1-2x/3;t=3/4;l=k+4t/3;
 require[FullSimplify[h>=4/15&&k<0&&1/12<=l<=1/2&&0<t<1,9/10<=x<=11/10]];
 require[Simplify[(l/.x->9/8)]==0];
 require[Simplify[(l/.x->23/20)]<0];
 require[FullSimplify[D[l,x]<0,9/10<=x<=11/10]];
 require[Simplify[Det[DiagonalMatrix[{l,t,t}]-s id[3]]-(l-s)(t-s)^2]==0]];
(* 190. Scale cancellation and all radii. Include the neutral dust
   limit and the explicit finite example for the two plots. *)
Module[{m,q,l,r,c,x,z,n,s},
 c=2m/r-q^2/r^2;x=q^2/(m r);
 require[Simplify[c-(m/q)^2(1-(1-x)^2)]==0];
 require[Simplify[(c/.{m->n m,r->n r,q->n q})-c]==0];
 require[Simplify[(c/.q->0)-2m/r]==0];
 require[FullSimplify[(1-(1-(q^2/(m r)))^2)/l^2<1,l>1&&m>0&&r>0&&q>0]];
 require[FullSimplify[1-z^2 s^2-z^2(n-s^2)>0,0<=z<=1&&0<s<1&&0<n<1]];
 require[FullSimplify[1-1/(5/4)^2==9/25&&(1-1/100)/(5/4)^2==396/625]];
 require[Simplify[D[2m/r-q^2/r^2,r]/.r->q^2/m]==0]];
(* 191. Retarded label and two-dimensional screen. *)
Module[{c,v,f,d,t,n,a,b,u,l,k,h,g,z,r,e,mm},
 f=c^2-v^2;d={1,-1/f};t={c/f,v};n={v/f,c};
 require[Simplify[{d.t,d.n}]=={1/(c+v),-1/(c+v)}];
 require[Simplify[d.DiagonalMatrix[{-1/f,f}].d]==0];
 require[Simplify[z (d.n)(c+v)]==-z];
 g=DiagonalMatrix[{-1,1,1,1}];k={1,1,0,0};e={{a,a,1,0},{b,b,0,1}};
 mm=DiagonalMatrix[{0,0,-h,-h}]+u Outer[Times,g.k,g.k];
 require[Simplify[e.g.Transpose[e]]==id[2]];
 require[Simplify[{mm.k,Tr[e.mm.Transpose[e]]}]=={{0,0,0,0},-2h}];
 require[FullSimplify[-2h-l<0,h>0&&l>0]];
 require[FullSimplify[v-1<0,-1<v<1]]];

(* 192. Exact critical damping in local proper phase. Include the
   polynomial inequalities that give uniform bounds on the tails. *)
Module[{s,p,q,y,v},
 y=(p+(p+q)s)Exp[-s];v=D[y,s];
 require[Simplify[{y,v}/.s->0]=={p,q}];
 require[Simplify[{v-(q-(p+q)s)Exp[-s],D[v,s]+y+2v}]=={0,0}];
 require[Simplify[D[y^2+v^2,s]+4v^2]==0];
 require[FullSimplify[2(1+s+s^2/2+s^3/6)>s(1+2s)&&2(1+s)>1+2s,s>=0]];
 require[Limit[(1+s)(1+2s)Exp[-s],s->Infinity]==0]];
(* 193-194. Compute Ricci directly from an arbitrary diagonal
   spherical metric. Delay simplification until the final difference
   so that no particular stress or motion is built into the check. *)
Module[{t,x,y,z,aa,bb,rr,a,b,r,enc,met,g,xx,ga,ric,ei,u,w,c,d,h00,h01,h11,curv,pred},
 a=aa[t,x];b=bb[t,x];r=rr[t,x];xx={t,x,y,z};
 met={-a^2,b^2,r^2,r^2 Sin[y]^2};g=DiagonalMatrix[met];
 ga=Table[(KroneckerDelta[i,k]D[met[[i]],xx[[j]]]+KroneckerDelta[i,j]D[met[[i]],xx[[k]]]-
 KroneckerDelta[j,k]D[met[[j]],xx[[i]]])/(2met[[i]]),{i,4},{j,4},{k,4}];
 ric=Table[Sum[D[ga[[k,i,j]],xx[[k]]]-D[ga[[k,i,k]],xx[[j]]]+
 Sum[ga[[k,k,l]]ga[[l,i,j]]-ga[[k,j,l]]ga[[l,i,k]],{l,4}],{k,4}],{i,4},{j,4}];
 ei=ric-g Tr[DiagonalMatrix[1/met].ric]/2;
 u=D[r,t]/a;w=D[r,x]/b;enc=r(1+u^2-w^2)/2;
 c=D[a,x]/(a b);d=D[b,t]/(a b);
 h00=D[u,t]/a-c w;h01=D[w,t]/a-c u;h11=D[w,x]/b-d u;
 curv=D[d,t]/a+d^2-D[c,x]/b-c^2;
 pred=DiagonalMatrix[{a^2(2enc/r^3-2h11/r),b^2(-2enc/r^3-2h00/r),
 r^2((h11-h00)/r-curv),r^2 Sin[y]^2((h11-h00)/r-curv)}];
 pred[[1,2]]=pred[[2,1]]=-2 a b h01/r;
 require[FullSimplify[ei-pred]==0 id[4]]];
(* 193-194. Here enc and encX denote M times a shell fraction and M times
   the derivative of that fraction. Substitute arbitrary radial jets. No division by velocity. *)
Module[{r,j,enc,encX,c,cx,d,v,g,gx,force,fx,dtg,h00,h11,base,p,rho},
 force=-enc/r^2+c g;dtg=v(force+enc/r^2)/g;
 gx=(v d j-encX/r+enc j/r^2)/g;fx=2enc j/r^3-encX/r^2+cx g+c gx;
 require[Simplify[dtg-c v]==0];
 require[Simplify[(d j+c j v/g)/j-dtg/g-d]==0];
 h00=force-c g;h11=g gx/j-d v;
 base=(fx+c j(force-v d)/g)/j-g cx/j-c^2;
 rho=2encX/(r^2 j);p=c r rho/(2g);
 require[Simplify[{2enc/r^3-2h11/r-rho,-2enc/r^3-2h00/r,(h11-h00)/r-base-p}]=={0,0,0}];
 require[Simplify[base-(2enc/r^3-encX/(r^2 j)-c encX/(g r j))]==0];
 require[Simplify[c rho-2g p/r]==0];
 require[Simplify[-rho (2v/r+d+c v/g)+d rho+2v(rho+p)/r]==0]];
(* 195. The shell solution in clock phase, chain rule for J and
   integrating factor for the clock. Here a is the mass profile. *)
Module[{x,z,v,a,f,g2,dslog,b,k,w,j,nu,r,c,xx},
 f=1/z^2-(z-1)-2v;g2=1+x^2 a(v^2-2/z);
 dslog=(D[g2,z]v+D[g2,v](-z+1-2v))/(2g2);
 require[Simplify[dslog-x^2 a v f/g2]==0];
 j=z+x(w+v b);nu=x a f j/g2;
 require[Simplify[k+nu-b dslog-k-x a f(z+x w)/g2]==0];
 r=x z;c=x a f/Sqrt[g2];
 require[Simplify[-x^3 a/r^2+c Sqrt[g2]-x a(1-z-2v)]==0];
 require[Simplify[c r/(2Sqrt[g2])-x^2 a z f/(2g2)]==0]];
(* 196. Interval arithmetic done in rational numbers. Each positive
   denominator is bounded below before inversion. *)
Module[{z,v,s},
 require[16/25<1-1/4*16/15&&1+1/(8*16^2)<36/25];
 require[1/2<256/289-3/16&&256/225+3/16<3/2];
 require[3/2(1/4+1/8*3/2*9/8*25/16)<1];
 require[1/8*17/16*3/2*25/32<1/6];
 require[1-6/32==13/16&&1+6/32==19/16];
 require[(1/8)(3/2)(19/16)(25/16)<1/2];
 require[FullSimplify[3+2s>=5/2,Abs[s]<=1/4&&Element[s,Reals]]]];
(* 197. Density, radial metric and differentiated velocity.
   k=a'/(2a). The final bound implies convergence of the lapse. *)
Module[{z,j,g,g0,h,v,p,q,s,y,w,b,k,xx,f,acc},
 y=(p+(p+q)s)Exp[-s];w=D[y,s];acc=D[w,s];
 require[Simplify[acc+y+2w]==0];
 require[Expand[z^2 j-1-(z-1)(z+1)j-j+1]==0];
 require[Simplify[(1+h(v^2-2/z))-(1-2h)-h(v^2+2(z-1)/z)]==0];
 require[Simplify[j/g-1/g0-(j-1)/g-(g0^2-g^2)/(g g0(g+g0))]==0];
 require[Limit[(1+s)^3 Exp[-s],s->Infinity]==0]];
(* 198. Surface in Schwarzschild coordinates and matching of both
   independent extrinsic curvatures. Express M/R^2 by w. *)
Module[{g,v,c,f,t,n,met,w,acc,at,ar,r,k},
 f=g^2-v^2;t={g/f,v};n={v/f,g};met=DiagonalMatrix[{-f,1/f}];
 require[Simplify[{t.met.t,t.met.n,n.met.n}]=={-1,0,1}];
 acc=c g-w;
 at=c v/f-2w g v/f^2+2w t[[1]]v/f;
 ar=acc+w f t[[1]]^2-w v^2/f;
 require[Simplify[{at,ar}-c n]=={0,0}];
 require[Simplify[n[[2]]/r-g/r]==0];
 require[Simplify[{1,-1/f}.t-1/(g+v)]==0];
 require[Simplify[{1,-1/f}.n+1/(g+v)]==0]];
(* 199. Absolute compactness, scale invariance and the vacuum tensor. *)
Module[{x,a,z,l,r,m,t,p,q,f},
 require[FullSimplify[0<=2x^2 a/z<=4/15,0<=x<=1&&0<a<=1/8&&z>=15/16]];
 require[Simplify[2(l m)/(l r)-2m/r]==0];
 require[Simplify[l m/(l r)^3-m/(l^2 r^3)]==0];
 f=1-2m/r;
 require[FullSimplify[ricciOf[{-f,1/f,r^2,r^2 Sin[p]^2},{t,r,p,q}]]==0 id[4]]];
(* 200. An arbitrary graph of a null component over the angular plane.
   Verify the sign at a minimum and the one-sided derivative at the cusp. *)
Module[{a,b,g,k,h,d,l,p,j,v,u,n},
 g=DiagonalMatrix[{-1,1,1,1}];k={1,1,0,0};p={{a,a,1,0},{b,b,0,1}};
 d=DiagonalMatrix[{0,0,-h,-h}]+l Outer[Times,g.k,g.k];
 require[Simplify[p.g.Transpose[p]]==id[2]];
 require[Simplify[{d.k,Tr[p.d.Transpose[p]]}]=={{0,0,0,0},-2h}];
 require[FullSimplify[-2h-j<0,h>0&&j>0]];
 require[FullSimplify[v-1<0,-1<v<1]];
 require[FullSimplify[(u/(n+v))(n+v)==u,n>Abs[v]&&Element[{u,n,v},Reals]]]];
(* 201-202. Dimensionless CCR and damping. Derive drift and diffusion
   with finite ladder matrices, testing away from the cutoff. *)
Module[{a,q,p,h,d,gen,obs,drift,u,w,g,j,t,s,c,b,prop,dag,sg,lam},
 a=Table[If[i+1==k,Sqrt[k-1],0],{i,12},{k,12}];
 q=(a+Transpose[a])/Sqrt[2];p=(a-Transpose[a])/(I Sqrt[2]);h=p.p/2;
 gen[o_]:=I comm[h,o]+2Transpose[a].o.a-Transpose[a].a.o-o.Transpose[a].a;
 obs={q,p};drift={p-q,-p};
 require[Take[comm[q,p],8,8]==I id[8]];
 Do[require[Simplify[Take[gen[obs[[i]]]-drift[[i]],8,8]]==0 id[8]],{i,2}];
 Do[u=obs[[i]];w=obs[[k]];
 require[Simplify[Take[gen[(u.w+w.u)/2]-
 (drift[[i]].w+w.drift[[i]]+u.drift[[k]]+drift[[k]].u)/2,8,8]]==KroneckerDelta[i,k] id[8]],{i,2},{k,2}];
 g={{-1,1},{0,-1}};j={{0,1},{-1,0}};prop[t_]:=Exp[-t]{{1,t},{0,1}};
 require[Simplify[D[prop[t],t]-g.prop[t]]==0 id[2]];
 require[Simplify[prop[t].j.Transpose[prop[t]]]==Exp[-2t]j];
 require[Simplify[Det[prop[t]]]==Exp[-2t]];
 require[Sort[Eigenvalues[id[2]+I j]]=={0,2}];
 sg={{3,1},{1,2}}/4;
 require[g.sg+sg.Transpose[g]+id[2]==0 id[2]];
 require[sg[[1,1]]>0&&Det[sg]==5/16];
 require[Simplify[D[sg-prop[t].sg.Transpose[prop[t]],t]-prop[t].Transpose[prop[t]]]==0 id[2]];
 require[FullSimplify[Limit[prop[t].sg.Transpose[prop[t]],t->Infinity]]==0 id[2]]];
(* 203. Neutral obstruction. Compare the exact Schwarzschild pair
   and evaluate the curvature in the static spherical ansatz. *)
Module[{r,m,f,g,l,n,k},
 f=1-2m/r;g={{-f,1},{1,0}};l={1,f/2};n={0,-1};
 require[Simplify[{l.g.l,n.g.n,l.g.n}]=={0,0,-1}];
 require[Simplify[2{l[[2]],n[[2]]}/.r->m]=={-1,-2}];
 k=D[f,{r,2}]^2+4(D[f,r]/r)^2+4((1-f)/r^2)^2;
 require[Simplify[k-48m^2/r^6]==0];
 require[Simplify[(k/.r->m)m^4]==48];
 require[FullSimplify[-1+r<0&&-2+r<0,Abs[r]<1&&Element[r,Reals]]]];
(* 203. Also contract the Riemann tensor calculated from the metric.
   Work away from f=0. The scalar simplifies before r=M is used. *)
Module[{t,r,th,ph,m,f,x,co,ga,ri,k},
 f=1-2m/r;co={t,r,th,ph};x={-f,1/f,r^2,r^2 Sin[th]^2};
 ga=Table[(KroneckerDelta[i,l]D[x[[i]],co[[j]]]+KroneckerDelta[i,j]D[x[[i]],co[[l]]]-
 KroneckerDelta[j,l]D[x[[j]],co[[i]]])/(2x[[i]]),{i,4},{j,4},{l,4}];
 ri=Table[Simplify[D[ga[[i,l,j]],co[[h]]]-D[ga[[i,h,j]],co[[l]]]+
 Sum[ga[[i,h,w]]ga[[w,l,j]]-ga[[i,l,w]]ga[[w,h,j]],{w,4}]],{i,4},{j,4},{h,4},{l,4}];
 k=Sum[x[[i]]ri[[i,j,h,l]]^2/(x[[j]]x[[h]]x[[l]]),{i,4},{j,4},{h,4},{l,4}];
 require[FullSimplify[k-48m^2/r^6]==0]];
(* 204. Large pulse. s is proper phase. Bounds use e>8/3. *)
Module[{s,z,v},
 z=1-s Exp[-s];v=D[z,s];
 require[Simplify[v-(s-1)Exp[-s]]==0];
 require[Simplify[D[v,s]-(2-s)Exp[-s]]==0];
 require[FullSimplify[5/8<(z/.s->1)<1&&Exp[-2]<1/7]];
 require[1-1/4*8/5==3/5&&64/25+3/8+2<5];
 require[FullSimplify[(5/8)(5/3)^(3/2)<3/2]];
 require[FullSimplify[s(1-s)<=1/4,Element[s,Reals]]];
 require[5/8-3/8==1/4&&1/8*5*5/6==25/48]];

(* 205. Measure the vacuum mass directly from the metric. Keep total
   physical mass and its length mm independent of all coordinates.
   Use an arbitrary material function and arbitrary evolving radius. *)
Module[{r,t,x,mass,gn,mm,f,lambda,a,rr,z,l,frac,j,kappaRho,ft,bb,u,w,c},
 mm=gn mass; f=1-2 mm/r;
 require[{D[mm,r],D[mm,t],D[mm,x]}=={0,0,0}];
 require[Simplify[{r(1-f)/2-mm,D[r(1-f)/2,r],r D[f,r]+f-1}]=={0,0,0}];
 require[Simplify[2D[r(1-ft[r])/2,r]-(1-ft[r]-r ft'[r])]==0];
 frac=x^3 a[x]/a[1];
 require[Simplify[{frac/.x->0,frac/.x->1,D[frac,t]}]=={0,1,0}];
 require[Simplify[D[frac,x]-x^2(3 a[x]+x a'[x])/a[1]]==0];
 rr=l x z[t,x]; j=D[rr,x];
 kappaRho=2mm D[frac,x]/(rr^2 j);
 require[Simplify[(kappaRho/.mass->l a[1]/gn)-2(3a[x]+x a'[x])/(l^2 z[t,x]^2 (j/l))]==0];
 require[Simplify[2D[mm,x]/(rr^2 j)]==0];
 require[Limit[2mm/r,r->0,Direction->"FromAbove",Assumptions->gn>0&&mass>0]===Infinity];
 require[Simplify[(2mm frac/rr)/.mass->l a[1]/gn]==2x^2 a[x]/z[t,x]];
 require[Simplify[2u mm frac/rr+2rr(u(-mm frac/rr^2+c w)-w c u)]==0]];
(* 206. Constant ADM mass does not exclude trapping in dust. The
   angular term and the proper velocity determine the enclosed fraction.
   B is the initial scale and b the instantaneous scale. *)
Module[{b,bb,chi,edge,r,rd2,gm,totalLength,lam},
 r=b Sin[chi];rd2=(bb/b-1)Sin[chi]^2;
 totalLength=bb Sin[edge]^3/2;lam=(Sin[chi]/Sin[edge])^3;
 gm=Simplify[r(1+rd2-Cos[chi]^2)/2];
 require[FullSimplify[gm-totalLength lam]==0];
 require[FullSimplify[{D[gm,b],D[totalLength,b],D[totalLength,chi],lam/.chi->edge}]=={0,0,0,1}];
 require[Simplify[(r-totalLength)/.{edge->Pi/6,chi->Pi/6,b->bb/8}]==0];
 require[FullSimplify[2{-Sqrt[7]Sin[Pi/6]+Cos[Pi/6],-Sqrt[7]Sin[Pi/6]-Cos[Pi/6]}==
   {-Sqrt[7]+Sqrt[3],-Sqrt[7]-Sqrt[3]}]];
 require[FullSimplify[-Sqrt[7]+Sqrt[3]<0&&-Sqrt[7]-Sqrt[3]<0]]];

(* 207. Two shifts on words. Check L_i^* L_j between levels with
   padding, and compare two distinct tensor factors. *)
Module[{l,t,p,dim=15,a,b,e},
 l[i_]:=Table[Boole[r==2(c-1)+i+1],{r,dim},{c,dim}];
 p=DiagonalMatrix[Prepend[ConstantArray[0,dim-1],1]];
 require[Sum[l[i].Transpose[l[i]],{i,2}]==id[dim]-p];
 Do[require[Take[Transpose[l[i]].l[j],7,7]==KroneckerDelta[i,j]id[7]],{i,2},{j,2}];
 a=l[1]+Transpose[l[1]];b=l[2]+Transpose[l[2]];
 require[comm[a,b].UnitVector[dim,1]!=0 UnitVector[dim,1]];
 require[comm[tensor[Take[a,4,4],id[4]],tensor[id[4],Take[b,4,4]]]==0 id[16]]];
(* 208. Exact contraction norm, all real future times. *)
Module[{s,t,z,h,a,r,b},
 a={{0,1},{-1,-2}};b[t_]:={{1+t,t},{-t,1-t}};h[t_]:=Exp[-t]b[t];
 require[Simplify[D[h[s],s]-a.h[s]]==0 id[2]];
 require[Simplify[h[s].h[t]-h[s+t]]==0 id[2]];
 require[Transpose[a]+a==DiagonalMatrix[{0,-4}]];
 require[Det[b[s]]//Simplify//(#==1&)];
 require[Simplify[Tr[Transpose[b[s]].b[s]]]==2+4s^2];
 r=Exp[-s](Sqrt[1+s^2]+s);
 require[FullSimplify[Det[Transpose[h[s]].h[s]-r^2 id[2]]]==0];
 require[FullSimplify[D[r,s]/r==-1+1/Sqrt[1+s^2],s>=0]];
 require[Limit[r,s->Infinity]==0]];
(* 209. A non-normal rational contraction. Resolve the Stinespring
   isometry as a sum over all prefixes of an input of length <= 3.
   Intertwining tests all padded columns, not only one-letter inputs. *)
Module[{h,l,t,g,d,dim=15,word,kmat,alpha,tt,j,words,empty,basis},
 h={{2,1},{-1,0}}/3;
 l[i_]:=Table[Boole[r==2(c-1)+i+1],{r,dim},{c,dim}];
 t[i_]:=Sum[h[[i,j]]l[j],{j,2}];
 g=id[dim]-Sum[t[j].Transpose[t[j]],{j,2}];
 require[PositiveDefiniteMatrixQ[g]];
 words=Join@@Table[Tuples[{1,2},k],{k,0,3}];
 tt[w_]:=Fold[Dot,id[dim],t/@w];
 require[Total[(tt[#].g.Transpose[tt[#]])&/@words]==id[dim]];
 (* Remove one output letter. The word order is first-letter first.
    The exact squared defect avoids any matrix square-root rounding. *)
 Do[require[If[Length[w]<3,Transpose[tt[Prepend[w,i]]],0 id[dim]]==
  Transpose[tt[w]].Transpose[t[i]]],{w,words},{i,2}]];
(* 210. Exact inverse for preparation using a real superposition of
   the empty word and a prescribed direction of one-letter states. *)
Module[{r,u,v,d,z},
 u=2r/(1+Sqrt[1-4r^2]);
 require[FullSimplify[u/(1+u^2)==r,0<=r<=1/2]];
 require[FullSimplify[0<=u<=1,0<=r<=1/2]];
 require[1/128<1/2&&1/128<1/64];
 require[Simplify[(1+v^2+z^2)^2-4(v^2+z^2)-(1-v^2-z^2)^2]==0]];
(* 211. Static ball. Compute all mixed Einstein components in the
   areal chart directly, then compare first proper derivatives. *)
Module[{x,t,p,q,l,r,f,n,v,u,co,met,re,ein,g,pr,ex},
 f=1-r^2/(4l^2);n=(3/4)^(3/4) f^(-1/4);
 met={-n^2,1/f,r^2,r^2 Sin[p]^2};
 re=ricciOf[met,{t,r,p,q}];g=DiagonalMatrix[1/met].re;
 ein=g-Tr[g]id[4]/2;
 require[FullSimplify[ein-(3/(4l^2))DiagonalMatrix[{-1,0,r^2/(16l^2 f),r^2/(16l^2 f)}],0<r<l]==0 id[4]];
 ex=1-l/(4r);
 require[FullSimplify[ricciOf[{-ex,1/ex,r^2,r^2 Sin[p]^2},{t,r,p,q}],r>l&&l>0]==0 id[4]];
 require[FullSimplify[{f-ex,n-Sqrt[ex],Sqrt[f]D[n,r]-Sqrt[ex]D[Sqrt[ex],r]}/.r->l,l>0]=={0,0,0}];
 require[FullSimplify[0<=r^2/(16l^2 f)<=1/12&&D[n,r]>=0&&f>=3/4,l>0&&0<=r<=l]];
 require[FullSimplify[D[r(1-ex)/2,r]==0&&r(1-ex)/2==l/8]]];
(* 212. Tilted slice. Compute projected radial and angular Hessians
   from the connection in proper distance, including the lapse term. *)
Module[{a,b,r,z,u,w,n,k,h,hr},
 h={{b u,-u/a},{-u/a,b u/a^2}};
 hr={b/a,1};
 require[Simplify[(hr.h.hr)/(1-b^2)+b u/a^2]==0];
 require[Simplify[-b/a*r*z/r^2+b z/(a r)]==0];
 require[Simplify[(-1+b^2)/a^2/.b->1/2]==-3/(4a^2)];
 require[FullSimplify[-u/(2a^2)<=0&&z/(2a r)>0,u>=0&&a>0&&z>0&&r>0]];
 require[FullSimplify[Min[w-z,-w-z]<0,z>0&&Element[w,Reals]]]];
(* 213. Bilinear metric comparison and strict trace margin.
   The derivative error is measured with the positive metric b. *)
Module[{s,z},
 require[(1+1/4)/(1-1/4)==5/3&&5/(3*16)<1/4];
 require[FullSimplify[Sqrt[5]/2*(3/2)*(16/15)*(5/3)/64==Sqrt[5]/48]];
 require[Sqrt[5]/12<1/4];
 require[-1/(1+1/4)+2*(1/4)/(1-1/4)==-2/15];
 require[FullSimplify[-1/(1+s)+2z/(1-s)<=-2/15,0<=s<=1/4&&0<=z<=1/4]]];
(* 214. Quadratic chart, acceleration and inverse in a principal
   frame. Noncommuting time jets are retained in the product rule. *)
Module[{s,q,p,c,y,f,u,v,w,x},
 q={{x,1,0},{1,v,w},{0,w,u}};p={{2,0,u},{0,1,v},{u,v,0}};
 c=-q-2p;y=q+s p+s^2 c/2;f=id[3]+y+y.y;
 require[Simplify[(D[f,s]/.s->0)-p-q.p-p.q]==0 id[3]];
 require[Simplify[(D[f,{s,2}]/.s->0)-c-q.c-c.q-2p.p]==0 id[3]];
 require[FullSimplify[(Sqrt[4(1+x+x^2)-3]-1)/2==x,x> -1/2]];
 require[FullSimplify[1+x+u>=1/2,Abs[x]<=1/4&&Abs[u]<=1/4&&Element[{x,u},Reals]]]];
(* 215. Vary only the spatial acceleration of the metric. Compute
   principal Ricci and Einstein symbols directly in a spatially
   orthonormal frame. Normal and mixed equations are independent. *)
Module[{a,b,c,d,e,f,n,x,g,gi,jet,ri,ei,expected,sp},
 x={{a,b,c},{b,d,e},{c,e,f}};
 g=DiagonalMatrix[{-n^2,1,1,1}];gi=Inverse[g];
 jet[i_,j_,k_,l_]:=If[i==1&&j==1&&k>1&&l>1,x[[k-1,l-1]],0];
 ri=Table[Sum[gi[[k,k]](jet[k,i,k,j]+jet[k,j,k,i]-jet[k,k,i,j]-jet[i,j,k,k])/2,{k,4}],{i,4},{j,4}];
 ei=Simplify[ri-g Tr[gi.ri]/2];
 require[ei[[1]]=={0,0,0,0}&&ei[[All,1]]=={0,0,0,0}];
 sp=2n^2 ei[[2;;,2;;]];
 require[Simplify[sp-x+Tr[x]id[3]]==0 id[3]];
 require[Simplify[sp-Tr[sp]id[3]/2-x]==0 id[3]]];
(* 216. Product-rule bounds on a pointwise metric and its derivatives.
   For comoving observers test the background dominant-energy margin. *)
Module[{x,d,y,z},
 require[FullSimplify[d+d^2<=1/16&&1+2d<=2,0<=d<=1/32]];
 require[FullSimplify[(1+2d)d+2d^2<=2d,0<=d<=1/32]];
 require[FullSimplify[1-x y z>=11/12,0<=x<=1/12&&-1<=y<=1&&-1<=z<=1]];
 require[FullSimplify[1-x y z>=2/3,0<=x<=1/12&&-2<=y<=2&&-2<=z<=2]];
 require[2/3-5/12==1/4]];
(* 217. Exact inequality for mixtures, in one diagonal mode. *)
Module[{a,f,b,c},
 f[z_]:=1+z+z^2;
 require[Simplify[(f[a]+f[-a])/2-f[0]]==a^2];
 require[FullSimplify[(f[b]+f[c])/2-f[(b+c)/2]==(b-c)^2/4]];
 require[(1/128)^2==1/16384]];
(* 218. Number energy, bottom-sector loss and vacuum return. *)
Module[{n,l,a,b,c,s},
 n=DiagonalMatrix[Range[0,8]];l=Table[Boole[i==j+1],{i,9},{j,9}];
 require[comm[n,l]==l];
 require[Simplify[D[Exp[-2s]((1+s)^2+s^2),s]+4s^2 Exp[-2s]]==0];
 require[Limit[Exp[-2s](Sqrt[1+s^2]+s)^2,s->Infinity]==0]];
(* 219. Compute G_nn for a time-dependent spatial scale and static
   radial lapse. Subtract the result on the same spatial geometry at
   zero velocity. Only this specialization is used in the mixture test. *)
Module[{r,t,n,a,b,z,f,metric,co,re,met,g,gn,u,v,s,w},
 co={t,r,u,v};
 met={-n[r]^2,a[t] b[r]^2,a[t] r^2,a[t] r^2 Sin[u]^2};
 re=ricciOf[met,co];
 gn=re[[1,1]]/n[r]^2+Tr[DiagonalMatrix[1/met].re]/2;
 w=Simplify[(gn/.{a[t]->1,a'[t]->z})-(gn/.{a[t]->1,a'[t]->0})];
 require[Simplify[w-3z^2/(4n[r]^2)]==0];
 require[Simplify[(w/.z->-z)-w]==0];
 require[FullSimplify[3z^2/(4s^2)>0,z>0&&s>0]]];

(* 220--223. Noncommuting first-letter readings, joint measurement of
   their unsharp marginals and independent checks of the two Bell distributions. *)
Module[{z=PauliMatrix[3],x=PauliMatrix[1],a,b,c,e,u,v,f,g,h,r,t,d,k,o,q,w},
 Do[
  {a,b,c}=r;
  e[u_,v_]:=(IdentityMatrix[2]+u a z/c+v b x/c)/4;
  require[Sum[{1,u,v,u v}/4,{u,{-1,1}},{v,{-1,1}}]=={1,0,0,0}];
  require[Sum[e[u,v],{u,{-1,1}},{v,{-1,1}}]==IdentityMatrix[2]];
  require[Sum[u v e[u,v],{u,{-1,1}},{v,{-1,1}}]==0 z];
  require[Sum[2 e[u,v].e[u,v],{u,{-1,1}},{v,{-1,1}}]==IdentityMatrix[2]];
  require[Sum[u e[u,v],{u,{-1,1}},{v,{-1,1}}]==a z/c];
  require[Sum[v e[u,v],{u,{-1,1}},{v,{-1,1}}]==b x/c];
  Do[require[Sort[Eigenvalues[e[u,v]]]=={0,1/2}];
     Do[w=If[t==1,{1,0,0,1},{0,1,1,0}]/Sqrt[2];
        require[w.KroneckerProduct[e[u,v],e[f,g]].w==(1+t a^2 u f/c^2+b^2 v g/c^2)/16],
        {t,{-1,1}},{f,{-1,1}},{g,{-1,1}}],{u,{-1,1}},{v,{-1,1}}],
  {r,{{3,4,5},{4,3,5},{1,0,1},{5,12,13}}}];
 require[z.x-x.z=={{0,2},{-2,0}}];
 require[KroneckerProduct[z,IdentityMatrix[2]].KroneckerProduct[IdentityMatrix[2],x]==KroneckerProduct[z,x]];
 k=Array[h,{3,3}];o=Array[d,{3,3}];q[w_]:=(Tr[w]^2-Tr[w.w])/2;
 require[Expand[t q[k]+(1-t) q[o]-q[t k+(1-t)o]-t (1-t) q[k-o]]==0];
 require[Simplify[q[u IdentityMatrix[3]/2]-3u^2/4]==0];
 require[Simplify[q[DiagonalMatrix[{u,v,0}]/2]-u v/4]==0]];
(* 224. Evaluate static spatial Ricci and the covariant Hessian of the
   lapse at a radial axis. Radial and both transverse components. *)
Module[{r,w,u,b,n,db,dd,rr,hh,curv,rho,p,sp,j,op,grad},
 w=Sqrt[1+r^2];u=1/(16w);b=1+u;n=(1-u)/b;
 op[j_]:={D[j,{r,2}],D[j,r]/r,D[j,r]/r};
 grad[j_]:={D[j,r],0,0};db=grad[b];dd=op[b];
 rr=-2 dd/b+6 db^2/b^2-2(Total[dd]/b+db.db/b^2);
 hh=op[n]-2 (2 db grad[n]-db.grad[n])/b;
 curv=Total[rr]/b^4;rho=12/(16w^5 b^5);p=rho u/(3(1-u));
 sp=rr/b^4-curv/2+(Total[hh]-hh)/(n b^4);
 require[Simplify[Together[curv/2-rho]]==0];
 require[FullSimplify[sp-ConstantArray[p,3],r>0]=={0,0,0}];
 require[FullSimplify[D[p,r]+(rho+p)D[n,r]/n,r>0]==0];
 require[Limit[-r^2 D[b^4,r]/2,r->Infinity]==1/8]];
(* 225--226. Wave law including the removable zero frequency and flux. *)
Module[{s,v,t,r,k,a,f,d,c,h,j},
 f[s_]:={{Cos[k s],Sin[k s]/k},{-k Sin[k s],Cos[k s]}};
 require[FullSimplify[f[s].f[t]-f[s+t]]==ConstantArray[0,{2,2}]];
 require[FullSimplify[D[f[s],s]-{{0,1},{-k^2,0}}.f[s]]==0 IdentityMatrix[2]];
 require[Limit[f[s],k->0]=={{1,s},{0,1}}];
 a=Array[j,{2,2}];h=Array[d,{2,1}];
 require[Simplify[a.h.Transpose[h].Transpose[a]-(a.h).Transpose[a.h]]==0 IdentityMatrix[2]];
 require[FullSimplify[5 r/(1+r^2)<=5/2,r>=0]];
 require[FullSimplify[2 Abs[v t]<=v^2+t^2,Element[{v,t},Reals]]];
 require[-1+5/8==-3/8];
 require[Simplify[D[Exp[-s]d[s],{s,2}]+2D[Exp[-s]d[s],s]+Exp[-s]d[s]-Exp[-s]d''[s]]==0]];
(* 227. Differentiate a full noncommuting inverse. Verify all normal
   principal entries by polarizing the second derivative jet of Ricci. *)
Module[{s,x,y,a,b,c,v,r,k,n,w,p,q,z,h,g,j,jet,u},
 a=DiagonalMatrix[{2,3,4}];b={{1,2,3},{2,0,-1},{3,-1,4}};c=Reverse[IdentityMatrix[3]];
 v=a+s b+s^2 c/2;r=Inverse[a];
 require[(D[v.v,{s,2}]/.s->0)==c.a+a.c+2b.b];
 require[(D[v-Inverse[v],{s,2}]/.s->0)==c+r.c.r-2r.b.r.b.r];
 require[FullSimplify[(x+Sqrt[x^2+4])/2-2/(x+Sqrt[x^2+4])==x,Element[x,Reals]]];
 h=Array[u,{3,3}];h=h+Transpose[h];g=DiagonalMatrix[{-n^2,1,1,1}];
 jet[x_,y_,p_,q_]:=If[x==1&&y==1&&p>1&&q>1,h[[p-1,q-1]],0];
 k=Table[Sum[(jet[i,p,i,q]+jet[i,q,i,p]-jet[i,i,p,q]-jet[p,q,i,i])/(2g[[i,i]]),{i,4}],{p,4},{q,4}];
 w=Simplify[k-g Tr[Inverse[g].k]/2];
 require[w[[1]]=={0,0,0,0}];
 require[Simplify[2 n^2 w[[2;;4,2;;4]]-(h-Tr[h] IdentityMatrix[3])]==0 IdentityMatrix[3]]];
(* 228--230. Pressure, speed, graph Hessian and trace margins. *)
Module[{r,u,b,n,a,z,d,x,y,p},
 require[FullSimplify[u/(3(1-u))<=1/45,0<=u<=1/16]];
 require[1-4/45-5/10==37/90 && 2/16<(15/17)^2 && (17/16)^4<2];
 b=1+1/(16 Sqrt[1+r^2]);n=(2-b)/b;
 require[FullSimplify[D[Log[b],r]+r/(16(1+r^2)^(3/2)b)==0,r>=0]];
 require[FullSimplify[D[Log[n],r]-2r/(16(1+r^2)^(3/2)(1-1/(256(1+r^2))))==0,r>=0]];
 require[FullSimplify[D[-Sqrt[1+r^2]/2,{r,2}]+1/(2(1+r^2)^(3/2))==0,r>=0]];
 require[9/8*32/255+1/16<5/24 && -7/16+4/3*5/24==-23/144];
 require[-23/288+1/24==-11/288];
 require[FullSimplify[-x-y<0,x>0&&y>=0]]];
(* 231--233. Norm, energy accounting and higher moments. *)
Module[{s,k,r,j,u,g,a,b,t,x},
 u={{Cos[s],-Sin[s]},{Sin[s],Cos[s]}};
 require[FullSimplify[Transpose[u].u]==IdentityMatrix[2]];
 require[FullSimplify[(Transpose[u].PauliMatrix[3].u).(Transpose[u].PauliMatrix[3].u)]==IdentityMatrix[2]];
 require[Simplify[D[Sin[k x],{x,4}]-k^4 Sin[k x]]==0];
 require[FullSimplify[j<=(r-a)/k,k>0&&j>=0&&b>=a&&r==k j+b&&Element[{a,b,r},Reals]]];
 require[Expand[k(j+1)-k j]==k];
 a[t_]:=(t[g]+t[-g])/2;b[t_]:=(6t[0]+t[2g]+t[-2g])/8;
 require[Table[Expand[b[Function[x,(1+x)^j]]-a[Function[x,(1+x)^j]]],{j,1,3}]=={0,0,0}];
 t[x_]:=1/(1+x)^2;
 require[Factor[b[t]-a[t]-3g^4(5-15g^2+4g^4)/((1-g^2)^2 (1-4g^2)^2)]==0];
 require[FullSimplify[b[t]>a[t],0<g<1/2]]];
(* 234. Energy-band obstruction. Check clock conditioning, the phase
   factors of the upper half-plane bound and the logarithmic integral. *)
Module[{e,t,u,a,h,r,m,z,x,p},
 require[FullSimplify[Exp[I(m-e)t] Exp[-I m t]==Exp[-I e t]]];
 require[FullSimplify[Abs[Exp[I e (t+I u)]]<=1, e>=0&&u>0&&Element[t,Reals]]];
 require[FullSimplify[Abs[Exp[I (m-e) (t+I u)]]==Exp[-(m-e)u], Element[{m,e,t,u},Reals]]];
 require[Reduce[m>=e&&u>0&&(m-e)u<0,{m,e,u},Reals]===False];
 p=I h (1+Exp[I a])/(1-Exp[I a]);
 require[FullSimplify[D[p,a]-((p^2+h^2)/(2h))]==0];
 require[FullSimplify[D[h Log[h^2+t^2]/2,t]-t h/(t^2+h^2)]==0];
 require[Limit[Log[h^2+r^2],r->Infinity]==Infinity];
 require[Limit[(1+t) Exp[-3t/8],t->Infinity]==0]];
(* 222. Independent symbolic contraction of the Gauss relation.
   The six independent time and spatial sections enter the trace
   with the timelike sign, while K is an arbitrary symmetric tensor. *)
Module[{k,x,temp,sec,nn,s,r},
 k=Array[x,{3,3}]; k=(k+Transpose[k])/2;
 nn=Sum[temp[i],{i,3}];
 r=2 Sum[sec[i,j],{i,2},{j,i+1,3}];
 s=2 Sum[sec[i,j]+k[[i,i]]k[[j,j]]-k[[i,j]]^2,{i,2},{j,i+1,3}]-2 nn;
 require[Expand[2nn+s-r-Tr[k]^2+Tr[k.k]]==0]];

(* 235. Full Ricci calculation for an arbitrary polarized
   cylinder. Substitute the reduced equations only after computing
   curvature. No inferred density or pressure is used. *)
Module[{t,r,a,z,x,y,g,f,h,met,co,v,jet,ric,s,x1,x2,rr,law,stress},
 co={t,r,a,z};v=x[t,r];s=y[t,r];f=g[t,r];
 met={-Exp[2(f-v)],Exp[2(f-v)],r^2 Exp[-2v],Exp[2v]};
 ric=ricciOf[met,co];
 x1=D[v,t];x2=D[v,r];
 h=r(D[v,t]^2+D[v,r]^2+D[s,t]^2+D[s,r]^2);
 rr=2r(D[v,t]D[v,r]+D[s,t]D[s,r]);
 law={D[v,{t,2}]->D[v,{r,2}]+D[v,r]/r,D[s,{t,2}]->D[s,{r,2}]+D[s,r]/r};
 require[Expand[(D[h,t]-D[rr,r])/.law]==0];
 jet={D[f,t]->rr,D[f,r]->h,D[f,{t,2}]->D[rr,t],
      D[f,{r,2}]->D[h,r],D[f,t,r]->D[h,t]};
 stress=2 Outer[Times,D[s,#]&/@co,D[s,#]&/@co];
 require[FullSimplify[(ric-stress)/.jet/.law,r>0]==ConstantArray[0,{4,4}]];
 require[FullSimplify[Exp[-2(f-v)]r D[s,r]==Exp[-2(f-v)]D[r s,r]-Exp[-2(f-v)]s]];
 require[FullSimplify[met[[3]] met[[4]]==r^2]]];
(* 236. Bessel wave equation and complex polarization of the flux.
   Two independent solutions supply the left and right factors. *)
Module[{t,r,k,l,a,b,u,v,w,h},
 a=Exp[I k t]BesselJ[0,k r];b=Exp[-I l t]BesselJ[0,l r];
 require[FullSimplify[D[b,{r,2}]+D[b,r]/r-D[b,{t,2}],r>0&&l>0]==0];
 u=r(D[a,t]D[b,t]+D[a,r]D[b,r]);
 v=r(D[a,t]D[b,r]+D[a,r]D[b,t]);
 require[FullSimplify[D[u,t]-D[v,r],r>0&&k>0&&l>0]==0];
 require[Limit[v,r->0]==0]];
(* 237. Derive mass from conical deficit and check derivative. *)
Module[{g,e,p,u,f},
 f[e_]:=(1-Exp[-4g e])/(4g);
 require[Simplify[8 Pi g f[e]==2 Pi(1-Exp[-4g e])]];
 require[Simplify[D[f[e],e]==Exp[-4g e]]];
 require[Simplify[f[p+e]==f[p]+Exp[-4g p]f[e]]];
 require[FullSimplify[f[-Log[1-4g u]/(4g)]==u,g>0&&0<u<1/(4g)]]];
(* 238,241,248. Occupation basis with unit norm, including all
   projected commutators and cross terms between two species. *)
Module[{d,a,c,h,b,s,x,y,q,p,ev,op,f,i,j,aa,pr},
 d=Select[Tuples[Range[0,8],2],#.{1,4}<16&&#.{1,2}<=8&];
 a[i_]:=Table[If[d[[x]]+UnitVector[2,i]==d[[y]],Sqrt[d[[y,i]]],0],{x,Length[d]},{y,Length[d]}];
 h=DiagonalMatrix[(#.{1,4})&/@d];p=16 IdentityMatrix[Length[d]]-h;
 require[h+p==16 IdentityMatrix[Length[d]]];
 require[h==Transpose[a[1]].a[1]+4 Transpose[a[2]].a[2]];
 Do[c=Transpose[a[i]];require[h.c-c.h=={1,4}[[i]]c];
    require[p.c-c.p==-{1,4}[[i]]c],{i,2}];
 require[a[1].a[2]==a[2].a[1]];
 require[a[1].Transpose[a[2]]-Transpose[a[2]].a[1]!=0h];
 x=a[1]+q a[2]; y=a[1]+4q a[2];
 op=x+Transpose[x];b=Transpose[y]-y;
 require[Expand[h.op-op.h-b]==0h];
 require[Expand[(op.b-b.op)[[1,1]]]==2+8 q^2];
 require[Tr[a[1].Transpose[a[1]]-Transpose[a[1]].a[1]]==0]];
(* 239,240,242. Weighted integral, energy localization and
   bilinear differences, with both Hankel orders represented. *)
Module[{k,e,s,x,y,z,t,a,u,v,b,g,h,r},
 require[Integrate[Sqrt[e/k],{k,0,e},Assumptions->e>0]==2e];
 require[FullSimplify[Integrate[k,{k,0,e}]==e^2/2]];
 require[FullSimplify[2g k^2/k+2g k^2/k==4g k,k>0]];
 require[FullSimplify[2g k/(4g)+2g k/(4g)==k,g>0]];
 require[Expand[(x-z)y+z(y-t)-x y+z t]==0];
 require[Simplify[Integrate[D[Exp[(1-s)x+s y],s],{s,0,1}]-(Exp[y]-Exp[x])]==0];
 require[FullSimplify[4g(2Sqrt[e])^2==16g e,g>0&&e>0]];
 require[FullSimplify[1<=Sqrt[e/k],0<k<e]]];
(* 243. Any finite product of the specified soft pairs is
   energy-admissible, but a harmonic lower bound diverges. *)
Module[{j,n},
 require[Sum[1/(4j^2),{j,1,Infinity}]==Pi^2/24];
 require[Pi^2/24<1];
 require[FullSimplify[Sqrt[4^j/(8j^2) 4^(-j)/2]==1/(4j),j>0]];
 require[Limit[HarmonicNumber[n],n->Infinity]==Infinity];
 require[FullSimplify[(j+1)^2<=4j^2,j>=1]]];
(* 244--246. Causal tests in physical and operator variables.
   Angular averages and the elementary lower bounds are exact. *)
Module[{x,k,r,e,t,z,q,h,v,f,j,p,c,n,w},
 (* Average the Taylor series termwise. Only the constant coefficient
    in ((z+1/z)/2)^(2j) survives the angular integral. *)
 Do[require[Coefficient[Expand[(1+z^2)^(2j)],z,2j]==Binomial[2j,j]];
    require[SeriesCoefficient[BesselJ[0,x],{x,0,2j}]==(-1)^j Binomial[2j,j]/(4^j (2j)!)],{j,0,10}];
 require[FullSimplify[Binomial[2n,n]/(2n)! == 1/(n!)^2, Element[n,Integers]&&n>=0]];
 require[FullSimplify[1-x^2/4>=3/4,0<=x<=1]];
 require[FullSimplify[x-x^3/6>=x/2,0<=x<=1]];
 require[Integrate[(3/4)^2 k t/2,{k,0,e}]==9 e^2 t/64];
 f=r^2 Exp[-2p[t,r]];q=Exp[2p[t,r]];
 require[FullSimplify[(D[f,t]+D[f,r])/(2f)+(D[q,t]+D[q,r])/(2q)==1/r]];
 require[Simplify[-Exp[-2c]+Exp[-2c]]==0];
 h=DiagonalMatrix[{0,e,2e}];v=Normal[SparseArray[{{1,3}->1},{3,3}]];
 require[FullSimplify[MatrixExp[I h z].v.MatrixExp[-I h z]==Exp[-2 I e z]v]];
 require[FullSimplify[D[Exp[-2 I e z],{z,3}]==(-2 I e)^3 Exp[-2 I e z]]]];
(* 247. Noncommutative chain rule by differentiating the cube. *)
Module[{x,y,a,b,s},
 a=Array[x,{3,3}];b=Array[y,{3,3}];
 require[Expand[3(a.a.b+b.a.a)-2(D[MatrixPower[a+s b,3],s]/.s->0)-
       (a.(a.b-b.a)-(a.b-b.a).a)]==0 IdentityMatrix[3]]];

(* 240. Differentiate the finite norm kernels at orders zero and
   one. The infinite-space norm uses Fourier Plancherel separately. *)
Module[{n,k,r,j,besselIntegral},
 Do[besselIntegral=r^2 (BesselJ[n,k r]^2-BesselJ[n-1,k r]BesselJ[n+1,k r])/2;
    require[FullSimplify[D[besselIntegral,r]-r BesselJ[n,k r]^2,r>0&&k>0]==0];
    require[Limit[besselIntegral,r->0]==0],{n,0,1}]];
(* 245. Arbitrary independent screen projections in a null plane. *)
Module[{a,b,c,d,h,g,v,x,y,z},
 v={{a,b},{c,d}};h={{x,y},{y,z}};g=Transpose[v].v;
 require[Together[Tr[Inverse[g].Transpose[v].h.v]-Tr[h]]===0]];
(* 248. One hard packet of each species in the compressed space. *)
Module[{a,b},
 a={{0,1,0},{0,0,0},{0,0,0}};b={{0,0,1},{0,0,0},{0,0,0}};
 require[a.Transpose[b]-Transpose[b].a=={{0,0,0},{0,0,0},{0,-1,0}}];
 require[Transpose[a].Transpose[b]==0 IdentityMatrix[3]]];
(* 242. Rotate a difference of two orthogonal pure preparations.
   Trace duality follows here from an explicit square remainder. *)
Module[{x,y,a,b,u,d,v},
 u={{x,-y},{y,x}};d=u.DiagonalMatrix[{1,-1}].Transpose[u];
 v={{a,b},{b,-a}};
 require[Expand[d.d-(x^2+y^2)^2 IdentityMatrix[2]]==0 IdentityMatrix[2]];
 require[Expand[4(x^2+y^2)^2(a^2+b^2)-Tr[d.v]^2-
        4(a d[[1,2]]-b d[[1,1]])^2]==0]];
(* 237,238,248. Relative time at fixed total and exact support
   condition that permits single packets and forbids their pair. *)
Module[{e,h,t,x,y},
 require[FullSimplify[Exp[I(e-h)t]/Exp[I e t]==Exp[-I h t]]];
 require[FullSimplify[e-x>0&&e-y>0&&x+y>e,
    e>0&&e/2<x<e&&e/2<y<e]]];

(* 249,250. Signed momentum shift and two independent Fock labels.
   Use polynomial creation and differential annihilation on a test
   function, so no matrix boundary simulates a highest state. *)
Module[{x,y,t,h,e,k,f,p,vars,op},
 vars={x,y};op=f[x,y]; p=e-h;
 require[Expand[(h+k)+(p-k)-e]==0];
 require[FullSimplify[Exp[I p t]/Exp[I e t]==Exp[-I h t]]];
 require[Limit[e-h,h->Infinity]==-Infinity];
 Do[require[Expand[D[vars[[j]]op,vars[[i]]]-vars[[j]]D[op,vars[[i]]]]==
        KroneckerDelta[i,j]op],{i,2},{j,2}];
 require[Expand[D[op,x,y]-D[op,y,x]]==0]];
(* 251. Independent Laplace integral and angular geometry. *)
Module[{d,s,r,b,u,z,n},
 require[FullSimplify[Integrate[Exp[-s u]BesselJ[0,d u],{u,0,Infinity},
         Assumptions->s>0&&d>0]==1/Sqrt[s^2+d^2],s>0&&d>0]];
 require[FullSimplify[(r-b Cos[z])^2+(b Sin[z])^2==
          (r-b)^2+2r b(1-Cos[z])]];
 Do[require[SeriesCoefficient[1/Sqrt[1+s],{s,0,n}]==
      (-1)^n Binomial[2n,n]/4^n],{n,0,12}]];
(* 252,253,262. Real and imaginary parts on the principal spacelike branch. Compute
   the imaginary part and the nonzero real quadrature independently.
   d^2-t^2=delta is strictly positive over the entire angular average. *)
Module[{d,t,delta,h,u,v,x,y,s,r,k},
 require[FullSimplify[Im[1/Sqrt[d^2+(-I t)^2]]==0,
         Element[{d,t},Reals]&&d>Abs[t]]];
 require[FullSimplify[Re[1/Sqrt[delta]]>0,delta>0]];
 require[FullSimplify[Im[1/(u-I v)]==v/(u^2+v^2),u>0&&v>=0]];
 require[Expand[d^2+(h-I t)^2-(d^2-t^2+h^2-2I h t)]==0];
 require[Expand[x*(x+y)^2-(x-y)^3-y*((x-y)^2+4x^2)]==0];
 require[FullSimplify[Im[1/Sqrt[delta+h^2-2I h t]]/.h->0,delta>0]==0];
 require[FullSimplify[(Exp[I k t]-Exp[-I k t])/(2I)==Sin[k t]]];
 require[FullSimplify[(Exp[I k t]+Exp[-I k t])/2==Cos[k t]]];
 require[FullSimplify[(s-r)^2-t^2>0,0<r<s&&0<t<s-r]]];
(* 254,255. Wave, J0 and its derivatives, the stress tensor product
   polarized into independent factors, and local support. *)
Module[{k,r,l,t,a,b,u,v,g,z,h,n,x,y},
 a=Exp[-I k t]BesselJ[0,k r]; b=Exp[I l t]BesselJ[0,l r];
 require[FullSimplify[D[a,{t,2}]==D[a,{r,2}]+D[a,r]/r,r>0&&k>0]];
 u=r(D[a,t]D[b,t]+D[a,r]D[b,r]);
 v=r(D[a,t]D[b,r]+D[a,r]D[b,t]);
 require[FullSimplify[D[u,t]-D[v,r],r>0&&k>0&&l>0]==0];
 require[Limit[v,r->0]==0];
 require[FullSimplify[g*((I k)^2+k^2)/k==0,k>0]];
 require[FullSimplify[2g*((I k)(-I k)+k^2)/k==4g k,k>0]];
 x=KroneckerProduct[{{1,2},{1,0}},IdentityMatrix[2]];
 y=KroneckerProduct[IdentityMatrix[2],{{2,3},{4,1}}];
 require[MatrixPower[x,2].MatrixPower[y,2]==MatrixPower[y,2].MatrixPower[x,2]];
 (* Use all three independent matter jets in Ricci at once. *)
 Module[{th,z0,coords,psi,ga,waves,metric,law,gr,gt,jet,source,
         f0,f1,f2,f3,g0},
  coords={t,r,th,z0};psi=f0[t,r];ga=g0[t,r];
  waves={psi,f1[t,r],f2[t,r],f3[t,r]};
  metric={-Exp[2(ga-psi)],Exp[2(ga-psi)],r^2 Exp[-2psi],Exp[2psi]};
  law=Table[D[w,{t,2}]->D[w,{r,2}]+D[w,r]/r,{w,waves}];
  gr=r Total[(D[#,t]^2+D[#,r]^2)&/@waves];
  gt=2r Total[(D[#,t]D[#,r])&/@waves];
  jet={D[ga,t]->gt,D[ga,r]->gr,D[ga,{t,2}]->D[gt,t],
       D[ga,{r,2}]->D[gr,r],D[ga,t,r]->D[gr,t]};
  source=2Total[Outer[Times,D[#,t] {1,0,0,0}+D[#,r] {0,1,0,0},
                         D[#,t] {1,0,0,0}+D[#,r] {0,1,0,0}]&/@Rest[waves]];
  require[FullSimplify[(ricciOf[metric,coords]-source)/.jet/.law,r>0]==ConstantArray[0,{4,4}]]]];
(* 256,257. An exterior packet and compact differences. H=k x d/dx.
   Compute [4g(E-H),q] with q=x+d/dx. *)
Module[{z,f,k,e,g,p,h,q,y,u,s,r,b,w},
 h[y_]:=k z D[y,z];q[y_]:=z y+D[y,z];p[y_]:=4g(e y-h[y]);
 require[Expand[p[q[f[z]]]-q[p[f[z]]]+4g k(z f[z]-D[f[z],z])]==0];
 require[Expand[D[w[r]u[r],r]-w'[r]u[r]-w[r]u'[r]]==0];
 require[FullSimplify[Integrate[D[r^2(1-r)^2,r],{r,0,1}]==0]];
 require[Expand[D[4g e-b[r],r]+b'[r]]==0]];
(* 258. Coherent-vector sandwich by r^N and translation by u.
   Verify both scalar exponent and vector argument before extension. *)
Module[{r,w,z,u,c},
 u=r w/(1-r^2); c=(1+r^2)w^2/(2(1-r^2));
 require[Together[c+(1-r^2)(u z-u^2)-w^2/2-r w z]===0];
 require[Together[r^2 z+(1-r^2)u-r(r z+w)]===0];
 require[FullSimplify[Limit[c,r->1,Direction->"FromBelow"]==Infinity,w>0]]];
(* 259. Large coherent shifts, radial integration by parts. *)
Module[{n,k,r,v,a,j,b},
 require[Limit[(Exp[2n]-1)/n,n->Infinity]==Infinity];
 require[Limit[2/n,n->Infinity]==0];
 j=BesselJ[0,k r];
 require[FullSimplify[D[r(v[r]D[j,r]-v'[r]j),r]+
       k^2 r v[r]j+D[r v'[r],r]j,r>0&&k>0]==0]];
(* 260,261. Energy and mass scales. Uniform metric estimates use
   differences of quadratic forms followed by scalar exponentiation. *)
Module[{a,b,c,d,g,e,h,m,x,y,v},
 require[Expand[(a^2+b^2-c^2-d^2)-(a-c)(a+c)-(b-d)(b+d)]==0];
 require[Simplify[Integrate[D[Exp[(1-v)x+v y],v],{v,0,1}]==Exp[y]-Exp[x]]];
 require[FullSimplify[(1-Exp[-4g(-Log[1-4g m]/(4g))])/(4g)==m,0<4g m<1&&g>0]];
 require[FullSimplify[Exp[-4g(e-h)]Exp[-4g h]==Exp[-4g e]]];
 require[FullSimplify[Exp[-4g(e-h)]>1,h>e&&g>0&&Element[{h,e},Reals]]]];
(* 253. Cross quadrature after division by i. Independent species
   give zero, while the shared oscillator contributes twice. *)
Module[{x,y,f,a,b,c,w},
 a[w_]:=x w+D[w,x];b[w_]:=x w-D[w,x];c[w_]:=y w+D[w,y];
 require[Expand[a[b[f[x,y]]]-b[a[f[x,y]]]]==2f[x,y]];
 require[Expand[a[c[f[x,y]]]-c[a[f[x,y]]]]==0]];
(* 258. Normal order the full exponential by solving the
   first-order equation with arbitrary polynomial initial data. *)
Module[{x,w,f,a},
 a=Exp[w^2/2+w x]f[x+w];
 require[FullSimplify[D[a,w]-x a-D[a,x]]==0];
 require[(a/.w->0)==f[x]]];

(* 263. Schwarzschild exterior, coframe, ADM surface integral.
   Differentiate Cartesian components before restricting to an axis. *)
Module[{t,r,m,x,y,z,xx,rr,u,h,f,v,n,b,a,th,ph},
 xx={x,y,z};rr=Sqrt[xx.xx];n=xx/rr;
 h=IdentityMatrix[3]+2m/(rr-2m) Outer[Times,n,n];
 v=Sum[n[[i]](D[h[[i,j]],xx[[j]]]-D[h[[j,j]],xx[[i]]]),{i,3},{j,3}];
 require[FullSimplify[(v/.{x->r,y->0,z->0})==4m/(r(r-2m)),r>2m>0]];
 require[Limit[r^2(4m/(r(r-2m)))/4,r->Infinity]==m];
 f=1-2m/r;
 require[FullSimplify[ricciOf[{-f,1/f,r^2,r^2 Sin[th]^2},{t,r,th,ph}]==
      ConstantArray[0,{4,4}],r>2m>0&&0<th<Pi]];
 b=IdentityMatrix[3]+a Outer[Times,n,n];
 require[FullSimplify[b.b-IdentityMatrix[3]-(a^2+2a)Outer[Times,n,n],
     x>0&&Element[{x,y,z},Reals]]==0IdentityMatrix[3]]];
(* 264,268. Overlap of open intervals of nonzero profile values.
   Verify both time orientations, then discrete overlaps independently. *)
Module[{t,s,u,k,c1,c2,lag,a,b,j},
 require[Resolve[ForAll[{t,s,u},Implies[Abs[t-s]<=4&&Abs[u-t]<1/2,
                  Abs[u-s+5]>=1/2&&Abs[u-s-5]>=1/2]],Reals]];
 a[x_]:=If[Abs[x]<4,(16-x^2)^2,0];
 b[x_]:=If[Abs[x]<4,(16-x^2)^3,0];
 Do[require[Total[Table[a[j] b[j-lag+40]-a[j+40]b[j-lag],{j,-44,4}]]==0],{lag,-32,32}];
 require[Total[Table[a[j]a[j]-a[j+40]a[j-40],{j,-44,4}]]==
         Total[Table[a[j]^2,{j,-3,3}]]]];
(* 265,266. Ten independent coordinates, corner bound and inverse.
   Sum of squares for both 4I+S and 4I-S. *)
Module[{x,v,s,p,q,vars,eta,h,t,b,k},
 s=Table[x[Min[i,j],Max[i,j]],{i,4},{j,4}];vars=DeleteDuplicates[Flatten[s]];
 require[MatrixRank[Table[Flatten[D[s,w]],{w,vars}]]==10];
 v=Array[q,4];
 Do[p=Sum[(1+k s[[i,i]])v[[i]]^2,{i,4}]+
     Sum[(1+k s[[i,j]])(v[[i]]+v[[j]])^2/2+
       (1-k s[[i,j]])(v[[i]]-v[[j]])^2/2,{i,3},{j,i+1,4}];
    require[Expand[p-v.(4IdentityMatrix[4]+k s).v]==0],{k,{-1,1}}];
 require[MinValue[{1-3t/2,0<=t<=1/4},t]==5/8];
 require[MaxValue[{1+3t/2,0<=t<=1/4},t]==11/8]];
(* 267. Optical cone bound with M=1. *)
Module[{r,f,p,q},
 require[FullSimplify[1-2/r>=7/9,r>=9]];
 require[18/7<4];
 require[FullSimplify[p^2/f^2+q^2/f<=(p^2+q^2)/f^2,
             0<f<1&&Element[{p,q},Reals]]]];
(* 269. Four signs from the sine expansion using both Weyl orders. *)
Module[{x,y,a,b,w,z},
 w[z_]:=Total[Flatten[Table[-a b Exp[-2-I a b z]/4,{a,{-1,1}},{b,{-1,1}}]]];
 require[FullSimplify[ComplexExpand[w[x]-w[-x]]==2I Exp[-2]Sin[x],Element[x,Reals]]];
 require[Sin[1]>0];require[w[0]==0]];
(* 270. Translation phase and the sign of generator i d/du. *)
Module[{t,u,k,f,x},
 require[FullSimplify[D[f[u-t],t]==I (I D[f[u-t],u])]];
 require[Simplify[I D[Exp[-I k u],u]==k Exp[-I k u]]];
 require[Limit[-k,k->Infinity]==-Infinity]];
(* 271,272. Boundary and vacuum tests. *)
Module[{a,b,x,y,i,h,u,v,p,q,z},
 x=Array[a,{2,2}];y=Array[b,{2,2}];i=IdentityMatrix[2];
 require[Expand[comm[KroneckerProduct[x,i],KroneckerProduct[i,y]]]==0 IdentityMatrix[4]];
 require[Expand[comm[z i,x]]==0 i];
 h=DiagonalMatrix[{0,u,v}];x={{1,p,q},{p,1,2},{q,2,3}};
 require[Expand[comm[x,comm[h,x]][[1,1]]]==2p^2 u+2q^2 v]];
(* 273. Compute twice the normal component of the four-dimensional
   Einstein tensor at the center.
   Build the first and second metric jets before contraction. The
   clock matrix and its first time derivative are zero in this test.
   A time-independent representative suffices for the constraint. *)
Module[{t,r,a,b,co,f,w,h,g,site,d,dd,con,dc,ric,jn,e,ans,ii,jj,kk,ll},
 co={t,r,a,b};site={r->10,a->Pi/2,b->0};f=1-2/r;
 w=(1-(r^2+100-20r Sin[a] Cos[b]))^6;
 g={-(1+e w)f,(1-e w)/f,(1-e w)r^2,(1-e w)r^2 Sin[a]^2};
 h=Simplify[g/.site];
 d=Table[D[g[[ii]],co[[jj]]]/.site,{ii,4},{jj,4}];
 dd=Table[D[g[[ii]],co[[jj]],co[[kk]]]/.site,{ii,4},{jj,4},{kk,4}];
 con[ii_,jj_,kk_]:=(KroneckerDelta[ii,kk]d[[ii,jj]]+KroneckerDelta[ii,jj]d[[ii,kk]]-
                     KroneckerDelta[jj,kk]d[[jj,ii]])/(2h[[ii]]);
 dc[ii_,jj_,kk_,ll_]:=(KroneckerDelta[ii,kk]dd[[ii,jj,ll]]+KroneckerDelta[ii,jj]dd[[ii,kk,ll]]-
                     KroneckerDelta[jj,kk]dd[[jj,ii,ll]])/(2h[[ii]])-
                     con[ii,jj,kk]d[[ii,ll]]/h[[ii]];
 ric=Table[Total[Table[dc[ii,jj,jj,ii]-dc[ii,jj,ii,jj]+
       Total[Table[con[ii,ii,kk]con[kk,jj,jj]-con[ii,jj,kk]con[kk,jj,ii],{kk,4}]],{ii,4}]],{jj,4}];
 ans=Together[-2ric[[1]]/h[[1]]+Total[ric/h]];
 require[Together[ans+336e/(5(1-e)^2)]===0];
 require[(ans/.e->1/8)==-384/35];
 require[(ans/.e->0)==0]];
(* 274. Matching derivatives through order five and orthogonality
   of the profile and its derivative.
   Compute derivative variance for the normalized packet at M=1. *)
Module[{u,w,v,c},
 w=(1-4u^2)^6;
 Do[require[(D[w,{u,j}]/.u->1/2)==0],{j,0,5}];
 c=Integrate[w^2,{u,-1/2,1/2}];
 require[c>0];require[Integrate[w D[w,u],{u,-1/2,1/2}]==0];
 require[Integrate[D[w,u]^2,{u,-1/2,1/2}]/c>0]];
(* 275,276. Resolvent identity, sine slope, trace pairing. *)
Module[{a,b,x,y,p,q,u,v,z},
 a=Array[x,{2,2}];b=Array[y,{2,2}];
 require[Map[Together,Inverse[a]-Inverse[b]-Inverse[a].(b-a).Inverse[b],{2}]==0IdentityMatrix[2]];
 require[FullSimplify[Abs[D[Sin[z],z]]<=1,Element[z,Reals]]];
 a={{p,q},{q,-p}};b={{u,v},{v,-u}};
 require[Expand[4(p^2+q^2)(u^2+v^2)-Tr[a.b]^2-4(p v-q u)^2]==0]];
(* 272. The vacuum derivative of [A(0),A(t)] is twice i
   times the first spectral moment for a positive gap w, spectral weight a,
   and A(t)=exp(iHt)A exp(-iHt). *)
Module[{t,a,w},
 require[FullSimplify[(D[a(Exp[I w t]-Exp[-I w t]),t]/.t->0)==2I w a]]];
(* 275. Equal-time difference norm and the uniform inverse bound. *)
Module[{z,y,t},
 require[FullSimplify[Abs[z+I y]^2==z^2+y^2,Element[{z,y},Reals]]];
 require[FullSimplify[1/(1-3t/2)<=8/5,0<=t<=1/4]]];

(* 277--281. Independent areal-radius and matching equations. *)
Module[{r,m,q,h,d,x,u,f,g,b,c,ff,j,y,mu,l,p},
 f=1-2m/r+q^2/r^2-h r^2;
 require[Together[(r D[f,r]+f-1)/r^2+3h+q^2/r^4]===0];
 require[Together[D[f,{r,2}]/2+D[f,r]/r+3h-q^2/r^4]===0];
 require[Together[(D[f,{r,2}]^2+4(D[f,r]/r)^2+4((1-f)/r^2)^2/.q->0)
    -48m^2/r^6-24h^2]===0];
 g=1-2/x-d x^2;
 require[Simplify[(g/.x->d^(-1/3))==1-3d^(1/3),d>0]];
 require[({g,D[g,x]}/.{x->3,d->1/27})=={0,0}];
 require[And@@Thread[({g/.x->3,g/.x->12,-g/.x->2}/.d->1/100000)>0]];
 c=2mu[r]/r+h r^2;
 require[Together[3c/r^2-3h-6mu[r]/r^3]===0];
 require[Together[-D[c,r]/r-c/r^2+3h+2mu'[r]/r^2]===0];
 require[Together[-D[c,{r,2}]/2-D[c,r]/r+3h+mu''[r]/r]===0];
 require[Together[D[c,r]+D[1-c,r]]===0];
 require[Together[(1-u)-(c-u)-(1-c)]===0];
 require[8/9+4 9^2/100000<1];
 b=2x^2/(1+x^2)^(3/2);
 require[Simplify[D[b,x]==2x(2-x^2)/(1+x^2)^(5/2),x>0]];
 require[4/(3Sqrt[3])+144/100000<1 && 2/26^(5/2)>1/100000];
 require[(b/.x->1)>1/2&&(b/.x->2)>1/2&&(b/.x->5)+25/100000<1/2];
 ff=16/25 (1-(x-1)^2)+d (25/16)^2/x^2-399/625;
 require[And@@Table[(ff/.{x->y,d->1/100000})<0,{y,{9/10,11/10}}]];
 require[(ff/.{x->1,d->0})>0&&(D[ff,{x,2}]/.{x->9/10,d->1/100000})<0];
 require[16/25+144/100000<1];
 l=1-2x/(3(3-2x));
 require[Simplify[D[l,x]<0,9/10<=x<=11/10]];
 require[1/12<=(l/.x->11/10)&&(l/.x->9/10)<=1/2]];
(* 282--283. Shell equations without specializing the jets. Here t=H^2 L^2/a. *)
Module[{r,j,b,m,c,g,u,h,k,du,dg,p,q,s,v,z,f,a,x,t,w,y},
 du=-m/r^2+h r+c g; dg=c u;
 require[Together[2g dg-2u du-2m u/r^2+2h r u]===0];
 k=2m/r^3-b/(r^2 j)+h+c(u w+m/r^2-b/(r j)-h r)/g+c(du-u w)/g-c^2;
 require[Together[(2m/r^2-b/(r j)-2h r)/r-k+3h-c b/(g r j)]===0];
 require[Together[du+m/r^2-h r-c g]===0];
 z=1+(p+(p+q)s)Exp[-s];v=D[z,s];f=z^-2+1-z-2v-t z;
 require[Simplify[D[v,s]+z+2v]==1];
 require[Together[D[1+a x^2(v^2-2/z-t z^2),s]-2a x^2 v f]===0];
 require[Simplify[D[(z-1)^2+v^2,s]==-4v^2]];
 require[512/100000<1/100&&1-1/8(2/(15/16)+1/100(17/16)^2)>(4/5)^2];
 require[(16/17)^2-3/16-17/1600>1/2&&(16/15)^2+3/16<3/2];
 require[6/5 1/8 3/2 18/16 (5/4)^3<1/2&&15/16-1/16-1/32==27/32];
 require[1-1/E>5/8 && 1-(16/5+1/100)/8>(3/4)^2 && 1+1/8<(9/8)^2];
 require[9/8 1/8 5 (4/3)^3<=5/3 && 5/8-5/12>0];
 require[(8/5)^2+3/8+2<5 && 1-2/Exp[2]-1/100>0]];
(* 284--286. Regular star, time function and variance. *)
Module[{x,p,r,m,h,f,b,l,n,c,e,u,w,a,z,k,y},
 p=(35x^3-42x^5+15x^7)/8;
 require[Expand[D[p,x]-105x^2(1-x^2)^2/8]===0];
 require[({p,D[p,x],D[p,{x,2}]}/.x->1)=={1,0,0}];
 require[MaxValue[{(35x^2-42x^4+15x^6)/32,0<=x<=1},x]<1/2];
 f=1-2m[r]/r-h r^2;b=(m[r]/r^2-h r)/f;
 require[Together[(f-1)/r^2+2f b/r+3h]===0];
 require[Together[f(D[b,r]+b^2+b/r)+D[f,r](b+1/r)/2+3h-m'[r] b/r]===0];
 w=r[l]/n[l]^2;
 require[Together[D[w,l]+2n'[l]w/n[l]-e^2 n[l]n'[l]w^3-
     (r'[l]-r[l] n'[l]/n[l] e^2 r[l]^2/n[l]^2)/n[l]^2]===0];
 require[Together[w r'[l]/r[l]-r'[l]/n[l]^2]===0];
 y=Exp[-x]u[x];require[Simplify[D[y,{x,2}]+2D[y,x]+y==Exp[-x]u''[x]]];
 require[Expand[1+x+x^2-(x+1/2)^2]==3/4];
 k[a_]:=(Total[a]^2-a.a)/2-3h;
 require[Simplify[(k[{x,x,x}]+k[{-x,-x,-x}])/2-k[{0,0,0}]==3x^2]]];
(* 287--289. Compute first-order Ricci directly from the metric.
   Work off the axis with t=conformal time. Test every component. *)
Module[{t,r,a,z,h,b,co,g,dg,j,dj,con,dc,ric,i,k,l,m,u,w,op,v},
 co={t,r,a,z}; g=DiagonalMatrix[{-1,1,b^2 r^2,1}]/(h t)^2;
 dg=ConstantArray[0,{4,4}];dg[[3,4]]=dg[[4,3]]=b r u[t,r]/(h t)^2;
 j=Inverse[g];dj=-j.dg.j;
 con[v_,w_]:=Table[Sum[v[[i,l]](D[w[[l,k]],co[[m]]]+D[w[[l,m]],co[[k]]]-
       D[w[[m,k]],co[[l]]])/2,{l,4}],{i,4},{k,4},{m,4}];
 dc=con[dj,g]+con[j,dg];j=con[j,g];
 ric[v_,w_]:=Table[Sum[D[v[[i,k,m]],co[[i]]]-D[v[[i,i,k]],co[[m]]]+
    Sum[v[[i,i,l]]w[[l,k,m]]-v[[i,m,l]]w[[l,i,k]],{l,4}],{i,4}],{k,4},{m,4}];
 require[Simplify[ric[j,j]-3h^2 g]==0g];
 op=D[u[t,r],{t,2}]-2D[u[t,r],t]/t-D[u[t,r],{r,2}]-D[u[t,r],r]/r+u[t,r]/r^2;
 require[Simplify[ric[dc,j]+ric[j+dc,j+dc]-ric[j,j]-ric[dc,j+dc]-3h^2 dg-
     (dg/.u[t,r]->(h t)^2 op/2)]==0g];
 w=b r/(h t)^2;
 require[Together[(h t)^2(D[w,{t,2}]-D[w,{r,2}])/w-6h^2]===0];
 require[(D[r,{t,2}]-D[r,{r,2}])===0];
 v=(1+I k t) Exp[-I k t];
 require[Simplify[D[v,{t,2}]-2D[v,t]/t+k^2 v]==0];
 require[Simplify[v Conjugate[D[v,t]]-Conjugate[v]D[v,t]==2 I k^3 t^2,Element[{k,t},Reals]]];
 require[FullSimplify[D[BesselJ[1,k r],{r,2}]+D[BesselJ[1,k r],r]/r+
   (k^2-1/r^2) BesselJ[1,k r]]==0]];
(* 290--292. Flux, optical bound and the actual constraint at the ball.
   In the last four-metric test M=1 and lam=d=Lambda M^2/3. *)
Module[{x,y,z,d,e,t,u},
 require[Expand[x^2+y^2+z^2+2x y-(x+y)^2-z^2]===0];
 require[Normal[Series[BesselJ[1,x],{x,0,3}]]==x/2-x^3/16];
 require[1-2/9-121/100000>3/4&&2/(3/4)<4&&8/3<4];
 require[Reduce[Abs[t]<=8/3&&Abs[Abs[t]-5]<1,t,Reals]===False]];
Module[{t,r,a,b,co,f,w,h,g,site,d,dd,con,dc,ric,jn,e,ans,ii,jj,kk,ll,lam},
 co={t,r,a,b};site={r->10,a->Pi/2,b->0};f=1-2/r-lam r^2;
 w=(1-(r^2+100-20r Sin[a] Cos[b]))^6;
 g={-(1+e w)f,(1-e w)/f,(1-e w)r^2,(1-e w)r^2 Sin[a]^2};
 h=Simplify[g/.site];
 d=Table[D[g[[ii]],co[[jj]]]/.site,{ii,4},{jj,4}];
 dd=Table[D[g[[ii]],co[[jj]],co[[kk]]]/.site,{ii,4},{jj,4},{kk,4}];
 con[ii_,jj_,kk_]:=(KroneckerDelta[ii,kk]d[[ii,jj]]+KroneckerDelta[ii,jj]d[[ii,kk]]-
                     KroneckerDelta[jj,kk]d[[jj,ii]])/(2h[[ii]]);
 dc[ii_,jj_,kk_,ll_]:=(KroneckerDelta[ii,kk]dd[[ii,jj,ll]]+KroneckerDelta[ii,jj]dd[[ii,kk,ll]]-
                     KroneckerDelta[jj,kk]dd[[jj,ii,ll]])/(2h[[ii]])-
                     con[ii,jj,kk]d[[ii,ll]]/h[[ii]];
 ric=Table[Total[Table[dc[ii,jj,jj,ii]-dc[ii,jj,ii,jj]+
       Total[Table[con[ii,ii,kk]con[kk,jj,jj]-con[ii,jj,kk]con[kk,jj,ii],{kk,4}]],{ii,4}]],{jj,4}];
 ans=Together[-2ric[[1]]/h[[1]]+Total[ric/h]];
 require[Together[ans-6lam-(6lam e(1-e)-24e(14/5-100lam))/(1-e)^2]===0];
 require[Together[(ans/.e->0)-6lam]===0];
 require[Together[(ans/.e->1/8)-6lam+384/35-19242lam/49]===0];
 require[Simplify[(ans/.e->1/8)-6lam<0,0<lam<=1/100000]]];

(* Null directions, pressure, damping and the sharp radial cutoff. *)
Module[{f,g,v,n,r,m,q,w,x,y,t,e,s,p,h,a,b},
 g={{-f,1},{1,0}};v={1,f/2};n={0,-1};
 require[Simplify[{Det[g],v.g.v,n.g.n,v.g.n,2v[[2]]/r,2n[[2]]/r}==
      {-1,0,0,-1,f/r,-2/r}]];
 require[Together[-2D[m-q^2/(2r),r]/r^2+q^2/r^4]===0];
 require[Together[Integrate[q^2/(2r^2),r] + q^2/(2r)]===0];
 require[Simplify[D[x^3/(1+x^2)^(3/2),x]==3x^2/(1+x^2)^(5/2),x>0]];
 require[Together[D[Exp[-s](a+(a+b)s),s]-Exp[-s](b-(a+b)s)]===0];
 require[FullSimplify[Limit[BesselJ[1,x]/x,x->0]==1/2]];
 require[Simplify[D[(x^2+y^2)/2,x] y-D[x y,y] y==0]];
 require[Expand[2(1+s+s^2/2+s^3/6)-s(1+2s)-2-s((2s-3)^2+3)/12]===0]];
(* 278, 283, 287 and 290. Check graph brackets, shell-clock
   integrating factor, logarithmic orbit identity and moving-disk flux. *)
Module[{x,y,r,t,z,a,b,k,f,u,p,q},
 f[x_]:=x-x^3-1/5;
 require[Sign[f/@({20914,20915,87888,87889}/100000)]=={-1,1,1,-1}];
 require[Together[(x a f[x](z+x k+x u b)/y^2-b x^2 a u f[x]/y^2)/y-
        x a f[x](z+x k)/y^3]===0];
 require[Expand[1-((1/8)(16/5+1/100 (17/16)^2))]>0];
 require[Simplify[D[Exp[p[x]+q[x]],{x,2}]/Exp[p[x]+q[x]]==
    p''[x]+q''[x]+(p'[x]+q'[x])^2]];
 require[Expand[2t x-t^2-x^2-y^2+(t-x)^2+y^2]===0];
 require[Simplify[D[(D[u[t,r],t]^2+D[u[t,r],r]^2)/2,t]-
   D[D[u[t,r],t]D[u[t,r],r],r]-
   D[u[t,r],t](D[u[t,r],{t,2}]-D[u[t,r],{r,2}])]==0]];
(* 293,295. Recompute the spatial curvature by direct contraction
   in coordinates (r,theta,z). Independent of the ADM derivation. *)
Module[{r,o,z,m,q,b,w,co,g,gi,c,ric,R3,i,j,k,l,u,v,d},
 co={r,o,z};m={{Exp[u[r]],Exp[u[r]]q[r]},
   {Exp[u[r]]q[r],Exp[-u[r]]+Exp[u[r]]q[r]^2}};
 require[Simplify[Det[m]]==1];
 v=Simplify[Inverse[m].D[m,r]];
 require[Simplify[Tr[v]]==0];
 require[Simplify[Tr[v.v]/2-u'[r]^2-Exp[2u[r]]q'[r]^2]==0];
 g=DiagonalMatrix[{Exp[2b[r]],1,1}];g[[2;;,2;;]]=w[r]m;
 gi=Simplify[Inverse[g]];
 c=Table[Simplify[Sum[gi[[i,l]](D[g[[j,l]],co[[k]]]+D[g[[k,l]],co[[j]]]-
              D[g[[j,k]],co[[l]]])/2,{l,3}]],{i,3},{j,3},{k,3}];
 ric=Table[Sum[D[c[[k,i,j]],co[[k]]]-D[c[[k,i,k]],co[[j]]]+
      Sum[c[[k,k,l]]c[[l,i,j]]-c[[k,j,l]]c[[l,i,k]],{l,3}],{k,3}],{i,3},{j,3}];
 R3=Tr[gi.ric];
 d=-2(w''[r]-b'[r]w'[r])/w[r]+w'[r]^2/(2w[r]^2)-
       (u'[r]^2+Exp[2u[r]]q'[r]^2)/2;
 require[Simplify[Exp[2b[r]]R3-d]===0]];
(* 294--296. Invert the kinetic form and eliminate two constraints.
   b here denotes exp(b) and j=pi.q'. *)
Module[{b,w,k,v,l,u,x,q,p,z,pb,pw,h,r,a,j,c,d,s,g,t,m},
 l=b w(-2k v-v^2/2+(u^2+x^2 q^2)/2);
 require[Simplify[{D[l,k],D[l,v]/w,D[l,u],D[l,q]}==
     {-2b w v,-2b k-b v,b w u,b w x^2 q}]];
 c=(pb^2/(8w)-pb pw/2+(p^2+z^2/x^2)/(2w))/b;
 require[Together[(c/.{pb->-2b w v,pw->-2b k-b v,p->b w u,z->b w x^2 q})-l]===0];
 w=a^2 r;pb=-4h w b;pw=-4h b-j/a^2;
 require[Together[4h a^2 b(1+r d)+pb d+pw a^2+j]===0];
 require[Together[(pw+4h b)2h w+2h r j]===0];
 (* C multiplied by exp(b); s=phi', x=exp(P), t=Q'. *)
 c=pb^2/(8w)-pb pw/2+(p^2+z^2/x^2)/(2w)-2a^2 d-a^4/(2w)+
       w((1/r+s)^2+x^2 t^2)/2+6h^2 w b^2;
 g=(p^2+z^2/x^2)/(4a^4 r)+r(s^2+x^2 t^2)/4;
 require[Together[c-2a^2(-d+s/2+g-h r b j/a^2)]===0];
 require[Together[c/.{s->0,t->0,d->0,p->0,z->0,j->0}]===0]];
(* 297--299. Volterra solution, gauge preservation and symplectic
   boundary term. B=a exp(phi/2)/y, a=exp(H t). *)
Module[{r,y,e,p,h,a,z,j,s,b,n,f,u,k,t,d,m,w,pb,dn,ds,db,dp,ell,g,x,l,q,F},
 y=Exp[-e[r]](1+p[r]);
 require[Simplify[D[y,r]+e'[r]y-Exp[-e[r]]p'[r]]===0];
 require[Simplify[(y/.r->0)/.{e[0]->0,p[0]->0}]==1];
 b=a z/u;
 require[Together[d/2-(-m u+h r z j/a)/u-(d/2+m-h r b j/a^2)]===0];
 (* d is now b', n is lapse, m is unrestricted momentum product. *)
 w=a^2 r;pb=-4h w b;s=2h r(1-n);dn=n(d+h r b m/a^2);
 ds=2h(1-n)-2h r dn;db=n(h+m/(2b a^2))+s d+ds;
 dp=-12h^2 n w b-2a^2(dn-n d)/b+ds pb-4h a^2 b(1+r d)s;
 require[Together[2h n w+s a^2-2h w]===0];
 require[Together[dp+4h w b(2h+db)]===0];
 require[Simplify[(-2a^2 Exp[-x]+D[2a(1-a Exp[-x]),x])==0]];
 require[Simplify[2p[r]/2-p[r]]==0];
 (* First variations of y at endpoint and time evolution of q.
    k is exp(-integral E) and z=exp(phi/2). *)
 require[Together[2h r q-2a k(-u p[r]/(2a^4 r)+h r z q/a)-
      (k z p[r]/(b w)+s q/.n->k z)]===0];
 require[Simplify[D[Exp[-e[r]]F[r],r]+e'[r]Exp[-e[r]]F[r]-Exp[-e[r]]F'[r]]==0]];
(* 300. Linear limit at the background of the full reduced generator.
   Q(t,r)=U(eta,r)/r, dt=a d eta.
   The first identity uses t=conformal time eta; the last uses cosmic t. *)
Module[{t,r,a,h,q,u,v,e,b,p,x,g,j,z},
 q=u[t,r]/r;
 require[Simplify[r(D[q,{t,2}]-2D[q,t]/t-D[q,{r,2}]-3D[q,r]/r)-
  (D[u[t,r],{t,2}]-2D[u[t,r],t]/t-D[u[t,r],{r,2}]-D[u[t,r],r]/r+u[t,r]/r^2)]==0];
 g=p^2/(2a^3 r^3)+a r^3 x^2/2;
 require[Together[D[g,p]-p/(a^3 r^3)]===0];
 require[Expand[D[g,x]-a r^3 x]===0];
 require[Simplify[D[Exp[3h t]D[u[t,r],t],t]/Exp[3h t]-
   D[u[t,r],{t,2}]-3h D[u[t,r],t]]==0]];
(* 301,302. Exact configuration, cubic derivative and chart failure. *)
Module[{r,f,x,y,d,u,a,h,g,e,p,k},
 f=1-r^2;g=r((x D[f,r])^2+r^2 Exp[2x f](y D[f,r])^2)/4;
 require[Simplify[Integrate[g/.x->0,{r,0,1}]]==y^2/6];
 require[Simplify[Integrate[g/.y->0,{r,0,1}]]==x^2/4];
 require[Simplify[Integrate[D[g,x]/.x->0,{r,0,1}]]==y^2/12];
 require[Simplify[(D[2a(1-Exp[-e[x]]),x]/.x->0)/.
      {e[0]->y^2/6,e'[0]->y^2/12}]==a Exp[-y^2/6]y^2/6];
 require[Simplify[(D[2a(1-Exp[-x^2/4]),{x,4}]/.x->0)]==-3a/2];
 (* The unweighted source is an upper bound since p is nonpositive. *)
 p=-k r f;
 require[Simplify[Integrate[p^2/(4a^4 r),{r,0,1}]]==k^2/(24a^4)];
 require[Simplify[Integrate[h p/a,{r,0,1}]]==-h k/(4a)];
 require[Simplify[1-h k/(4a)<0,a>0&&h>0&&k>4a/h]]];
(* 303--305. Dirichlet basis, Gaussian isometry, anti-normal order,
   normalized background replacement and compression error. *)
Module[{s,i,j,x,y,z,n,p,q,k,t,w},
 Do[require[Integrate[s^(i-1)(1-s)^2/2,{s,0,1}]==1/(i(i+1)(i+2))],{i,1,8}];
 Do[require[Integrate[Exp[-s]s^i,{s,0,Infinity}]==i!],{i,0,7}];
 Do[require[Integrate[Exp[I i s],{s,0,2Pi}]==If[i==0,2Pi,0]],{i,-4,4}];
 require[Simplify[w x^2+(1-w)y^2-(w x+(1-w)y)^2==w(1-w)(x-y)^2]];
 require[Simplify[w+(1-w)]==1];
 require[Simplify[Sum[2^-j,{j,1,Infinity}]]==1];
 require[Simplify[MaxValue[{x Exp[-x],x>=0},x]]==1/E]];
(* 306--308. Unitary time ordering, canonical moment and chart tails. *)
Module[{a,b,t,v,x,y,z,s,d,k,n,u,r,p,l,g},
 a={{0,I},{I,0}}; b={{I,0},{0,-I}};
 require[a.b!=b.a];require[ConjugateTranspose[a]==-a&&ConjugateTranspose[b]==-b];
 u[0]=IdentityMatrix[2];u[1]=a;
 Do[u[n+1]=a.u[n]+n b.u[n-1],{n,1,8}];
 Do[require[Sum[Binomial[n,k] ConjugateTranspose[u[k]].u[n-k],{k,0,n}]
      ==0IdentityMatrix[2]],{n,1,9}];
 Do[require[Integrate[t^n/n!,{t,0,x}]==x^(n+1)/(n+1)!],{n,0,7}];
 require[Integrate[Exp[-s](s-1),{s,0,Infinity}]==0];
 require[Integrate[Exp[-s]s,{s,0,Infinity}]==1];
 require[Integrate[Exp[-s],{s,1,Infinity}]==1/E];
 require[Limit[(1-1/E)^n,n->Infinity]==0];
 require[Limit[Exp[-x 2^n],n->Infinity,Assumptions->x>0]==0]];
(* 309. Completing the square and the two scale bounds. *)
Module[{x,t,l,u,k,s,m},
 require[Expand[l^2-4(l t-t^2)-(l-2t)^2]===0];
 require[Integrate[x^(3/4),{x,0,1}]==4/7];
 require[Simplify[(u^8/u^2)==(u^8)^(3/4),u>0]];
 require[Sum[2^-k,{k,1,Infinity}]==1]];
(* 310,311. Differential representation rather than number matrices.
   Test the sign of the two translation derivatives, coherent
   normalization, and the anti-normal ordering correction. *)
Module[{x,p,z,f,Xc,Pc,u,v,h,s,a,b,n},
 Xc[f_]:=x f; Pc[f_]:=-I h D[f,x];
 require[Expand[Xc[Pc[f[x]]]-Pc[Xc[f[x]]]-I h f[x]]===0];
 require[Expand[Xc[Pc[Pc[f[x]]]]-Pc[Pc[Xc[f[x]]]]-2 I h Pc[f[x]]]===0];
 s=Exp[-((x-u)^2+(p-v)^2)/(2h)];
 require[Simplify[D[s,v]+D[s,p]]===0];
 require[Simplify[D[s,u]+D[s,x]]===0];
 require[Simplify[D[Exp[I v x/h],v]==I x Exp[I v x/h]/h]];
 require[Simplify[Integrate[Exp[-x^2/(2h)]/Sqrt[2 Pi h],{x,-Infinity,Infinity},
             Assumptions->h>0]]==1];
 require[Integrate[Exp[-x^2/2] x^2/Sqrt[2 Pi],{x,-Infinity,Infinity}]==1];
 require[FullSimplify[Exp[-Abs[z]^2]Sum[Abs[z]^(2n)/n!,{n,0,Infinity}]==1,
                       Element[z,Complexes]&&z!=0]]];
(* 312. Nonzero response from the cross mode at finite amplitude.
   Verify the profile-integral derivative and the vacuum witness. *)
Module[{x,t,r,k,g,v,h},
 g=Exp[2x(1-r^2)]r^5;
 require[Simplify[(g-(g/.x->-x))>0,x>0&&0<r<1]];
 require[Integrate[D[g,x]/.x->0,{r,0,1}]==1/12];
 require[FullSimplify[2(1-Exp[-t^2/4])>0,t>0]];
 require[FullSimplify[Exp[-h(0+0+1-1)]==1]];
 require[Limit[Exp[-h (v^-2-1)],v->0,Assumptions->h>0]==0]];
(* 313--316. Open radial chart, boundary rate and limiting tests. *)
Module[{r,s,i,j,u,z,v,h,a,k,phi,x,f,g,n,t,b,y,p,w,d,e,q,l},
 s=r^2/(1+r^2);f=(1+r^2)^(-3);
 Do[require[Together[r^(2i-1) f^2-s^(i-1)(1-s)^(5-i)D[s,r]/2]===0],{i,1,2}];
 require[Limit[r^6 f,r->Infinity]==1];
 require[Limit[r^7 D[f,r],r->Infinity]==-6];
 (* Boundary variation with fixed W and a, b the logarithm. *)
 require[Simplify[-2a^2 Exp[-b]+D[2a(1-a Exp[-b]),b]]==0];
 require[Simplify[D[Exp[h t-b[t]],t]/.b'[t]->h]==0];
 require[Limit[r^2/r^6,r->Infinity]==0];
 require[Limit[r^3/r^7,r->Infinity]==0];
 require[Integrate[r^(-5),{r,1,Infinity}]==1/4];
 require[Integrate[r^(-9),{r,1,Infinity}]==1/8];
 require[Sum[2^(-n),{n,0,Infinity}]==2];
 require[Expand[e^2-2l e+l^2-(e-l)^2]===0];
 (* Open nonlinear profile. Separate derivative from the two squares. *)
 g=r ((x D[f,r])^2+r^2 Exp[2x f](z D[f,r])^2)/4;
 require[Simplify[Integrate[g/.z->0,{r,0,Infinity}]]==3x^2/28];
 require[Simplify[Integrate[g/.x->0,{r,0,Infinity}]]==3z^2/70];
 require[Simplify[Integrate[D[g,x]/.x->0,{r,0,Infinity}]]==z^2/40];
 require[Simplify[D[2a(1-Exp[-q[x]]),x]/.x->0/.
     {q[0]->3z^2/70,q'[0]->z^2/40}]==a z^2 Exp[-3z^2/70]/20];
 p=-k r f;
 require[Simplify[Integrate[p^2/(4a^4 r),{r,0,Infinity}]]==k^2/(40a^4)];
 require[Simplify[Integrate[h p/a,{r,0,Infinity}]]==-h k/(4a)];
 v=1-35u^4+84u^5-70u^6+20u^7;
 require[Expand[D[v,u]+140u^3(1-u)^3]===0];
 require[(v/.u->0)==1&&(v/.u->1)==0];
 Do[require[(D[v,{u,n}]/.u->0)==0&&(D[v,{u,n}]/.u->1)==0],{n,1,3}];
 require[Limit[Integrate[r^-5,{r,t,Infinity},Assumptions->t>0],t->Infinity]==0]];
(* 317--321. Independent symbolic frame, Gram determinants and density.
   The Gaussian representation uses dimensionless coordinates. *)
Module[{r0,r,n,k,l,q,u,v,t,h,j,x,y,z,p,w,d,m,a,b,e,f,g,mat,base,energy},
 r=Table[Boole[k<=n<=k+1],{n,1,13},{k,1,12}];
 require[Transpose[r].r==Table[Max[0,2-Abs[k-l]],{k,12},{l,12}]];
 require[Diagonal[Transpose[r].r/2]==ConstantArray[1,12]];
 require[Simplify[Exp[-h(x^2+m^-2-1)]<=1,h>0&&0<m<=1&&Element[x,Reals]]];
 require[Limit[Exp[-h(m^-2-1)],m->0,Assumptions->h>0]==0];
 require[Expand[q x+(1-q)x-x]===0];
 require[Expand[q (x-x)^2+(1-q)(y-y)^2]===0];
 u=r0^2/(1+r0^2);
 require[Together[r0 D[u,r0]/2-u(1-u)]===0];
 Do[f=(1-t)^3 t^j;
    require[Together[D[f,t]-(1-t)^2(j t^(j-1)-(j+3)t^j)]===0],{j,0,9}];
 (* Exact Gram matrix in monomials. Compare to the triangular transform. *)
 Do[mat=Table[Coefficient[Expand[Cancel[D[(1-t)^3 t^j,t]/(1-t)^2]],t,k],
              {k,0,n-1},{j,0,n-1}];
    require[Det[mat]==(-1)^n (n+2)!/2];
    base=Table[Beta[k+j+1,5],{k,0,n-1},{j,0,n-1}];
    energy=Table[Integrate[Expand[t(1-t)D[(1-t)^3 t^j,t] D[(1-t)^3 t^k,t]],{t,0,1}],
                 {j,0,n-1},{k,0,n-1}];
    require[energy==Transpose[mat].Table[Beta[k+j+2,6],{j,0,n-1},{k,0,n-1}].mat];
    require[Det[energy]/Det[base]>=(n!/256^n)^2],{n,1,6}];
 Do[f=LegendreP[k,2t-1];
    require[Integrate[Expand[f^2],{t,0,1}]/Coefficient[f,t,k]^2==
            1/((2k+1)Binomial[2k,k]^2)],{k,0,8}];
 require[Simplify[(k+1)^2/(4(2k+1)(2k+3))>1/16,k>=0]];
 require[Simplify[t(1-t)^5>=t^2(1-t)^6,0<=t<=1]];
 require[Expand[h x^2-x+1/(4h)-(2h x-1)^2/(4h)]===0];
 require[Integrate[Exp[-x^2/h]/Sqrt[Pi h],{x,-Infinity,Infinity},Assumptions->h>0]==1];
 require[FullSimplify[Integrate[Exp[-x^2 y],{x,-Infinity,Infinity},Assumptions->y>0]==Sqrt[Pi]/Sqrt[y],y>0]];
 require[Limit[a^n/n!,n->Infinity,Assumptions->a>0]==0]];
(* 322--324. Radial control and shrinking compressed tails. *)
Module[{n,k,d,j,s,x,r,f,p,a,m,u,v,i,z,g,q,h,t,c,b,w},
 require[Minimize[{s(1-s),1/4<=s<=1/2},s][[1]]>=1/8];
 Do[require[Minimize[{s^(i-1)(1-s)^(5-i),1/4<=s<=1/2},s][[1]]>=1/32],{i,1,2}];
 require[FullSimplify[Sum[1/(k!(d-k)!),{k,0,d}]==2^d/d!,Element[d,Integers]&&d>=1]];
 require[FullSimplify[Integrate[1/(s(1-s)),{s,x,1-x},Assumptions->0<x<1/2]==2Log[(1-x)/x],0<x<1/2]];
 f=(1+r^2)^-3;
 require[Together[D[f,r]+6r/(1+r^2)^4]===0];
 Do[require[Integrate[r^j/(1+r^2)^7,{r,0,Infinity}]<Infinity],{j,1,5,2}];
 require[Integrate[r/(1+r^2)^3,{r,0,Infinity}]==1/4];
 require[FullSimplify[Limit[Exp[c Sqrt[t]-h t^2](1+t),t->Infinity,Assumptions->h>0&&c>0],
                       h>0&&c>0]==0];
 require[Limit[Exp[c n]/n!,n->Infinity,Assumptions->c>0]==0];
 require[Sum[t^n/n!,{n,0,Infinity}]==Exp[t]];
 require[FullSimplify[Exp[-x]Sum[x^k/k!,{k,0,Infinity}]==1,x>0]]];
(* 325--327. Duhamel sign, late time and adjacent shell Hermite test. *)
Module[{x,n,q,u,v,b,g,p,h,t,r,a,k,d,w,z},
 require[Expand[D[u[t]v[t],t]/.{u'[t]->I u[t]b/h,v'[t]->-I d v[t]/h}]
         ==Expand[I u[t](b-d)v[t]/h]];
 require[FullSimplify[Limit[2(1-Exp[-x](1+q/a))+2b/a,a->Infinity]==2(1-Exp[-x])]];
 require[FullSimplify[2(1-Exp[-x])Exp[-h(x^2+Exp[2x]-1)]>0,x>0&&h>0]];
 require[Limit[2(1-Exp[-x])Exp[-h(x^2+Exp[2x]-1)],x->Infinity,Assumptions->h>0]==0];
 Do[p=Expand[HermiteH[n,x/Sqrt[2]]/Sqrt[2]^n];
    require[Integrate[p Exp[-x^2/2]/Sqrt[2 Pi],{x,-Infinity,Infinity}]==Boole[n==0]];
    require[Integrate[p x^2 Exp[-x^2/2]/Sqrt[2 Pi],{x,-Infinity,Infinity}]==
          Boole[n==0]+2Boole[n==2]],{n,0,10}]];
(* 328--332. Product minor, ladder moments, Gaussian response and the
   derivative of the exact two-shape energy in canonical coordinates. *)
Module[{x,y,a,b,c,d,t,h,j,m,q,n,k,g,p,r,s,f,w,z,u,v,l},
 require[Expand[D[Det[{{1+t a,t b},{t c,t d}}],t]/.t->0]==d];
 require[Expand[(a+b)-(a+c)-(d+b)+(d+c)]===0];
 require[Expand[(a+b+c+d)-(a-b+c-d)-(a+b-c-d)+(a-b-c+d)]==4d];
 require[Table[(k+1)-k-1,{k,12}]==ConstantArray[0,12]];
 require[FullSimplify[Exp[-t]Sum[t^n/n!,{n,1,Infinity}]==1-Exp[-t],t>0]];
 require[Limit[t^3 Exp[-t],t->Infinity]==0];
 g=Exp[-(x-y)^2/(2h)]/Sqrt[2Pi h];
 require[FullSimplify[D[g,y]-(x-y)g/h]==0];
 Do[require[Integrate[x^n D[g,y]/.y->0,{x,-Infinity,Infinity},Assumptions->h>0]==Boole[n==1]],
        {n,0,2}];
 require[Integrate[x^4 Exp[-x^2/2]/Sqrt[2Pi],{x,-Infinity,Infinity}]==3];
 Do[require[Integrate[s^(n+1)Exp[-s],{s,0,Infinity}]==(n+1)!],{n,0,6}];
 f=(1+r^2)^(-3);
 require[Integrate[r f^2,{r,0,Infinity}]==1/10];
 require[Integrate[r^3 f^2,{r,0,Infinity}]==1/40];
 p=r ((x D[f,r])^2+r^2 Exp[2x f](z D[f,r])^2)/4;
 u=Integrate[p/.x->0,{r,0,Infinity}];
 v=Integrate[D[p,x]/.x->0,{r,0,Infinity}];
 require[Simplify[2Exp[-u]v==z^2 Exp[-3z^2/70]/20]];
 require[FullSimplify[2Exp[-u]v>0,z>0]];
 require[FullSimplify[2Exp[-u]v/.z->0]==0];
 require[Simplify[2Exp[-u]v==7/6(3z^2/70)Exp[-3z^2/70]]]];
(* 333--335. Closed-form late vacuum lower bound, removal of the spatial
   filter, and a test distinguishing a measurement change from a cutoff. *)
Module[{h,p,i,g,k,r,z,x,w,a,s,t,b},
 require[FullSimplify[3/28+3Exp[2]/70<1/2]];
 require[Minimize[{3x^2/28,1/2<=x<=1},x][[1]]==3/112];
 require[Maximize[{x^2/10+z^2/40,1/2<=x<=1&&-1<=z<=1},{x,z}][[1]]==1/8];
 require[Integrate[1/Sqrt[10*40],{x,1/2,1},{z,-1,1}]==1/20];
 g=2(1-Exp[-i]) Exp[-h(i^2+Exp[2i]-1)];
 b=(1-Exp[-3/112])Exp[-1/(16h)-h(E-3/4)]/(40 Pi h);
 require[FullSimplify[b>0,h>0]];
 require[FullSimplify[(g/.i->0)==0]];
 require[FullSimplify[Limit[Exp[-s 2^k w],s->0]==1,w>0]];
 require[Limit[Exp[-t 2^k w],k->Infinity,Assumptions->t>0&&w>0]==0];
 require[Limit[Exp[-s t],s->0]==1];
 require[FullSimplify[1/4-p(1-p)==(p-1/2)^2]];
 require[FullSimplify[Sqrt[p(1-p)]/.p->1]==0]];
(* Cross-check the exceptional first sector, the one-step band and
   a mixed double transition in two rotated local bases. *)
Module[{d,i,j,k,n,t,e,r,a,b,c,f,z},
 d=16;
 t[j_]:=DiagonalMatrix[Table[Boole[k<2^j],{k,0,d-1}]];
 e[0]=ConstantArray[0,{d,d}]; e[1]=t[1];
 Do[e[j]=t[j]-t[j-1],{j,2,5}];
 require[First[Diagonal[e[1]]]==1&&Tr[e[1]]==2];
 require[Sum[e[k],{k,1,5}]==IdentityMatrix[d]];
 r[j_]:=(e[j]+e[j-1])/Sqrt[2];
 require[Sum[r[j].r[j],{j,1,5}]==IdentityMatrix[d]];
 Do[require[r[j].t[k]==e[0]],{k,1,3},{j,k+2,5}];
 z=KroneckerProduct[{{1,1},{1,-1}},{{1,1},{1,-1}}]/2;
 require[Expand[(z.DiagonalMatrix[{a,b,c,f}].Transpose[z])[[4,1]]-(a-b-c+f)/4]===0]];
(* 336--339. Old ordering, exact open generator, covariance and CCR.
   Positive-Lambda expansion is retained. Use a separate symbolic path. *)
Module[{f0,x,y,u,v,r,n,k,p,h,s,a,b,j,e,t,d,c,f,m,g,z,q,ell,w,aa},
 Do[require[Sum[Boole[k<=n<=k+1]Boole[k+2<=n<=k+3],{n,1,12}]==0];
    require[Sum[Boole[k<=n<=k+1]Boole[k+1<=n<=k+2],{n,1,12}]==1],{k,1,9}];
 require[FullSimplify[D[Exp[-x (t^2+Exp[2t]-1)],x]<0,x>0&&t>0]];
 require[Expand[2a(1-(u+h/a b e j))+2h j-2a(1-u)-2h j(1-b e)]===0];
 require[Simplify[r (r p (1/r+v)+r^3 q g)-r p(1+r v)-r^3 q(r g)]==0];
 require[FullSimplify[Exp[-x]Exp[y]-Exp[-(x-y)]]==0];
 require[Integrate[(u-s)^8/24^2,{s,0,u}]==u^9/5184];
 Do[f=s^k;g=D[f,{s,5}];
    require[Expand[Sum[(D[f,{s,n}]/.s->0)u^n/n!,{n,0,4}]+
           Integrate[(u-s)^4/24*g,{s,0,u}]-u^k]===0],{k,0,10}];
 require[Limit[Exp[-x^2](1+x)^30,x->Infinity]==0];
 require[FullSimplify[Exp[u x-u^2/2]Exp[-x^2/2]==Exp[-(x-u)^2/2]]];
 require[Expand[u x-u^2/2+v(x-u)-v^2/2-(u+v)x+(u+v)^2/2]===0];
 g=-I h (D[#,x]-x #/2)&;
 require[Expand[x g[f0[x]]-g[x f0[x]]-I h f0[x]]===0]];
(* 340--344. Dense adjoint tests, common form and spectral inverse.
   In the matrix resolvent example the kinetic and potential terms
   do not commute, so the position of each factor matters. *)
Module[{n0,a,b,c,d,i,j,k,l,r,s,u,v,w,t,x,y,h,z,p,q,m,f,g,mat,kin,inv},
 require[Simplify[Exp[-x]Exp[x]y-y]==0];
 Do[require[Integrate[Expand[D[x^i Exp[-x^2/2],x]],{x,-Infinity,Infinity}]==0],{i,0,6}];
 Do[require[Integrate[r^i/(1+r)^6,{r,0,Infinity}]==1/20],{i,{1,3}}];
 w=(1+c^2)(1+Exp[x]+Exp[-2x]);
 require[FullSimplify[w>=1+c^2&&w>=Exp[-2x]&&w>=c^2 Exp[x],Element[{c,x},Reals]]];
 kin={{2,1},{1,1}};mat=DiagonalMatrix[{1,3}];
 inv[t_]:=Inverse[IdentityMatrix[2]+mat+t kin];
 require[Together[inv[a]-inv[b]-(b-a)inv[a].kin.inv[b]]==ConstantArray[0,{2,2}]];
 require[Together[D[inv[a],a]+inv[a].kin.inv[a]]==ConstantArray[0,{2,2}]];
 Do[require[Limit[D[Exp[1-1/t],{t,i}],t->0,Direction->"FromAbove"]==0],{i,0,3}];
 require[ComplexExpand[Re[(x-I y)(u+I v)]-x u-y v]==0];
 require[Expand[h t^2/2-c t+c^2/(2h)-(h t-c)^2/(2h)]===0];
 require[FullSimplify[Limit[(h n0^2 b+d n0+c)/n0^2,n0->Infinity]==h b]];
 require[Expand[(a+b)^2+(a-b)^2-2(a^2+b^2)]===0]];
(* 345--348. Clock comparisons, Galerkin inverses, conjugated gradient
   and kinetic decay. All identities use the indicated variable domains. *)
Module[{t,u,v,x,h,a,b,d,f,g,k,p,r,s,c,z,m,trial,inv},
 require[Expand[D[u[t]v[t],t]/.{u'[t]->I a u[t]/h,v'[t]->-I b v[t]/h}]==
         Expand[I(a-b)u[t]v[t]/h]];
 require[FullSimplify[Conjugate[Exp[-I x t]] Exp[-I x t]==1,Element[{x,t},Reals]]];
 m={{1+a,1},{1,1+b}};trial={{1,k},{0,1}};
 require[Together[trial.Inverse[Transpose[trial].m.trial].Transpose[trial]-Inverse[m]]==
         ConstantArray[0,{2,2}]];
 require[Simplify[Exp[-I p x/h](-I h)D[Exp[I p x/h] f[x],x]-
                    (p f[x]-I h f'[x])]==0];
 require[Limit[(-I h d+p f[x]),h->0]==p f[x]];
 require[Limit[Exp[-(u+v/a^4)],a->Infinity]==Exp[-u]];
 require[Limit[(c+h z)/a,a->Infinity]==0]];
(* 349--352. Actual half-line nonlinear response, product-state test
   and late pulse. Four amplitudes are phases, not probabilities. *)
Module[{r,f,x,z,t,u,v,p,d,a,b,c,y,g,h,k,w,mat},
 f=(1+r^2)^(-3);
 p=r ((x D[f,r])^2+r^2 Exp[2x f](z D[f,r])^2)/4;
 require[FullSimplify[(p-(p/.x->-x))>0,x>0&&z>0&&r>0]];
 require[Integrate[Expand[p/.z->0],{r,0,Infinity}]==3 x^2/28];
 u=Integrate[p/.x->0,{r,0,Infinity}];v=Integrate[D[p,x]/.x->0,{r,0,Infinity}];
 require[Simplify[u==3 z^2/70&&v==z^2/40]];
 require[Simplify[2Exp[-u]v==z^2 Exp[-3z^2/70]/20]];
 require[Expand[D[Det[{{1+t a,t b},{t c,t d}}],t]/.t->0]==d];
 require[Expand[(a+c)-(a+d)-(b+c)+(b+d)]===0];
 require[Limit[Exp[h k t/a],a->Infinity]==1];
 require[Limit[Sqrt[a]/a,a->Infinity]==0];
 mat={{Exp[-I t a],Exp[-I t b]},{Exp[-I t c],Exp[-I t d]}}/2;
 require[FullSimplify[4 Det[mat]Conjugate[Det[mat]]==
                Sin[t (a-b-c+d)/2]^2,Element[{a,b,c,d,t},Reals]]];
 require[FullSimplify[Sin[x/2]^2>0,0<x<2]];
 require[Limit[Sin[x/2]^2/x^2,x->0]==1/4]];
(* 353--355. Exact radial remainder, detector completeness and added
   form, including independent zero tests. *)
Module[{r,u,x,y,w,s,c,p,q,z,a,b,h,m,i},
 u=1+r;
 w=1/(4u^4)-1/(5u^5)+1/(2u^2)-1/u^3+3/(4u^4)-1/(5u^5);
 require[Together[D[w,r]+(r+r^3)/u^6]===0];
 require[(w/.r->0)==1/10&&Limit[w,r->Infinity]==0];
 s=Sin[x];c=Cos[x];
 p={{c^2,s c},{s c,s^2}};q=IdentityMatrix[2]-p;
 require[Simplify[p.p+q.q]==IdentityMatrix[2]];
 require[Simplify[p.q]==ConstantArray[0,{2,2}]];
 require[Simplify[(a+2h b)-(a+h b)]==h b];
 require[Limit[h b,h->0]==0];
 require[Simplify[(a+h b+z)-(a+h b)-z]==0]];
(* 336, 340, 341, 345, 351. Direct couplings, enlarged shift. *)
Module[{m,k,n,u,x,y,z,r,a,h,b,t},
 m={{0,x,0},{x,0,y},{0,y,0}};
 require[m[[1,3]]==0&&MatrixPower[m,2][[1,3]]==x y];
 require[m==Transpose[m]];
 require[FullSimplify[x^2+y^2+z^2>=y^2+z^2,Element[{x,y,z},Reals]]];
 require[FullSimplify[(1+x^2)(1+y^2+z^2)>=z^2,Element[{x,y,z},Reals]]];
 require[Expand[D[Exp[h t]b,t]-h Exp[h t]b]===0]];
(* 356--360. Old Gaussian quadratic variation, pairings, change of
   density, fractional-linear radial map and translation sign. *)
Module[{r,s,x,y,u,v,p,q,a,b,h,w,g,d,f,c,n,k,t,m,z,l},
 require[Integrate[x^4 Exp[-x^2/2]/Sqrt[2 Pi],{x,-Infinity,Infinity}]==3];
 require[Simplify[n(3(s^2/n)^2-(s^2/n)^2)==2s^4/n]];
 require[Limit[2s^4/n,n->Infinity]==0];
 require[Expand[(h(n^2+1)-h)-h n^2]===0];
 u=r^2/(1+r^2);g=(1-u)^3;
 require[Together[g r-(1-u)D[u,r]/2]===0];
 require[Together[g r^3-u D[u,r]/2]===0];
 require[FullSimplify[(a Sqrt[x/y])Sqrt[y/z]==a Sqrt[x/z],x>0&&y>0&&z>0]];
 require[FullSimplify[(a Sqrt[x/y])^2 y-a^2 x==0,x>0&&y>0]];
 d[s_,v_]:=1+(Exp[2s]-1)v; f[s_,v_]:=Exp[2s]v/d[s,v];
 require[FullSimplify[f[t,f[s,x]]==f[t+s,x]]];
 require[FullSimplify[d[s,x] d[t,f[s,x]]==d[t+s,x]]];
 require[FullSimplify[D[w[f[s,x]]/d[s,x]^3,s]/.s->0]==
         2x(1-x)w'[x]-6x w[x]//Simplify];
 require[FullSimplify[(1-f[s,x])^3-(1-x)^3/d[s,x]^3]==0];
 require[FullSimplify[Exp[I y (x-v)] Exp[-I y x]==Exp[-I y v]]];
 require[Expand[D[(x-s v)y,s]+v y]===0]];
(* 361--364. Non-Gaussian vector, bump jets, telescope, holonomy. *)
Module[{x,y,t,k,n,f,g,u,b,j,m,r,s,l,z,h,a,d,v,w},
 require[Integrate[Exp[-Abs[x]]/2,{x,-Infinity,Infinity}]==1];
 require[Integrate[x^2 Exp[-Abs[x]]/2,{x,-Infinity,Infinity}]==2];
 require[Integrate[Exp[-Abs[x]]/8,{x,-Infinity,Infinity}]==1/4];
 require[Integrate[u,{u,0,1}]==1/2];
 Do[f=D[x^j,{x,5}];
    require[Expand[Sum[(D[x^j,{x,k}]/.x->0)u^k/k!,{k,0,4}]+
       Integrate[(u-x)^4 f/24,{x,0,u}]-u^j]===0],{j,0,10}];
 b=(x-1)^6(2-x)^6;
 Do[require[(D[b,{x,j}]/.x->1)==0&&(D[b,{x,j}]/.x->2)==0],{j,0,5}];
 require[Integrate[Expand[b],{x,1,2}]==Beta[7,7]];
 require[FullSimplify[Integrate[x b,{x,1,2}]/Integrate[b,{x,1,2}]==3/2]];
 require[FullSimplify[1-u-2d>=d&&u+d>=d,0<=u<1&&0<d<=(1-u)/4]];
 Do[require[Expand[w[0]+Sum[w[k]-w[k-1],{k,1,n}]-w[n]]===0],{n,1,10}];
 require[FullSimplify[(Exp[I x]-Exp[-I x])/(2I)==Sin[x]]];
 require[Limit[Sin[h x]/h,h->0]==x];
 require[FullSimplify[Sin[x+2 Pi]-Sin[x]==0]];
 require[FullSimplify[Abs[Sin[x]]<=1,Element[x,Reals]]]];
(* 365--370. Integrated bounds, Hermiticity, Dyson coefficients and
   dilation of a classical phase. The exterior factor has its own slot. *)
Module[{r,j,k,m,w,t,u,n,y,x,h,p,s,a,z,f,v,b,c,q,g,l,d},
 Do[require[Integrate[r/(1+r^2)^k,{r,0,Infinity}]==1/(2(k-1))];
    require[Integrate[r^3/(1+r^2)^k,{r,0,Infinity}]==1/(2(k-1)(k-2))],{k,{64,128}}];
 require[Sum[2^(-64n),{n,0,Infinity}]==1/(1-2^-64)];
 m={{x,y},{y,z}};w={{p,u},{u,v}};
 require[Transpose[m.w+w.m]==m.w+w.m];
 require[Expand[2h g+2a(1-l)+2h(p-b l)-(2a(1-l)+2h(g+p-b l))]===0];
 require[FullSimplify[Exp[-I x t]Conjugate[Exp[-I x t]]==1,Element[{x,t},Reals]]];
 require[Sum[t^n/n!,{n,0,Infinity}]==Exp[t]];
 Do[require[Sum[(-1)^k Binomial[n,k],{k,0,n}]==0],{n,1,20}];
 require[Expand[D[f[t]g[t],t]/.{f'[t]->I a f[t]/h,g'[t]->-I b g[t]/h}]==
         Expand[I(a-b)f[t]g[t]/h]];
 require[Expand[(m.(m-w)+(m-w).w)-(m.m-w.w)]==ConstantArray[0,{2,2}]];
 require[FullSimplify[D[p f[Exp[s]r],s]/.s->0]==p r f'[r]];
 require[Simplify[Exp[-I x/h] Exp[I(x-h t y)/h]==Exp[-I t y]]]];
(* 371--375. Bulk and tail exponents, shifted variational inverse,
   spatial phase contrast, late pulse and finite-start product minor. *)
Module[{x,y,u,v,f,k,n,a,b,c,d,z,t,r,m,h,q,p,i,j,l,s},
 Do[require[Limit[h^(j(1-14/32)-i/32),h->0,Direction->"FromAbove"]==0];
    require[Limit[h^((64j-i)/32-j),h->0,Direction->"FromAbove"]==0],
    {i,1,2},{j,1,2}];
 require[Expand[(1+z^2)x^2-2y x+y^2-
      ((1+z^2)(x-y/(1+z^2))^2+y^2-y^2/(1+z^2))]//Together//PossibleZeroQ];
 require[Simplify[D[(1+z^2)x^2-2y x,x]/.x->y/(1+z^2)]==0];
 f=(1+r^2)^(-3);
 p=r ((x D[f,r])^2+r^2 Exp[2x f](z D[f,r])^2)/4;
 require[FullSimplify[(p-(p/.x->-x))>0,x>0&&z>0&&r>0]];
 require[Integrate[p/.z->0,{r,0,Infinity}]==3 x^2/28];
 require[Integrate[p/.x->0,{r,0,Infinity}]==3 z^2/70];
 require[Integrate[D[p,x]/.x->0,{r,0,Infinity}]==z^2/40];
 require[Limit[Exp[h s t/a],a->Infinity]==1];
 require[Limit[1/a^4,a->Infinity]==0];
 require[Limit[(a^(-1)+a^(-4)),a->Infinity]==0];
 m={{Exp[-I t a],Exp[-I t b]},{Exp[-I t c],Exp[-I t d]}}/2;
 require[FullSimplify[4 Det[m]Conjugate[Det[m]]==Sin[t (a-b-c+d)/2]^2,
                       Element[{a,b,c,d,t},Reals]]];
 require[FullSimplify[Sin[x/2]^2>0,0<x<2]];
 require[Expand[D[Det[{{1+t a,t b},{t c,t d}}],t]/.t->0]==d];
 require[Expand[(a+b)-(a+c)-(d+b)+(d+c)]===0]];
(* A finer sector test, the normalized affine response and two
   independent projections, one on each factor of the product. *)
Module[{u,x,a,b,c,d,h,e,k,y,t,v,m,p,r,z,w,j,f,g},
 f=u^(13/4);
 require[FullSimplify[D[f,{u,3}]==585 u^(1/4)/64,u>0]];
 require[FullSimplify[Limit[D[(x u/(1-u+x u))^(13/4)/(1-u+x u)^3,
       {u,3}]/u^(1/4),u->0,Direction->"FromAbove",Assumptions->x>0]==
        585 x^(13/4)/64,x>0]];
 require[Limit[u/Sqrt[u],u->0,Direction->"FromAbove"]==0];
 require[FullSimplify[Exp[-x/2](1+x/2)<=1,x>=0]];
 w=(z-1)^6(2-z)^6;
 require[Integrate[(a+b z)(c+e z)w,{z,1,2}]/Integrate[w,{z,1,2}]==
     (30a c+45(a e+b c)+68b e)/30//Simplify];
 require[FullSimplify[Limit[Sin[h x/b] b/h,h->0]==x,b>0]];
 m=DiagonalMatrix[{a,b}];p=DiagonalMatrix[{1,0}];
 require[m.p-p.m==ConstantArray[0,{2,2}]];
 require[(IdentityMatrix[2]-p).m.p==ConstantArray[0,{2,2}]];
 g={{a,b},{c,d}};v={{x,y},{t,z}};
 k=KroneckerProduct[g,IdentityMatrix[2]]+KroneckerProduct[IdentityMatrix[2],v];
 require[k[[4,1]]===0];
 require[Expand[{1,-1}.g.{1,1}-(a+b-c-d)]===0];
 require[Expand[{1,-1,-1,1}.DiagonalMatrix[{a,b,c,d}].{1,1,1,1}-(a-b-c+d)]===0]];
(* Review: one spatial derivative is lost for each scale derivative.
   Differentiate the radial pullback explicitly through two spatial
   derivatives, and cancel the initial dilation in the pulse frame. *)
Module[{t,u,s,h,p,r,x,a,y,z,q,v,f,b,g,c,d},
 d=1+(Exp[2s]-1)u;f=g[Exp[2s]u/d]/d^3;
 Do[require[FullSimplify[(D[D[f,{u,j}],s]/.s->0)-
      D[2u(1-u)g'[u]-6u g[u],{u,j}]]===0],{j,0,2}];
 require[FullSimplify[Exp[2b(t+h s/a)]Exp[-2b t]-Exp[2b h s/a]]===0];
 require[Expand[(x-y)^2+(z-v)^2-(x^2+y^2+z^2+v^2-2(x y+z v))]===0];
 require[Expand[D[(x-s y)^2+(z-s v)^2,s]/.s->0]==-2(x y+z v)//Simplify]];
(* 376--379. Lower branch, defect, uniform floor and integrated drift.
   h f_h(x) = g(h x) with g(-z)=-2+1/z, z>1. *)
Module[{n,h,x,y,k,r,u,c,a,z,p,b,d,m,s,t,j},
 require[Limit[-2 a n+c,n->Infinity,Assumptions->a>0]==-Infinity];
 p=-2-1/x;
 require[(p/.x->-1)==-1&&(D[p,x]/.x->-1)==1];
 require[FullSimplify[p> -2&&p>x&&0<D[p,x]<1,x< -1]];
 require[Limit[p,x->-Infinity]==-2];
 require[Together[(p/.x->-z)+z-(z-1)^2/z]===0];
 require[Expand[4z^3-27(z-1)^2-(z-3)^2(4z-3)]===0];
 require[FullSimplify[(z-1)^2/z<=4z^2/27,z>=1]];
 require[Together[(p/.x->-3)+3-4*9/27]===0];
 require[FullSimplify[Limit[h x/h,h->0]==x]];
 require[FullSimplify[(p/.x->-z)+z>0,z>1]];
 require[FullSimplify[(2a(-4/h)-2a c/h)==-(2a/h)(4+c),a>0&&h>0]];
 c=Integrate[(2r+r^3)/(1+r^2)^64,{r,0,Infinity}];
 require[c==125/7812];
 require[Sum[2^(-64n),{n,0,Infinity}]==1/(1-2^-64)];
 m={{x,y},{y,z}};b={{u,t},{t,k}};
 require[Transpose[m.b+b.m]==m.b+b.m];
 require[FullSimplify[0<=1-Exp[-x]<=1,x>=0]]];
(* 380--383. Endpoint, strictly translating conjugation, edge,
   invariant remainder and nonzero commutator slope. *)
Module[{s,t,u,w,c,d,x,y,z,v,k,r,l,p,f,m,b,h,j,a,n,g},
 d=1+(Exp[2s]-1)u;
 require[FullSimplify[(w[Exp[2s]u/d]/d^3/.u->1)==Exp[-6s]w[1]]];
 require[FullSimplify[Log[Abs[Exp[6s]x]]/6-Log[Abs[x]]/6==s,
    Element[{x,s},Reals]&&x!=0]];
 require[FullSimplify[Exp[I k (t+s)] Exp[-I k t]-Exp[I k s]==0]];
 require[FullSimplify[Exp[-I s x/h]Exp[I k s]==Exp[-I s(x-h k)/h],h>0]];
 require[FullSimplify[u+2(1-u)/4<1,0<=u<1]];
 require[FullSimplify[(x+c==x)==False,Element[c,Reals]&&c!=0]];
 require[FullSimplify[Abs[Exp[I k x]]==1,Element[{k,x},Reals]]];
 m=DiagonalMatrix[{x,x,y}];b={{a,c,0},{d,z,0},{0,0,v}};
 require[m.b-b.m==ConstantArray[0,{3,3}]];
 require[Expand[m.b.b-b.b.m]==ConstantArray[0,{3,3}]];
 f[t_]:=(-2-1/(h t))/h;
 require[Limit[2a(f[x-h k]+f[y-h k])+z,k->Infinity,Assumptions->h>0]==z-8a/h//Simplify];
 require[FullSimplify[D[f[x],x]==1/(h^2 x^2),h>0&&x< -1/h]];
 require[FullSimplify[Limit[(f[x-h k]-f[x])/k,k->0]==-1/(h x^2),h>0&&x< -1/h]];
 require[Expand[(x-h k-x)+h k]===0];
 require[FullSimplify[-2a h/(h x)^2<0,x< -1/h&&h>0&&a>0]];
 require[Expand[z v-v z]===0]];
(* 384--385. Ordered propagator, edge limit and expectation recovery. *)
Module[{x,y,z,h,a,n,s,t,p,q,c,k,e,f,j},
 require[Sum[x^n/n!,{n,0,Infinity}]==Exp[x]];
 require[FullSimplify[Exp[-I t x/h]Exp[I t x/h]==1,h>0]];
 require[FullSimplify[Limit[Exp[-I s 2a(-4-1/(x-k)-1/(y-k))/h^2],
           k->Infinity]==Exp[I s 8a/h^2],h>0]];
 require[FullSimplify[Limit[8a h ((h x+y)^2+(h z+p)^2)/27,h->0]==0]];
 require[Expand[2(x^2+y^2)-(x+y)^2-(x-y)^2]===0]];
(* 386--388. Smooth non-compact field and compact momentum.  The
   radius r=R x scales the spatial energy and the kinetic bound
   independently, leaving the integrated signed momentum linear. *)
Module[{x,r,f,v,c,p,a,b,y,z,t,h,k,s,R,u,j,g,q,w,m},
 f=(1+x^2)^(-3); c=Together[1+x D[f,x]];
 require[FullSimplify[c==1-6x^2/(1+x^2)^4]];
 require[FullSimplify[c>=47/128,Element[x,Reals]]];
 require[FullSimplify[(c/.x->1/Sqrt[3])==47/128]];
 require[FullSimplify[f/2>=32/125,0<=x<=1/2]];
 require[Integrate[x D[f,x]^2/4,{x,0,Infinity}]==3/28];
 require[Integrate[x/4,{x,0,1/2}]==1/32];
 require[Integrate[x,{x,0,1/4}]==1/32];
 require[3/28+1/32==31/224&&32/125-31/224==3293/28000];
 require[FullSimplify[1-Exp[z]<=-z,z>=0]];
 require[FullSimplify[31/224-z>=0,0<=z<=31/224]];
 require[FullSimplify[D[Exp[t],t]>0,Element[t,Reals]]&&Exp[0]==1];
 require[FullSimplify[Integrate[Exp[t],{t,0,31/224-z}]==Exp[31/224-z]-1]];
 require[FullSimplify[Exp[-z] y>=0,Element[z,Reals]&&y>=0]];
 require[FullSimplify[(Exp[-z](1+y)-Exp[-31/224])-
      (Exp[-31/224](Exp[31/224-z]-1)+Exp[-z] y)==0]];
 require[FullSimplify[1/(1+u/((1-u)R^2))^3/(1-u)^3==
       R^6/(R^2(1-u)+u)^3,0<=u<1&&R>0]];
 require[FullSimplify[(R x)(a^2/R)R==a^2 R x,R>0]];
 require[FullSimplify[(R x)(a^2/R)^2 R/(4a^4)==x/4,a>0&&R>0]];
 require[FullSimplify[R*(R x)(D[f,x]/R)^2==x D[f,x]^2,R>0]];
 k=2a-2h a^2 R (47/128)(3293/28000)/32;
 require[Limit[k,R->Infinity,Assumptions->a>0&&h>0]==-Infinity]];
(* 389--391. Relative dispersion, tensor test, and finite-time
   pulse. A nonlinear function of the sum need not have zero minor. *)
Module[{z,x,y,t,u,p,q,h,a,b,c,d,e,f,g,k,s,r,m,v,j,n,l},
 require[FullSimplify[(-2+1/z)+z==(z-1)^2/z,z>1]];
 require[FullSimplify[Exp[-I t x] Exp[I t x]-1==0]];
 require[(-2+1/2)-2(-1)+0==1/2];
 p={{a,b},{c,d}}; q={{u,x},{y,z}};
 m=KroneckerProduct[p,IdentityMatrix[2]]+KroneckerProduct[IdentityMatrix[2],q];
 require[m[[4,1]]===0];
 require[Expand[D[Det[{{1+t a,t b},{t c,t d}}],t]/.t->0]==d];
 require[Expand[Det[{{a c,a d},{b c,b d}}]]===0];
 require[Limit[Exp[-I s x/a],a->Infinity]==1];
 require[Limit[Exp[x s h/a],a->Infinity]==1];
 require[Limit[1/a+1/a^4,a->Infinity]==0];
 m={{Exp[-I s a],Exp[-I s b]},{Exp[-I s c],Exp[-I s d]}}/2;
 require[FullSimplify[4 Det[m] Conjugate[Det[m]]==Sin[s(a-b-c+d)/2]^2,
              Element[{a,b,c,d,s},Reals]]]];
(* Additional checks for the trial family, tensor response, free
   comparison and loss of a common h-independent lower bound. *)
Module[{x,y,s,h,k,b,t,a,r,z,u,p,m,l,q,j,v,d,e,w,c},
 require[FullSimplify[Limit[x-2h k,k->Infinity,Assumptions->h>0]==-Infinity]];
 require[FullSimplify[Limit[(x-h k)+(y-h k),k->-Infinity,Assumptions->h>0]==Infinity]];
 require[FullSimplify[Limit[Exp[I s(-2+1/k)]-Exp[-2I s],k->Infinity]==0]];
 require[FullSimplify[(-2+1/z)+z<=4z^2/27,z>=1]];
 require[FullSimplify[Limit[1/(y-h k)-1/(x-h k),k->Infinity]==0,h>0]];
 require[FullSimplify[Limit[h (x+1/h),h->0]==1]];
 require[Expand[(a+b)-(a+d)-(c+b)+(c+d)]===0];
 require[FullSimplify[(1+x^2)^3<=125/64,0<=x<=1/2]];
 require[FullSimplify[Exp[-31/224]>0]];
 require[FullSimplify[Limit[-(2a/h)(4+125/(7812(1-2^-64))),h->0,
    Direction->"FromAbove",Assumptions->a>0]==-Infinity]]];
(* Independent review tests. Expectation versus action, the
   Lipschitz bound at a crossing, and the plotted witness. *)
Module[{x,y,p,v,q,w,z,t,k,a,b,m,r,s,g},
 p=DiagonalMatrix[{x,y}];v={1,0};q={{0,1},{1,0}};
 m=p.q-q.p;
 require[v.m.v===0];
 require[FullSimplify[m.v=={0,y-x}]];
 require[FullSimplify[(m.v).(m.v)>0,Element[{x,y},Reals]&&x!=y]];
 require[FullSimplify[0<y-(-2+1/z)<=y+z,y>=-1&&z>1]];
 w=(Exp[I x]-Exp[I y])/4;
 require[FullSimplify[4 w Conjugate[w]==Sin[(x-y)/2]^2,
     Element[{x,y},Reals]]];
 require[Expand[4 (a-b)^2+4(a+b)^2-8(a^2+b^2)]===0];
 require[FullSimplify[Exp[-I k x]Exp[I k x]-1==0]]];

(* Separate channels act with a tensor identity on opposite sides. *)
Module[{u,v,a,b,c,d,x,y,z,t,p=IdentityMatrix[2]},
 u=KroneckerProduct[{{a,b},{c,d}},p];
 v=KroneckerProduct[p,{{x,y},{z,t}}];
 require[Expand[u.v-v.u]===ConstantArray[0,{4,4}]]];
(* Check 381. Both adjacent windows miss the endpoint; d_0
   bounds each width, including when there is only one term. *)
Module[{u,d},
 require[FullSimplify[u+2d<=u+4d<=(1+u)/2<1,
      0<=u<1&&0<d<=(1-u)/8]];
 require[FullSimplify[u+2(1-u)/4==(1+u)/2&& (1+u)/2<1,0<=u<1]]];
(* 392--395. Binding on the full space. The localization kernel is
   compactly supported in [-1/8,1/8] with two zero endpoint jets. *)
Module[{x,s,h,a,b,c,d,v,u,m,r,q,t,j,f,w,z,p,k,i,n,l,y},
 require[FullSimplify[Log[Abs[Exp[-6s]x]]/6==Log[Abs[x]]/6-s,
          Element[{s,x},Reals]&&x!=0]];
 require[FullSimplify[0<x-s<1,1/4<=x<=3/4&&-1/8<=s<=1/8]];
 require[FullSimplify[Exp[6(Log[1+1/h]/6)]==1+1/h,h>0]];
 k=(1-64s^2)^4;
 Do[require[(D[k,{s,j}]/.s->1/8)==0&&(D[k,{s,j}]/.s->-1/8)==0],{j,0,3}];
 require[Integrate[k,{s,-1/8,1/8}]>0];
 require[Integrate[D[k,{s,2}],{s,-1/8,1/8}]==0];
 v={1,0,0,1}/Sqrt[2];
 require[v.v==1];
 p=Outer[Times,v,v];
 require[p.p==p&&Tr[p]==1];
 require[Partition[v,2].Transpose[Partition[v,2]]==IdentityMatrix[2]/2];
 require[Tr[MatrixPower[IdentityMatrix[2]/2,2]]==1/2];
 require[Det[Partition[v,2]]==1/2];
 q={{m,b-I c},{b+I c,d}};u={1,0};r=q.u;
 w=Outer[Times,r,ComplexExpand[Conjugate[r]]]/m;
 require[FullSimplify[(q-w).u=={0,0},m>0]];
 require[FullSimplify[w.w==Tr[w]w,m>0]];
 require[FullSimplify[Tr[w]==(m^2+b^2+c^2)/m,m>0]];
 require[FullSimplify[q-w==DiagonalMatrix[{0,d-(b^2+c^2)/m}],m>0]];
 f=m(x^2+y^2)+2x a+2y b+d;
 require[Together[f-((m x+a)^2+(m y+b)^2)/m-d+(a^2+b^2)/m]===0]];
(* 396--399. Rest edge, minimality, endpoint commutator and phase. *)
Module[{x,y,z,a,b,c,m,u,q,r,w,v,s,h,t,k,p,d,j,l,n,e},
 require[FullSimplify[(x-y z)/(1-z)-x==z(x-y)/(1-z),0<=z<1]];
 require[Limit[(x-y z)/(1-z),z->0]==x];
 q={{m,b},{b,d}};u={1,0};r=q.u;w=Outer[Times,r,r]/m;
 require[FullSimplify[q-w==DiagonalMatrix[{0,(m d-b^2)/m}],m>0]];
 require[FullSimplify[(m d-b^2)/m>=0,m>0&&m d>=b^2]];
 v={{a,c},{x,y}};
 require[FullSimplify[u.((q-w).v-v.(q-w)).u==0,m>0]];
 require[Expand[u.(q.v-v.q).u-b(x-c)]===0];
 require[FullSimplify[D[Exp[-I (t-s)e/h],t] I h==e Exp[-I (t-s)e/h],h>0]];
 require[FullSimplify[Exp[-I (t-s)e/h] Exp[-I (s-k)e/h]==Exp[-I (t-k)e/h],h>0]];
 require[FullSimplify[Exp[-I (t-s)e/h] Exp[I (t-s)e/h]==1,h>0]];
 require[Sum[z^j/j!,{j,0,Infinity}]==Exp[z]];
 require[FullSimplify[Limit[-(2a(4+c)+a)/h,h->0,Direction->"FromAbove",
         Assumptions->a>0&&c>0]==-Infinity]]];
(* 400--402. The classical error, the large-a response and the
   bound on the cost of any permanently occupied ground ray. *)
Module[{x,y,z,a,h,b,c,p,q,t,k,u,v,w,f,j,d,l,r,n},
 require[FullSimplify[0<=(-2+1/z)+z<=4 z^2/27,z>=1]];
 require[FullSimplify[(h (h x)^2)^2/(a/h)==h^7 x^4/a,h>0&&a>0]];
 require[Limit[h^7,h->0]==0];
 require[Limit[1+1/h,h->0,Direction->"FromAbove"]==Infinity];
 require[Limit[1/a+1/a^4,a->Infinity]==0];
 require[FullSimplify[Limit[(a x+c)^2/(a(a y+b)),a->Infinity]==x^2/y,y>0]];
 require[FullSimplify[2(1-Exp[-x])>0,x>0]];
 require[FullSimplify[Limit[(x+a y)/a,a->Infinity]==y]];
 require[Expand[(a-b)-(c+b)-(a-c-2b)]===0];
 q=DiagonalMatrix[{x,y}];v={1,1}/Sqrt[2];w=q.v;
 r=Outer[Times,w,w]/(v.w);
 require[FullSimplify[(q-r).v=={0,0},x>0&&y>0]];
 require[FullSimplify[Tr[r]==(x^2+y^2)/(x+y),x>0&&y>0]];
 require[FullSimplify[Tr[r]>0,x>0&&y>0]];
 require[FullSimplify[Limit[Exp[h t/a],a->Infinity]==1]]];
(* 403--404. Single-channel free action and the corner determinant. *)
Module[{p,q,u,v,w,d,x,y,z,a,b,c,m,t,k,n,h,s},
 p={{x,y},{z,d}};q={{a,b},{c,h}};
 w=KroneckerProduct[p,IdentityMatrix[2]]+KroneckerProduct[IdentityMatrix[2],q];
 require[w[[1,4]]===0];
 u=DiagonalMatrix[{1,0,0,0}];v=DiagonalMatrix[{0,0,0,1}];
 require[u.w.v==ConstantArray[0,{4,4}]];
 require[Expand[D[Det[{{1+t a,t b},{t c,t d}}],t]/.t->0]==d];
 m={{Exp[-I s a],Exp[-I s b]},{Exp[-I s c],Exp[-I s d]}}/2;
 require[FullSimplify[4 Det[m] Conjugate[Det[m]]==Sin[s(a-b-c+d)/2]^2,
              Element[{a,b,c,d,s},Reals]]];
 require[FullSimplify[Sin[x/2]^2>0,0<x<2]]];
(* 405--407. A small binding control, its scalar secular equation,
   a two-level example, and the resolvent of the common-ray model. *)
Module[{x,y,z,a,b,c,d,e,m,t,f,p,v,u,r,s,w,k,n,h,j,q,l},
 require[FullSimplify[2d/(x+d)>=1&&2d/(x+2d)<=1,0<=x<=d&&d>0]];
 require[FullSimplify[D[1/(x-s),s]>0,x>=0&&s<0]];
 require[FullSimplify[2h^2/h==2h,h>0]];
 m=DiagonalMatrix[{0,e}];p={{1,1},{1,1}}/2;
 q=m-2e p;
 require[Expand[Det[x IdentityMatrix[2]-q]-(x^2+e x-e^2)]===0];
 require[FullSimplify[(x^2+e x-e^2/.x->-e(1+Sqrt[5])/2)==0]];
 require[FullSimplify[q.{(1+Sqrt[5])/2,1}==
            -e(1+Sqrt[5])/2*{(1+Sqrt[5])/2,1}]];
 require[FullSimplify[1<(1+Sqrt[5])/2<2]];
 require[FullSimplify[2e(1/(2e)+1/(3e)) / 2==5/6,e>0]];
 require[FullSimplify[2e(1/e+1/(2e))/2==3/2,e>0]];
 m=DiagonalMatrix[{a,b}];u={1,1};r=m.u;v=u.r;
 q=m-Outer[Times,r,r]/v;
 w=Inverse[m+x IdentityMatrix[2]];
 require[FullSimplify[(q+x IdentityMatrix[2]).(w+
    w.Outer[Times,r,r].w/(v-r.w.r))==IdentityMatrix[2],a>0&&b>0&&x>0]];
 require[FullSimplify[v-r.w.r==x(2a b+(a+b)x)/((a+x)(b+x)),a>0&&b>0&&x>0]]];
(* Review. Test exact annihilation for both correlated windows
   and arbitrary channel mixing, including an extra bounded term
   preserving each endpoint range. *)
Module[{x,y,a,b,c,d,e,f,k,l,p,q,v,r,m,u,w,t,z,h,o,s,j},
 p=Array[pairA,{3,3}];q=Array[pairB,{3,3}];
 m=KroneckerProduct[p,IdentityMatrix[3]]+KroneckerProduct[IdentityMatrix[3],q]+
       DiagonalMatrix[Array[diagB,9]];
 v=(UnitVector[9,5]+UnitVector[9,9])/Sqrt[2];
 r=(m-e IdentityMatrix[9]).v;
 require[r[[1]]===0];
 u=DiagonalMatrix[UnitVector[9,1]];
 require[Outer[Times,r,Conjugate[r]].u==ConstantArray[0,{9,9}]];
 w=Outer[Times,v,v];
 require[Tr[w.w]==1&&Tr[w.DiagonalMatrix[v^2]]==1/2];
 require[FullSimplify[2h^2 x<=2h^2,0<=x<=1&&h>0]];
 require[FullSimplify[(1-x)^2+x^2>=1/2,0<=x<=1]];
 require[2*(3/8)==3/4&&1/8+2/8==3/8];
 require[FullSimplify[2d/(y+d)>1,d>0&&0<=y<=3d/4]];
 require[FullSimplify[1+1/h>x,x>1&&0<h<1/(x-1)]];
 require[FullSimplify[Limit[(a+b*x)/(1-x),x->0]==a]];
 require[Integrate[(1-64s^2)^4,{s,-1/8,1/8}]==32/315]];
(* 408--413. Independent analytic change of variables, fixed-r
   time derivative, canonical pairing and integrated constraint. *)
Module[{t,h,x,b,c,d,r,w,u,v,f,g,a,j,l,z,y,m,n,k,p,q,s,i,e},
 b=Exp[-h t]; c=Exp[x/2]; d=b+(1-b)c; r=u d^2;
 w=x-2 Log[d]; f=D[r,t]; g=D[w,t];
 require[Simplify[f-2h r(c/d-1)]==0];
 require[Simplify[g+2h(c/d-1)]==0];
 require[Simplify[r*c^2/d^2-u*c^2]===0];
 require[Simplify[r/.t->0]==u&&Simplify[w/.t->0]==x];
 j=D[r,u]+D[r,x]l/u;
 require[Simplify[j-d*(d+(1-b)c*l)]===0];
 (* l=u X1', z=u X2'. Chain rule at fixed Eulerian r. *)
 m=D[w,x]l/u; n=z/u;
 require[Simplify[j D[w,x]-m D[r,x]-b*d]===0];
 require[Simplify[-n D[r,x]+d*(1-b)c*z]===0];
 require[Simplify[j*g-m*f+2h(c/d-1)(j+r*m)]===0];
 require[Simplify[-n*f+2h(c/d-1)r*n]===0];
 require[Simplify[(j/.{t->Log[2],h->1,x->0,l->-3})==-1/2]];
 a={{b*d,0},{-d*(1-b)c*z,j}};
 require[Simplify[Inverse[Transpose[a]].Transpose[a]]==IdentityMatrix[2]];
 require[Simplify[{p,q}.a.{s,i}-(Transpose[a].{p,q}).{s,i}]==0];
 require[Expand[2e(1-y)+2h k+2h(c-1)k-2e(1-y+h c k/e)]===0];
 y=1+l^2 u+u^2; e=u(1+k^2 u);
 require[Expand[1-(y/.u->v)+Integrate[D[y,u]+e y,{u,0,v}]-
                        Integrate[e y,{u,0,v}]]===0];
 e=.;
 require[FullSimplify[e*(p^2+q^2+m1^2+n1^2)==0\[Equivalent]
       (p==0&&q==0&&m1==0&&n1==0),e>0&&Element[{p,q,m1,n1},Reals]]]];
(* 414--416. Linear energy, two independent packets and radial
   Fourier coordinates. Test inverse scaling and both signs. *)
Module[{x,w,p,r,q,a,b,u,s,k,v,c,d,e,t,m,n},
 require[Simplify[SeriesCoefficient[2a (1-Exp[-s^2 q]),{s,0,2}]==2a q]];
 require[Simplify[SeriesCoefficient[2s p(1-Exp[s x/2-s^2 q]),{s,0,2}]==-p x]];
 require[Simplify[(a^2 p^2/a^3+a*(x/a)^2)==(p^2+x^2)/a]];
 require[Simplify[Exp[-Log[2]]==1/2]];
 require[FullSimplify[2(1-Exp[-x-w])-2(1-Exp[-x])-2(1-Exp[-w])==
                    -2(1-Exp[-x])(1-Exp[-w])]];
 require[2(1-1/4)-2==-1/2];
 require[Integrate[2 Exp[-s],{s,0,Log[2]}]==1];
 require[FullSimplify[k Abs[(k x+I p)/Sqrt[2k]]^2==(k^2 x^2+p^2)/2,
              Element[{x,p},Reals]&&k>0]];
 require[FullSimplify[2 Im[(k x-I p)(k w+I q)/(2k)]==x q-p w,
              Element[{x,p,w,q},Reals]&&k>0]];
 Do[require[Simplify[Integrate[r^(m-1),{r,0,v}]==v^m/m]],{m,{2,4}}]];
(* 417--420. Exact Fock identities, Weyl variance, vacuum,
   soft radial packets, propagator and exponential bounds. *)
Module[{a,x,y,m,z,h,p,f,s,t,q,d,u,v,w,b,j,k,c,n},
 a=Table[If[j==k-1,Sqrt[k-1],0],{j,6},{k,6}];
 require[Transpose[a].a==DiagonalMatrix[Range[0,5]]];
 require[a.UnitVector[6,1]==ConstantArray[0,6]];
 b=IdentityMatrix[6]+UpperTriangularize[ConstantArray[1,{6,6}],1];
 q=Transpose[a].Transpose[b].b.a;
 require[NullSpace[q]=={UnitVector[6,1]}&&PositiveSemidefiniteMatrixQ[q]];
 require[FullSimplify[Sum[Exp[-x]x^n/n!,{n,0,Infinity}]==1,x>=0]];
 require[FullSimplify[D[x-2(1-Exp[-x/2]),x]>=0,x>=0]]; require[2(1-Exp[0])==0];
 require[Simplify[D[Exp[x],x]>0,Element[x,Reals]]]; require[Simplify[Exp[m]Exp[-m]]==1];
 require[FullSimplify[Exp[I(t-s)]Exp[I(s-v)]==Exp[I(t-v)]]];
 require[Exp[I(t-s)*0]==1];
 Do[require[FullSimplify[0<Integrate[k^j,{k,v/2,v}]/
           Integrate[k^(j-1),{k,v/2,v}]<v,v>0]],{j,{2,4}}]];
(* 421--425. Exponential telescoping, coherent vector residual,
   displacement, finite probes, coupling and quantization ambiguity. *)
Module[{t,x,y,h,m,q,a,b,c,d,z,k,r,s,n,p,f,g,u,v,w,e},
 require[FullSimplify[(x-y)Integrate[Exp[(1-t)x+t y],{t,0,1}]==Exp[x]-Exp[y],
       x!=y&&Element[{x,y},Reals]]];
 require[FullSimplify[Sum[n m^n/n!,{n,0,Infinity}]==m Exp[m],m>=0]];
 require[Expand[(x+I h y)(x-I h y)-x^2-h^2 y^2]===0];
 require[Simplify[(Exp[m]Sqrt[h](1+m)(1+k))^2/.h->p Exp[-2m]/(n^2(1+m)^2(1+k)^2)]==p/n^2];
 require[FullSimplify[Limit[Exp[1/n]-1,n->Infinity]==0]];
 require[Expand[(a+b+c)x-(a+b)x-c y]==Expand[c(x-y)]];
 require[FullSimplify[Exp[-h x/2]>0,h>0&&x>=0]];
 require[Factor[Det[Table[v^(j-1),{v,{x,y,z}},{j,3}]]-
                 (y-x)(z-x)(z-y)]===0];
 require[FullSimplify[Limit[(1+h)q,h->0]==q]];
 require[FullSimplify[2(1-Exp[-x])/(2x)>2(1-Exp[-2x])/(4x),x>0]];
 require[FullSimplify[Log[4/3]>1/4]];
 require[FullSimplify[(Exp[x/2]-1)p>0,x>0&&p>0]]];

(* Extra probes for the scale, free vacuum and off-diagonal
   response. Phase velocities at t=0 and chart fold are exact. *)
Module[{x,u,y,m,t,n,h,r,w,j,b,k,s,a,z,c,v,d,f,g},
 require[FullSimplify[Limit[(2(1-Exp[-x/2]))/x,x->0]==1]];
 require[Simplify[Sum[(n+1)x^n/n!,{n,0,Infinity}]==(1+x)Exp[x]]];
 require[FullSimplify[Exp[-x/2]Exp[-y/2]==Exp[-(x+y)/2]]];
 require[FullSimplify[2(1-Exp[-2Log[2]])-4(1-Exp[-Log[2]])==-1/2]];
 require[Simplify[Limit[(1+t)q0,t->0]==q0]];
 require[FullSimplify[Limit[(x+t y)/(1+t),t->Infinity]==y]];
 require[FullSimplify[Exp[Log[x/y]]y==x,x>0&&y>0]];
 require[FullSimplify[Log[4/3]-2/16>0]];
 b=Exp[-h t];c=Exp[x/2]; d=b+(1-b)c;
 require[Simplify[D[d^2,t]/.t->0]==2h(c-1)];
 require[Simplify[D[x-2 Log[d],x]/.x->0]==b];
 require[FullSimplify[Exp[-h t]>0,Element[{h,t},Reals]]]];
(* 426. A bounded diagnostic difference h times the vacuum
   projection and a sequence of soft trials. *)
Module[{k,t,h,m,n,p,v,w,q},
 p=DiagonalMatrix[{1,0,0}];m=DiagonalMatrix[{0,k,2k}];
 require[p.p==p&&p.m==0p];
 require[FullSimplify[Det[m+h p]>0,h>0&&k>0]];
 require[UnitVector[3,2].(m+h p).UnitVector[3,2]==k];
 require[Limit[k/.k->1/n,n->Infinity]==0];
 require[Limit[Norm[h p,"Frobenius"],h->0]==0]];
(* 427--432. Freeze the Hessian, preserve the observable labels,
   check the sign of the Weyl phase and the ground characteristic. *)
Module[{a,k,x,y,p,q,m,t,u,w,r,s,v,h,f,b,c,j,l,d,g,n,z},
 s=DiagonalMatrix[{a,1/a}];j={{0,1},{-1,0}};
 require[Simplify[Transpose[s].j.s]==j];
 require[Simplify[(Inverse[s].{p,q}).(s.{x,y})]==p*x+q*y];
 require[Simplify[(s.{k x,y}).(s.{k x,y})/(2a)==(a k^2 x^2+y^2/a^3)/2]];
 require[Simplify[s.{{0,k/a^3},{-k*a,0}}.Inverse[s]==(k/a)j]];
 require[FullSimplify[Exp[-I h x]Exp[-I h y]==Exp[-I h(x+y)]]];
 require[FullSimplify[Integrate[Exp[I(k+m)t],{t,0,2Pi}]==0,
           Element[{k,m},Integers]&&k>0&&m>=0]];
 require[FullSimplify[Limit[2/((k+m)t),t->Infinity]==0,k>0&&m>=0]];
 require[Tr[j]==0&&j.j==-IdentityMatrix[2]];
 require[Expand[({y,-x}.j.{x,y})-x^2-y^2]==0];
 require[Expand[({-y,x}.j.{x,y})+x^2+y^2]==0];
 s=.; g=Exp[-h (x^2+y^2)t^2/2];
 require[Simplify[D[g,t]+h (x^2+y^2)t g]===0&& (g/.t->0)==1];
 require[Simplify[-I(I h u s)-I(I h u s)==2h u s]];
 require[FullSimplify[Limit[Exp[-h (s+1/n)/2],n->Infinity]==Exp[-h s/2]]];
 require[FullSimplify[Limit[Exp[-h/(2a^2)+I x/n],n->Infinity]==Exp[-h/(2a^2)]]];
 require[Simplify[D[Exp[x],x]>0,Element[x,Reals]]];
 require[FullSimplify[D[-h/(2a^2),a]>0,a>0&&h>0]];
 require[Simplify[Exp[-h/(2a^2)]/.a->2]==Exp[-h/8]];
 require[Simplify[Exp[-h a^2/2]/.a->2]==Exp[-2h]];
 require[Simplify[Exp[-h a^2/2] Exp[-h/(2a^2)]==
   Exp[-h(a^2+a^(-2))/2]]]];
(* 433--436. Exact shear evolution. Differentiate the fundamental
   matrix, including the moving scale. Use the dual plane for tests. *)
Module[{s,t,k,b,c,l,e,g,r,u,x,v,h,j,p,q,f,y,a,d,w,z},
 a[t_]:=-1/(h t);l[t_]:=-1/t;
 b[t_]:={{1,l[t]/k},{0,1}}; c[t_]:=DiagonalMatrix[{a[t],1/a[t]}];
 r[x_]:={{Cos[x],Sin[x]},{-Sin[x],Cos[x]}};
 f[t_]:=Inverse[c[t]].Inverse[b[t]].r[k(t-s)].b[s].c[s];
 require[Simplify[D[l[t],t]==l[t]^2]];
 require[Simplify[D[a[t],t]==l[t]a[t]]];
 require[Simplify[D[f[t],t]-{{0,k/a[t]^2},{-k a[t]^2,0}}.f[t]]==ConstantArray[0,{2,2}]];
 require[Simplify[f[s]]==IdentityMatrix[2]];
 require[Simplify[Det[f[t]]]==1];
 require[Simplify[r[x].r[y]==r[x+y]]];
 require[Simplify[r[2Pi]]==IdentityMatrix[2]];
 g=Inverse[c[t]].Inverse[b[t]].b[s].c[s];
 require[Simplify[(f[t]-g)/.k->2Pi/(t-s)]==ConstantArray[0,{2,2}]];
 require[Simplify[g.{1,0}]=={t/s,0}];
 require[Simplify[Transpose[g].{0,1}]=={0,s/t}];
 require[Simplify[g[[1,2]]==(l[s]-l[t])/(k a[t]a[s])]];
 require[FullSimplify[s/t>1,s<t<0]];
 require[FullSimplify[Limit[Exp[-h (s/t)^2 (q+x)/2],x->0]==Exp[-h (s/t)^2 q/2]]];
 require[FullSimplify[-h q/2 > -h u^2 q/2,h>0&&q>0&&u>1]]];
(* 437--439. The same nonlinear energy in each set of coordinates.
   Weighted Weyl translation and exponential summations. *)
Module[{a,x,v,f,r,p,c,w,k,h,t,q,z,j,m,s,g,n,l,y},
 require[FullSimplify[Exp[Log[x/y]] y==x,x>0&&y>0]];
 require[2(1-Exp[-Log[2]])==1&&2(1-Exp[-2Log[2]])==3/2];
 require[FullSimplify[Log[4/3]>2/16]];
 require[FullSimplify[k Abs[x+I y+I h(a+I p)]^2-k Abs[x+I y]^2==
     k(2h(a y-x p)+h^2(a^2+p^2)),Element[{a,p,x,y,h,k},Reals]]];
 require[FullSimplify[Sum[m^j/j!,{j,0,Infinity}]==Exp[m]]];
 require[FullSimplify[Sum[j m^j/j!,{j,0,Infinity}]==m Exp[m]]];
 require[FullSimplify[Sum[j^2 m^j/j!,{j,0,Infinity}]==(m+m^2)Exp[m]]];
 require[FullSimplify[D[x-2(1-Exp[-x/2]),x]>=0,x>=0]];
 require[2(1-Exp[0])==0]];
(* 440--444. A literal factor permutation, not a fitted
   scalar. Distinguish unitary equivalence of operators from
   simultaneous equivalence with fixed observables. *)
Module[{a,x,y,v,u,r,t,d,f,p,q,c,b,w,g,j,k,e,m,z,h,n,s,l},
 r={{1,x},{x,1+x^2}}; t=r.r; s=DiagonalMatrix[{0,m}];
 d=s.s; a={{0,m},{0,0}}; f=Transpose[a].t.a; p=s.t.s; q=r.d.r;
 require[Det[r]==1&&Transpose[a].a==d];
 require[Expand[Det[y IdentityMatrix[2]-p]-Det[y IdentityMatrix[2]-q]]===0];
 require[Simplify[q.Inverse[r].{1,0}]=={0,0}];
 require[f.{1,0}=={0,0}&&p.{1,0}=={0,0}];
 require[q[[1,1]]==m^2*x^2];
 require[Simplify[{f,p,q}/.{x->1,m->1}]=={{{0,0},{0,2}},{{0,0},{0,5}},{{1,2},{2,4}}}];
 require[FullSimplify[Sqrt[x](Sqrt[x]-Sqrt[y])==x-Sqrt[x y],x>=0&&y>=0]];
 require[FullSimplify[x(Sqrt[x]-Sqrt[y])^2<=(x-y)^2,x>=0&&y>=0]];
 require[FullSimplify[Sum[(j-x)^2 Exp[-x] x^j/j!,{j,0,Infinity}]==x,x>0]];
 require[Simplify[Limit[Sqrt[h](1+x)^2 Exp[x],h->0]==0]];
 require[Simplify[(Exp[m](1+m)^2(1+p1)^2 Sqrt[h])^2/.
   h->z Exp[-2m]/(n^2(1+m)^4(1+p1)^4)]==z/n^2];
 require[Factor[Det[Table[u^(j-1),{u,{x,y,z}},{j,3}]]-
                   (y-x)(z-x)(z-y)]===0]];
(* 445--446. Matrix element with a spectator and uniqueness
   of a continuous form on the coherent core by differentiation. *)
Module[{x,y,r,m,t,z,w,b,f,c,d,s,n,k,g,u,v,j,a,h},
 require[FullSimplify[Sqrt[x(x+y)]>x,x>0&&y>0]];
 require[Sqrt[1(1+3)]-1==1];
 require[FullSimplify[Sqrt[x(x+y)]-x==x y/(Sqrt[x(x+y)]+x),x>0&&y>0]];
 g=Sum[c[j,k]z^j w^k/Sqrt[j! k!],{j,0,4},{k,0,4}];
 Do[require[Simplify[(D[g,{z,m},{w,n}]/.{z->0,w->0})==
             Sqrt[m! n!]c[m,n]]],{m,0,4},{n,0,4}];
 require[Simplify[Sum[(1+j)x^j/j!,{j,0,Infinity}]==(1+x)Exp[x]]]];

(* Correctly labeled spectator and graph checks. Check conjugate
   eigen-axes, the two oscillator scales and a common positive gap
   in the log ratios for the two pure stretch examples at t=0. *)
Module[{t,x,y,m,n,z,p,q,b,l,d,w,u,a,k,r,s,g,h},
 require[FullSimplify[Log[1/(2Log[2])]-Log[3/(8Log[2])]==Log[4/3]]];
 require[FullSimplify[2 (1-Exp[-Log[2]])-2(1-Exp[-2Log[2]])==-1/2]];
 require[FullSimplify[Exp[-Log[2]/4]==2^(-1/4)]];
 require[FullSimplify[(1/a^2+a^2-2)==(a-1/a)^2,a>0]];
 require[FullSimplify[Limit[Integrate[k^3,{k,x,x+1/n}],n->Infinity]==0]];
 require[FullSimplify[Abs[Exp[I(t+x)n]]==1,Element[{t,x,n},Reals]]];
 require[Limit[2/n,n->Infinity]==0];
 r={{1,x},{x,1+x^2}}; s=DiagonalMatrix[{0,m}];
 require[Simplify[(s.r).Transpose[s.r]==s.r.r.s]];
 require[Simplify[Transpose[s.r].(s.r)==r.s.s.r]];
 require[Simplify[Det[u IdentityMatrix[2]-r.s.s.r]-
                  Det[u IdentityMatrix[2]-s.r.r.s]]==0];
 require[FullSimplify[Limit[Exp[1/(16n)]-1,n->Infinity]==0]];
 require[FullSimplify[Integrate[2 h x Exp[-h x^2],{x,0,Infinity}]==1,h>0]]];
(* 442. Noncommuting three-by-three residual and both root bounds. *)
Module[{c,t,v,m,w,delta,res,a,b,x,y},
 c=Array[rc,{3,3}];t=Array[rt,{3,3}];v=Array[rv,3];
 delta=c.v-m v;
 res=c.t.c.v-m^2 w v;
 a=c.t.delta;b=m c.(t-w IdentityMatrix[3]).v;
 require[Expand[res-a-b-m w delta]=={0,0,0}];
 require[Expand[res-a-b]==Expand[m w delta]];
 require[FullSimplify[y(Sqrt[x]-Sqrt[y])^2<=(x-y)^2,x>=0&&y>=0]];
 require[FullSimplify[x(Sqrt[x]-Sqrt[y])^2<=(x-y)^2,x>=0&&y>=0]]];
(* 447--449. Independent conformal equations and both endpoints.
   Conformal times s,t<0 are independent of the clock labels in print.
   The individual triangular factors have poles. Check their product. *)
Module[{a,l,s,t,x,y,m,j,d,k,h,u,v,b,r,z,q},
 a[t_]:=-1/(h t); l[t_]:=-1/t;
 j={{0,1},{-1,0}}; d[t_]:=DiagonalMatrix[{a[t],1/a[t]}];
 b[t_]:={{1,l[t]/k},{0,1}}; r[u_]:={{Cos[u],Sin[u]},{-Sin[u],Cos[u]}};
 m[t_,s_]:=Inverse[d[t]].Inverse[b[t]].r[k(t-s)].b[s].d[s];
 require[Simplify[D[r[k(t-s)],t]-k j.r[k(t-s)]]==ConstantArray[0,{2,2}]];
 require[Simplify[D[m[t,s],t]-{{0,k/a[t]^2},{-k a[t]^2,0}}.m[t,s]]==ConstantArray[0,{2,2}]];
 require[Simplify[m[t,t]]==IdentityMatrix[2]];
 require[FullSimplify[Det[m[t,s]]==1]];
 require[FullSimplify[m[t,u].m[u,s]==m[t,s]]];
 z={{l[t],k},{-k,-l[t]}};
 require[Simplify[{x,y}.z.{x,y}==l[t](x^2-y^2)]];
 require[FullSimplify[Abs[l[t](x^2-y^2)]<=l[t](x^2+y^2),
   t<0&&Element[{x,y},Reals]]];
 require[Simplify[Map[Limit[#,k->0]&,m[t,s],{2}]]==IdentityMatrix[2]];
 (* 455--457. Treat the bounded sine and cosine as indeterminates. *)
 q=Inverse[d[t]].Inverse[b[t]].{{x,y},{-y,x}}.b[s].d[s];
 require[Simplify[Map[Limit[#,k->Infinity]&,q,{2}]]==
     Simplify[Inverse[d[t]].{{x,y},{-y,x}}.d[s]]];
 require[Simplify[((d[t].m[t,s].Inverse[d[s]])/.k->2Pi/(t-s))==
   {{1,(l[s]-l[t])(t-s)/(2Pi)},{0,1}}]];
 v=Transpose[Inverse[b[t]].b[s]].{1,0};
 require[FullSimplify[v.v-1==(l[s]-l[t])^2/k^2]];
 require[FullSimplify[Limit[(l[s]-l[t])^2/k^2,k->Infinity]==0]]];
(* 450--454. Use a symbolic symplectic matrix with independent
   parameters. Keep the transpose order in both dual tests. *)
Module[{r,g,m,o,a,b,c,d,e,f,u,v,x,y,z,w,p,t,s,q,l,n,h,j},
 j={{0,-1},{1,0}};
 r[x_]:=MatrixExp[-x j];
 g[x_,y_,z_]:={{x,y},{z,(1+y z)/x}};
 a=g[x,y,z];b=g[u,v,w];m=a.Inverse[b];
 o=Inverse[a];p=Inverse[b]; t=r[c].o;s=r[d].p;q=r[c-d];
 require[Simplify[Transpose[m].Transpose[o].o.m==Transpose[p].p]];
 require[Simplify[(a.j.o).m==m.(b.j.p)]];
 require[Simplify[(a.j.o).(a.j.o)==-IdentityMatrix[2]]];
 require[Simplify[Transpose[o].o.(a.j.o)==j]];
 require[Simplify[Inverse[t].t==IdentityMatrix[2]]];
 require[Simplify[t.j.Transpose[t]==j]];
 require[Simplify[t.m==q.s]];
 require[Simplify[r[c-d].r[d-e]==r[c-e]]];
 require[Simplify[Transpose[q].q==IdentityMatrix[2]]];
 require[Simplify[Transpose[q].Transpose[Inverse[t]]==
   Transpose[Inverse[s]].Transpose[m]]];
 require[Simplify[Inverse[t].Transpose[Inverse[t]]==a.Transpose[a]]];
 require[FullSimplify[Conjugate[Exp[-I(c-d)n]]Exp[-I(c-d)n]==1,
   Element[{c,d,n},Reals]]];
 require[Simplify[I h D[Exp[-I(c-d)n],c]==h n Exp[-I(c-d)n]]];
 require[FullSimplify[Limit[Exp[-h (u+1/n)/2],n->Infinity]==Exp[-h u/2]]]];
(* 455--459. Narrow-band ratios, smooth clock, connection sign. *)
Module[{a,g,s,h,t,x,y,k,j,c,p,f,u,m,w,z,b,r,q,n},
 a[t_]:=Exp[h t]; g[t_]:=a[t]+a[t]^(-1)+a[t]^(-3);
 s[t_]:=(a[t]-1+1-1/a[t]+(1-a[t]^(-3))/3)/h;
 require[Simplify[D[s[t],t]==g[t]]];
 require[Simplify[s[0]==0&&g[0]==3]];
 require[FullSimplify[a[t]g[t]-Exp[2h Abs[t]]>=1,Element[t,Reals]&&h>0]];
 require[FullSimplify[((h-h x)/(2Pi n/((1-1/x)/h)))^2==
    (x-1)^4/(4Pi^2 n^2 x^2),x>1&&h>0&&n>0]];
 require[Table[1/n^2,{n,1,5}]=={1,1/4,1/9,1/16,1/25}];
 require[FullSimplify[-b/x^2 < -b/y^2,0<x<y&&b>0]];
 j={{0,1},{-1,0}};c={{x,y},{z,(1+y z)/x}};p=Inverse[c];q={{u,w},{w,r}};
 m=g[t] k j-c.j.q.p;
 require[Simplify[m==j.(g[t]k IdentityMatrix[2]-Transpose[p].q.p)]];
 require[Simplify[m.c+c.j.q==g[t] k j.c]]];
(* 460--466. Admissible scalar logarithms, domains, vacuum,
   spectral edge, spectator amplitude and exact frame subtraction. *)
Module[{x,y,u,v,n,h,t,k,a,b,m,p,d,f,c,q,r,g,j,w,z},
 a=(2+1/(2 Log[2]))/3;b=(2+3/(8 Log[2]))/3;
 require[FullSimplify[0<b<a<1&&a-b==1/(24Log[2])]];
 require[FullSimplify[Log[a]-Log[b]>2/96]];
 require[FullSimplify[(g d+f-x)/(g d)>0,g>0&&d>0&&g d>x&&f>=0]];
 require[FullSimplify[D[Exp[I t x]-1,t]/.t->0]==I x];
 require[Simplify[(Exp[I t x]-1)/.x->0]==0];
 r={{1,x},{x,1+x^2}};u={{0,a},{0,b}};
 q=Transpose[u].Transpose[r].r.u;
 require[Det[r]==1&&q.{1,0}=={0,0}];
 require[Simplify[q==Transpose[r.u].(r.u)]];
 require[Simplify[Transpose[q]-q]==ConstantArray[0,{2,2}]];
 require[Simplify[I h D[Exp[I t] Exp[-I t(1+x/h)],t]==
   x Exp[I t] Exp[-I t(1+x/h)]]];
 require[FullSimplify[Integrate[k^2,{k,x/2,x}]/Integrate[k,{k,x/2,x}]==7x/9,x>0]];
 require[Limit[7g h x Exp[m]/9,x->0]==0];
 require[Expand[Det[{{1,1,1},{x,y,z},{x^2,y^2,z^2}}]-(x-y)(x-z)(z-y)]===0];
 require[Simplify[(r.r.{1,0})[[2]]==x(2+x^2)]];
 require[FullSimplify[g x y>0,g>0&&x>0&&y>0]];
 require[FullSimplify[Sum[j m^j/j!,{j,0,Infinity}]==m Exp[m]]];
 require[FullSimplify[Limit[Exp[1/(96n)]-1,n->Infinity]==0]];
 require[Simplify[(Sqrt[h] Exp[m](1+m)(1+p))^2/.
   h->Exp[-2m]/(n^2(1+m)^2(1+p)^2)]==1/n^2];
 require[Simplify[(g d+f-x)-(g d-x)==f]];
 require[Simplify[g d Exp[Log[(g d+f-x)/(g d)]]-g d+x==f]]];
(* 462. Exercise domain-independent unitary and composition identities
   on a time-dependent two-state problem with changing eigendirections.
   Differentiate a known product. No numerical time integrator is used. *)
Module[{p,v,r,t,s,z,y,b,c,q},
 p[t_]:={{Cos[t],Sin[t]},{-Sin[t],Cos[t]}};
 v[t_]:=p[t].DiagonalMatrix[{1,Exp[-I t^2]}];
 r[t_]:=DiagonalMatrix[{1,Exp[I t^2]}].Transpose[p[t]];
 b[t_]:=I D[v[t],t].r[t];
 q[t_,s_]:=v[t].r[s];
 require[FullSimplify[ConjugateTranspose[v[t]]==r[t],Element[t,Reals]]];
 require[FullSimplify[ConjugateTranspose[b[t]]==b[t],Element[t,Reals]]];
 require[Simplify[q[t,s].q[s,z]==q[t,z]]];
 require[Simplify[q[t,s].q[s,t]==IdentityMatrix[2]]];
 require[Simplify[I D[q[t,s],t]==b[t].q[t,s]]]];
(* 467--472. Weak equations in real coordinates, the radial
   derivative, a false stationary curve and its velocity defect. *)
Module[{x,y,k,a,h,t,u,w,g,f,b,v,p,z,d,i,q,r,e,c,s,m,n},
 d=k(x^2+y^2);b=x y+Sin[x]+t y;g=a d Exp[b];
 f={D[g,y],-D[g,x]}/2;
 require[Simplify[2Det[{f,{u,w}}]==(D[g,x]u+D[g,y]w)]];
 require[Simplify[D[Sin[n x]/n,x]/.x->0]==1];
 require[Limit[1/n,n->Infinity]==0];
 require[Simplify[D[4i x^2+2(1-Exp[-i x^2]),x]/.x->1]==4i(2+Exp[-i])];
 require[FullSimplify[4i(2+Exp[-i])>0,i>0]];
 require[Simplify[(D[-(e+t q)(y+t v)+c+t s,t]/.t->0)==-e v-q y+s]];
 require[Simplify[(D[(e+t q)(y+t v),t]/.t->0)==e v+q y]];
 require[Integrate[(1+r)^(-5),{r,0,Infinity}]==1/4];
 require[FullSimplify[({x,y,a,0}-{x,y,0,a}).({x,y,a,0}-{x,y,0,a})==2a^2]];
 require[Limit[1/n^2,n->Infinity]==0]];
(* 473--476. A two-coordinate pure barred derivative test of the
   product Hessian, treating z and its conjugate independently.
   Increments r,s vary conjugate coordinates only. *)
Module[{r,s,x,y,z,d,u,v,p,q,j,k,w,b,c,l,g,m,n,a,f,t,h},
 w={r,s};p={x,y};u={j,k};
 l=-Outer[Times,u,u]-(Outer[Times,p,u]+Outer[Times,u,p])/d;
 b=c+u.w+w.l.w/2; g=(d+p.w)Exp[b];
 require[Simplify[(D[g,{{r,s}}]/.{r->0,s->0})==Exp[c](p+d u)]];
 require[Simplify[(D[g,{{r,s},2}]/.{r->0,s->0})==ConstantArray[0,{2,2}]]];
 require[Simplify[a Exp[c](p+d((I {m,n}/(a Exp[c])-p)/d))==I {m,n}]];
 (* A real Taylor correction, including the conjugate monomial. *)
 f=(j+I k)(r-I s)+(j-I k)(r+I s)+((x+I y)(r-I s)^2+(x-I y)(r+I s)^2)/2;
 require[Simplify[(D[f,r]+I D[f,s])/.{r->0,s->0}]==2(j+I k)];
 require[Simplify[D[f,{r,2}]+2 I D[f,r,s]-D[f,{s,2}]==4(x+I y)]];
 require[Simplify[D[Exp[I t x],{t,2}]==-x^2 Exp[I t x]]];
 require[FullSimplify[Limit[h x+h^2 y,h->0]==0]]];
(* 477--480. Positive reparametrization, clock error, exact
   Weyl product and the absolute weight of a word. *)
Module[{a,b,c,d,e,f,g,h,k,m,n,x,y,r,s,t,z,u,v,w,l,j},
 require[Simplify[D[Exp[-I k s]z[s],s]+I k Exp[-I k s]z[s]==Exp[-I k s]z'[s]]];
 require[Simplify[(k x+d y)/(1/(g Exp[b]))==g Exp[b](k x+d y)]];
 require[FullSimplify[D[Exp[c t](x+t y),t]>=c Exp[c t](x+t y),y>0&&Element[{c,t,x},Reals]]];
 require[FullSimplify[Abs[Exp[I h x]]==1,Element[{h,x},Reals]]];
 require[Expand[(-y) v-x u]==-({x,y}.{u,v})];
 require[Simplify[Sum[1,{r,1,j},{s,r+1,j}]==j(j-1)/2]];
 require[Simplify[(x+y)^2-x^2-y^2==2x y]]];
(* 481--484. Direct summations and normalized coherent vector
   Taylor remainder. The tail is bounded by the third factorial moment. *)
Module[{w,t,x,y,j,m,n,a,b,d,p,k,u,v,h,c,s,r,z,f,l},
 require[Simplify[Sum[(j+1)j(j-1)(j-2)Exp[-x]x^j/j!,{j,3,Infinity}]==(x+4)x^3]];
 require[FullSimplify[j+1<=j(j-1)(j-2),j>=3&&Element[j,Integers]]];
 require[Simplify[Sum[j^3 m^j/j!,{j,0,Infinity}]==Exp[m](m+3m^2+m^3)]];
 require[Simplify[Sum[j(j-1)m^j/j!,{j,0,Infinity}]==m^2 Exp[m]]];
 require[Simplify[(D[Exp[b+t u+t^2 l/2],{t,2}]/.t->0)==Exp[b](l+u^2)]];
 require[Expand[d(l+u^2)+2p u/.l->-u^2-2p u/d]===0];
 require[Simplify[Sqrt[2]p u+d(l+u^2)/Sqrt[2]==(2p u+d(l+u^2))/Sqrt[2]]];
 (* Differentiate a displaced coherent state at the origin of the
    path increment. Check the sign of its parallel component. *)
 z=x+I y;w=a+I b;
 f=Exp[-(x^2+y^2+(x+t a)^2+(y+t b)^2)/(2h)+(x-I y)(z+t w)/h];
 require[Simplify[I h D[f,t]/.t->0]==-x b+y a];
 require[Simplify[(D[t w f/Sqrt[h],t]/.t->0)==w/Sqrt[h]]];
 require[Simplify[-(-c-x b+y a)-(x b-y a)==c]];
 require[FullSimplify[Integrate[(h x+h^(3/2)y)/h,{t,0,s}]==s(x+Sqrt[h]y),h>0]]];
(* 485--490. A weak high-frequency term and its derivatives.
   Sequential Weyl readings, residual and stationary countertest. *)
Module[{p,m,n,t,h,g,j,f,x,y,b,z,k,u,v,d,r,a,c,s},
 Do[require[Limit[(D[Sin[p x]/p^5,{x,j}]/.x->0),p->Infinity]==0],{j,0,3}];
 require[Limit[p^3/p^5,p->Infinity]==0];
 require[FullSimplify[1/(n Exp[m](1+m)(1+p))<=1/(n p),n>=1&&m>=0&&p>0]];
 require[FullSimplify[D[x-2(1-Exp[-x/2]),x]>=0,x>=0]];
 require[FullSimplify[2(1-Exp[-x/2])==0,x==0]];
 require[Expand[(x-a)y z+a(y-b)z+a b(z-c)-(x y z-a b c)]===0];
 require[Limit[2/n+3/n^2,n->Infinity]==0];
 require[Simplify[(k x+d u)/.u->-k x/d]==0];
 require[Simplify[(d(v+u^2)+2k x u)/.{u->-k x/d,v->k^2 x^2/d^2}]==0];
 require[Simplify[I D[Exp[-I k t]z,t]==k Exp[-I k t]z]];
 require[FullSimplify[Exp[I k t]Exp[-I k t]==1]]];
(* 491--497. Differentiate actual plane profiles and the local
   variation density. The regular spin-two strain has no Q/r term. *)
Module[{x,y,r,s,u,v,z,f,g,p,q,b,c,l,a,h,e,j,t,w,d,m,k,o,n,i},
 r=x^2+y^2; w={x,y}q[r]; p={x,y}g[r];
 d={{D[w[[1]],x]-D[w[[2]],y],D[w[[2]],x]+D[w[[1]],y]}};
 require[Simplify[w.p==r q[r]g[r]]];
 require[Simplify[First[d].First[d]==4r^2 q'[r]^2]];
 require[Simplify[x D[w,x]+y D[w,y]-w==2r {x,y}q'[r]]];
 require[Simplify[p.(x D[w,x]+y D[w,y]-w)==2r^2 g[r]q'[r]]];
 require[Simplify[D[l[t]u[t],t]/.{l'[t]->e l[t],u'[t]->-e u[t]+c}]==l[t]c];
 (* N=L exp(phi/2). Differentiate the entire current, including the
    explicit stretch in N. s,v are stretch and shear strains. *)
 e=(s^2+Exp[2f]v^2+a^(-4)(u^2+Exp[-2f]z^2))/4;
 j=u(1+x s)+z x v; n=l Exp[f/2];
 k=2a l b e+2h (1-n)j;
 require[Simplify[D[k,f]==a l b(Exp[2f]v^2-a^(-4)Exp[-2f]z^2)-h n j]];
 require[Simplify[D[k,z]==a^(-3)l b Exp[-2f]z+2h (1-n)x v]];
 require[Simplify[D[k,s]==a l b s+2h (1-n)x u]];
 require[Simplify[D[k,u]==a^(-3)l b u+2h (1-n)(1+x s)]];
 require[Simplify[D[x f[x]g[x],x]==g[x](f[x]+x f'[x])+x f[x]g'[x]]];
 require[Simplify[D[f[x](x g'[x]-g[x]),x]==f'[x](x g'[x]-g[x])+x f[x]g''[x]]];
 d={{x,0,0},{y,0,0},{0,x,-y},{0,y,x}};
 require[Simplify[Transpose[d].d==r IdentityMatrix[3]]];
 m=DiagonalMatrix[{1,1,Exp[2f],Exp[2f]}];
 o=DiagonalMatrix[{1,Exp[-2f],Exp[-2f]}]/a^4;
 require[Simplify[m.d.o==Transpose[o.Transpose[d].m]]]];
(* 498--507. Tail weights, spatial differentiation, commutator
   gain, energy cancellation, two smoothings and the shear source. *)
Module[{a,b,c,d,s,t,v,w,u,p,q,n,l,x,r,j,m,z},
 require[FullSimplify[Integrate[r/(1+r^2)^3,{r,0,Infinity}]==1/4]];
 require[Simplify[D[Exp[p[x]/2]l[x],x]/.l'[x]->x a l[x]]==
    Exp[p[x]/2]l[x](x a+p'[x]/2) // Simplify];
 require[Simplify[D[v[x]w[x],x]-v[x]w'[x]==v'[x]w[x]]];
 require[Simplify[D[q[a x+b],x]==a q'[a x+b]]];
 require[Simplify[D[w[x]v[x]^2,x]-2 w[x]v[x]v'[x]==w'[x]v[x]^2]];
 require[Simplify[D[Exp[-a t]u[t],t]==Exp[-a t](u'[t]-a u[t])]];
 require[FullSimplify[Integrate[(x/n)n^2,{x,0,1/n}]==1/(2n),n>0]];
 require[FullSimplify[Integrate[x n^2,{x,0,1/n}]==1/2,n>0]];
 require[Expand[(a b-c d)-((a-c)b+c(b-d))]===0];
 require[Simplify[D[q[(x^2+t^2)/n^2],x]==2x q'[(x^2+t^2)/n^2]/n^2]];
 require[Limit[(a+b)/n,n->Infinity]===0];
 require[FullSimplify[-a Exp[-s]v^2<0,a>0&&v>0&&Element[s,Reals]]];
 require[Simplify[D[a l Exp[2x]v^2/2,x]/.x->0]==a l v^2]];
(* 508--514. Differentiate the coherent projector kernel twice (one test per commutator)
   explicitly, evaluate both Gaussian moments and propagate noise. *)
Module[{x,y,q,p,h,k,s,d,r,l,n,b,c,t,a,m,u,v,j,w,z},
 k=Exp[-((x-q)^2+(y-q)^2)/(2h)+I p(x-y)/h];
 require[Simplify[(x-y)k==-I h D[k,p]]];
 require[Simplify[-I h(D[k,x]+D[k,y])==I h D[k,q]]];
 require[FullSimplify[Integrate[Exp[-(q-x)^2/h]/Sqrt[Pi h],{q,-Infinity,Infinity},
     Assumptions->h>0&&Element[x,Reals]]==1]];
 require[FullSimplify[Integrate[q^2 Exp[-(q-x)^2/h]/Sqrt[Pi h],{q,-Infinity,Infinity},
     Assumptions->h>0&&Element[x,Reals]]==x^2+h/2]];
 require[FullSimplify[Integrate[x^2 Exp[-x^2/(2h)]/Sqrt[2 Pi h],{x,-Infinity,Infinity},
     Assumptions->h>0]==h]];
 require[Expand[(a+b)(a x^2+b y^2)-(a x+b y)^2-a b(x-y)^2]===0];
 require[FullSimplify[Sqrt[m(m+d h)]<=m+d h,m>=0&&d>0&&h>0]];
 require[Simplify[D[Exp[-2l t](u[t]+d h),t]/.u'[t]->2l(u[t]+d h)]===0];
 require[FullSimplify[2d h Exp[2n l](1+b^2)<=1/n^2,
      n>=1&&d>0&&l>=0&&b>=0&&h>0&&2d h n^2(1+b^2)Exp[2n l]<=1]];
 require[Limit[1/n^2,n->Infinity]===0];
 require[FullSimplify[Abs[I Exp[I t]]==1,Element[t,Reals]]];
 require[Expand[(x-a)y z+a (y-b)z+a b(z-c)-x y z+a b c]===0];
 require[FullSimplify[2(x^2+y^2)>=(x+y)^2,Element[{x,y},Reals]]]];
(* 494 and 512--514. At vacuum the terms proportional to delta j in
   the first variation of K cancel. expansion is H, distinct from h.
   Derive the phase group law and the generator on a test function,
   the vanishing real covariance and the energy error bound. *)
Module[{a,b,c,f,x,t,s,p,q,h,l,n,r,k,z,d,expansion},
 require[Simplify[D[2a(1-(1+t expansion p/a))+2 expansion t p,t]==0]];
 require[Expand[t q(x+h t p/2)+s q(x+h t p+h s p/2)-(t+s)q(x+h(t+s)p/2)]===0];
 require[Simplify[(D[Exp[I t q(x+h t p/2)] f[x+h t p],t]/.t->0)==
      I(q x f[x]-I h p f'[x])]];
 require[FullSimplify[Re[Conjugate[(x-q)(1+I t)]I(x-q)(1+I t)]==0,Element[{x,q,t},Reals]]];
 require[Simplify[Integrate[l(r+t d)d,{t,0,1}]==l(r d+d^2/2)]];
 require[FullSimplify[l<=Exp[n l],n>=1&&l>=0]];
 require[FullSimplify[l^2 2d h Exp[2 n l]<=1/n^2,
     n>=1&&l>=1&&h>0&&d>=1&&2d h n^2 l^2 Exp[2n l]<=1]]];
(* 515--518. Annular phases, a trace bound, weighted integral,
   Liouville volume and the superexponential estimate. *)
Module[{r,x,y,z,j,m,n,d,h,a,b,c,p,k,v,u,s,t},
 require[Expand[(r-x)^2+y^2-r^2+2r x-x^2]==y^2];
 Do[require[Simplify[Integrate[Exp[2Pi I j x],{x,0,1}]==If[j==0,1,0]]],{j,-6,6}];
 p={{x^2,x y},{x y,y^2}};
 require[Simplify[p.p==(x^2+y^2)p]];
 require[Integrate[r/(1+r^2)^3,{r,0,Infinity}]==1/4];
 v[d_]:=Pi^d(2n)^(2d)/d!;
 require[FullSimplify[v[d]/(2Pi h)^d==(2n^2/h)^d/d!,Element[d,Integers]&&d>=1&&h>0&&n>0]];
 require[FullSimplify[Integrate[Log[x],{x,1,d}]==d Log[d]-d+1,d>1]];
 require[Limit[z Log[1/z],z->Infinity]==-Infinity];
 require[Simplify[D[Exp[-I a t/h]/Exp[-I b t/h],t]==-I(a-b)/h Exp[-I(a-b)t/h]]]];
(* 519--521. End and drift decomposition. Direct oscillator and
   virial tests in angular momenta zero and one. *)
Module[{a,b,c,d,f,g,h,k,l,m,n,r,x,y,j,p,q,t,u,v,w,z},
 require[Expand[2a(1-(x+h/a y))+2h z-(2a(1-x)+2h(z-y))]===0];
 require[FullSimplify[ArcTan[-x]+ArcTan[x]==0,Element[x,Reals]]];
 require[Limit[ArcTan[t x]/t,t->0]==x];
 Do[
    f=r^l Exp[-r^2/2] LaguerreL[n,l,r^2];
    k=4n+2l+2;
    require[Simplify[-D[f,{r,2}]-D[f,r]/r+l^2 f/r^2+r^2 f-k f]==0];
    (* Set v=r^2. The squared L2 and potential integrals reduce
       to polynomial moments int_0^infinity v^m exp(-v) dv=m!. *)
    p=Expand[v^l LaguerreL[n,l,v]^2];
    g=CoefficientList[p,v];
    require[2 g.Factorial[Range[1,Length[g]]]==k g.Factorial[Range[0,Length[g]-1]]],
    {n,0,6},{l,0,1}];
 require[FullSimplify[Integrate[v^n Exp[-v],{v,0,Infinity}]==n!,Element[n,Integers]&&n>=0]];
 require[Simplify[D[r^2 q[r]^2,r]==r(q[r]^2+(q[r]+r q'[r])^2-r^2 q'[r]^2)]]];
(* 522--526. Empty and occupied slots and compression. Check a
   noncommuting product derivative in the Duhamel comparison. *)
Module[{a,b,c,d,e,f,g,j,k,h,r,s,p,q,t,w,x,y,z,u,v},
 require[Simplify[DiagonalMatrix[{Sqrt[1-p],0}]^2+
     DiagonalMatrix[{Sqrt[p],1}]^2==IdentityMatrix[2]]];
 require[Expand[p+q-p q-(1-(1-p)(1-q))]===0];
 require[Sum[1/(j(j+1)),{j,1,Infinity}]==1];
 require[Expand[(a+b)(a x^2+b y^2)-(a x+b y)^2-a b(x-y)^2]===0];
 u={{a[t],b[t]},{c[t],d[t]}};v={{e[t],f[t]},{g[t],j[t]}};
 require[Simplify[D[u.v,t]==D[u,t].v+u.D[v,t]]];
 require[FullSimplify[Re[I x]==0,Element[x,Reals]]];
 require[FullSimplify[Sum[(x^k/k!),{k,0,Infinity}]==Exp[x]]]];
(* 527--529. Coherent input, spare amplitude s, radial moments
   and the odd part on the diagonals of the number basis. *)
Module[{a,b,h,r,s,n,k,p,x,y,z,u,t,c},
 require[Simplify[Sum[(n+1)x^n/n!,{n,0,Infinity}]==(1+x)Exp[x]]];
 require[Simplify[Sum[x^n/n!,{n,1,Infinity}]+s==Exp[x]-1+s]];
 require[Expand[(x+1)-(1-s^2)z+x-2x(1-(1-s)z)
       -(1-z+s^2 z+2(1-s)z x)]===0];
 (* The gap starts at zero with zero slope and positive curvature. *)
 c=x-1+Exp[-x];
 require[(c/.x->0)==0&&(D[c,x]/.x->0)==0];
 require[FullSimplify[D[c,{x,2}]>0,Element[x,Reals]]];
 require[FullSimplify[Min[x,y]<=Sqrt[x y],x>0&&y>0]];
 require[Limit[h^(1/2)h^(-1/4),h->0,Direction->"FromAbove"]===0];
 require[FullSimplify[ArcTan[x] (r^2+x^2)+ArcTan[-x](r^2+(-x)^2)==0,Element[{r,x},Reals]]]];
(* 530--536. Large spatial derivatives, connected diagonal, entangling
   matrix element, absent-channel law and the bad-event estimate. *)
Module[{a,b,r,s,x,y,z,u,w,q,d,j,k,h,l,t,p,f,m,n},
 require[Expand[2(x+y)^2+2y^2-x^2-(x+2y)^2]===0];
 require[Limit[Exp[-x],x->Infinity]==0];
 require[Expand[2a-2a-2a+2a(1-b)+2a b]===0];
 Do[require[Sum[I^(k j),{j,0,3}]==If[k==0,4,0]],{k,-1,1}];
 m=Table[f[j,k],{j,4},{k,4}];
 q[u_,w_]:={1,w,u,u w};
 require[Expand[Total[Flatten[Table[q[-I^(-x),-I^(-y)].m.q[I^x,I^y],
     {x,0,3},{y,0,3}]]]-16(f[1,1]-f[2,2]-f[3,3]+f[4,4])]===0];
 require[Simplify[D[a[t]b[t]-r[t]s[t],t]/.{a[0]->1,b[0]->0,r[0]->0,s[0]->0}/.t->0/.{a[0]->1,b[0]->0,r[0]->0,s[0]->0}]==b'[0]];
 require[Expand[4(a^2+b^2+r^2+s^2)-(a+b+r+s)^2-
    Total[((#[[1]]-#[[2]])^2&)/@Subsets[{a,b,r,s},{2}]]]===0];
 require[Simplify[DiagonalMatrix[{p,1}].{{a,b},{r,s}}.DiagonalMatrix[{p,1}]=={{a p^2,b p},{r p,s}}]];
 require[Simplify[DiagonalMatrix[{1,0}].DiagonalMatrix[{a,b}]==DiagonalMatrix[{a,b}].DiagonalMatrix[{1,0}]]];
 require[Limit[Exp[-h x^2/4],h->0]==1];
 require[FullSimplify[1<=x^2/d^2,x>=d&&d>0]]];
(* Fixed quantum time tails, projected position number density,
   and the energy comparison for a Schwartz input. *)
Module[{x,y,h,t,r,s,z,u,l,b,n,m,d},
 require[FullSimplify[Integrate[(x^2+y^2)Exp[-x^2-y^2]/Pi,{y,-Infinity,Infinity},
     Assumptions->Element[x,Reals]]==Exp[-x^2](x^2+1/2)/Sqrt[Pi],Element[x,Reals]]];
 require[FullSimplify[(2Sqrt[m]-x)/Sqrt[2n+1]-(-2Sqrt[m]-x)/Sqrt[2n+1]==
    4Sqrt[m]/Sqrt[2n+1],n>=0&&m>0]];
 require[Limit[4Sqrt[m]/Sqrt[2n+1],n->Infinity]===0];
 require[Limit[(Exp[t]-1-t)/t^2,t->0]==1/2];
 require[FullSimplify[D[x-ArcTan[x],x]==x^2/(1+x^2)]];
 require[Simplify[D[Exp[-h x^2/4],x]/.x->0]==0];
 require[FullSimplify[h^(1/2)h^(-1/4)==h^(1/4),h>0]];
 require[FullSimplify[Integrate[r Exp[-r],{r,0,Infinity}]==1]]];
(* 532. The two-mode partial transpose minor. a,b stand for the
   quadratic probabilities, x+i y for the first-order coherence. *)
Module[{t,a,b,x,y,p},
 p=Det[{{a t^2,t(x+I y)},{t(x-I y),b t^2}}];
 require[Simplify[Limit[p/t^2,t->0]==-x^2-y^2]];
 require[FullSimplify[-x^2-y^2<0,Element[{x,y},Reals]&&x^2+y^2>0]]];
(* 537--541. Direct analytic tests on the initial ball, vacuum
   energy Hessian, oscillator factors, integrability and lapse jets. Here h means H. *)
Module[{a,b,c,d,h,t,m,n,f,x,y,z,p,q,r,g,w,s,u,v,j,k},
 require[FullSimplify[Pi^(n-1) r^(2n-2)/(n-1)!/(Pi^n r^(2n)/n!)==n/(Pi r^2),
       Element[n,Integers]&&n>=1&&r>0]];
 require[Integrate[x,{x,-1,1}]==0];
 f[t_]:=2a(1-Exp[-t^2 (b+a^(-4)p^2)/4])+2h(1-Exp[t q/2-t^2 c])t p;
 require[Simplify[(D[f[t],{t,2}]/.t->0)==a b+a^(-3)p^2-2h p q,a>0]];
 require[FullSimplify[a b+a^(-3)p^2-2h p q+(1+a^3 h^2)q^2==
    a b+a^(-3)(p-a^3 h q)^2+q^2,a>0]];
 w=x g[x]-g'[x];v=-g''[x]+x^2 g[x];
 require[Expand[-D[w,{x,2}]+x^2 w-(x v-D[v,x])-2 w]===0];
 require[FullSimplify[Product[2(m+k),{k,1,9}]==2^9 (m+9)!/m!,Element[m,Integers]&&m>=0]];
 require[FullSimplify[Integrate[r/(1+r^2/d)^2,{r,0,Infinity},Assumptions->d>0]==d/2,d>0]];
 require[Integrate[r/(1+r^2)^(9/8),{r,0,Infinity}]==4];
 require[FullSimplify[(D[(1-Exp[u[t]]) j[t],{t,2}])==
  (1-Exp[u[t]])j''[t]-Exp[u[t]](2 u'[t]j'[t]+(u''[t]+u'[t]^2)j[t])]];
 require[FullSimplify[D[Exp[u[t]],{t,3}]==Exp[u[t]](u'[t]^3+3u'[t]u''[t]+u'''[t])]]];
(* 542--547. Current response, energy stability, slicing and
   time grids. Check the inverse, not merely symplectic volume. Here h means epsilon_h. *)
Module[{a,b,c,d,h,t,n,x,y,z,p,q,r,g,u,v,l,k,j,m,w,e,s,f,o,mat},
 g=ArcTan[h x]/h;
 require[FullSimplify[{D[g,x],D[g,{x,2}],D[g,{x,3}]}==
     {1/(1+h^2 x^2),-2h^2 x/(1+h^2 x^2)^2,
     (-2h^2+6h^4 x^2)/(1+h^2 x^2)^3},h>0&&Element[x,Reals]]];
 j={{0,1},{-1,0}};m={{a,b},{b,c}};w=DiagonalMatrix[{d,0}];l=j.m;
 require[Simplify[Transpose[l].(m+w)+(m+w).l=={{2b d,c d},{c d,0}}]];
 require[Simplify[Transpose[l].j+j.l==ConstantArray[0,{2,2}]]];
 mat={{a,b},{c,d}};
 require[Simplify[mat.Inverse[mat]==IdentityMatrix[2],a d!=b c]];
 require[FullSimplify[Det[DiagonalMatrix[{Sqrt[n],1}].mat]==Sqrt[n] Det[mat],n>0]];
 require[FullSimplify[n^(5+1/2) r^2 (n+1/r)==n^(-3/4)+n^(-6)/.r->n^(-25/4),n>0]];
 require[Limit[n^(1/2+5/8-2),n->Infinity]==0]];
(* 548--551. Quadratic wave packet: kinetic term, ordering,
   transport of complex width, variance and vacuum projection. From here h means hbar/C*. *)
Module[{x,q,p,h,a,b,c,s,t,k,z,w,u,v,f,g,d,e,r,m,xi,y},
 f=Exp[I(p (x-q)+z (x-q)^2/2)/h];
 require[FullSimplify[-h^2 D[f,{x,2}]/f==(p+z(x-q))^2-I h z]];
 require[FullSimplify[-I h ((x-q)D[f,x]+D[(x-q)f,x])/(2f)==(x-q)(p+z(x-q))-I h/2]];
 require[Simplify[(D[v[t]/u[t],t]/.{v'[t]->-a u[t]-b v[t],u'[t]->b u[t]+c v[t]})==
   -a-2b v[t]/u[t]-c (v[t]/u[t])^2]];
 require[FullSimplify[ComplexExpand[Im[(c+I d)/(a+I b)]]==(a d-b c)/(a^2+b^2),
    Element[{a,b,c,d},Reals]&&a^2+b^2>0]];
 require[FullSimplify[Integrate[Exp[-x^2/h]x^2/Sqrt[Pi h],{x,-Infinity,Infinity},
    Assumptions->h>0]==h/2,h>0]];
 require[FullSimplify[Integrate[Exp[-x^2/h+I xi x]/Sqrt[Pi h],{x,-Infinity,Infinity},
    Assumptions->h>0&&Element[xi,Reals]]==Exp[-h xi^2/4],h>0&&Element[xi,Reals]]];
 (* Vacuum disk complement. For the squeezed packet, a one-dimensional
    centered Gaussian with variance s^2 has this exponential moment. *)
 require[FullSimplify[Integrate[Exp[x^2/(4s^2)] Exp[-x^2/(2s^2)]/(Sqrt[2Pi]s),
     {x,-Infinity,Infinity},Assumptions->s>0]==Sqrt[2],s>0]];
 require[FullSimplify[Integrate[Exp[-r^2/(2h)]r/h,{r,d,Infinity},
    Assumptions->h>0&&d>0]==Exp[-d^2/(2h)],h>0&&d>0]];
 require[FullSimplify[Integrate[(1-t)^2/2,{t,0,1}]==1/6]]];
(* 552--558. Second and fourth moments on the extra coordinates,
   mixed remainder, Duhamel error, chart and nonlinear shear test. *)
Module[{n,k,h,x,r,v,m,d,s,t,y,q,b,a,g,z,f,pair},
 Do[require[Integrate[x^k Exp[-x],{x,0,Infinity}]==k!],{k,0,4}];
 Do[require[FullSimplify[Integrate[x^(-1-k),{x,n,Infinity},Assumptions->n>0]==n^(-k)/k,n>0]],
     {k,{10,11,12}}];
 require[FullSimplify[Integrate[Integrate[2x y,{x,0,1}],{y,0,1}]==1/2]];
 require[FullSimplify[(x+y)^2-x^2==2x y+y^2]];
 require[FullSimplify[ComplexExpand[Abs[Exp[I x]-1]^2]==2-2Cos[x],Element[x,Reals]]];
 require[Simplify[2-2Cos[x]==4Sin[x/2]^2]];
 require[FullSimplify[Abs[(a+x)/(b+y)-a/b]==Abs[b x-a y]/Abs[b (b+y)],
      Element[{a,b,x,y},Reals]&&b>0&&b+y>0]];
 require[FullSimplify[-a Exp[-b]r^2 q^2<0,a>0&&r>0&&Element[{b,q},Reals]&&q!=0]];
 require[FullSimplify[Sum[2^(-3k/4),{k,1,Infinity}]==1/(2^(3/4)-1)]];
 (* Powers are checked as functions, independently of the emitter. *)
 h=n^(-14);
 Do[require[FullSimplify[pair[[1]]==n^pair[[2]],n>0]];
    require[Limit[pair[[1]],n->Infinity]==0],
    {pair,{{(n^3)^(5/8)n^-2,-1/8},{Sqrt[n]h^(1/4),-3},
      {Sqrt[h]n^(5/8)n^3,-27/8},{h^(-9/8)(n^3)^(-6),-9/4},
      {h^(-1/2)n^-2 Sqrt[n^-11],-1/2},{Sqrt[n^-10],-5},
      {n^(3/2)n^-2,-1/2},{h^(-1/8)n^(-2),-1/4}}}]];
(* 559--562. Direct tests of the normalized initial packet, current
   response, radial lift, and analytic majorant in a decreasing strip. *)
Module[{x,r,q,w,h,p,u,a,b,k,t,s,j,v,c,d,g,f,y,m,n},
 require[Simplify[Exp[-(x-x)^2/(4h)]==1,h>0]];
 require[FullSimplify[Limit[Exp[-n^(3/2)/16],n->Infinity]===0]];
 require[FullSimplify[D[ArcTan[Sqrt[t] x]/Sqrt[t],x]==1/(1+t x^2),t>0]];
 require[Expand[(a+b x)+(c-1)b x-(a+c b x)]===0];
 require[Simplify[D[r q[r],r]-q[r]==r q'[r]]];
 require[Simplify[(D[r^2 w[r],r])/r^2==w'[r]+2w[r]/r]];
 require[FullSimplify[Integrate[r Exp[-r],{r,x,Infinity},Assumptions->x>0]==(1+x)Exp[-x],x>0]];
 require[Limit[(1+1/k)^k,k->Infinity]===E];
 require[FullSimplify[(1/k) (k+1) (1+1/k)^(k-1)==(1+1/k)^k,k>0]];
 (* The Catalan majorant solves b=Ct/(1-A b). *)
 f=(1-Sqrt[1-4a b t])/(2a);
 require[FullSimplify[f(1-a f)==b t,a>0&&b>0&&0<t<1/(4a b)]]];
(* 563--565. Generate the radial polynomial for l=0,1 from angular
   integration. Integrate the polynomial moments of the initial data.
   x is radius squared and t is the mixture variable. *)
Module[{x,y,r,k,l,t,m,u,v,s,a,b,c,g,j,d},
 Do[
   g=Sum[(-1)^(k-j) x^j/((k-j)!j!(j+l)!),{j,0,k}];
   require[Expand[g-(-1)^k LaguerreL[k,l,x]/(k+l)!]===0];
   c=CoefficientList[Expand[(-1)^k LaguerreL[k,l,x]],x];
   require[FullSimplify[Sum[c[[j+1]](j+l)! u^(k-j),{j,0,k}]==
             (k+l)!/k! (1-u)^k]];
   require[FullSimplify[Integrate[Cos[t]^l Cos[t]^(2k+l),{t,0,2Pi}]/(2Pi)==
         (2k+l)!/(2^(2k+l)k!(k+l)!) ]],
   {l,0,1},{k,0,6}];
 require[FullSimplify[Integrate[Exp[-u x],{x,0,Infinity},Assumptions->u>0]==1/u,u>0]];
 require[Expand[-x^2/2+y^2/2+Sqrt[2](a x-b y)-(a^2-b^2)/2+
         (x-Sqrt[2] a)^2/2-((a^2+b^2)/2+y^2/2-Sqrt[2] b y)]===0];
 require[FullSimplify[1/(4t)+4k t-2Sqrt[k]==(4Sqrt[k]t-1)^2/(4t),k>0&&t>0]];
 require[Limit[(Log[(1-2t)/(1+2t)]+4t)/t^3,t->0]==-16/3];
 require[FullSimplify[k^(l/2) (k^(-1/2))^(l-3/2) k^(-3/4)==1,k>0&&Element[l,Reals]]];
 require[Limit[k^3 Exp[-2Sqrt[k]],k->Infinity]===0]];
(* 566--568. Independent normalized number-basis matrix check with
   radical entries. s is an inclusion amplitude. Keep levels 0 through 4
   below the upper edge after composing the factors. *)
Module[{s,x,y,d,a,b,c,t,k,m,l,u,z,r,j,p,q,w,f,g,v,n,lo,hi,keep,df},
 lo=Table[If[j==k+1,Sqrt[k]If[k==1,s,1],0],{k,1,8},{j,1,8}];
 hi=Transpose[lo];q=lo+hi;p=I(hi-lo);
 r=DiagonalMatrix[{s^2,2-s^2,1,1,1,1,1,1}];
 keep[u_]:=Take[u,5,5];
 require[Simplify[keep[q.p-p.q-2I r]==ConstantArray[0,{5,5}]]];
 Do[
   (* <m|a^b abar^c|l> from angular cancellation and the radial
      moment. Both input and output vacuum coefficients carry s. *)
   df[b_,c_]:=If[m+b==l+c,(m+b)!/Sqrt[m!l!]If[m==0,s,1]If[l==0,s,1],0];
   require[Simplify[(q.q+r)[[1+m,1+l]]==df[2,0]+2df[1,1]+df[0,2]]];
   require[Simplify[(p.p+r)[[1+m,1+l]]==-df[2,0]+2df[1,1]-df[0,2]]];
   require[Simplify[((q.p+p.q)/2)[[1+m,1+l]]==I(df[0,2]-df[2,0])]],
    {m,0,4},{l,0,4}];
 (* x and y stand for alpha and its conjugate with independent
    formal derivatives. The extra ladder x-d/dy raises the index. *)
 Do[
   f=Nest[Function[g,Expand[x g-D[g,y]]],y^m,k];
   require[Expand[D[f,x]-If[k==0,0,k Nest[Function[g,Expand[x g-D[g,y]]],y^m,k-1]]]===0];
   require[Expand[y f-Nest[Function[g,Expand[x g-D[g,y]]],y^(m+1),k]-D[f,x]]===0],
   {m,0,5},{k,0,4}]];
(* 569--577. Algebra of graph estimates, covariance defect,
   transport of the square, and concentration of initial words. *)
Module[{a,b,c,x,y,j,k,r,v,e,t,l,g,m,q,p,z,f,n,s,d,u,w,op,rr},
 u={{x,a},{b,y}};v={{a,b},{y,x}};w={{a,x},{x,b}};rr=DiagonalMatrix[{a,b}];
 require[Expand[u.(v.w)-(u.v).w]===ConstantArray[0,{2,2}]];
 require[Expand[(u.v).w-w.(u.v)-(u.(v.w-w.v)+(u.w-w.u).v)]===ConstantArray[0,{2,2}]];
 require[FullSimplify[Transpose[u.v].(u.v)==Transpose[v].Transpose[u].u.v]];
 require[FullSimplify[2x y<=x^2+y^2,Element[{x,y},Reals]]];
 m=DiagonalMatrix[{c,0}];g=w+m;d=DiagonalMatrix[{x,y}];
 op[a_,b_]:=a.b-b.a;
 require[Simplify[op[w+d,g+d]+op[m,g+d]==ConstantArray[0,{2,2}]]];
 require[Simplify[op[u,v.v]==op[u,v].v+v.op[u,v]]];
 require[Simplify[rr.u-rr.(u-z IdentityMatrix[2])==z rr]];
 require[Simplify[rr.u+u.rr-2u==(rr-IdentityMatrix[2]).u+u.(rr-IdentityMatrix[2])]];
 require[Limit[n^40 Exp[-2Sqrt[(100 Log[n])^2]],n->Infinity]===0];
 Do[require[FullSimplify[(x+2)^k-(x+1)^k<=k (x+2)^(k-1),x>=0]],{k,1,8}];
 Do[require[FullSimplify[Integrate[x^(2k)Exp[-x^2]/Sqrt[Pi],{x,-Infinity,Infinity}]==
   (2k)!/(4^k k!)]],{k,0,4}]];
(* 578--584. Exact exponent ledger, mixed radial term, endpoint
   ratio, and an actual difference of scalar forces at the axis. *)
Module[{n,h,w,r,u,c,d,a,b,x,f,t,v,k,p,l,j,i},
 h=n^-60;w=Sqrt[h] n^(9/2);r=n^-8;
 Do[require[FullSimplify[i[[1]]==n^i[[2]],n>0]];
    require[Limit[i[[1]],n->Infinity]===0],
    {i,{{(n^12)^(5/8)r,-1/2},{n^(5/8) w^3/h,-127/8},
        {(w/r)^4 h^(-9/8),-5/2},{(n^12)^(-6) h^(-9/8),-9/2},
        {Sqrt[h n^12],-24},{w n^(-11/2)/Sqrt[h],-1},
        {Sqrt[n^-10],-5},{n^(3/2)w,-24}}}];
 Do[require[FullSimplify[Integrate[x^(-k-1),{x,n,Infinity},Assumptions->n>0]==
              n^(-k)/k,n>0]],{k,{10,11,12}}];
 require[Expand[(x+a)^2-x^2-a^2-2a x]===0];
 require[FullSimplify[(a+x)/(b+t)-a/b==(b x-a t)/(b(b+t)),b>0&&b+t>0]];
 require[Limit[D[Exp[-t x^2],x]/x,x->0]==-2t];
 require[FullSimplify[2a Exp[-b-c]x-2a Exp[-b]x>0,a>0&&c>0&&x<0&&Element[b,Reals]]]];
(* 585,586,605. Nonconstant shear Q=delta Exp[-r^2/2], f_0 positive.
   Standard real readout x has variance h, while the canonical vacuum
   quadrature has variance h/2. The off-diagonal entry has one s. *)
Module[{r,x,h,d,s,a,b,c,j,t,v,p,m,k,u,z,y,f},
 require[FullSimplify[r D[d Exp[-r^2/2],r]==-d r^2 Exp[-r^2/2]]];
 require[FullSimplify[Integrate[r^5 Exp[-3 r^2/2],{r,0,Infinity}]==8/27]];
 require[FullSimplify[Integrate[r^5 Exp[-r^2],{r,0,Infinity}]==1]];
 require[FullSimplify[Integrate[x^2 Exp[-x^2/(2h)]/Sqrt[2Pi h],
              {x,-Infinity,Infinity},Assumptions->h>0]==h,h>0]];
 v=DiagonalMatrix[{s,1}];p=I Sqrt[h/2]{{0,-1},{1,0}};
 m=v.{{a,b+I c},{b-I c,d}}.v;
 require[FullSimplify[((p.m-m.p)/(I h))[[1,1]]==-Sqrt[2/h]s b,h>0]];
 require[FullSimplify[Sqrt[2/h]h/Sqrt[2h]==1,h>0]];
 (* W translates the vacuum argument by h. Integrate the two
    first-level overlaps and the squared error from 1+i p. *)
 Do[require[FullSimplify[Integrate[Sqrt[2/h](x+j h) Exp[-(x^2+(x+h)^2)/(2h)]/
     Sqrt[Pi h],{x,-Infinity,Infinity},Assumptions->h>0]==
     (2j-1)Sqrt[h/2] Exp[-h/4],h>0]],{j,0,1}];
 require[Limit[(2+h/2-2(1+h/2)Exp[-h/4])/h^2,h->0]==3/16];
 require[Limit[(Exp[-h/4]-1)/h,h->0]==-1/4]];
(* 587--591. Gaussian kernels in dimension two, derivative commutation,
   adjoint filtering, current multiplier, logarithmic schedule. *)
Module[{r,b,x,y,u,w,k,g,t,z,a,c,e,q,l,j,f,d},
 k=b^2/(4Pi)Exp[-b^2 r^2/4];
 require[Integrate[2Pi r k,{r,0,Infinity},Assumptions->b>0]===1];
 require[FullSimplify[Integrate[2Pi r k^2,{r,0,Infinity},Assumptions->b>0]==b^2/(8Pi),b>0]];
 require[FullSimplify[Integrate[2Pi r Exp[-2r^2/b^2],{r,0,Infinity},Assumptions->b>0]==Pi b^2/2,b>0]];
 require[FullSimplify[D[k,r]==-b^2 r k/2]];
 require[FullSimplify[D[Exp[-x^2/b^2]f[x],x]==Exp[-x^2/b^2](f'[x]-2x f[x]/b^2)]];
 require[Expand[D[w[x]u[x]^2,x]-w'[x]u[x]^2-2w[x]u[x]u'[x]]===0];
 g={{a,c},{u,w}};z={x,y};e={{x,0},{0,y}};
 require[Simplify[D[(g.z).(g.z)/2,{{x,y}}]==Transpose[g].g.z]];
 require[FullSimplify[D[ArcTan[t x]/t,x]==1/(1+t^2 x^2),t>0]];
 require[FullSimplify[D[ArcTan[t x]/t,{x,2}]==-2x t^2/(1+t^2 x^2)^2,t>0]];
 require[FullSimplify[D[ArcTan[t x]/t,{x,3}]==2t^2(3t^2 x^2-1)/(1+t^2 x^2)^3,t>0]];
 require[Limit[Exp[c (1+Sqrt[l])-l],l->Infinity,Assumptions->c>0]===0]];
(* 592--596. Coherent radial integrals, two-channel compression,
   exact commutators on polynomial inputs through third order. *)
Module[{m,k,n,j,r,x,y,c,d,u,a,g,h,z,p,t,b,f,op,w,l},
 Do[require[Integrate[2r^(2k+1) Exp[-r^2],{r,0,Infinity}]==k!],{k,0,11}];
 c=DiagonalMatrix[{Cos[x],Cos[y]}];d=DiagonalMatrix[{Sin[x],Sin[y]}];
 a={{b,p},{p,h}};g={{x,r},{r,t}};u=c.a.c+d.g.d;
 require[FullSimplify[c.c+d.d==IdentityMatrix[2]]];
 require[FullSimplify[u.c-c.a==-c.a.d.d+d.g.d.c]];
 require[Simplify[Transpose[u]==u]];
 require[Expand[(x-y)z+x(y-z)-y(x-z)]===0];
 op[f_]:=D[x^4 f,{x,2}];
 Do[require[Expand[D[op[x^n],{x,k}]-op[D[x^n,{x,k}]]-
       Sum[Binomial[k,j]D[D[x^4,{x,j}]D[x^n,{x,k-j}],{x,2}],{j,1,k}]]===0],
         {n,0,7},{k,1,3}]];
(* 597--604. Summed contraction, Gaussian sixth moment, weighted
   occupation, filter bounds, error powers, phases and connected charge. *)
Module[{n,a,b,c,d,q,f,t,h,x,y,p,z,l,m,r,u},
 require[Expand[(a^2+b^2)(x^2+y^2)-(a x+b y)^2-(a y-b x)^2]===0];
 require[Expand[(n+1)(n+2)(n+3)-n(n-1)(n-2)-9n(n-1)-18n-6]===0];
 require[FullSimplify[D[x-1+Exp[-x],x]>=0,x>=0]];
 require[FullSimplify[(1-Exp[-x/2])^2<=1-Exp[-x],x>=0]];
 require[FullSimplify[Limit[(1-Exp[-h^4 (1+x)/2])/h^4,h->0]==(1+x)/2,x>0]];
 require[FullSimplify[Limit[Exp[-h^4(1+2n)],n->Infinity,Assumptions->h>0]==0]];
 Do[require[FullSimplify[p[[1]]==h^p[[2]],h>0]];
    require[Limit[p[[1]],h->0,Direction->"FromAbove"]===0],
    {p,{{Sqrt[h^4/h],3/2},{h^(-9/8) Sqrt[h^3],3/8},
        {h^(-1/8)h^(3/8),1/4},{h^(-1/8)h^(3/2)/Sqrt[h],7/8},{h^(-1/8)h/Sqrt[h],3/8}}}];
 require[FullSimplify[ComplexExpand[Abs[Exp[I x]-Exp[I y]]^2]==4Sin[(x-y)/2]^2,
                      Element[{x,y},Reals]]];
 require[Together[(x+a)/(y+b)-x/y-(a y-x b)/(y(y+b))]===0];
 require[FullSimplify[2a-2a-2a+2a (1-c)==-2a c]];
 require[FullSimplify[Exp[-x]a+(1-Exp[-x])b>0,x>0&&a>0&&b>0]]];
(* 606--609. Vacuum complement probability, coherent tail and
   exponential tilt of a one-mode reading, then projection kernels. *)
Module[{n,t,u,s,v,w,h,x,y,z,a,b,c,d,j,l,m,p,q,f,g},
 require[FullSimplify[Integrate[x^-13,{x,n,Infinity},Assumptions->n>0]==n^-12/12,n>0]];
 require[FullSimplify[h^(-9/8)(h^(-1/3))^-6==h^(7/8),h>0]];
 require[FullSimplify[Sum[(2j)^2,{j,1,n}]==2n(n+1)(2n+1)/3,Element[n,Integers]&&n>0]];
 require[FullSimplify[Sum[(l/(1-u))^j/j!,{j,0,Infinity}] Exp[-l]==Exp[l u/(1-u)],0<u<1&&l>0]];
 Do[require[FullSimplify[Integrate[v^j Exp[-(1-u)v]/j!,{v,0,Infinity},Assumptions->0<u<1]==
                         (1-u)^(-j-1),0<u<1]],{j,0,4}];
 require[Together[(a-(1-s^2)b)/(1-u)+(1-s^2)b-(a-u(1-s^2)b)/(1-u)]===0];
 require[Expand[(x^2+y^2)/2-x y-(x-y)^2/2]===0];
 p={{s^2,s t},{s t,t^2}};
 require[FullSimplify[p.p==p,s^2+t^2==1&&s>0&&t>0]]];
(* 610--615. Off-range products, coordinate commutator, one-mode
   disk cutoff and strict positivity of the normal flux coefficient. *)
Module[{i,x,y,t,m,s,d,u,w,p,v,c,a,b,g,f,j,k,z,b0,q,n},
 u={{1,0},{0,1},{1,1}};v=u.Inverse[Transpose[u].u].Transpose[u];
 p=IdentityMatrix[3]-v;f=DiagonalMatrix[{x,t,y}];g=DiagonalMatrix[{a,b,c}];
 require[Simplify[v.f.v.g.v-v.g.v.f.v==v.g.p.f.v-v.f.p.g.v]];
 require[Expand[(x+y)^3-x^3-3x^2 y-(3x y^2+y^3)]===0];
 require[Integrate[t^2 Exp[-t^2/4],{t,-Infinity,Infinity}]==4Sqrt[Pi]];
 a=Table[If[j==i+1,Sqrt[i]If[i==1,s,1],0],{i,1,8},{j,1,8}];
 b=Transpose[a];q=(a+b)/Sqrt[2];p=I(b-a)/Sqrt[2];
 require[Simplify[Take[(q.p-p.q)/I,6,6]==DiagonalMatrix[{s^2,2-s^2,1,1,1,1}]]];
 require[FullSimplify[Min[s^2,2-s^2,1]==s^2&&Max[s^2,2-s^2,1]<=2,0<s<1]];
 require[Expand[D[x y,x]D[x^2+y^2,y]-D[x y,y]D[x^2+y^2,x]-2(y^2-x^2)]===0];
 require[Simplify[(D[{x,y}f0[(x^2+y^2)/t^2],{{x,y}}]/.{x->0,y->0})==f0[0]IdentityMatrix[2],t>0]];
 require[FullSimplify[s^2 x+(2-s^2)y+t>=s^2(x+y+t),0<s<1&&x>=0&&y>=0&&t>=0]]];
(* 616--623. Transport, oscillator cross term and radial identities.
   The radial density is r dr. Check both polarizations independently. *)
Module[{x,y,r,t,a,b,c,d,f,u,p,q,w,v,l,m,s,j,e,z,g,k},
 require[Simplify[D[f[x-a t],t]+a D[f[x-a t],x]==0]];
 require[Expand[D[x^2 f[x] f'[x]-x f[x]^2,x]-
       (x^2 f'[x]^2+x^2 f[x] f''[x]-f[x]^2)]===0];
 require[Simplify[D[r^2 f[r]^2,r]==2r f[r]^2+2r^2 f[r] f'[r]]];
 require[FullSimplify[Integrate[r/(1+r^2)^2,{r,0,Infinity}]==1/2]];
 require[Expand[a x^2-b y^2-(a-b)x^2-b(x+y)(x-y)]===0];
 Do[
   require[Simplify[r (q[r](D[l[r]p[r],r]-j l[r]p[r]/r)+
     p[r](D[l[r]q[r],r]+(1+j)l[r]q[r]/r))-D[r l[r]q[r]p[r],r]==r l'[r]p[r]q[r]]],
   {j,0,1}];
 require[Simplify[2r w[r]q[r]D[v[r]q[r],r]-D[r w[r]v[r]q[r]^2,r]==
              (r w[r]v'[r]-w[r]v[r]-r w'[r]v[r])q[r]^2]];
 require[Simplify[D[w[t](x[t]-y[t])^2,t]==w'[t](x[t]-y[t])^2+
             2w[t](x[t]-y[t])(x'[t]-y'[t])]];
 require[FullSimplify[D[Log[1+t/e],t]==1/(e+t),t>0&&e>0]];
 require[Limit[Log[1+1/e],e->0,Direction->"FromAbove"]===Infinity];
 require[FullSimplify[ComplexExpand[Abs[Exp[I x]-Exp[I y]]^2]==4Sin[(x-y)/2]^2,Element[{x,y},Reals]]]];
(* 624--627. Initial derivative, vacuum Hessian and graph estimate
   powers, divergent exponential tilt of an untruncated vacuum. *)
Module[{x,y,m,p,q,h,t,a,b,c,n,r,s,j,u,v,k,z,d},
 require[FullSimplify[D[h Sin[t/h],t]/.t->0]==1];
 require[Integrate[r^5 Exp[-3 r^2/2],{r,0,Infinity}]==8/27];
 require[Simplify[(D[2a(1-Exp[-t^2 x])+ArcTan[b t^2(y+t p)]/b,t]/.t->0)==0]];
 require[Together[a^-3(p-a^3 b q)^2+q^2-(a^-3 p^2-2b p q+(1+a^3 b^2)q^2)]===0];
 h=n^-60;z=Sqrt[h]n^(9/2);
 Do[require[FullSimplify[k[[1]]==n^k[[2]],n>0]];
    require[Limit[k[[1]],n->Infinity]===0],
     {k,{{n^(5/8)z^3/h,-127/8},{h^(-9/8)(z n^8)^4,-5/2},
        {h^(-9/8)n^-72,-9/2},{z n^(-11/2)/Sqrt[h],-1}}}];
 require[FullSimplify[Integrate[Exp[c x-x^2/(2v)]/Sqrt[2Pi v],{x,-Infinity,Infinity},
        Assumptions->v>0&&c>0]==Exp[c^2 v/2],v>0&&c>0]];
 require[Limit[Exp[c j^2]/j^13,j->Infinity,Assumptions->c>0]===Infinity]];
(* 628--630. Negative rotation on coherent readings, chord estimate,
   positive number approximations, radial second moment and convexity. *)
Module[{q,p,t,n,k,s,x,y,v,u,w,z,m},
 v={q,p};u={{Cos[t],Sin[t]},{-Sin[t],Cos[t]}}.v;
 require[FullSimplify[(u-v).(u-v)==2(1-Cos[t])v.v]];
 require[FullSimplify[(u[[1]]-I u[[2]])==Exp[I t](q-I p),Element[{p,q,t},Reals]]];
 require[FullSimplify[Integrate[Exp[-s] Sin[s t n]/t,{s,0,Infinity},Assumptions->t>0&&n>=0]==n/(1+t^2 n^2),n>=0&&t>0]];
 require[FullSimplify[D[n/(1+t^2 n^2),t]<=0,n>=0&&t>0]];
 require[Limit[n/(1+t^2 n^2),t->0]==n];
 Do[require[Integrate[x^(k+1)Exp[-x]/k!,{x,0,Infinity}]==k+1],{k,0,6}];
 require[FullSimplify[(1-t)x^2+t y^2-((1-t)x+t y)^2==t(1-t)(x-y)^2]]];
(* 631--633. Conjugate the energy matrix by the exponential of an occupation projection. Integrate the
   transition tail. Sum the coherent occupations and split at j. *)
Module[{a,b,c,d,s,t,n,m,k,l,x,u,z,w,r,q},
 require[FullSimplify[DiagonalMatrix[{1,Exp[s]}].{{a,b},{c,d}}.DiagonalMatrix[{1,Exp[-s]}]-{{a,b},{c,d}}==
    {{0,(Exp[-s]-1)b},{(Exp[s]-1)c,0}}]];
 require[FullSimplify[Integrate[x^(-7/2),{x,m,Infinity},Assumptions->m>0]==2/(5 m^(5/2)),m>0]];
 require[FullSimplify[Sum[Exp[-l]l^k/k!,{k,1,Infinity}]==1-Exp[-l],l>0]];
 require[Limit[n^(3/8)(n^(1/2))^(-5/2),n->Infinity]===0];
 require[Limit[n^(-3)Sum[k^3,{k,1,m}]/.m->Sqrt[n],n->Infinity]===0];
 require[FullSimplify[Min[k,m]+Max[k-m,0]==k,k>=0&&m>=0]]];
(* 634--635. Gamma square-root tails, conjugation speed and the
   bound for a rough moment on a time of order (log n)/n. *)
Module[{r,t,n,m,s,v,u,d,h,z},
 require[FullSimplify[D[v^2-1-2Log[v]-(v-1)^2,v]==2(1-1/v),v>0]];
 require[FullSimplify[(v^2-1-2Log[v]-(v-1)^2)/.v->1]==0];
 require[FullSimplify[Integrate[Exp[-(1-t)r],{r,0,Infinity},Assumptions->0<t<1]==1/(1-t),0<t<1]];
 require[FullSimplify[Sqrt[n]*h^(-5/8)/n/.h->n^(-3),n>0]==n^(11/8)];
 require[Limit[n^(11/8)Log[n]/n^(23/16),n->Infinity]==0]];
(* 636--638. Radial bounds, product rule, and angular continuation
   in the anti-holomorphic convention with the list atom retained. *)
Module[{a,q,p,z,c,b,r,l,v,s,j,n,t,u,m,f,g,x,k},
 require[FullSimplify[Integrate[r^(-3),{r,Sqrt[j],Infinity},Assumptions->j>0]==1/(2j),j>0]];
 require[FullSimplify[Sum[(2^k)^(-1/2),{k,0,Infinity}]==1/(1-1/Sqrt[2])]];
 require[Expand[D[r b[r]p[r],r]-r b[r]p'[r]-b[r]p[r]-r b'[r]p[r]]===0];
 require[Expand[D[r^2 f[r]^2,r]-2r f[r]^2-2r^2 f[r] f'[r]]===0];
 require[FullSimplify[Exp[I (b-a) (t+I s)]==Exp[s(a-b)] Exp[I (b-a)t]]];
 require[FullSimplify[Cos[I s]+I Sin[I s]==Exp[-s]]];
 require[FullSimplify[Cos[I s]-I Sin[I s]==Exp[s]]]];
(* 639--645. Tilt inequalities, radial second moment, moving exponent,
   choice of scales and two rare-event error bounds. *)
Module[{j,k,x,n,m,h,a,b,t,s,w,l,d,r,f,g,v,z,c},
 require[FullSimplify[D[2x+Log[1-x],x]>=0,0<=x<=1/2]];
 (* Prove exp(x)<=1/(1-x)<=1+2x by two rational tests. *)
 require[FullSimplify[D[-Log[1-x]-x,x]>=0,0<=x<=1/2]];
 require[FullSimplify[1+2x>=1/(1-x),0<=x<=1/2]];
 Do[require[FullSimplify[Integrate[r^k Exp[-r+(x r)]/k!,{r,0,Infinity},Assumptions->0<x<1]==
                   (1-x)^(-k-1),0<x<1]],{k,0,5}];
 require[FullSimplify[D[Exp[-a n t],t]==-a n Exp[-a n t]]];
 require[FullSimplify[Integrate[n^2 Exp[-a n t],{t,0,Infinity},Assumptions->n>0&&a>0]==n/a,n>0&&a>0]];
 h=n^-3;m=n^(7/8);
 require[FullSimplify[1/(h m^(3/2))==n^(27/16)&&m^(3/4)n^(1/4)/n==n^(-3/32),n>0]];
 require[FullSimplify[Sqrt[m]/(h n^2)==n^(23/16),n>0]];
 require[Limit[n^4 Exp[-n^(45/32)],n->Infinity]==0];
 require[Limit[Exp[n^(11/8)Log[n]-n^(45/32)],n->Infinity]==0];
 require[Limit[Log[n]Exp[Sqrt[Log[n]]]/n,n->Infinity]===0];
 require[FullSimplify[Integrate[t^k Exp[-t],{t,0,Infinity},Assumptions->k>0]==Gamma[1+k],k>0]]];
(* 646--648. Oscillator virial identity on scalar radial modes,
   opposite-phase slope, and sparse large occupation counterexample. *)
Module[{q,p,j,k,r,f,v,b,z,h,n,x,t},
 Do[f= Sqrt[2]Exp[-r^2/2] LaguerreL[k,r^2];
   require[Integrate[r D[f,r]^2,{r,0,Infinity}]==2k+1],{k,0,4}];
 v=(j q^2+p^2)/2-b q p;
 require[Expand[(q D[v,p]-p D[v,q])/.p->-q]==Expand[(j-1)q^2]];
 require[Limit[2(n-1)/n,n->Infinity]===2];
 require[FullSimplify[(2 n^(-3)n^2 n^4)/n==2 n^2,n>0]];
 require[Limit[(1-1/n)+Exp[t]/n,n->Infinity]==1]];
(* 649--651. Tail speed, number cutoff and scalar tilt.
   The power checks use n=h^(-1/3), ignoring bounded floor ratios. *)
Module[{n,h,m,r,x,y,t,a,b,d},
 h=n^-3;m=h^(-9/4);
 require[FullSimplify[{n^2 h^(-5/4),Sqrt[h m]/Sqrt[h],Sqrt[n]h^(-5/8)}==
          {n^(23/4),n^(27/8),n^(19/8)},n>0]];
 require[Limit[n^(27/8)Exp[-n^(27/8)/2+n^(19/8)],n->Infinity]===0];
 require[FullSimplify[Sum[2^(-r),{r,d,Infinity}]==2^(1-d),d>0]];
 require[Expand[a^2 x^2+b^2 y^2-2a b x y-(a x-b y)^2]===0];
 require[Limit[h Sum[x,{x,1,n}],n->Infinity]===0]];
(* 652--653. Time-dependent mass and local Taylor expansion of both
   terms of k. The current includes the factor 2H. *)
Module[{a,b,c,s,p,z,x,y,u,v,h,r,j,d,f,g},
 require[Together[a^-3 (y-b a^3 x)^2+(c-b^2 a^3)x^2-(a^-3 y^2-2b x y+c x^2)]===0];
 j=u^2 (s^2+Exp[2u x]z^2+a^-4(y^2+Exp[-2u x]p^2))/4;
 d=2b (1-Exp[u x/2-u^2 v])(u y+u^2 r);
 require[FullSimplify[D[2a(1-Exp[-j])+ArcTan[h^(1/8) d]/h^(1/8),{u,2}]/.u->0]==
          FullSimplify[a(s^2+z^2)+a^-3(y^2+p^2)-2b x y]];
 require[Expand[D[f[u]g[u],{u,2}]-f''[u]g[u]-2 f'[u]g'[u]-f[u]g''[u]]===0];
 require[Limit[Sqrt[r]r^(-3/4),r->Infinity]===0]];
(* 654--658. Local Gaussian kernels, tensor projection difference,
   tensorization, positive defect and absorption. *)
Module[{x,y,z,s,t,p,q,u,v,a,b,k,m,h,n},
 require[Expand[2x y-x^2-y^2+(x-y)^2]===0];
 Do[require[Integrate[x^(2k+1) Exp[-x^2/2],{x,0,Infinity}]==2^k k!],{k,0,6}];
 require[Integrate[x^(-12),{x,1,Infinity}]==1/11];
 require[Expand[((x y)^2-(u v)^2)-(x y-u v)(x y+u v)]===0];
 require[Expand[x y-u v-(x-u)y-u(y-v)]===0];
 require[And@@Flatten[Table[1-p q<=1-p+1-q,{p,0,1},{q,0,1}]]];
 require[FullSimplify[(1-a)x>=x/2,0<a<1/2&&x>0]]];
(* 659. Verify the coherent mass identity by the finite heat
   expansion on monomials. The Weyl symbol of a compression is
   exp(h Delta/4) f. A quadratic has exact first commutator. *)
Module[{x,y,h,f,heat,r,s},
 heat[f_]:=Sum[(h/4)^r/r! Nest[Function[z,D[z,{x,2}]+D[z,{y,2}]],f,r],{r,0,4}];
 Do[f=x^r y^s;
   require[Expand[2x D[heat[f],y]-heat[2x D[f,y]-h D[f,x,y]]]===0],{r,0,3},{s,0,3}]];
(* 660--662. Lift the omitted state into the vacuum plus an atom.
   Check both off-diagonal directions and the commutator expansion. *)
Module[{a,b,c,d,u,v,w,p,q,r,x,y,z,m,i,j,k,l,mm,ord,pr,com,powers},
 com[x_,y_]:=x.y-y.x;
 pr={{a^2,0,a b},{0,1,0},{a b,0,b^2}};
 ord={{x,y,0},{y,z,0},{0,0,0}};
 mm=pr.ord.pr-ord;
 require[Expand[mm-{{(a^4-1)x,(a^2-1)y,a^3 b x},{(a^2-1)y,0,a b y},{a^3 b x,a b y,a^2 b^2 x}}]===ConstantArray[0,{3,3}]];
 require[Expand[com[mm,DiagonalMatrix[{u,v,w}]][[1,3]]-a^3 b x(w-u)]===0];
 require[Expand[com[mm,DiagonalMatrix[{u,v,w}]][[3,1]]-a^3 b x(u-w)]===0];
 require[Expand[(i+j)(x^2+y^2)-(Sqrt[i]x+Sqrt[j]y)^2-(Sqrt[i]y-Sqrt[j]x)^2]===0];
 powers=NestList[Function[mat,Expand[mat.pr]],IdentityMatrix[3],4];
 Do[require[Expand[com[ord,powers[[k+1]]]-Total[Table[powers[[i+1]].com[ord,pr].powers[[k-i]],{i,0,k-1}]]]===ConstantArray[0,{3,3}]],{k,1,4}]];
(* 663--666. Vacuum moments, leakage, interpolation and static
   exponential countertest at the first scalar mode. *)
Module[{n,s,x,k,h,r,u,b},
 Do[require[Integrate[x^k Exp[-x],{x,0,Infinity}]==k!],{k,0,8}];
 h=n^-3;
 require[FullSimplify[n^2 h n==1,n>0]];
 require[FullSimplify[h^(-9/8)(Sqrt[h n] n^(3/4))^(4 k+14)==n^(-k-1/8),n>0&&k>0]];
 require[Limit[(1+1/11)/x,x->Infinity]===0];
 require[FullSimplify[(1-u)^2+2u==1+u^2]];
 Do[require[Expand[(s x+b u)(s x^(2k-1)+b u^(2k-1))-(s x^k+b u^k)^2-
              s b x u (x^(k-1)-u^(k-1))^2]===0],{k,1,6}];
 require[Limit[Exp[-Sqrt[n]](h (n^5-1))^k,n->Infinity,Assumptions->k>0]===0];
 require[Limit[Exp[n-Sqrt[n]],n->Infinity]===Infinity]];
(* WolframScript and a directly invoked local kernel expose different lists. *)
verify[Last[If[Length[$ScriptCommandLine]>0,$ScriptCommandLine,$CommandLine]]];

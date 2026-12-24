(* Evaluate the common integer program with an independent exact arithmetic kernel. *)
verify[path_String] := Module[{rows,values,counts,n=0,op,a,b},
  rows=ReadList[path,{Number,Number,Number}];
  values=ConstantArray[0,Length[rows]];
  counts=ConstantArray[0,127];
  Do[{op,a,b}=row;
     Switch[op,0,values[[++n]]=a,1,values[[++n]]=values[[a]]+values[[b]],
       2,values[[++n]]=values[[a]] values[[b]],
       _,If[op>=0 || values[[a]]!=values[[b]],Exit[2]]; counts[[-op]]++],
     {row,rows}];
  If[Total[counts]==0,Exit[3]];
  Do[If[counts[[i]]>0,Print[ToString[i]<>" "<>ToString[counts[[i]]]]],{i,127}]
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
verify[Last[$ScriptCommandLine]];

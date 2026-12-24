(* Evaluate the common integer program with an independent exact arithmetic kernel. *)
verify[path_String] := Module[{rows,values,counts,n=0,op,a,b},
  rows=ReadList[path,{Number,Number,Number}];
  values=ConstantArray[0,Length[rows]];
  counts=ConstantArray[0,99];
  Do[{op,a,b}=row;
     Switch[op,0,values[[++n]]=a,1,values[[++n]]=values[[a]]+values[[b]],
       2,values[[++n]]=values[[a]] values[[b]],
       _,If[op>=0 || values[[a]]!=values[[b]],Exit[2]]; counts[[-op]]++],
     {row,rows}];
  If[Total[counts]==0,Exit[3]];
  Do[If[counts[[i]]>0,Print[ToString[i]<>" "<>ToString[counts[[i]]]]],{i,99}]
];
(* A second derivation uses Kronecker products and exact matrix ranks, without
   consuming either the scalar instructions or their expected answers. *)
require[expr_] := If[!TrueQ[expr],Print["Independent matrix test failed: ",expr];Exit[4]];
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
verify[Last[$ScriptCommandLine]];

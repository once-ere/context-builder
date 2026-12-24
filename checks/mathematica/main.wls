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
verify[Last[$ScriptCommandLine]];

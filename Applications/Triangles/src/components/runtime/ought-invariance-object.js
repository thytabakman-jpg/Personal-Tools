/* Ought detail artwork: invariance. Shares the native spatial painter and detail identity. */
function paintOughtInvarianceObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Root facts change; both copied successor profiles stay fixed.
  for(const [i,p] of [a,b].entries()){node(p,.15,i===0?.54+.44*phase:1-.45*phase);for(const q of [[p[0],-.34,p[2]+.27],[p[0],.34,p[2]-.27]]){link(p,q);node(q,.10);}}
  
}

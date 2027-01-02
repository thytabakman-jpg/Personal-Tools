/* Ought detail artwork: rankchoice. Shares the native spatial painter and detail identity. */
function paintOughtRankchoiceObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Two available actions at different reason ranks.
  node(a,.13);for(const [i,q] of [[.38,-.31,.31],[.38,.31,-.31]].entries()){link(a,q);art.box(q,[.31,i?.20:.45,.31],i?.24:.58);node(q,i?.09:.15,i?.57:1);}
  
}

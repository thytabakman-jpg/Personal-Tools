/* Ought detail artwork: modal. Shares the native spatial painter and detail identity. */
function paintOughtModalObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Universal accessible worlds, not agent choice/ability.
  node(a,.14);for(const q of [[.56,-.39,-.35],[.69,0,.12],[.56,.39,.38]]){link(a,q);chamber(q,.18);node(q,.09);pulse(a,q);}
}

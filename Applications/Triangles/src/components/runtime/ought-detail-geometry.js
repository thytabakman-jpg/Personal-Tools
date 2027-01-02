/* Shared Ought detail geometry: syntax. Shares the native spatial painter and detail identity. */
function paintOughtSyntaxObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Root-normative formula: atoms inside O vs an atom outside.
  chamber([-.38,0,-.15],.35);node([-.48,-.10,-.25]);node([-.28,.10,.01]);node([.49,0,.27],.13,.94,'#80B7F0');
}

/* Shared Ought detail geometry: closure. Shares the native spatial painter and detail identity. */
function paintOughtClosureObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Tautology added without changing the class of truth conditions.
  chamber(o,.64,.28);chamber([-.22,0,-.12],.28,.57);node([-.22,0,-.12],.13);node([.34,-.21,.22],.11,.65);node([.34,.22,-.20],.11,.65);
}

/* Shared Ought detail geometry: invariance. Shares the native spatial painter and detail identity. */
function paintOughtInvarianceObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Root facts change; both copied successor profiles stay fixed.
  for(const [i,p] of [a,b].entries()){node(p,.15,i===0?.54+.44*phase:1-.45*phase);for(const q of [[p[0],-.34,p[2]+.27],[p[0],.34,p[2]-.27]]){link(p,q);node(q,.10);}}

}

/* Shared Ought detail geometry: quotient. Shares the native spatial painter and detail identity. */
function paintOughtQuotientObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Distinct formulations map to the same equivalence class.
  for(const p of [[-.61,-.27,-.35],[-.61,.27,.35]]){node(p);link(p,b);pulse(p,b);}
  chamber(b,.29);node(b,.15);
}

/* Shared Ought detail geometry: modal. Shares the native spatial painter and detail identity. */
function paintOughtModalObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Universal accessible worlds, not agent choice/ability.
  node(a,.14);for(const q of [[.56,-.39,-.35],[.69,0,.12],[.56,.39,.38]]){link(a,q);chamber(q,.18);node(q,.09);pulse(a,q);}
}

/* Shared Ought detail geometry: nogap. Shares the native spatial painter and detail identity. */
function paintOughtNogapObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Same reduct; incompatible reason rankings remain possible.
  node(a,.14);for(const [i,q] of [[.48,-.29,-.32],[.48,.29,.35]].entries()){link(a,q,.48);art.box(q,[.39,.23,.30],.28);node([q[0]+.16,q[1]+(i?-.10:.10),q[2]],.09);node([q[0]-.16,q[1]-(i?-.10:.10),q[2]],.12);nodes.push(art.project(q));}

}

/* Shared Ought detail geometry: proof. Shares the native spatial painter and detail identity. */
function paintOughtProofObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Premises and normative proof target as a proof tree.
  for(const p of [[-.55,-.35,-.30],[-.55,.35,.28]]){art.box(p,[.24,.19,.24],.32);link(p,o);}
  art.box(o,[.27,.23,.26],.40);link(o,b);art.box(b,[.29,.26,.26],.50);nodes.push(art.project(a),art.project(o),art.project(b));
}

/* Shared Ought detail geometry: choice. Shares the native spatial painter and detail identity. */
function paintOughtChoiceObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Alternative choice cells with the same guaranteed outcome.
  node(a,.13);for(const q of [[-.05,-.37,-.32],[-.05,.37,.32]]){link(a,q);art.box(q,[.38,.33,.33],.22);node(q,.10);link(q,b);}
  chamber(b,.22);node(b,.12);
}

/* Shared Ought detail geometry: rankchoice. Shares the native spatial painter and detail identity. */
function paintOughtRankchoiceObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // Two available actions at different reason ranks.
  node(a,.13);for(const [i,q] of [[.38,-.31,.31],[.38,.31,-.31]].entries()){link(a,q);art.box(q,[.31,i?.20:.45,.31],i?.24:.58);node(q,i?.09:.15,i?.57:1);}

}

/* Shared Ought detail geometry: threshold. Shares the native spatial painter and detail identity. */
function paintOughtThresholdObject(state){
 const {d,art,nodes,node,chamber,link,pulse,a,b,o,phase}=state;
 // All actions meeting the baseline threshold entail target.
  art.face([[-.70,.15,-.52],[.32,.15,-.52],[.32,.15,.52],[-.70,.15,.52]],.18,.6);
  for(const q of [[-.56,-.31,-.36],[-.10,-.08,.35]]){node(q,.13);link(q,b);pulse(q,b);}
  node([-.35,.43,.12],.09,.38);chamber(b,.23);node(b,.12);
}

(function(PB){
'use strict';
// Bounded Discriminator/Diagnosis-inspired analysis of the existing assessment key.
// Do not infer a learner's intent or certify a clinical decision from a draft weight.
function inspect(q,a){
 const options=q.options, multi=PB.scoring.isMulti(q), max=Math.max(...options.map(o=>o.weight));
 const selected=new Set(a?.committed?a.selected:[]);
 // Best is the positive-weight set for multiple selection, or the argmax set for single selection.
 const best=options.map((o,i)=>({o,i})).filter(({o})=>multi?o.weight>0:o.weight===max).map(({i})=>i);
 const bestSet=new Set(best);
 // Ordered representations of the two set differences: B \ S and S \ B.
 const missed=best.filter(i=>!selected.has(i));
 const selectedInferior=[...selected].filter(i=>!bestSet.has(i));
 // Multiple selection: all beneficial options selected and no negative selected weight.
 // Single selection: selected set intersects the maximum-weight set.
 const full=multi
     ? missed.length===0&&[...selected].every(i=>options[i].weight>=0)
     : [...selected].some(i=>bestSet.has(i));
 return {best,missed,selectedInferior,selected:[...selected],multi,unanswered:!selected.size,full};
}
function compare(q,left,right){const x=q.options[left],y=q.options[right];if(!x||!y||left===right)return null;return {left:x,right:y,difference:x.weight-y.weight,judgment:x.weight===y.weight?'Equal assigned weight: this key does not establish a preference.':x.weight>y.weight?'First response has the higher assigned weight.':'Second response has the higher assigned weight.'};}
function attach(to,q,a){
 const {node}=PB.dom,r=inspect(q,a),d=node('details');d.append(node('summary','Compare responses and examine decision evidence'));
 d.append(node('p',r.unanswered?'No answer recorded.':r.full?'Your selection meets the highest-scoring response criteria.':r.multi?`${r.missed.length} beneficial response(s) omitted; ${r.selectedInferior.length} selected response(s) were neutral or negative.`:`The selected response did not attain the maximum assigned weight.`, 'note'));
 d.append(node('p','These observations describe your response, not its cause. Compare the rationales to determine whether a distinction, missing fact, timing or wording affected your decision. Draft answer weights are not independent clinical validation.','small'));
 const label=(id,text)=>{const l=node('label',text);l.htmlFor=id;return l;};
 const s1=node('select'),s2=node('select');s1.id='compare-first-'+q.id;s2.id='compare-second-'+q.id;
 for(let i=0;i<q.options.length;i++){for(const s of [s1,s2]){const o=node('option',q.options[i].text);o.value=String(i);s.append(o);}}
 s1.value=String(r.selectedInferior[0]??r.selected[0]??0);s2.value=String(r.missed.find(i=>i!==Number(s1.value))??r.best.find(i=>i!==Number(s1.value))??(Number(s1.value)===0?1:0));
 const out=node('div');function render(){out.replaceChildren();const c=compare(q,Number(s1.value),Number(s2.value));if(!c){out.append(node('p','Select two distinct responses.'));return;}for(const [name,o] of [['First',c.left],['Second',c.right]])out.append(node('h3',name+' response · '+o.weight),node('p',o.text),node('p',o.reason));out.append(node('p',c.judgment,'note'));}
 s1.onchange=s2.onchange=render;d.append(label(s1.id,'First response'),s1,label(s2.id,'Second response'),s2,out);render();to.append(d);
}
PB.reasoning=Object.freeze({inspect,compare,attach});
})(PB_MODULE("modules/reasoning.js",["dom","scoring"],["reasoning"]));

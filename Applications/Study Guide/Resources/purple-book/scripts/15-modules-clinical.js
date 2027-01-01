(function(PB){
'use strict';
PB.clinical=(()=>{
    function project(e,c,ci) { return c.steps.map((q, si) => ({ ...q, title: c.title, context: c.context, source: q.source || c.source, caseId:c.id, educationDebrief:c.education_debrief, caseNo: ci + 1, step: si + 1, stepCount: c.steps.length, priorUpdates: [...new Set((c._allSteps || c.steps).slice(0, (c._allSteps || c.steps).findIndex(x => x.id === q.id)).map(x => x.update).filter(Boolean))], reviewStatus: q.reviewStatus || 'Draft clinical content', family: c.id, competency: q.topic?.split(' / ')[0] || q.domain, topic: q.topic || q.prompt, depth: 1 })); }
function same(a,b){return !!a&&!!b&&a.caseNo!==undefined&&a.caseNo===b.caseNo&&a.family===b.family;}
function previous(st){return st.i>0&&same(st.items[st.i],st.items[st.i-1]);}
function history(st){const out=[],q=st.items[st.i];for(let i=0;i<st.i;i++){const p=st.items[i];if(!same(p,q))continue;for(const id of st.answers[i]?.selected||[]){const o=p.options[id];if(o?.reveal)out.push({section:p.step,text:o.reveal});}}return out;}
function isolated(q){return {...q,caseNo:undefined,contextMode:q.caseId?'Standalone legacy clinical section; preceding choices are not simulated.':'Self-contained competency practice.'};}
return Object.freeze({project,previous,history,isolated});})();

})(PB_MODULE("modules/clinical.js",[],["clinical"]));
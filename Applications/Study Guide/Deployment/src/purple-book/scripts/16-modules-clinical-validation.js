(function(PB){
'use strict';
PB.clinicalValidation=(()=>{function inspect(cases,standalone=[]){const errors=[],ids=new Set(),caseIds=new Set();function item(q){if(!q.id||ids.has(q.id))errors.push('Invalid or repeated item ID '+q.id);ids.add(q.id);if(!q.prompt||!Array.isArray(q.options)||q.options.length<2){errors.push('Missing prompt/options '+q.id);return;}const hasPositiveWeight=q.options.some(o=>o.weight>0);
if(!hasPositiveWeight)errors.push('No positively weighted option '+q.id);
const distinctTexts=new Set(q.options.map(o=>o.text));
if(distinctTexts.size!==q.options.length)errors.push('Repeated option text '+q.id);for(const o of q.options){if(!o.text||!Number.isFinite(o.weight)||!o.reason)errors.push('Invalid response '+q.id);}}for(const c of cases){if(!c.id||caseIds.has(c.id))errors.push('Invalid case ID '+c.id);caseIds.add(c.id);if(!c.context||!c.steps?.length)errors.push('Missing case context or sections '+c.id);for(const q of c.steps||[])item(q);}// Section count is the cardinality of distinct IDs before standalone items are added.
const sections=ids.size;
for(const q of standalone)item(q);
return {errors,cases:caseIds.size,sections,standalone:standalone.length};}return Object.freeze({inspect});})();

})(PB_MODULE("modules/clinical-validation.js",[],["clinicalValidation"]));
(function(PB){
'use strict';
// Read-only presentation. Never commits assessment or exposure evidence.
PB.crpoLibrary=(()=>{
 const k=PB.crpoKnowledge, {node,button}=PB.dom;
 const source=(to,id)=>{const r=k.source(id);if(!r)return;const a=node('a',r.label);a.href=r.url;a.target='_blank';a.rel='noopener noreferrer';const p=node('p','','small');p.append(a,node('span',' · '+r.scope));to.append(p);};
 const paragraph=(to,label,value)=>{to.append(node('h3',label),node('p',value));};
 function detail(to,r){
  to.append(node('h2',r.id+' · '+r.title),node('p','Draft educational material; independent clinical and claim-level verification pending.','small'));
  paragraph(to,'Knowledge',r.knowledge);paragraph(to,'Clinical application',r.clinical_application);paragraph(to,'Common reasoning error',r.reasoning_error);
  const g=k.groups.get(r.group_id);const info=node('details');info.append(node('summary','Competency group · '+r.group_id),node('p',g.overview));to.append(info);
  to.append(node('p','Examination contexts: '+r.context_ids.map(i=>PB.config.CRPO.learningAreas[i-1]).join('; '),'small'));
  for(const m of k.modulesFor(r.id)){const d=node('details');d.append(node('summary',m.title));for(const s of m.body.split('\n\n'))d.append(node('p',s));for(const id of m.source_ids)source(d,id);to.append(d);}
  sgBindEducationalContent(to,'clinical',['dossier:'+r.id],()=> 'Knowledge');
  const refs=node('details');refs.append(node('summary','Reading references (not claim-level verification)'));for(const id of r.source_ids)source(refs,id);to.append(refs);
 }
 function attach(to,q){const ids=[...new Set([...(q.competencyIds||[]),...q.options.flatMap(o=>o.competencyIds||[])])];for(const id of ids){const r=k.get(id);if(!r)continue;const d=node('details');d.className='note';d.append(node('summary','Knowledge dossier: '+id+' · '+r.title));detail(d,r);to.append(d);} }
 let dialog;
 function open(target){
  if(dialog?.open)dialog.close();if(dialog)dialog.remove();dialog=node('dialog');dialog.className='pb-knowledge-dialog';dialog.id='pbKnowledgeDialog';dialog.setAttribute('aria-label','CRPO knowledge library');
  const head=node('div','','row');head.append(node('h2','CRPO knowledge library'),node('div','','spacer'),button('Close',()=>dialog.close(),'ghost'));dialog.append(head,node('p','136 draft dossiers · 27 group overviews · 56 extended modules. Reading does not count as assessment mastery.','small'));
  const controls=node('div','','row'),search=node('input'),domain=node('select'),tab=node('select');search.type='search';search.id='pbKnowledgeSearch';domain.id='pbKnowledgeDomain';tab.id='pbKnowledgeSection';search.placeholder='Search competency ID, title or concept';search.setAttribute('aria-label','Search knowledge dossiers');domain.setAttribute('aria-label','Filter competency domain');tab.setAttribute('aria-label','Knowledge library section');
  function opt(el,value,label){const o=node('option',label);o.value=value;el.append(o);}
  opt(domain,'','All domains');for(const d of k.data.domains)opt(domain,String(d.id),d.title);for(const [v,l] of [['dossiers','Competencies'],['modules','Extended modules'],['sources','References'],['exam','Exam guidance']])opt(tab,v,l);
  controls.append(tab,domain,search);dialog.append(controls);const body=node('div');dialog.append(body);(document.getElementById('pbRoot')||document.body).append(dialog);
  function render(){body.replaceChildren();const t=tab.value;domain.disabled=t!=='dossiers';search.disabled=t!=='dossiers';if(t==='dossiers'){const rows=k.search(search.value,domain.value);body.append(node('p',rows.length+' matching competency dossiers','small'));for(const r of rows){const d=node('details');d.dataset.competency=r.id;d.append(node('summary',r.id+' · '+r.title));detail(d,r);body.append(d);if(r.id===target)d.open=true;}}else if(t==='modules'){for(const m of k.data.clinical_modules){const d=node('details');d.append(node('summary',m.title),node('p','Related competencies: '+m.competency_ids.join(', '),'small'));for(const s of m.body.split('\n\n'))d.append(node('p',s));for(const id of m.source_ids)source(d,id);sgBindEducationalContent(d,'clinical',['module:'+m.id],()=> 'Knowledge');body.append(d);}}else if(t==='sources'){body.append(node('p','Public reading references; some legal links need live consolidation checks. Overlapping exact URLs are grouped without losing original source IDs.','note'));for(const r of k.byUrl.values()){const d=node('details');d.append(node('summary',r.entries[0].label));for(const e of r.entries)source(d,e.id);body.append(d);}}else{body.append(node('h3','Examination guidance'));for(const n of k.data.exam_notes)body.append(node('p',n));body.append(node('h3','Candidate experiences (anecdotal)'));for(const r of k.data.community_observations){body.append(node('p',r.finding),node('p',r.design_consequence,'small'));source(body,r.source_id);}body.append(node('h3','Limitations'));for(const n of k.data.metadata.limitations.filter(s=>!s.startsWith('No 4.0')&&!s.startsWith('No application integration')))body.append(node('p',n,'small'));}}
  search.oninput=domain.onchange=tab.onchange=render;if(target)search.value=target;render();dialog.showModal();search.focus();
 }
 return Object.freeze({open,attach});
})();

})(PB_MODULE("modules/crpo-library.js",["config", "crpoKnowledge", "dom"],["crpoLibrary"]));
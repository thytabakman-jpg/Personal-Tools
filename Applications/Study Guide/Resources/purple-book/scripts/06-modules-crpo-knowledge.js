(function(PB){
'use strict';
// CRPO profile owns competency identity and context mapping; research owns educational content.
PB.crpoKnowledge=(()=>{
 const data=PB.raw.crpoKnowledge, profile=PB.crpoCompetencies.profile;
 const dossiers=new Map(data.dossiers.map(r=>[r.id,r])),groups=new Map(data.groups.map(r=>[r.id,r]));
 const sources=new Map(), byUrl=new Map();
 function register(id,url,label,scope,kind){
  if(sources.has(id))throw Error('Duplicate source alias '+id);
  if(!/^https?:\/\//i.test(url))throw Error('Invalid source URL '+id);
  let record=byUrl.get(url);if(!record){record={url,aliases:[],entries:[]};byUrl.set(url,record);}
  const entry={id,url,label,scope,kind};record.aliases.push(id);record.entries.push(entry);sources.set(id,entry);
 }
 for(const [id,r] of Object.entries(profile.sourceRegistry))register(id,r.url,r.authority+' · '+r.role,r.role,'existing practice reference');
 for(const r of data.source_registry)register(r.id,r.url,r.title+' · '+r.publisher,r.scope,r.kind);
 const check=(ok,message)=>{if(!ok)throw Error('CRPO knowledge: '+message);};
 check(dossiers.size===data.dossiers.length&&dossiers.size===PB.crpoCompetencies.components.size,'competency parity');
 check(groups.size===Object.keys(profile.groups).length,'group parity');
 const refs=r=>check(r.source_ids.every(id=>sources.has(id)),'unresolved source '+r.id);
 for(const [id,g] of groups){const pg=profile.groups[id];check(pg&&g.domain===pg.domain,'group authority '+id);check(JSON.stringify([...g.context_ids].sort())===JSON.stringify(profile.contexts.flatMap((c,i)=>c.includes(id)?[i+1]:[]).sort()),'context authority '+id);refs(g);}
 for(const [id,r] of dossiers){check(profile.groups[r.group_id]?.components[id]&&r.domain===profile.groups[r.group_id].domain,'component '+id);check(JSON.stringify([...r.context_ids].sort())===JSON.stringify([...groups.get(r.group_id).context_ids].sort()),'dossier context '+id);refs(r);}
 for(const r of data.clinical_modules){check(r.competency_ids.every(id=>dossiers.has(id)),'module targets '+r.id);refs(r);}
 check(data.community_observations.every(r=>sources.has(r.source_id)),'community references');
 const modulesFor=id=>data.clinical_modules.filter(r=>r.competency_ids.includes(id));
 const search=(query='',domain='')=>{const terms=PB.util.normalize(query).split(' ').filter(Boolean);return [...dossiers.values()].filter(r=>(!domain||String(r.domain)===String(domain))&&terms.every(t=>PB.util.normalize([r.id,r.title,r.knowledge,r.clinical_application,r.reasoning_error,groups.get(r.group_id).title].join(' ')).includes(t)));};
 return Object.freeze({data,dossiers,groups,sources,byUrl,modulesFor,search,get:id=>dossiers.get(id),source:id=>sources.get(id)});
})();

})(PB_MODULE("modules/crpo-knowledge.js",["crpoCompetencies", "raw", "util"],["crpoKnowledge"]));
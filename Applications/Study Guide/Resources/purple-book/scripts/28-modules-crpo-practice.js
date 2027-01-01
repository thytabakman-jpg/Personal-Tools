(function(PB){
'use strict';
// Clinical case planning and performance evidence are distinct from standalone learning.
PB.crpoPractice=(()=>{
 const {shuffle}=PB.util, profile=PB.crpoCompetencies.profile, evidence=PB.storage.load('crpoPractice42',{items:{},sessions:0});
 const isAssessment=st=>st.m==='sim'||st.m==='diagnostic'||st.m==='individual';
 const all=()=>PB.repository.data.CRPO;
 const original=c=>c.id.startsWith('CRPO-C42-')||c.id.startsWith('CRPO-C40-');
 const data=c=>{const counts=Array(7).fill(0),ids=new Set();for(const q of c.steps){counts[q.area]++;for(const o of q.options)for(const id of o.competencyIds||[])ids.add(id);}return {c,counts,ids,size:c.steps.length};};
 const project=(cs,scored=true)=>cs.flatMap((c,i)=>PB.clinical.project('CRPO',c,i).map(q=>({...PB.repository.occurrenceIndexes.CRPO.get(q.id),...q,practiceScored:scored&&c.scored!==false})));
 function weak(){
  const rows=Object.values(evidence.items),areas=Array(7).fill(0),ids={},kinds={IG:0,DM:0};
  // Loss = positive shortfall from full credit, accumulated by area, kind and competency.
  for(const r of rows){
   const loss=Math.max(0,1-r.raw/(r.max||1));
   areas[r.area]+=loss;
   kinds[r.kind]+=loss;
   // Missed and harmful evidence are separate contributions, even for the same ID.
   for(const id of r.missedIds||[])ids[id]=(ids[id]||0)+loss;
   for(const id of r.harmfulIds||[])ids[id]=(ids[id]||0)+loss;
  }
  return {areas,ids,kinds,has:rows.length>0};
 }
 function cases(choice={}){const h=PB.coverage.state('CRPO'), selected=[],counts=Array(7).fill(0);if(choice.id){const c=all().find(c=>c.id===choice.id);if(!c)throw Error('Unknown CRPO case');h.cases[c.id]=(h.cases[c.id]||0)+1;PB.coverage.save();return project([c]);}for(const c of all())for(const q of c.steps)counts[q.area]+=(h.cases[c.id]||0);const n=1,settings={};for(const c of all())if(c.setting)settings[c.setting]=(settings[c.setting]||0)+(h.cases[c.id]||0);
  for(let j=0;j<n;j++){let pool=all().filter(c=>!selected.includes(c)&&c.id!==choice.excludeId);if(!pool.length)pool=all().filter(c=>!selected.includes(c));const developed=pool.filter(c=>c.education_debrief&&!(h.cases[c.id]||0));if(developed.length)pool=developed;const min=Math.min(...pool.map(c=>h.cases[c.id]||0));pool=pool.filter(c=>(h.cases[c.id]||0)===min);
   function rank(c){
    // Mean section priority: unmet area share plus one bonus per unseen competency.
    const totalExposure=counts.reduce((sum,count)=>sum+count,0)||1;
    let sectionPrioritySum=0;
    for(const q of c.steps){
     const observedShare=counts[q.area]/totalExposure;
     const areaDeficit=Math.max(0,PB.config.CRPO.target[q.area]-observedShare);
     sectionPrioritySum+=areaDeficit;
     const sectionCompetencies=new Set([...(q.competencyIds||[]),...q.options.flatMap(o=>o.competencyIds||[])]);
     for(const id of sectionCompetencies)if(!h.crpoTargets?.[id])sectionPrioritySum+=.035;
    }
    const meanPriority=sectionPrioritySum/c.steps.length;
    const exposurePenalty=(h.cases[c.id]||0)*1;
    const originalBonus=original(c)?.12:0;
    const settingPenalty=c.setting?Math.min(5,settings[c.setting]||0)*.045:0;
    return meanPriority-exposurePenalty+originalBonus-settingPenalty;
   }
   const c=shuffle(pool).sort((a,b)=>rank(b)-rank(a))[0];selected.push(c);h.cases[c.id]=(h.cases[c.id]||0)+1;for(const q of c.steps)counts[q.area]++;
  }PB.coverage.save();return project(selected);
 }
 function record(st,q,a){if(!a?.committed||q.practiceScored===false)return;const {raw,max}=PB.scoring.scoreItem(q,a);if(max<=0)return;const selected=new Set(a.selected),multi=PB.scoring.isMulti(q),missedIds=new Set(),harmfulIds=new Set();for(const [i,o] of q.options.entries()){if(!selected.has(i)&&o.weight>0&&(multi||o.weight===max))for(const id of o.competencyIds||[])missedIds.add(id);if(selected.has(i)&&o.weight<0)for(const id of o.competencyIds||[])harmfulIds.add(id);}const old=evidence.items[q.id];evidence.items[q.id]={caseId:q.caseId,area:q.area,kind:q.kind,raw,max,missedIds:[...missedIds],harmfulIds:[...harmfulIds],attempts:(old?.attempts||0)+1,time:Date.now()};PB.storage.save('crpoPractice42',evidence);}
 function finish(st){if(st.e!=='CRPO'||st.crpo42Recorded||!isAssessment(st))return;st.crpo42Recorded=true;evidence.sessions++;const h=PB.coverage.state('CRPO'),seen=new Set();for(let i=0;i<st.items.length;i++){const q=st.items[i];if(!seen.has(q.caseId)){seen.add(q.caseId);if(st.m!=='individual'&&st.answers[i]?.selected?.length)h.cases[q.caseId]=(h.cases[q.caseId]||0)+1;}if(st.answers[i]?.committed){PB.coverage.bump(h,q,'CRPO');if(st.answers[i].selected.length)PB.coverage.complete('CRPO',q);if(q.practiceScored!==false)PB.crpoCompetencies.record(q,st.answers[i]);}record(st,q,st.answers[i]);}PB.coverage.save();PB.storage.save('crpoPractice42',evidence);}
 function analysis(st){const rows=Array.from({length:7},()=>({raw:0,max:0,answered:0,n:0}));const kinds={IG:{missed:0,harmful:0,neutral:0,unanswered:0},DM:{missed:0,harmful:0,neutral:0,unanswered:0}};for(let i=0;i<st.items.length;i++){const q=st.items[i];if(q.practiceScored===false)continue;const a=st.answers[i],sel=new Set(a?.committed?a.selected:[]),r=rows[q.area],s=PB.scoring.scoreItem(q,a),k=kinds[q.kind];r.raw+=s.raw;r.max+=s.max;r.n++;r.answered+=Number(sel.size>0);if(!sel.size)k.unanswered++;if(PB.scoring.isMulti(q))k.missed+=q.options.filter((o,j)=>o.weight>0&&!sel.has(j)).length;else if(sel.size&&s.raw<s.max)k.missed++;k.harmful+=q.options.filter((o,j)=>o.weight<0&&sel.has(j)).length;k.neutral+=q.options.filter((o,j)=>o.weight===0&&sel.has(j)).length;}return {rows,kinds};}
 return Object.freeze({cases,record,finish,analysis,weak,evidence,isAssessment});
})();

})(PB_MODULE("modules/crpo-practice.js",["clinical", "config", "coverage", "crpoCompetencies", "repository", "scoring", "storage", "util"],["crpoPractice"]));
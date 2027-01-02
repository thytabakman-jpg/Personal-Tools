/* ===== education/state.js =====
 * Owns learner-facing companion state, comparison records and panel visibility.
 * Inputs: model data, parent, cross, conceptLessons and runtime selection.
 * Outputs: relationRecords, comparisonItems, comparisonItem and setCompanion.
 * Does not own the semantic graph, terminal renderer or OBS presentation.
 *
 * Navigation:
 * 1. Companion/tab, practice and PAD axis state.
 * 2. Relationship records and comparison catalogue.
 * 3. Comparison selection and companion visibility controls.
 */
let companionOpen=true, activeCompanionView='Learn';
let compareA='', compareB='', practiceIndex=0, practiceChoice=null, practiceAttempt=null, practiceSpaceKey='root';
let guidedStep=-1;
const axisValues = { Valence:50, Arousal:50, Dominance:50 };
const axisSpecs = {
    Valence:['Unpleasant','Neutral','Pleasant','Pleasantness, not intensity or moral value.'],
    Arousal:['Low activation','Moderate','High / activated','Conventional reported activation; not identical to emotional intensity or bodily arousal.'],
    Dominance:['Controlled / powerless','Moderate','In control','Felt influence or control in the situation, not objective control, interpersonal dominance or desire to lead.']
};
// === Relationship catalogue derived from canonical model data ===
const relationRecords = [];
for (const [space, item] of Object.entries(data)) {
    item.relationships.forEach(record => relationRecords.push({
        id:space+'::'+record.label, kind:'within', space,
        a:record.a, b:record.b, label:record.label,
        explanation:record.explanation || 'No explanation has been authored for this relationship.',
        example:record.example || 'No separate illustrative example has been authored yet.'
    }));
}
for (const crossRecord of cross) {
    const {a,b,label}=crossRecord;
    relationRecords.push({id:'cross::'+label,kind:'cross',space:'cross',...crossRecord});
}
const relationRecordByLabel = new Map(relationRecords.map(r=>[r.label,r]));
const allConcepts = Object.keys(parent);
function relationBetween(a,b) {
    return relationRecords.find(r=>(r.a===a&&r.b===b)||(r.a===b&&r.b===a)) || null;
}
// === Comparison catalogue and lookup ===
const comparisonItems = [
    {id:'space:root',label:'Psychology',kind:'space',name:'root'},
    ...allConcepts.map(n=>({id:(data[n]?'space:':'concept:')+n,label:n,kind:data[n]?'space':'concept',name:n})),
    ...relationRecords.map(r=>({id:'relation:'+r.label,label:r.label,kind:'relationship',name:r.label,record:r}))
];
function comparisonId(name){return (data[name]?'space:':'concept:')+name;}
function comparisonItem(id) {
    const item=comparisonItems.find(x=>x.id===id);
    if(!item)return null;
    if(item.kind==='relationship')return {...item,definition:item.record.explanation,example:item.record.example,record:item.record};
    const n=item.name;
    return {...item,definition:conceptLessons[n]?.definition||'',example:conceptLessons[n]?.example||'',parent:parent[n]||null,notes:data[n]?.modelNote||'',children:data[n]?.nodes||[],relationships:data[n]?.relationships?.map(r=>r.label)||[]};
}
function compareSelection(a,b) {
    compareA=a;compareB=b;companionComparisonContext=companionContextKey(current());setTab('Compare');
}
// === Companion visibility and accessible control state ===
let companionCloseTimer=0;
function setCompanion(open){
    companionOpen=open;clearTimeout(companionCloseTimer);const panel=$('companion'),workspace=document.querySelector('.workspace');
    panel.inert=!open;panel.setAttribute('aria-hidden',String(!open));
    if(open){panel.hidden=false;workspace.classList.remove('companion-closed');update();}
    else{workspace.classList.add('companion-closed');if(reduced||window.innerWidth<=800)panel.hidden=true;else panel.hidden=false;}
    $('companionToggle').setAttribute('aria-expanded',String(open));$('companionToggle').textContent=open?'Companion −':'Companion +';
}
$('companionToggle').onclick=()=>setCompanion(!companionOpen);
$('closeCompanion').onclick=()=>{setCompanion(false);$('companionToggle').focus();};



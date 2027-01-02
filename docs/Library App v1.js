

/*
 * AI OWNERSHIP MAP: Drawing Library runtime (canonical source).
 * TABS / active: learning-view labels and selection.
 * questionNumber / triangleView / groupFor / matches: classification.
 * currentSvg / previewSvg / fillSlots: artwork composition.
 * render / sidebarToggle / connectChoices / renderJumpResults: sidebar and workspace UI.
 * openEditor / save.onclick: browser-local SVG editing.
 * Dependencies: catalogues and Library Identity Registry v1.js load first in index.html.
 * Do not edit generated App/Library App v1.js; preserve localStorage keys.
 */
// Catalogue assembly and learning-view configuration.
const QUESTION_BY_SG={1046:1,169:2,361:3,679:4,1051:5,1095:6};
const LIBRARY_DRAWINGS = [...LIBRARY_OTHER_DRAWINGS, ...LIBRARY_PEOPLE_DRAWINGS, ...LIBRARY_FEEDBACK_DRAWINGS]
  .sort((a, b) => a[0] - b[0]).map(([, item]) => item);
const ITEMS = LIBRARY_DRAWINGS.map(item => ({...item, migrated: true}));
// Show authored Feedback only. Generated blank Option A-D frames are unfinished scaffolds,
// not teaching cards; keeping them out of the visible catalogue prevents duplicate outlines.
// The blank SVG source files remain on disk until a separate, verified cleanup is authorised.
ITEMS.push(...LIBRARY_FEEDBACK);
// Keep Combined People layouts together by their question, preserving their order within each question.
const combinedPositions=[];
ITEMS.forEach((item,index)=>{if(/combined-people|people-by-question/i.test(item.file))combinedPositions.push(index)});
const combinedByQuestion=combinedPositions.map(index=>ITEMS[index]).sort((a,b)=>{
  const number=item=>{const value=Array.isArray(item.questions)&&item.questions.length===1?Number(item.questions[0]):Number(item.file.match(/q(\d+)(?:[-_.]|$)/i)?.[1]);return Number.isFinite(value)&&value>0?value:Infinity};
  return number(a)-number(b) || (a.file==='combined-people-q2-front-runner.svg'?-1:b.file==='combined-people-q2-front-runner.svg'?1:0);
});
combinedPositions.forEach((index,i)=>{ITEMS[index]=combinedByQuestion[i]});
// Load the current titled-card revision instead of a stale browser-cached SVG.
for(const item of ITEMS)if(item.bookQuestion&&item.sourceUrl)item.sourceUrl+=(item.sourceUrl.includes('?')?'&':'?')+'v=707-concepts-1';
const TABS=[
  ...[1,2,3,4,5,6].map(n=>({id:'q'+n,label:'Question '+n})),
  {id:'feedback',label:'Feedback'},
  {id:'answers',label:'All Answers'},
  {id:'etymology',label:'Etymology'},
  {id:'theory',label:'Theory and Concepts'},
  {id:'knowledge-sources',label:'Original Knowledge Sources'},
  {id:'people',label:'People'},
  {id:'combined-people',label:'Combined People'},
  {id:'triangle-learn',label:'Triangle Learn'},
  {id:'triangle-explore',label:'Triangle Explore'},
  {id:'triangle-etymology',label:'Triangle Etymology'},
  {id:'triangle-people',label:'Triangle People'}
];
let active='combined-people';
// Stable filename and view migrations are owned by Library Identity Registry v1.js.
// Preserve legacy browser-local statuses and edits across filename changes.
function loadRenamedStorage(key){let stored={};try{stored=JSON.parse(localStorage.getItem(key))||{}}catch(e){}const migrated={};let changed=false;for(const [id,value] of Object.entries(stored)){const nextId=ID_RENAMES[id]||id;migrated[nextId]=value;if(nextId!==id)changed=true}if(changed)try{localStorage.setItem(key,JSON.stringify(migrated))}catch(e){}return migrated}
let status=loadRenamedStorage('drawings');
let edits=loadRenamedStorage('drawing-svg-edits-v2');
const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n};
const escapeText=s=>String(s||'');
function isOriginalKnowledge(item){return /^(?:clinical-supervision|standard-error-of-measurement|sem-family-tree|parenting-styles-matrix|shared-therapeutic-contracting|dialectical-behavior-therapy|emic-and-etic-distinction)-knowledge\.svg$/i.test(item.file)}
// Classification: map authored artwork to questions and subject views.
function questionNumber(item){
  if(isOriginalKnowledge(item))return null;
  if(Array.isArray(item.questions)&&item.questions.length===1)return Number(item.questions[0]);
  const mapped=QUESTION_BY_FILE[item.file];if(mapped)return mapped;
  const m=item.file.match(/q([1-6])(?:[-_.]|$)/i);if(m)return Number(m[1]);
  const sg=item.file.match(/sg-(\d+)/i);return sg&&QUESTION_BY_SG[Number(sg[1])]||null;
}
function triangleView(item){const mapped=TRIANGLE_VIEW_BY_ID[item.file];if(mapped)return mapped;const match=item.file.match(/^triangle-(learn|explore)-/i);return match?'triangle-'+match[1].toLowerCase():null}
function isTriangle(item){return Boolean(triangleView(item))}

function groupFor(item){
  const f=item.file.toLowerCase();
  if(/feedback/.test(f))return 'Feedback';
  if(/all-answers/.test(f))return 'All Answers';
  if(/etymology|2-term/.test(f))return 'Etymology';
  if(isOriginalKnowledge(item))return 'Original Knowledge Source';
  if(/knowledge/.test(f))return 'Theory and Concepts';
  if(/people/.test(f))return 'People';
  const view=triangleView(item);
  if(/compare/.test(f))return 'Compare';
  if(view==='triangle-learn')return 'Triangle Learn';
  if(view==='triangle-explore')return 'Triangle Explore';
  return view?'Triangle':'Study SVG';
}
function downloadFilename(item){return item.file;}
function displayName(item){
  const question=questionNumber(item);
  return `${groupFor(item)}${question?` · Q${question}`:''}`;
}
function matches(item,tab){
  const qn=questionNumber(item),f=item.file.toLowerCase(),title=item.title.toLowerCase();
  if(/^q[1-6]$/.test(tab))return qn===Number(tab.slice(1));
  if(tab==='feedback')return /feedback/.test(f);
  if(tab==='answers')return /all-answers/.test(f);
  if(tab==='etymology')return /etymology|2-term/.test(f)&&!isTriangle(item);
  if(tab==='theory')return /knowledge/.test(f)&&!isTriangle(item)&&!isOriginalKnowledge(item);
  if(tab==='knowledge-sources')return isOriginalKnowledge(item);
  if(tab==='people')return /people/.test(f)&&!isTriangle(item)&&!/combined-people|people-by-question/i.test(f);
  if(tab==='combined-people')return /combined-people|people-by-question/i.test(f)&&!isTriangle(item);
  if(tab==='triangle-learn')return triangleView(item)==='triangle-learn';
  if(tab==='triangle-explore')return triangleView(item)==='triangle-explore'&&!/compare|comparison candidate/i.test(f+' '+item.title);
  if(tab==='triangle-etymology')return isTriangle(item)&&/etymology/i.test(f+' '+item.title);
  if(tab==='triangle-people')return isTriangle(item)&&/people/i.test(f+' '+item.title);
  return false;
}
// Public canonical Triangles palette: Applications/Triangles/staged/components/model/palettes.js.
// These approved concept identities are distinct from the feedback correct/incorrect status colours.
const TRIANGLE_CONCEPT_COLOURS=Object.freeze({
Thoughts:'#B38FE5',Feelings:'#00BCAA',Behaviours:'#DB9046',
Ought:'#BEA1E9',Is:'#D998CE',Want:'#9AADF4',
Valence:'#53C3D8',Dominance:'#7CC591',Arousal:'#57C7B7',
Intentional:'#EC9886',Habitual:'#E1A269',Reactive:'#C8AF5F',
Be:'#7D9DEC',Do:'#C3A1F5',Reason:'#FDA9E4',
Actuality:'#A594D3',Possibility:'#D89FCE',Necessity:'#FEB0BD',
Desire:'#56AADA',Goal:'#9DB0F9',Value:'#DDB6FF',
Pleasant:'#62B19E',Unpleasant:'#70C3D4',Neutral:'#9ECEFE',
Self:'#9BAA46',Situation:'#71CB8D',Others:'#4DE3D9',
Neural:'#6DB474',Bodily:'#48CCBB',Felt:'#62DBFC',
Choice:'#DD7DA2',Planning:'#FA9580',Execution:'#FFB969',
Context:'#E37F76',Repetition:'#EDA15A',Automaticity:'#DECA63',
Orienting:'#DA8A4C',Approach:'#D0B24C',Defence:'#B0D97F'
});
// The key is the SVG filename; labels are the precise authored visual-text meaning,
// not substring matches against ordinary grammar (e.g. "is", "be" or "do").
// Expand this semantic registry when a new feedback SVG uses a Triangles concept.
const FEEDBACK_CONCEPT_LABELS=Object.freeze({
'Purple Book 1095 - Reality Therapy - Feedback.svg':{
'Want':'Want','What do I want?':'Want','Choice and':'Choice','planning':'Planning'
},
'Purple Book 1095 - REBT - Feedback.svg':{
'feeling':'Feelings','or action':'Behaviours'
}
});
const colouredFeedbackCache=new Map();
// SVG presentation transformations. Keep original artwork source unchanged.
function applyFeedbackConceptColours(file,source){
 const labels=FEEDBACK_CONCEPT_LABELS[file];
 if(!labels||!source)return source;
 const key=file+'\u0000'+source;
 if(colouredFeedbackCache.has(key))return colouredFeedbackCache.get(key);
 const doc=new DOMParser().parseFromString(source,'image/svg+xml');
 if(doc.querySelector('parsererror')||doc.documentElement.localName!=='svg')return source;
 let count=0;
 for(const node of doc.querySelectorAll('text')){
   const label=(node.textContent||'').trim().replace(/\s+/g,' ');
   const concept=labels[label];
   if(!concept)continue;
   node.setAttribute('fill',TRIANGLE_CONCEPT_COLOURS[concept]);
   node.setAttribute('data-triangle-concept',concept);
   count++;
 }
 const result=count?new XMLSerializer().serializeToString(doc.documentElement):source;
 colouredFeedbackCache.set(key,result);
 return result;
}
// Feedback art may include legacy unbordered outer panels in browser-local edits.
// Keep every stroked artwork border and remove only near-canvas panels without one.
function stripFeedbackOuterPlate(svg){
 if(!svg||!svg.includes('<rect'))return svg;
 const doc=new DOMParser().parseFromString(svg,'image/svg+xml');
 if(doc.querySelector('parsererror')||doc.documentElement.localName!=='svg')return svg;
 const vb=(doc.documentElement.getAttribute('viewBox')||'').trim().split(/[\s,]+/).map(Number);
 if(vb.length!==4||vb.some(n=>!Number.isFinite(n))||vb[2]<=0||vb[3]<=0)return svg;
 let removed=false;
 for(const rect of [...doc.querySelectorAll('rect')]){
   const n=key=>Number(rect.getAttribute(key)||0);
   const x=n('x'),y=n('y'),w=n('width'),h=n('height');
   const nearCanvas=x<=vb[0]+vb[2]*.08&&y<=vb[1]+vb[3]*.08
     &&w>=vb[2]*.83&&h>=vb[3]*.88;
   // Keep stroked artwork borders. Remove only unbordered outer panels.
   if(nearCanvas&&!rect.hasAttribute('stroke')&&rect.hasAttribute('fill')){
     rect.remove();removed=true;
   }
 }
 return removed?new XMLSerializer().serializeToString(doc.documentElement):svg;
}
// Composed drawings: a slot such as <svg data-source="Feedback/Card.svg" x y width height/>
// shows the current version of another library card, so a changed card appears in every
// drawing that uses it at the next page load. Optional slot attributes: id, data-view
// (part of the card, as a viewBox) and data-label (accessible name).
const SLOT_ATTRIBUTES=new Set(['id','x','y','width','height','data-source','data-view','data-label']);
const itemBySource=new Map(ITEMS.filter(item=>item.sourceUrl).map(item=>[decodeURIComponent(item.sourceUrl.split('?')[0]),item]));
function hasSlots(svg){return Boolean(svg)&&svg.includes('data-source=')}
function slotSources(svg){
 if(!hasSlots(svg))return [];
 const doc=new DOMParser().parseFromString(svg,'image/svg+xml');
 return [...new Set([...doc.querySelectorAll('svg[data-source]')].map(slot=>itemBySource.get(slot.getAttribute('data-source'))).filter(Boolean))];
}
function fillSlots(svg){
 if(!hasSlots(svg))return svg;
 const doc=new DOMParser().parseFromString(svg,'image/svg+xml');
 if(doc.querySelector('parsererror'))return svg;
 [...doc.querySelectorAll('svg[data-source]')].forEach((slot,index)=>{
   const item=itemBySource.get(slot.getAttribute('data-source')),raw=item&&(edits[item.file]||item.svg);
   const card=raw&&!hasSlots(raw)?new DOMParser().parseFromString(currentSvg(item),'image/svg+xml').documentElement:null;
   slot.replaceChildren();
   if(!card||card.localName!=='svg'||card.querySelector('parsererror')){
     const note=doc.createElementNS('http://www.w3.org/2000/svg','text');
     note.setAttribute('x','8');note.setAttribute('y','20');note.setAttribute('font-size','10');note.setAttribute('fill','#e06c75');
     note.textContent='Card not available';slot.append(note);return;
   }
   // Cards share IDs such as "title", so make each ID unique to its slot.
   const prefix=(slot.id||'slot-'+(index+1))+'--',ids=new Set([...card.querySelectorAll('[id]')].map(node=>node.id));
   for(const node of [card,...card.querySelectorAll('*')])for(const attr of [...node.attributes]){
     if(attr.name==='id')attr.value=prefix+attr.value;
     else if(/^aria-(labelledby|describedby)$/.test(attr.name))attr.value=attr.value.split(/\s+/).map(id=>ids.has(id)?prefix+id:id).join(' ');
     else if(/href$/.test(attr.name)&&ids.has(attr.value.slice(1))&&attr.value[0]==='#')attr.value='#'+prefix+attr.value.slice(1);
     else if(attr.value.includes('url(#'))attr.value=attr.value.replace(/url\(#([^)]+)\)/g,(all,id)=>ids.has(id)?`url(#${prefix}${id})`:all);
   }
   for(const attr of card.attributes)if(!SLOT_ATTRIBUTES.has(attr.name)&&!attr.name.startsWith('xmlns'))slot.setAttribute(attr.name,attr.value);
   if(slot.hasAttribute('data-view'))slot.setAttribute('viewBox',slot.getAttribute('data-view'));
   if(slot.hasAttribute('data-label')){slot.removeAttribute('aria-labelledby');slot.setAttribute('aria-label',slot.getAttribute('data-label'))}
   slot.append(...[...card.childNodes].map(node=>doc.importNode(node,true)));
 });
 return new XMLSerializer().serializeToString(doc.documentElement);
}
async function ensureSvg(item){
 await loadSvg(item);
 await Promise.allSettled(slotSources(edits[item.file]||item.svg).map(loadSvg));
}
async function loadSvg(item){
 if(item.svg!==null)return;
 if(!item.svgLoad){
   // no-cache: ask the server for the current version on each page load.
   item.svgLoad=fetch(item.sourceUrl,{cache:'no-cache'}).then(response=>{
     if(!response.ok)throw new Error('Could not load the SVG file');
     return response.text();
   }).then(svg=>{item.svg=svg}).finally(()=>{item.svgLoad=null});
 }
 await item.svgLoad;
}
function currentSvg(item){
 const original=edits[item.file]||item.svg;
 if(hasSlots(original))return fillSlots(original);
 if(!/feedback\.svg$/i.test(item.file))return original;
 return applyFeedbackConceptColours(item.file,stripFeedbackOuterPlate(original));
}
function previewSvg(item){
 const svg=currentSvg(item);
 if(!/etymology\.svg$/i.test(item.file))return svg;
 const ink=bk.value==="#111d2e"||bk.value==="#000000"?"#eef5ff":"#000000";
 return svg.replace(/<svg\\b([^>]*)>/i,(_match,attrs)=>'<svg'+( /\\bfill=/.test(attrs)?attrs:attrs+' fill="'+ink+'"')+'>')
   .replace(/fill="currentColor"/g,'fill="'+ink+'"');
}
function persistStatus(){try{localStorage.setItem('drawings',JSON.stringify(status))}catch(e){}}
function persistEdits(){try{localStorage.setItem('drawing-svg-edits-v2',JSON.stringify(edits));return true}catch(e){alert('The browser could not save this SVG edit. The edit has not been saved.');return false}}
// Workspace construction, navigation controls, and rendering.
const g=document.getElementById('g'),fl=document.getElementById('fl'),q=document.getElementById('q'),st=document.getElementById('st'),jump=document.getElementById('jump'),pt=document.getElementById('pt'),pf=document.getElementById('pf'),bk=document.getElementById('bk'),viewHelp=document.getElementById('viewHelp');
const cardByFile=new Map();
for(const item of ITEMS){
  const c=el('article','c');c.dataset.file=item.file;
  const heading=el('b','',item.title);c.append(heading);
  const meta=el('div','subtitle',downloadFilename(item)+' · '+displayName(item));c.append(meta);
  const stage=el('div','svg-stage'),img=el('img');if(/feedback\.svg$/i.test(item.file))c.dataset.feedback='true';img.alt=item.title;img.loading='lazy';stage.append(img);c.append(stage);
  const actions=el('div','card-actions');
  const mk=(key,label)=>{const b=el('button','btn',label);b.onclick=()=>{status[item.file]=status[item.file]===key?'':key;persistStatus();render()};actions.append(b);return b};
  const ok=mk('ok','Looks good'),fix=mk('fix','Needs fixing'),del=mk('del','Delete');
  const copy=el('button','btn','Copy SVG');copy.onclick=async()=>{try{await ensureSvg(item);await navigator.clipboard.writeText(currentSvg(item));copy.textContent='Copied';setTimeout(()=>copy.textContent='Copy SVG',1100)}catch(e){copy.textContent='Copy blocked'}};actions.append(copy);
  const download=el('button','btn','Download SVG');download.onclick=async()=>{try{await ensureSvg(item)}catch(e){alert('Could not load this SVG.');return}const blob=new Blob([currentSvg(item)],{type:'image/svg+xml'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=downloadFilename(item);a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};actions.append(download);
  const edit=el('button','btn','Edit SVG');edit.onclick=async()=>{try{await ensureSvg(item);openEditor(item)}catch(e){alert('Could not load this SVG.')}};actions.append(edit);
  const actionToggle=el('button','btn compact-actions-toggle','Show actions');actionToggle.type='button';actionToggle.setAttribute('aria-expanded','false');actionToggle.setAttribute('aria-label','Show actions for '+item.title);actionToggle.onclick=()=>{const open=c.classList.toggle('actions-open');actionToggle.setAttribute('aria-expanded',String(open));actionToggle.textContent=open?'Hide actions':'Show actions';actionToggle.setAttribute('aria-label',(open?'Hide':'Show')+' actions for '+item.title)};
  c.append(actionToggle,actions);g.append(c);
  item.card=c;item.img=img;item.ok=ok;item.fix=fix;item.del=del;
  cardByFile.set(item.file,c);
  jump.add(new Option(`${item.title} ${displayName(item)}`,item.file));
}
jump.prepend(new Option('Jump to drawing...',''));jump.value='';
for(const tab of TABS){const b=el('button','filter-btn',tab.label);b.type='button';b.dataset.tab=tab.id;b.onclick=()=>{active=tab.id;render()};(tab.id.startsWith('q')?document.getElementById('questionFilters'):fl).append(b)}
function tabItems(){return ITEMS.filter(item=>matches(item,active))}
function render(){
  const t=q.value.toLowerCase();let shown=0,good=0,total=0;
  for(const item of ITEMS){
    const p=status[item.file]||'';
    const match=matches(item,active)&&(item.file+' '+item.title+' '+item.words).toLowerCase().includes(t)&&(st.value?(p||'none')===st.value:p!=='del');
    item.card.hidden=!match;if(match)shown++;
    if(item.migrated && item.svg===null && (!edits[item.file] || hasSlots(edits[item.file]))){
      item.img.src=item.sourceUrl;
      if(match && !item.previewLoad){
        item.previewLoad=ensureSvg(item).then(()=>{
          item.img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(previewSvg(item));
        }).catch(()=>{}).finally(()=>{item.previewLoad=null});
      }
    }else{
      item.img.src=item.sourceUrl&&!item.migrated&&!edits[item.file]?item.sourceUrl:'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(previewSvg(item));
    }
    for(const [button,key] of [[item.ok,'ok'],[item.fix,'fix'],[item.del,'del']]){button.classList.toggle('active',p===key);if(key==='del')button.textContent=p==='del'?'Restore':'Delete'}
    if(matches(item,active)&&p!=='del'){total++;if(p==='ok')good++}
  }
  for(const b of document.querySelectorAll('.sidebar-nav button[data-tab]')){const selected=b.dataset.tab===active;b.classList.toggle('active',selected);if(selected)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')}
  pt.textContent=good+' / '+total+' look good';pf.style.width=(total?100*good/total:0)+'%';
  const label=TABS.find(t=>t.id===active)?.label||'';
  const hint=active==='combined-people'?'These layouts use the existing People cards as live source slots. The note on each layout says what position and lines mean. Changes to source cards appear on reload.':active.startsWith('q')?'Every SVG identified for this question appears here. The same SVG is shared with its subject tab; saved edits follow it across both views.':active.startsWith('triangle-')?'Triangle materials are grouped here. Triangle Etymology and Triangle People will show any matching triangle SVGs included in this file.':'Browse the artwork in this category. Use search or status to narrow the results.';
  viewHelp.textContent=label+' · '+shown+' visible SVG'+(shown===1?'':'s')+'. '+hint+(active==='feedback'?' · Source version: Feedback clean v4':'');
  let empty=g.querySelector('.empty-state');if(!shown){if(!empty){empty=el('div','empty-state');empty.className='empty-state';g.append(empty)}empty.textContent='No drawings match this view and your current filters. Try clearing the search or choosing All status.'}else if(empty)empty.remove();
}
const sidebar=document.getElementById('librarySidebar'),sidebarToggle=document.getElementById('sidebarToggle');
function setSidebarOpen(open){sidebar.hidden=!open;sidebarToggle.setAttribute('aria-expanded',String(open));sidebarToggle.textContent=open?'◀ Hide sidebar':'▶ Show sidebar'}
sidebarToggle.onclick=()=>setSidebarOpen(sidebar.hidden);
// A mostly horizontal left swipe closes the mobile sidebar; vertical swipes scroll it.
let sidebarTouch=null;
sidebar.addEventListener('touchstart',event=>{if(!window.matchMedia('(max-width: 700px)').matches||event.touches.length!==1||event.target.closest('input, textarea, select')){sidebarTouch=null;return}const touch=event.touches[0];sidebarTouch={x:touch.clientX,y:touch.clientY,id:touch.identifier}},{passive:true});
sidebar.addEventListener('touchend',event=>{if(!sidebarTouch)return;const touch=[...event.changedTouches].find(point=>point.identifier===sidebarTouch.id);if(touch){const dx=touch.clientX-sidebarTouch.x,dy=touch.clientY-sidebarTouch.y;if(dx<=-60&&Math.abs(dx)>Math.abs(dy)*1.4)setSidebarOpen(false)}sidebarTouch=null},{passive:true});
sidebar.addEventListener('touchcancel',()=>{sidebarTouch=null},{passive:true});
function connectChoices(id,select){const buttons=[...document.getElementById(id).querySelectorAll('button')];function sync(){buttons.forEach(button=>{const selected=button.dataset.value===select.value;button.classList.toggle('active',selected);button.setAttribute('aria-pressed',String(selected))})}buttons.forEach(button=>button.onclick=()=>{select.value=button.dataset.value;select.dispatchEvent(new Event('change'));sync()});sync();return sync}
const syncStatus=connectChoices('statusChoices',st);connectChoices('backgroundChoices',bk);
const jumpSearch=document.getElementById('jumpSearch'),jumpResults=document.getElementById('jumpResults');
function renderJumpResults(){jumpResults.replaceChildren();const text=jumpSearch.value.trim().toLowerCase();if(!text){jumpResults.textContent='Type a name to find a drawing.';return}const matches=ITEMS.filter(item=>(item.title+' '+item.file+' '+displayName(item)).toLowerCase().includes(text));for(const item of matches.slice(0,50)){const button=el('button','jump-result',item.title+' · '+displayName(item));button.type='button';button.onclick=()=>{jump.value=item.file;jump.dispatchEvent(new Event('change'));syncStatus()};jumpResults.append(button)}if(!matches.length)jumpResults.textContent='No drawings found.';else if(matches.length>50){const hint=el('p','view-help','Showing first 50 matches. Add more words to narrow the list.');jumpResults.append(hint)}}
jumpSearch.addEventListener('input',renderJumpResults);renderJumpResults();
q.oninput=st.onchange=render;
jump.onchange=()=>{if(!jump.value)return;const item=ITEMS.find(i=>i.file===jump.value);if(!item)return;const n=questionNumber(item);if(n)active='q'+n;else if(item.bookQuestion)active='feedback';q.value='';st.value='';render();item.card.scrollIntoView({block:'center',behavior:'smooth'});jump.value=''};
const layoutButtons=[...document.querySelectorAll('#layoutChoices button')];function setLayout(layout){g.classList.toggle('list',layout==='list');g.classList.toggle('compact-grid',layout==='compact');layoutButtons.forEach(button=>{const selected=button.dataset.layout===layout;button.classList.toggle('active',selected);button.setAttribute('aria-pressed',String(selected))})}layoutButtons.forEach(button=>button.onclick=()=>setLayout(button.dataset.layout));setLayout('grid');
bk.onchange=()=>{const checker=bk.value==='checker';g.style.setProperty('--preview-bg',checker?'#fff':bk.value);g.style.setProperty('--bk',checker?'transparent':bk.value);g.classList.toggle('checker-preview',checker);render()};
document.getElementById('th').onclick=()=>{const r=document.documentElement;r.dataset.theme=r.dataset.theme==='dark'?'light':'dark'};
// Browser-local SVG editor. Save keys are shared across all learning views.
const panel=el('div','edit-panel'),box=el('section','edit-box'),editorTitle=el('h2','', 'Edit SVG');editorTitle.style.margin='0';editorTitle.style.fontSize='16px';
const editorHint=el('p','view-help','Edits are saved in this browser and shared by every tab that shows this SVG.');editorHint.style.margin='0';
const textarea=el('textarea');textarea.setAttribute('aria-label','SVG markup');const editorActions=el('div','edit-actions');
const cancel=el('button','btn','Cancel'),reset=el('button','btn','Restore original'),save=el('button','btn','Save SVG');editorActions.append(reset,cancel,save);box.append(editorTitle,editorHint,textarea,editorActions);panel.append(box);document.body.append(panel);let editing=null;
function openEditor(item){editing=item;editorTitle.textContent='Edit SVG · '+item.title;const raw=edits[item.file]||item.svg;textarea.value=hasSlots(raw)?raw:currentSvg(item);panel.classList.add('open');textarea.focus()}
function closeEditor(){panel.classList.remove('open');editing=null}
cancel.onclick=closeEditor;panel.onclick=e=>{if(e.target===panel)closeEditor()};
reset.onclick=()=>{if(!editing)return;textarea.value=editing.svg};
save.onclick=()=>{if(!editing)return;const value=textarea.value.trim();let doc;try{doc=new DOMParser().parseFromString(value,'image/svg+xml')}catch(e){alert('This SVG could not be parsed.');return}if(doc.querySelector('parsererror')||doc.documentElement?.localName!=='svg'){alert('Please provide valid SVG markup with an <svg> root element.');return}const previous=edits[editing.file];edits[editing.file]=value;if(!persistEdits()){if(previous===undefined)delete edits[editing.file];else edits[editing.file]=previous;return}const file=editing.file;closeEditor();render();if(hasSlots(value))ensureSvg(ITEMS.find(i=>i.file===file)).then(render,()=>{});const card=cardByFile.get(file);if(card)card.scrollIntoView({block:'center',behavior:'smooth'})};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&panel.classList.contains('open'))closeEditor()});
bk.onchange();
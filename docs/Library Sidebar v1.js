/* Canonical sidebar interactions; loaded before Library App v1.js.
 * Structure: index.html. Presentation: Library Styles v1.css.
 * Identity and saved-state keys remain in their original owners.
 */
window.initDrawingLibrarySidebar=function initDrawingLibrarySidebar(ctx){
 const {ITEMS,el,displayName,questionNumber,render,g,q,st,jump,bk,setActive}=ctx;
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
jump.onchange=()=>{if(!jump.value)return;const item=ITEMS.find(i=>i.file===jump.value);if(!item)return;const n=questionNumber(item);if(n)setActive('q'+n);else if(item.bookQuestion)setActive('feedback');q.value='';st.value='';render();item.card.scrollIntoView({block:'center',behavior:'smooth'});jump.value=''};
const layoutButtons=[...document.querySelectorAll('#layoutChoices button')];function setLayout(layout){g.classList.toggle('list',layout==='list');g.classList.toggle('compact-grid',layout==='compact');layoutButtons.forEach(button=>{const selected=button.dataset.layout===layout;button.classList.toggle('active',selected);button.setAttribute('aria-pressed',String(selected))})}layoutButtons.forEach(button=>button.onclick=()=>setLayout(button.dataset.layout));setLayout('grid');
bk.onchange=()=>{const checker=bk.value==='checker';g.style.setProperty('--preview-bg',checker?'#fff':bk.value);g.style.setProperty('--bk',checker?'transparent':bk.value);g.classList.toggle('checker-preview',checker);render()};
document.getElementById('th').onclick=()=>{const r=document.documentElement;r.dataset.theme=r.dataset.theme==='dark'?'light':'dark'};

};

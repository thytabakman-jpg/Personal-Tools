/* Source-derived interactive 3D graph-object previews, independent of SVG Drawing views.
   Data is a published snapshot of ICC-System graph.js; this is NOT the full Triangle renderer. */
const TRIANGLE_3D_OBJECTS=[
 {id:"root",title:"Psychology",kind:"shape",nodes:["Thoughts","Feelings","Behaviours"],edges:[[0,1,"Appraisal"],[1,2,"Affective feedback"],[2,0,"Direction"]]},
 {id:"Thoughts",title:"Thoughts",kind:"shape",nodes:["Ought","Is","Want"],edges:[[0,1,"Discrepancy"],[1,2,"Unfulfilled desire"],[2,0,"Tension"]]}
];
(function(){
 const host=document.getElementById('g');
 if(!host)return;
 const cards=[];
 const radians=n=>n*Math.PI/180;
 function make(obj){
  const card=document.createElement('article');card.className='c triangle3d-card';card.dataset.triangle3d=obj.id;
  const title=document.createElement('b');title.textContent=obj.title;
  const subtitle=document.createElement('div');subtitle.className='subtitle';subtitle.textContent='Interactive 3D graph preview · ICC-System source snapshot · '+obj.id;
  const canvas=document.createElement('canvas');canvas.width=600;canvas.height=360;canvas.style.cssText='display:block;width:100%;height:auto;touch-action:none;cursor:grab;background:#101b2b;border-radius:10px';
  canvas.setAttribute('aria-label','Drag to rotate the '+obj.title+' 3D graph');
  const help=document.createElement('div');help.className='subtitle';help.textContent='Drag to rotate · Reset restores original orientation';
  const reset=document.createElement('button');reset.className='btn';reset.textContent='Reset view';
  const ctx=canvas.getContext('2d');let yaw=.42,pitch=.35,drag=null;
  const points=obj.nodes.map((name,i)=>{const a=2*Math.PI*i/obj.nodes.length-Math.PI/2;return {name,x:Math.cos(a),y:Math.sin(a),z:i%2?.25:-.25}});
  function project(p){
   const x=p.x*Math.cos(yaw)-p.z*Math.sin(yaw),z=p.x*Math.sin(yaw)+p.z*Math.cos(yaw);
   const y=p.y*Math.cos(pitch)-z*Math.sin(pitch),depth=p.y*Math.sin(pitch)+z*Math.cos(pitch);
   const scale=110*3.4/(3.4+depth);
   return {x:300+x*scale,y:180+y*scale,depth};
  }
  function draw(){
   ctx.clearRect(0,0,600,360);const pts=points.map(project);
   ctx.lineWidth=2;ctx.strokeStyle='#91b6e2';
   for(const [a,b,label] of obj.edges){const p=pts[a],q=pts[b];ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();ctx.fillStyle='#d0deed';ctx.font='12px system-ui';ctx.textAlign='center';ctx.fillText(label,(p.x+q.x)/2,(p.y+q.y)/2-8)}
   pts.forEach((p,i)=>{ctx.beginPath();ctx.arc(p.x,p.y,13,0,2*Math.PI);ctx.fillStyle=['#8b7be7','#5dbac4','#e3ad66'][i%3];ctx.fill();ctx.fillStyle='#f3f7ff';ctx.font='bold 15px system-ui';ctx.textAlign='center';ctx.fillText(points[i].name,p.x,p.y-23)});
  }
  canvas.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY};canvas.setPointerCapture(e.pointerId)});
  canvas.addEventListener('pointermove',e=>{if(!drag)return;yaw+=(e.clientX-drag.x)*.012;pitch=Math.max(-1.2,Math.min(1.2,pitch+(e.clientY-drag.y)*.012));drag={x:e.clientX,y:e.clientY};draw()});
  canvas.addEventListener('pointerup',()=>{drag=null});canvas.addEventListener('pointercancel',()=>{drag=null});
  reset.onclick=()=>{yaw=.42;pitch=.35;draw()};
  card.append(title,subtitle,canvas,help,reset);draw();return card;
 }
 for(const obj of TRIANGLE_3D_OBJECTS){const card=make(obj);host.append(card);cards.push({obj,card})}
 window.renderTriangle3DObjects=function(active,query){
  let visible=0;
  for(const {obj,card} of cards){
   const match=active==='3d-layers'&&(obj.title+' '+obj.id+' '+obj.nodes.join(' ')).toLowerCase().includes(query.toLowerCase());
   card.hidden=!match;if(match)visible++;
  }
  return visible;
 };
 // The Library app has already performed its first render before this module loads.
 // Synchronise initial visibility immediately; subsequent tab changes call the bridge.
 window.renderTriangle3DObjects(document.querySelector('.sidebar-nav .filter-btn.active')?.dataset.tab||'',document.getElementById('q')?.value||'');
})();

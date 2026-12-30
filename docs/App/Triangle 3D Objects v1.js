/* Canonical graph-derived component inspector.
 * Source: ICC-System triangle/components/model/graph.js.
 * Layout world coordinates follow triangle/components/runtime/geometry.js coords():
 * [cos(pi/2 + i*2pi/n), 0, sin(pi/2 + i*2pi/n)].
 * This is an isolated component viewer, NOT the complete production renderer.
 */
(function(){
 const host=document.getElementById('g');
 if(!host||typeof TRIANGLE_3D_SOURCE_RECORDS==='undefined')return;
 // === Canonical source records and cached cards ===
 const records=TRIANGLE_3D_SOURCE_RECORDS;
 const spaces=new Map(records.filter(r=>r.kind==='layer').map(r=>[r.space,r]));
 const views=new Map();
 // === Construct one isolated component preview ===
 function build(record){
   const card=document.createElement('article');card.className='c triangle3d-card';card.dataset.triangle3d=record.id;
   const heading=document.createElement('b');heading.textContent=record.title;
   const detail=document.createElement('div');detail.className='subtitle';
   detail.textContent=record.space+' · '+record.kind+' · ICC-System graph source';
   if(record.kind==='glyph'||record.kind==='transition'){
     const info=document.createElement('div');info.className='subtitle';
     info.textContent=record.kind==='glyph'
       ?'Native reviewed terminal glyph in ICC-System. The production Canvas symbol has not been exported; no substitute artwork is displayed.'
       :'Native motion path in ICC-System. Animation is not yet exported; no substitute transition is displayed.';
     const owner=document.createElement('code');owner.textContent=record.source;
     card.append(heading,detail,info,owner);
     return card;
   }
   const canvas=document.createElement('canvas');canvas.width=500;canvas.height=300;
   canvas.style.cssText='display:block;width:100%;height:auto;touch-action:none;cursor:grab;border-radius:8px;background:#101b2b';
   canvas.setAttribute('aria-label','Rotate '+record.title+' component preview');
   const reset=document.createElement('button');reset.type='button';reset.className='btn';reset.textContent='Reset rotation';
   const ctx=canvas.getContext('2d');let yaw=.35,pitch=.55,drag=null;
   const group=spaces.get(record.space);const nodes=group?.nodes||[];
   // Model-space nodes are projected independently of the production renderer.
   const world=nodes.map((name,i)=>{const a=Math.PI/2+i*2*Math.PI/nodes.length;return {name,x:Math.cos(a),y:0,z:Math.sin(a)}});
   const proj=p=>{const x=p.x*Math.cos(yaw)-p.z*Math.sin(yaw),z=p.x*Math.sin(yaw)+p.z*Math.cos(yaw);
     const y=p.y*Math.cos(pitch)-z*Math.sin(pitch),depth=p.y*Math.sin(pitch)+z*Math.cos(pitch);
     const scale=95*4.8/(4.8+depth);return {x:250+x*scale,y:150+y*scale}};
   const edgeKey=e=>e.a+'|'+e.b;
   // === Preview drawing: edges first, then labelled nodes ===
   function draw(){
     if(!ctx)return;ctx.clearRect(0,0,500,300);
     const pts=world.map(proj), edges=group?.edges||[];
     for(const e of edges){
       if(record.kind==='terminal'&&e.a!==record.node&&e.b!==record.node)continue;
       if(record.kind==='line'&&edgeKey(e)!==edgeKey(record.edge))continue;
       const a=nodes.indexOf(e.a),b=nodes.indexOf(e.b);if(a<0||b<0)continue;
       ctx.strokeStyle='#91b6e2';ctx.lineWidth=record.kind==='line'?4:2;ctx.beginPath();
       ctx.moveTo(pts[a].x,pts[a].y);ctx.lineTo(pts[b].x,pts[b].y);ctx.stroke();
       if(record.kind==='line'){ctx.fillStyle='#e6f0ff';ctx.textAlign='center';ctx.font='13px system-ui';ctx.fillText(e.label,(pts[a].x+pts[b].x)/2,(pts[a].y+pts[b].y)/2-10)}
     }
     pts.forEach((p,i)=>{if(record.kind==='terminal'&&nodes[i]!==record.node)return;
       if(record.kind==='line'&&nodes[i]!==record.edge.a&&nodes[i]!==record.edge.b)return;
       ctx.fillStyle=['#8b7be7','#5dbac4','#e3ad66'][i%3];ctx.beginPath();ctx.arc(p.x,p.y,10,0,Math.PI*2);ctx.fill();
       ctx.fillStyle='#f3f7ff';ctx.textAlign='center';ctx.font='bold 13px system-ui';ctx.fillText(nodes[i],p.x,p.y-17)});
   }
   // === Pointer rotation and camera reset ===
   canvas.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY};canvas.setPointerCapture(e.pointerId)});
   canvas.addEventListener('pointermove',e=>{if(!drag)return;yaw+=(e.clientX-drag.x)*.012;pitch=Math.max(-1.3,Math.min(1.3,pitch+(e.clientY-drag.y)*.012));drag={x:e.clientX,y:e.clientY};draw()});
   canvas.addEventListener('pointerup',()=>drag=null);canvas.addEventListener('pointercancel',()=>drag=null);
   reset.onclick=()=>{yaw=.35;pitch=.55;draw()};
   card.append(heading,detail,canvas,reset);draw();return card;
 }
 // === Public filtering and lazy card creation ===
 window.renderTriangle3DObjects=function(active,query){
   const is3d=active.startsWith('3d-');let shown=0;
   const term=(query||'').toLowerCase();
   for(const record of records){
     const match=is3d&&record.categories.includes(active)&&(record.title+' '+record.space+' '+record.id).toLowerCase().includes(term);
     let card=views.get(record.id);
     if(match&&!card){card=build(record);views.set(record.id,card);host.append(card)}
     if(card)card.hidden=!match;
     if(match)shown++;
   }
   return shown;
 };
 window.renderTriangle3DObjects('', '');
})();

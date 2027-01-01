/* ===== education/motion-lab.js ===== */
// Recovered Dec 7 reference experiment. This lab is isolated from live camera/settings.
// Screen-plane reference: stationary equilateral parent, tilt 90°, vertical offset 40, radius 66.
function motionLabSvg(phase,tilt,offset,radius,variant){
 const s=teachingSvg(variant==='reference'?'Recovered edge-on reference':'Scaled live proportions in a stationary face-on parent',420,340);
 const points=[[210,85],[70,327.49],[350,327.49]];
 s.append(diagramEl('polygon',{points:points.map(p=>p.join(',')).join(' '),fill:'#302445',stroke:color('Thoughts'),'stroke-width':2,'data-lab-parent':'true'}));
 // Equilateral parent circumradius = side length / sqrt(3).
 const sideLength=points[2][0]-points[1][0];
 const parentRadius=sideLength/Math.sqrt(3);
 const cy=points[0][1]+(variant==='reference'?offset:parentRadius*childInset/100);
 const r=variant==='reference'?radius:parentRadius*childSize/100;
 const tiltRadians=tilt*Math.PI/180,verticalProjection=Math.cos(tiltRadians);
 const edge=Math.abs(verticalProjection)<1e-5;
 // Project three vertices at equally spaced angles onto the screen plane.
 const vertexCount=points.length, angleStep=360/vertexCount;
 const pts=points.map((_,i)=>{
  const angle=(phase+i*angleStep)*Math.PI/180;
  return {i,x:points[0][0]+r*Math.sin(angle),y:cy-r*Math.cos(angle)*verticalProjection};
 });
 const sorted=[...pts].sort((a,b)=>a.x-b.x||a.i-b.i),lo=sorted[0],hi=sorted[2];
 const [a,b,c]=pts;
 const doubleArea=Math.abs((b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x));
 const edgeLengths=pts.map((q,i)=>Math.hypot(q.x-pts[(i+1)%pts.length].x,q.y-pts[(i+1)%pts.length].y));
 // Altitude relative to the longest edge = twice projected area / edge length.
 const altitude=doubleArea/Math.max(1e-9,...edgeLengths);
 const face=ease(clamp(altitude/3,0,1));
 s.append(diagramEl('line',{x1:210,y1:85,x2:210,y2:cy,stroke:'#94a9c6','stroke-width':1,opacity:.45,'data-lab-guide':'true'}));
 s.append(diagramEl('line',{x1:lo.x,y1:lo.y,x2:hi.x,y2:hi.y,stroke:'#6be7d4','stroke-width':3,opacity:1-face}));
 s.append(diagramEl('polygon',{points:pts.map(p=>`${p.x},${p.y}`).join(' '),fill:'#295c65',stroke:'#6be7d4','stroke-width':2,opacity:face}));
 for(const p of pts){const extreme=p===lo||p===hi,show=!edge||extreme;const g=diagramEl('g',{'data-lab-vertex':'ABC'[p.i],visibility:show?'visible':'hidden',opacity:extreme?1:face});g.append(diagramEl('circle',{cx:p.x,cy:p.y,r:4,fill:['#d4fff7','#59e0c5','#60b6ed'][p.i]}),diagramEl('text',{x:210+(p.i-1)*52,y:38,'text-anchor':'middle',fill:['#d4fff7','#59e0c5','#60b6ed'][p.i],'font-size':12},'ABC'[p.i]));s.append(g);}
 s.append(diagramEl('circle',{cx:210,cy,r:2.5,fill:'#ecc78c','data-lab-pivot':'true'}));return s;
}
function openMotionLab(){
 const d=$('motionLabDialog'),body=$('motionLabBody');body.replaceChildren();let phase=0,tilt=90,offset=40,radius=66,playing=false,last=0,frame=0,drag=null;
 const grid=make('div','motion-lab-grid'),a=make('section',''),b=make('section',''),ref=make('div',''),live=make('div',''),status=make('p','small-muted');status.setAttribute('role','status');
 a.append(make('h3','','Recovered reference (90° / 40)'),ref);b.append(make('h3','','Current live size and inset'),live);grid.append(a,b);body.append(grid);
 const sliders=make('div','motion-lab-controls');const fields={};
 function syncSVG(host,fresh){const existing=host.firstElementChild;if(!existing){host.append(fresh);return;}const patch=(a,b)=>{for(const attr of [...a.attributes])if(!b.hasAttribute(attr.name))a.removeAttribute(attr.name);for(const attr of [...b.attributes])if(a.getAttribute(attr.name)!==attr.value)a.setAttribute(attr.name,attr.value);for(let j=0;j<b.children.length;j++)patch(a.children[j],b.children[j]);};patch(existing,fresh);}
 function redraw(){syncSVG(ref,motionLabSvg(phase,tilt,offset,radius,'reference'));syncSVG(live,motionLabSvg(phase,tilt,offset,radius,'live'));fields.phase.value=Math.round(phase)%360;status.textContent=`Spin ${Math.round(phase)%360}° · Tilt ${tilt}° · Reference offset ${offset} · Live inset ${childInset}% · Live size ${childSize}%`;}
 function slider(key,label,min,max,value,fn){const l=make('label','',label),i=document.createElement('input');i.type='range';i.min=min;i.max=max;i.value=value;i.setAttribute('aria-label',label);i.dataset.labControl=key;i.oninput=()=>{playing=false;play.textContent='Play rotation';fn(Number(i.value));redraw();};fields[key]=i;l.append(i);sliders.append(l);}
 slider('phase','Spin angle',0,359,0,v=>phase=v);slider('tilt','Tilt angle',0,180,90,v=>tilt=v);slider('offset','Reference vertical position',-10,160,40,v=>offset=v);slider('radius','Reference radius',20,100,66,v=>radius=v);
 const actions=make('div','lens-buttons'),play=button('Play rotation',()=>{playing=!playing;play.textContent=playing?'Pause rotation':'Play rotation';last=performance.now();},'');actions.append(play,button('Advance 30°',()=>{playing=false;play.textContent='Play rotation';phase=(phase+30)%360;redraw();},''),button('Restore reference',()=>{playing=false;play.textContent='Play rotation';phase=0;tilt=90;offset=40;radius=66;fields.tilt.value=tilt;fields.offset.value=offset;fields.radius.value=radius;redraw();},''));
 body.append(status,actions,sliders,make('p','small-muted','Both parents are stationary. At 90° the child plane projects onto a line: only the two extreme vertices are drawn. The right panel illustrates the current parent-relative proportions at a face-on camera, not an arbitrary-angle perspective. The lab does not change live settings.'));
 for(const el of [ref,live]){el.style.touchAction='none';el.onpointerdown=e=>{if(drag)return;playing=false;play.textContent='Play rotation';drag={id:e.pointerId,x:e.clientX,phase};el.setPointerCapture(e.pointerId);};el.onpointermove=e=>{if(drag?.id!==e.pointerId)return;phase=((drag.phase+(e.clientX-drag.x)*1.5)%360+360)%360;redraw();};el.onpointerup=el.onpointercancel=el.onlostpointercapture=e=>{if(drag?.id===e.pointerId)drag=null;};}
 function tick(now){if(!d.open)return;if(playing){phase=(phase+Math.min(.05,(now-last)/1000)*20)%360;redraw();}last=now;frame=requestAnimationFrame(tick);}
 d.onclose=()=>{playing=false;cancelAnimationFrame(frame);$('motionLab').focus();};$('closeMotionLab').onclick=()=>d.close();d.showModal();redraw();frame=requestAnimationFrame(tick);
}
$('motionLab').onclick=openMotionLab;



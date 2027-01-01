/*
 * AI architecture map: map/occupancy.js
 * Purpose: Map and regular-stage occupancy measurement.
 * Entry points: regularBaseOccupancy, mapFitBox, mapViewportMetrics, mapBaseMetrics.
 * Dependencies: map.js supplies SVG geometry; camera.js owns map camera state; geometry.js supplies Canvas alpha spans.
 * Invariant: Raster measurement includes labels and glyphs; preserve state restoration after temporary measurements.
 * This module is concatenated into the shared Triangle runtime in manifest order.
 */
/* Full Triangle occupancy and fit calculations.
 * Loaded after map.js and before camera.js in the shared script scope.
 * Calls into the camera's map state at runtime; no duplicate state is introduced.
 */
// === Camera occupancy and fit calculations ===
function regularBaseOccupancy(k){
 // Measure the actual Regular canvas drawing at unit zoom, including child triangles,
 // terminal glyphs and every rendered word. This avoids comparing SVG labels with
 // a Regular triangle measured from vertices alone.
 const nav=triangleInputMapBridge.snapshot(),saved={path:nav.path,yaw,pitch,zoom,xray,panX,panY,selected:nav.selected,selectedRelation:nav.selectedRelation,transition,leafTransition};
 const oldCurrent=nav.current,targetCamera=cameraFor(k);let result=null;
 try{
  triangleInputMapBridge.setPath(pathTo(k));yaw=targetCamera.yaw;pitch=targetCamera.pitch;zoom=1;xray=targetCamera.xray;panX=0;panY=0;
  if(oldCurrent!==k)triangleInputMapBridge.setSelection(null,null);
  transition=null;leafTransition=null;
  ctx.clearRect(0,0,W,H);drawCurrent(false);
  const image=ctx.getImageData(0,0,C.width,C.height);let minX=C.width,minY=C.height,maxX=0,maxY=0;
  forEachAlphaSpan(image.data,C.width,C.height,9,(y,left,right)=>{
   minX=Math.min(minX,left);maxX=Math.max(maxX,right);minY=Math.min(minY,y);maxY=y+1;
  });
  if(maxX>minX&&maxY>minY){const sx=C.width/Math.max(1,W),sy=C.height/Math.max(1,H),width=(maxX-minX)/sx,height=(maxY-minY)/sy;result=Math.max(width/Math.max(1,W),height/Math.max(1,H-112));}
 }catch(e){
  // Approximate fallback if pixels cannot be sampled: use projected vertices plus apex, not text/glyph bounds.
  const cam={...view(),zoom:1,panX:0,panY:0},pts=coords(k,cam),apex=project([0,-1.33,0],cam);
  if(pts[0]?.centreShift){apex.x+=pts[0].centreShift.x;apex.y+=pts[0].centreShift.y;}
  const all=[...pts,apex],xs=all.map(p=>p.x),ys=all.map(p=>p.y);
  result=Math.max((Math.max(...xs)-Math.min(...xs))/Math.max(1,W),(Math.max(...ys)-Math.min(...ys))/Math.max(1,H-112),1e-6);
 }finally{
  triangleInputMapBridge.restoreNavigation(saved);yaw=saved.yaw;pitch=saved.pitch;zoom=saved.zoom;xray=saved.xray;panX=saved.panX;panY=saved.panY;transition=saved.transition;leafTransition=saved.leafTransition;
  ctx.clearRect(0,0,W,H);drawCurrent(false);
 }
 return Math.max(result||1e-6,1e-6);
}
function mapFitBox(k,depth){
 const key=JSON.stringify([k,depth]),cached=mapFitBoxes.get(key);if(cached)return cached;
 const ks=visibleMapGroups(k,depth),pts=[...ks].filter(x=>originalMap[x]).flatMap(x=>originalMap[x]);
 if(!pts.length){const c=k==='all'?rootCentre:mapCentres[k]||rootCentre;const box={x:c[0],y:c[1],r:300,pad:140,pts:[[c[0]-150,c[1]-150],[c[0]+150,c[1]+150]]};mapFitBoxes.set(key,box);return box;}
 const left=Math.min(...pts.map(p=>p[0])),right=Math.max(...pts.map(p=>p[0])),top=Math.min(...pts.map(p=>p[1])),bottom=Math.max(...pts.map(p=>p[1]));
 const box={x:(left+right)/2,y:(top+bottom)/2,r:Math.max(right-left,bottom-top)/2+(k==='all'?105:depth>1?100:85),pad:k==='all'?155:140,pts};mapFitBoxes.set(key,box);return box;
}
function mapViewportMetrics(r=mapViewport.getBoundingClientRect()){
 const top=64,bottom=48;
 const height=Math.max(1,r.height-top-bottom);
 // The translation is the content-band midpoint minus the full viewport midpoint.
 const contentCentreY=(top+(r.height-bottom))/2;
 const viewportCentreY=r.height/2;
 return {width:Math.max(1,r.width),height,offsetY:contentCentreY-viewportCentreY,fullWidth:Math.max(1,r.width),fullHeight:Math.max(1,r.height)};
}
function mapExtents(box,angle){
 const radians=angle*Math.PI/180,cos=Math.cos(radians),sin=Math.sin(radians);
 let dx=0,dy=0;
 // Half-extents are the maxima of the absolute rotated coordinates about the box centre.
 for(const p of box.pts){
  const x=p[0]-box.x,y=p[1]-box.y;
  const rotatedX=x*cos-y*sin,rotatedY=x*sin+y*cos;
  dx=Math.max(dx,Math.abs(rotatedX));
  dy=Math.max(dy,Math.abs(rotatedY));
 }
 return {dx,dy};
}
// Maximal uniform scale fitting both padded rotated extents into the viewport.
function mapFitScale(box,angle,m){
 const {dx,dy}=mapExtents(box,angle);
 return Math.min(m.width/(2*(dx+box.pad)),m.height/(2*(dy+box.pad)));
}
function measureMapOccupancy(k,depth,m){
 const rects=[...visibleMapGroups(k,depth)].map(key=>mapGroups.get(key)?.getBoundingClientRect()).filter(q=>q&&q.width+q.height>0);
 if(!rects.length)return null;
 const left=Math.min(...rects.map(q=>q.left)),right=Math.max(...rects.map(q=>q.right)),top=Math.min(...rects.map(q=>q.top)),bottom=Math.max(...rects.map(q=>q.bottom));
 return Math.max((right-left)/m.width,(bottom-top)/m.height);
}
function mapBaseMetrics(k=mapScope,depth=mapDepth,angle=mapAngle,renderPass=null){
 const r=renderPass?.rect??mapViewport.getBoundingClientRect(),m=renderPass?.metrics??mapViewportMetrics(r),box=mapFitBox(k,depth);
 const fit=mapFitScale(box,angle,m);
 const host=$('mapSvg');
 // A standalone measurement restores the scene. A render pass immediately writes the final camera, so restoring the intermediate camera is redundant.
 const old=renderPass?null:{transform:mapScene.getAttribute('transform'),width:host.style.width,height:host.style.height,viewBox:mapSvg.getAttribute('viewBox')};
 host.style.width=r.width+'px';host.style.height=r.height+'px';mapSvg.setAttribute('viewBox',`${-r.width/2} ${-r.height/2} ${r.width} ${r.height}`);
 updateMapTextOrientation(angle);
 updateMapPortals(fit,angle,false);
 mapScene.setAttribute('transform',`translate(${mapPanX} ${mapPanY+m.offsetY}) scale(${fit}) rotate(${angle}) translate(${-box.x} ${-box.y})`);
 let occ=measureMapOccupancy(k,depth,m)??1e-6,measuredFit=fit;
 // If measured group occupancy exceeds the safe viewport, apply one shrink correction and remeasure; this is not a guaranteed exact fit.
 const correction=1/Math.max(1,occ);
 if(correction<.995){
  const adjusted=fit*correction*.985;measuredFit=adjusted;
  mapScene.setAttribute('transform',`translate(${mapPanX} ${mapPanY+m.offsetY}) scale(${adjusted}) rotate(${angle}) translate(${-box.x} ${-box.y})`);
  occ=measureMapOccupancy(k,depth,m)??occ;
 }
 if(old){
  if(old.transform===null)mapScene.removeAttribute('transform');else mapScene.setAttribute('transform',old.transform);
  host.style.width=old.width;host.style.height=old.height;
  if(old.viewBox===null)mapSvg.removeAttribute('viewBox');else mapSvg.setAttribute('viewBox',old.viewBox);
 }
 return {occupancy:Math.max(occ,1e-6),fit:measuredFit,correction:measuredFit/fit};
}
function mapBaseOccupancy(k=mapScope,depth=mapDepth,angle=mapAngle){return mapBaseMetrics(k,depth,angle).occupancy;}

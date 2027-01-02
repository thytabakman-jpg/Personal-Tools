/* Relationship glyph paths, sampling and painting for the native scene.
 * Loaded after geometry.js; shared camera and drawing bindings stay there. */
// === Relationship path sampling ===
// Flatten authored normalized SVG paths once; disconnected strokes remain disconnected.
// The sampler supports every command in this glyph family, including reflected Q/T
// controls and endpoint-parameterized elliptical arcs. No DOM path-length queries.
const relationPolylineCache=new Map();
function relationPolylines(d){
 if(relationPolylineCache.has(d))return relationPolylineCache.get(d);
 // Reject unparsed characters rather than silently altering authored geometry.
 // SVG permits comma/whitespace separators and adjacent signed numbers.
 const tokenPattern=/[a-zA-Z]|[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:e[-+]?\d+)?/gi;
 const tokens=[];
 let cursor=0,match;
 while((match=tokenPattern.exec(d))!==null){
  if(/[^,\s]/.test(d.slice(cursor,match.index)))throw Error('Invalid relation path: unexpected token');
  tokens.push(match[0]);
  cursor=tokenPattern.lastIndex;
 }
 if(/[^,\s]/.test(d.slice(cursor)))throw Error('Invalid relation path: trailing token');
 const lines=[];let line=[],i=0,cmd='',x=0,y=0,start=[0,0],control=null,previous='';
 const number = () => {
  const token = tokens[i++];
  if (token === undefined || /^[a-z]$/i.test(token)) {
   throw Error('Invalid relation path: missing numeric parameter');
  }
  const value = Number(token);
  if (!Number.isFinite(value)) {
   throw Error('Invalid relation path: non-finite numeric parameter');
  }
  return value;
 };
 const point=(xx,yy)=>{x=xx;y=yy;line.push([x,y]);};
 const flush=()=>{if(line.length)lines.push(line);line=[];};
 while(i<tokens.length){
  if(/^[a-z]$/i.test(tokens[i]))cmd=tokens[i++];
  if(!cmd)throw Error('Invalid relation path: expected command');
  const relative=cmd===cmd.toLowerCase(),op=cmd.toUpperCase(),ox=x,oy=y;
  if(op==='Z'){
   // Closing a path is a segment back to its subpath start. A subsequent
   // relative command starts at that start point, per SVG path semantics.
   point(...start);control=null;previous=op;cmd='';continue;
  }

  if(op==='M'||op==='L'){
   let xx=number(),yy=number();if(relative){xx+=ox;yy+=oy;}
   if(op==='M'){flush();start=[xx,yy];}point(xx,yy);control=null;
   if(op==='M')cmd=relative?'l':'L';
  }else if(op==='H'){point(number()+(relative?ox:0),oy);control=null;
  }else if(op==='V'){point(ox,number()+(relative?oy:0));control=null;
  }else if(op==='Q'||op==='T'){
   let cx,cy;if(op==='Q'){cx=number();cy=number();if(relative){cx+=ox;cy+=oy;}}
   else{cx=control&&['Q','T'].includes(previous)?2*ox-control[0]:ox;cy=control&&['Q','T'].includes(previous)?2*oy-control[1]:oy;}
   let ex=number(),ey=number();if(relative){ex+=ox;ey+=oy;}
   for(let n=1;n<=16;n++){const t=n/16,v=1-t;point(v*v*ox+2*v*t*cx+t*t*ex,v*v*oy+2*v*t*cy+t*t*ey);}control=[cx,cy];
  }else if(op==='A'){
   let rx=Math.abs(number()),ry=Math.abs(number());const phi=number()*Math.PI/180,large=number(),sweep=number();let ex=number(),ey=number();if(relative){ex+=ox;ey+=oy;}
   if(!rx||!ry||Math.hypot(ex-ox,ey-oy)<1e-10){point(ex,ey);}
   else{
    const co=Math.cos(phi),si=Math.sin(phi),dx=(ox-ex)/2,dy=(oy-ey)/2,xp=co*dx+si*dy,yp=-si*dx+co*dy;
    const scale=Math.sqrt(xp*xp/(rx*rx)+yp*yp/(ry*ry));if(scale>1){rx*=scale;ry*=scale;}
    const denominator=rx*rx*yp*yp+ry*ry*xp*xp;
    const factor=(large===sweep?-1:1)*Math.sqrt(Math.max(0,(rx*rx*ry*ry-denominator)/Math.max(denominator,1e-20)));
    const cxp=factor*rx*yp/ry,cyp=-factor*ry*xp/rx,cx=co*cxp-si*cyp+(ox+ex)/2,cy=si*cxp+co*cyp+(oy+ey)/2;
    const a=Math.atan2((yp-cyp)/ry,(xp-cxp)/rx),b=Math.atan2((-yp-cyp)/ry,(-xp-cxp)/rx);let delta=b-a;
    if(sweep&&delta<0)delta+=2*Math.PI;if(!sweep&&delta>0)delta-=2*Math.PI;
    for(let n=1;n<=24;n++){const theta=a+delta*n/24;point(cx+co*rx*Math.cos(theta)-si*ry*Math.sin(theta),cy+si*rx*Math.cos(theta)+co*ry*Math.sin(theta));}
   }control=null;
  }else throw Error('Unsupported relation path command '+op);
  previous=op;
 }
 flush();const segments=[];let length=0;
 for(const points of lines)for(let j=1;j<points.length;j++){
  const a=points[j-1],b=points[j],size=Math.hypot(b[0]-a[0],b[1]-a[1]);if(!size)continue;
  segments.push({a,b,start:length,size});length+=size;
 }
 const result={lines,segments,length};
 // Dynamic geometry is bounded, not retained once per animation frame forever.
 if(relationPolylineCache.size>=256)relationPolylineCache.delete(relationPolylineCache.keys().next().value);
 relationPolylineCache.set(d,result);return result;
}
// Arc-length segments are ordered. This shared lower-bound lookup is used
// by both point sampling and partial-stroke rendering.
function relationSegmentIndex(segments,distance){
 let low=0,high=segments.length;
 while(low<high){
  const mid=(low+high)>>>1;
  if(segments[mid].start+segments[mid].size<distance)low=mid+1;
  else high=mid;
 }
 return low;
}
function relationStrokeInterval(d,from,to){
 const path=relationPolylines(d),lo=motionUnit(Math.min(from,to))*path.length,hi=motionUnit(Math.max(from,to))*path.length;
 const result=[];if(hi-lo<1e-8)return result;
 for(let i=relationSegmentIndex(path.segments,lo);i<path.segments.length;i++){
  const s=path.segments[i];
  if(s.start>=hi)break;
  const a=Math.max(lo,s.start),b=Math.min(hi,s.start+s.size);if(b<=a)continue;
  const point=t=>[s.a[0]+(s.b[0]-s.a[0])*t,s.a[1]+(s.b[1]-s.a[1])*t];
  result.push([point((a-s.start)/s.size),point((b-s.start)/s.size)]);
 }return result;
}
function relationPathPoint(d,unit){
 const path=relationPolylines(d),at=motionUnit(unit)*path.length;
 if(!path.segments.length)return null;
 const s=path.segments[Math.min(relationSegmentIndex(path.segments,at),path.segments.length-1)];
 const t=motionUnit((at-s.start)/s.size);return [s.a[0]+(s.b[0]-s.a[0])*t,s.a[1]+(s.b[1]-s.a[1])*t];
}
function relationSignalPath(points) {
    return points.map(path => path.map((point, index) => {
        const command = index ? 'L' : 'M';
        return command + point.map(value => value.toFixed(4)).join(' ');
    }).join(' ')).join(' ');
}
function relationWave(amplitude,crest,gate=null,from=-1,to=1){
 const points=[];for(let n=0;n<=40;n++){
  const x=from+(to-from)*n/40;const envelope=Math.exp(-Math.pow((x-crest)/.27,2));
  const a=amplitude*(gate!==null&&x>0?gate:1);points.push([x,-a*envelope*Math.sin((x-crest)*11)]);
 }return points.map((p,i)=>(i?'L':'M')+p.map(x=>x.toFixed(4)).join(' ')).join(' ');
}
// === Relationship glyph painting ===
const relationGlyphCache=new Map();
function relationGlyphPaths(label){return RELATION_GLYPH_PATHS[label]||null;}
// Projected length and model-space radius cap share the camera factor.
function relationGlyphRadius(length,zoomFactor=1){return Math.min(length*.115,zoomFactor*Math.max(9,Math.min(18,sceneScale()*.065)));}
function drawRelationGlyph(owner,record,a,b,hot=false,zoomFactor=a.sceneCamera?.zoom??1){
 if(owner==='root'||!links)return null;
 const paths=relationGlyphPaths(record.label);
 if(!paths||typeof Path2D==='undefined')return null;
 const length=Math.hypot(b.x-a.x,b.y-a.y);
 if(length<48)return null;
 const r=relationGlyphRadius(length,zoomFactor);
 const at={x:(a.x+b.x)/2,y:(a.y+b.y)/2};
 ctx.save();
 ctx.translate(at.x,at.y);
 const first=a.n&&a.n!==record.a?b:a,last=first===a?b:a;
 const angle=Math.atan2(last.y-first.y,last.x-first.x);
 ctx.rotate(angle);ctx.scale(r,r);
 const inherited=ctx.globalAlpha;
 ctx.lineCap='round';ctx.lineJoin='round';
 // Frame evaluation owns animation semantics; this function only paints the
 // resulting paths and traces into the current transformed Canvas space.
 const frame=relationGlyphFrame(record.label,motionSeconds(),reduced);
 for(let i=0;i<frame.length;i++){
  const m=frame[i];ctx.save();ctx.translate(m.x,m.y);ctx.scale(m.sx,m.sy);
  const colour=displayConceptColour(i?record.b:record.a);
  ctx.strokeStyle=colour;ctx.fillStyle=colour;
  ctx.globalAlpha=inherited*m.opacity;ctx.lineWidth=hot?.17:(i?.14:.12);
  // Cache only unchanged silhouettes; deforming paths have frame-local lifetime.
  const key=record.label+':'+i;let cached=relationGlyphCache.get(key);
  if(!cached||cached.d!==m.d){cached={d:m.d,path:new Path2D(m.d)};relationGlyphCache.set(key,cached);}
  ctx.stroke(cached.path);
  for(const trace of m.traces){
   ctx.globalAlpha=inherited*trace.opacity;ctx.lineWidth=hot?.25:.21;
   ctx.beginPath();for(const [a,b] of trace.segments){ctx.moveTo(...a);ctx.lineTo(...b);}ctx.stroke();
  }
  for(const light of m.lights){
   ctx.globalAlpha=inherited*light.opacity;ctx.strokeStyle=colour;ctx.lineWidth=hot?.34:.29;ctx.beginPath();for(const [from,to] of light.segments){ctx.moveTo(...from);ctx.lineTo(...to);}ctx.stroke();
  }
  ctx.restore();
 }
 ctx.restore();
 return {...at,tw:r*1.85,hh:r*1.5,angle,visible:true};
}


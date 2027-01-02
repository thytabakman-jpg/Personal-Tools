/* Diagram and SVG ownership map
 * 1. sgDiagramSpec: validate structured diagram records and path geometry.
 * 2. sgSvgDimensions, sgSvgActiveTag, sgSvgAttributeAllowed: shared passive-SVG guards.
 * 3. sgNativeSvg: validate native SVG source without rewriting geometry.
 * 4. sgStoredDiagram: choose the structured or native validation contract.
 * 5. sgLibraryFile, sgLibrarySvg: load and compose published library artwork.
 * 6. sgNativeSvgFrame: display a validated SVG in an isolated frame.
 * Boundary: preserve SVG sanitisation, source bytes, ID rewriting and fallback semantics.
 * The first four sections are validation; the last two are browser/library integration.
 */
// === Structured diagram validation: record, attributes, paths ===
function sgDiagramSpec(value){
 const record=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
 const exact=(x,k)=>record(x)&&Object.keys(x).sort().join(',')===k.slice().sort().join(',');
 const num=x=>typeof x==='number'&&Number.isFinite(x)&&Math.abs(x)<=20000;
 const plain=x=>typeof x==='string'&&x.length>0&&x.length<=500&&!/[<>\u0000-\u001f]/u.test(x);
 const colour=x=>typeof x==='string'&&/^(?:#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})|currentColor|none|black|white|transparent)$/.test(x);
 const fail=kind=>{throw Error('invalid_diagram_'+kind)};
 function tokens(text,commands){
  if(typeof text!=='string'||!text.length||text.length>6000)fail('geometry');
  const pattern=commands?/[MmZzLlHhVvCcSsQqTtAa]|[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?/y:/[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?/y;
  const out=[];let i=0,comma=false;
  while(i<text.length){
   if(/\s/.test(text[i])){i++;continue;}
   if(text[i]===','){if(comma||!out.length||typeof out.at(-1)!=='number')fail('geometry');comma=true;i++;continue;}
   pattern.lastIndex=i;const m=pattern.exec(text);if(!m)fail('geometry');
   const t=m[0],v=/^[A-Za-z]$/.test(t)?t:Number(t);
   if(typeof v==='number'?!num(v):comma)fail('geometry');
   out.push(v);i=pattern.lastIndex;comma=false;
  }
  if(comma||!out.length)fail('geometry');return out;
 }
 function path(v){
  const ts=tokens(v,true),counts={M:2,L:2,H:1,V:1,C:6,S:4,Q:4,T:2,A:7,Z:0};
  if(typeof ts[0]!=='string'||ts[0].toUpperCase()!=='M')fail('path');
  let i=0;
  while(i<ts.length){
   const command=ts[i++];if(typeof command!=='string')fail('path');
   const key=command.toUpperCase(),arity=counts[key];let count=0;
   while(i<ts.length&&typeof ts[i]==='number'){
    // One complete segment occupies [i, segmentEnd), with exactly arity parameters.
    const segmentEnd=i+arity;
    if(!arity||segmentEnd>ts.length||!ts.slice(i,segmentEnd).every(num))fail('path');
    if(key==='A'&&(ts[i]<0||ts[i+1]<0||![0,1].includes(ts[i+3])||![0,1].includes(ts[i+4])))fail('path');
    i=segmentEnd;count++;
   }
   if(arity&&!count)fail('path');
  }
 }
 function points(v,min){
  const ts=tokens(v,false),pointCount=ts.length/2;
  // Every point is an (x,y) pair, with a shape-specific minimum count.
  if(!Number.isInteger(pointCount)||pointCount<min)fail('points');
 }
 const common=['fill','stroke','stroke-width','opacity'];
 const tags={rect:['x','y','width','height','rx','ry'],circle:['cx','cy','r'],ellipse:['cx','cy','rx','ry'],line:['x1','x2','y1','y2'],path:['d'],polyline:['points'],polygon:['points'],text:['x','y','font-size','font-weight','text-anchor']};
 const required={rect:['width','height'],circle:['r'],ellipse:['rx','ry'],line:['x1','x2','y1','y2'],path:['d'],polyline:['points'],polygon:['points'],text:[]};
 if(!exact(value,['width','height','alt','elements'])||!num(value.width)||!num(value.height)||value.width<80||value.width>2000||value.height<80||value.height>4000||!plain(value.alt)||!Array.isArray(value.elements)||!value.elements.length||value.elements.length>200)throw Error('invalid_diagram');
 for(const el of value.elements){
  if(!record(el)||typeof el.tag!=='string'||!Object.hasOwn(tags,el.tag)||!exact(el,el.tag==='text'?['tag','attrs','text']:['tag','attrs'])||!record(el.attrs)||el.tag==='text'&&!plain(el.text))fail('element');
  if(!required[el.tag].every(k=>Object.hasOwn(el.attrs,k)))fail('geometry');
  for(const [k,v] of Object.entries(el.attrs)){
   if(![...common,...tags[el.tag]].includes(k))fail('attribute');
   if(k==='fill'||k==='stroke'){if(!colour(v))fail('colour');}
   else if(k==='d')path(v);
   else if(k==='points')points(v,el.tag==='polygon'?3:2);
   else if(k==='text-anchor'){if(!['start','middle','end'].includes(v))fail('anchor');}
   else if(k==='font-weight'){if(![400,500,600,700,800,'normal','bold'].includes(v))fail('weight');}
   else if(!num(v)||['width','height','rx','ry','r','stroke-width','font-size'].includes(k)&&v<0||k==='opacity'&&(v<0||v>1))fail('number');
  }
 }
 return value;
}

// === Shared passive-SVG dimension and attribute guards ===
function sgSvgDimensions(viewBox,width,height){
 const numeric=/^[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?$/;
 const length=v=>{const m=String(v??'').trim().match(/^(\d+(?:\.\d*)?|\.\d+)(px|in|cm|mm|pt|pc)?$/i);return m?Number(m[1])*({px:1,in:96,cm:96/2.54,mm:96/25.4,pt:96/72,pc:16}[m[2]?.toLowerCase()||'px']):0;};
 let w,h;
 if(viewBox){const a=viewBox.trim().split(/[\s,]+/);if(a.length!==4||!a.every(x=>numeric.test(x)&&Number.isFinite(Number(x))))throw Error('invalid_svg_dimensions');[, ,w,h]=a.map(Number);}
 else{w=length(width);h=length(height);}
 if(!Number.isFinite(w)||!Number.isFinite(h)||w<=0||h<=0)throw Error('invalid_svg_dimensions');
 // The longer side may be at most 100 times the shorter side, in either orientation.
 const aspectRatio=Math.max(w,h)/Math.min(w,h);
 if(aspectRatio>100)throw Error('invalid_svg_dimensions');
 return [w,h];
}

function sgSvgActiveTag(name){
 return /^(?:script|foreignobject|iframe|object|embed|audio|video|a|animate|animatecolor|animatetransform|animatemotion|set|discard|link|meta|base)$/i.test(name.split(':').at(-1));
}

function sgSvgAttributeAllowed(name,value){
 const local=name.split(':').at(-1).toLowerCase();
 return !local.startsWith('on')&&local!=='base'&&(local!=='href'||/^\s*(?:#[^\s]*|data:image\/(?:png|jpeg|gif|webp);base64,[a-z0-9+/=\s]+)\s*$/i.test(value));
}

// === Native SVG source validation and XML namespace contract ===
function sgNativeSvg(raw){
 // Native SVG source is the data. No geometry conversion or element/style reconstruction.
 // The envelope guard protects the JSON-in-HTML boundary and checks passive XML structure.
 const fail=()=>{throw Error('invalid_native_svg')};
 if(typeof raw!=='string'||!raw.trim()||raw.length>1000000||/<\/?script\b|<[!]|SGCOMPONENT:|[\u0000-\u0008\u000b\u000c\u000e-\u001f\uFFFE\uFFFF\uD800-\uDFFF]/iu.test(raw))fail();
 let i=0,root=null,finished=false;const stack=[];
 const svgNS='http://www.w3.org/2000/svg',xmlNS='http://www.w3.org/XML/1998/namespace',xmlnsNS='http://www.w3.org/2000/xmlns/';
 const initialNS=Object.assign(Object.create(null),{xml:xmlNS});
 const ws=()=>{while(i<raw.length&&/[ \t\r\n]/.test(raw[i]))i++;};
 function decode(s){
  if(/&(?!amp;|lt;|gt;|quot;|apos;|#[0-9]+;|#x[0-9a-fA-F]+;)/.test(s))fail();
  return s.replace(/&(amp|lt|gt|quot|apos|#[0-9]+|#x[0-9a-fA-F]+);/g,(_,e)=>{
   const named={amp:'&',lt:'<',gt:'>',quot:'"',apos:"'"};
   if(Object.hasOwn(named,e))return named[e];
   const n=e.startsWith('#x')?Number.parseInt(e.slice(2),16):Number(e.slice(1));
   if(!Number.isInteger(n)||n>0x10ffff||n<32&&![9,10,13].includes(n)||n>=0xd800&&n<=0xdfff||n===0xfffe||n===0xffff)fail();
   return String.fromCodePoint(n);
  });
 }
 ws();
 // An XML declaration must precede all whitespace; external processing instructions are not allowed.
 const declaration=/^<\?xml[ \t\r\n]+version[ \t\r\n]*=[ \t\r\n]*(?:"1\.0"|'1\.0')(?:[ \t\r\n]+encoding[ \t\r\n]*=[ \t\r\n]*(?:"UTF-8"|'UTF-8'))?(?:[ \t\r\n]+standalone[ \t\r\n]*=[ \t\r\n]*(?:"(?:yes|no)"|'(?:yes|no)'))?[ \t\r\n]*\?>/.exec(raw.slice(i));if(declaration){if(i!==0)fail();i+=declaration[0].length;ws();}
 while(i<raw.length){
  if(raw[i]!=='<'){
   const j=raw.indexOf('<',i),end=j<0?raw.length:j,t=raw.slice(i,end);
   if(!stack.length&&!/^[ \t\r\n]*$/.test(t)||t.includes(']]>'))fail();decode(t);i=end;continue;
  }
  const m=/^<(\/?)([A-Za-z_][A-Za-z0-9_.:-]*)/.exec(raw.slice(i));if(!m)fail();i+=m[0].length;
  const name=m[2];if(sgSvgActiveTag(name))fail();
  if(m[1]){ws();if(raw[i++]!=='>'||stack.pop()?.name!==name)fail();if(!stack.length)finished=true;continue;}
  if(finished)fail();
  const attrs=Object.create(null);let self=false,closed=false;
  while(i<raw.length){
   const prev=i;ws();
   if(raw.startsWith('/>',i)){i+=2;self=true;closed=true;break;}
   if(raw[i]==='>'){i++;closed=true;break;}
   if(prev===i)fail();
   const a=/^([A-Za-z_][A-Za-z0-9_.:-]*)[ \t\r\n]*=[ \t\r\n]*(["'])/.exec(raw.slice(i));if(!a||Object.hasOwn(attrs,a[1]))fail();
   i+=a[0].length;const end=raw.indexOf(a[2],i);if(end<0||raw.slice(i,end).includes('<'))fail();
   const v=decode(raw.slice(i,end));if(!sgSvgAttributeAllowed(a[1],v))fail();attrs[a[1]]=v;i=end+1;
  }
  if(!closed)fail();
  // Match the browser's SVG element-namespace contract before publishing. Keep native
  // geometry and attributes untouched; only XML identity and binding rules are checked.
  const namespaces=Object.create(stack.at(-1)?.namespaces??initialNS);
  for(const [key,value] of Object.entries(attrs)){
   if(key==='xmlns'){if(value===xmlNS||value===xmlnsNS)fail();namespaces['']=value;}
   else if(key.startsWith('xmlns:')){
    const prefix=key.slice(6);
    if(!prefix||prefix.includes(':')||prefix==='xmlns'||!value||value===xmlnsNS||(prefix==='xml')!==(value===xmlNS))fail();
    namespaces[prefix]=value;
   }
  }
  // The isolated HTML document embeds an unprefixed SVG element tree. Prefixes on
  // elements would not round-trip through its HTML parser; namespaced attributes are allowed.
  if(name.includes(':')||namespaces['']!==svgNS)fail();
  const expanded=new Set();
  for(const key of Object.keys(attrs)){
   if(key==='xmlns'||key.startsWith('xmlns:'))continue;
   const parts=key.split(':');if(parts.length>2||parts.some(part=>!part))fail();
   const uri=parts.length===2?namespaces[parts[0]]:'';if(parts.length===2&&!uri)fail();
   const identity=JSON.stringify([uri,parts.at(-1)]);if(expanded.has(identity))fail();expanded.add(identity);
  }
  if(!root){if(name!=='svg'||attrs.xmlns!==svgNS)fail();root=attrs;sgSvgDimensions(attrs.viewBox,attrs.width,attrs.height);}
  else if(!stack.length)fail();
  if(!self){stack.push({name,namespaces});if(stack.length>128)fail();}
  else if(!stack.length)finished=true;
 }
 if(!root||!finished||stack.length)fail();
 return raw;
}

// === Stored-diagram dispatch ===
function sgStoredDiagram(value){return typeof value==='string'?sgNativeSvg(value):sgDiagramSpec(value);}

// Live library cards. A stored SVG whose root has data-library-source="Drawings/Card.svg"
// (or "Feedback/Card.svg") shows its stored copy at once, then the current card from the
// published Drawing Library. If the library card cannot be loaded or is not a valid passive
// SVG, the stored copy stays. Each file is requested once per page load.
// === Published Library retrieval and validated SVG composition ===
const sgLibraryBase='https://thytabakman-jpg.github.io/Personal-Tools/';
const sgLibraryFiles=new Map();
const sgLibraryRendered=new Map();
const sgLibraryPath=v=>typeof v==='string'&&/^(?:Drawings|Feedback)\/[^\\/?#%\u0000-\u001f]+\.svg$/.test(v)?v:null;
function sgLibraryFile(path){
 if(!sgLibraryPath(path))return Promise.reject(Error('invalid_library_source'));
 if(!sgLibraryFiles.has(path))sgLibraryFiles.set(path,fetch(sgLibraryBase+path.split('/').map(encodeURIComponent).join('/'),
  {cache:'no-cache',credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(10000)}).then(response=>{
   if(!response.ok)throw Error('library_source_unavailable');return response.text();
  }).then(text=>sgNativeSvg(text.replace(/<!--[\s\S]*?-->/g,'').trim())));
 return sgLibraryFiles.get(path);
}
// Same slot contract as fillSlots in the Drawing Library's "Library App v1.js".
async function sgLibrarySvg(path){
 const parse=text=>{const doc=new DOMParser().parseFromString(text,'image/svg+xml');if(doc.querySelector('parsererror'))throw Error('invalid_library_svg');return doc;};
 const doc=parse(await sgLibraryFile(path)),slots=[...doc.querySelectorAll('svg[data-source]')];
 const own=new Set(['id','x','y','width','height','data-source','data-view','data-label']);
 await Promise.all(slots.map(async(slot,index)=>{
  const card=parse(await sgLibraryFile(slot.getAttribute('data-source'))).documentElement;
  if(card.querySelector('svg[data-source]'))throw Error('nested_library_composition');
  const prefix=(slot.id||'slot-'+(index+1))+'--',ids=new Set([...card.querySelectorAll('[id]')].map(n=>n.id));
  for(const n of [card,...card.querySelectorAll('*')])for(const a of [...n.attributes]){
   if(a.name==='id')a.value=prefix+a.value;
   else if(/^aria-(labelledby|describedby)$/.test(a.name))a.value=a.value.split(/\s+/).map(id=>ids.has(id)?prefix+id:id).join(' ');
   else if(/href$/.test(a.name)&&a.value[0]==='#'&&ids.has(a.value.slice(1)))a.value='#'+prefix+a.value.slice(1);
   else if(a.value.includes('url(#'))a.value=a.value.replace(/url\(#([^)]+)\)/g,(all,id)=>ids.has(id)?`url(#${prefix}${id})`:all);
  }
  for(const a of card.attributes)if(!own.has(a.name)&&!a.name.startsWith('xmlns'))slot.setAttribute(a.name,a.value);
  if(slot.hasAttribute('data-view'))slot.setAttribute('viewBox',slot.getAttribute('data-view'));
  if(slot.hasAttribute('data-label')){slot.removeAttribute('aria-labelledby');slot.setAttribute('aria-label',slot.getAttribute('data-label'));}
  slot.replaceChildren(...[...card.childNodes].map(n=>doc.importNode(n,true)));
 }));
 return new XMLSerializer().serializeToString(doc.documentElement);
}

// === Isolated browser rendering of validated native SVG ===
const sgFrameSource=new WeakMap();
function sgNativeSvgFrame(raw,section,frame=document.createElement('iframe')){
 // Use browser XML parsing and native SVG rendering in a separate, non-scriptable document.
 // Preserve the source string in storage; the browser performs no scene conversion.
 sgNativeSvg(raw);
 const ns='http://www.w3.org/2000/svg',doc=new DOMParser().parseFromString(raw,'image/svg+xml'),root=doc.documentElement;
 if(doc.querySelector('parsererror')||root.localName!=='svg'||root.namespaceURI!==ns)throw Error('invalid_native_svg_xml');
 for(const el of [root,...root.querySelectorAll('*')]){
  if(el.namespaceURI!==ns||sgSvgActiveTag(el.localName))throw Error('invalid_native_svg_element');
  for(const a of el.attributes)if(!sgSvgAttributeAllowed(a.name,a.value))throw Error('invalid_native_svg_attribute');
 }
 const source=section?sgLibraryPath(root.getAttribute('data-library-source')):null;
 // A successfully resolved card can render directly on subsequent visits. Do not
 // navigate a new iframe twice in the same microtask: cached srcdoc updates can
 // leave its SVG viewport at zero even when the SVG document exists.
 if(source&&sgLibraryRendered.has(source)){
  try{sgNativeSvgFrame(sgLibraryRendered.get(source),null,frame);sgFrameSource.set(frame,raw);section.prepend(frame);return true;}
  catch{sgLibraryRendered.delete(source);}
 }
 const [w,h]=sgSvgDimensions(root.getAttribute('viewBox'),root.getAttribute('width'),root.getAttribute('height'));
 if(!root.hasAttribute('viewBox'))root.setAttribute('viewBox',`0 0 ${w} ${h}`);
 const alt=root.getAttribute('aria-label')||root.querySelector('title')?.textContent?.trim()||'Teaching diagram';
 frame.setAttribute('sandbox','');frame.setAttribute('referrerpolicy','no-referrer');frame.setAttribute('data-companion-custom-diagram','true');frame.setAttribute('title',alt);frame.tabIndex=-1;
 Object.assign(frame.style,{display:'block',width:'100%',height:'auto',aspectRatio:`${w} / ${h}`,border:'0',background:'transparent',pointerEvents:'none'});
 // CSS is permitted only inside the isolated document. No scripts, network fetches, forms,
 // or parent access. Local SVG fragments, gradients, transforms and embedded image data work.
 const inherited=getComputedStyle(document.getElementById('pbRoot')||document.documentElement).color;
 // Matching embedding and embedded colour schemes prevents an opaque browser canvas.
 const parentScheme=getComputedStyle(document.documentElement).colorScheme;
 const scheme=parentScheme==='dark'?'dark':parentScheme==='light dark'||parentScheme==='dark light'?(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'):'light';
 frame.style.colorScheme=scheme;
 const colour=/^(?:rgba?\([\d.,%\s]+\)|#[a-fA-F0-9]{3,8})$/.test(inherited)?inherited:'black';
 const csp="default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:; base-uri 'none'; form-action 'none'; object-src 'none'";
 frame.srcdoc='<!doctype html><html><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="'+csp+'"><style>html,body{margin:0;width:100%;height:100%;overflow:hidden;background:transparent;color-scheme:'+scheme+';color:'+colour+'}body>svg{display:block;width:100%!important;height:100%!important;}</style></head><body>'+new XMLSerializer().serializeToString(root)+'</body></html>';
 if(section){
  sgFrameSource.set(frame,raw);
  section.prepend(frame);
  if(source)sgLibrarySvg(source).then(current=>{
   const replacement=document.createElement('iframe');
   sgNativeSvgFrame(current,null,replacement);
   sgFrameSource.set(replacement,raw);
   sgLibraryRendered.set(source,current);
   if(frame.parentNode)frame.replaceWith(replacement);
  }).catch(()=>{});
 }
 return true;
}

/* Generic presentation of registered details; no catalogue or geometry ownership. */
function detailObjectPicker(parentKey,selectedKey='',prompt='Open a child object'){
    const children=detailRegistry.children.get(parentKey)||[];
    if(!children.length)return null;
    const label=make('label','',prompt),picker=make('select','');
    picker.setAttribute('aria-label',prompt);
    picker.style.cssText='display:block;width:100%;max-width:100%;margin:8px 0;padding:8px;background:#14263a;color:var(--ink);border:1px solid #48627c;border-radius:8px;font:inherit';
    const placeholder=make('option','','Select an object…');placeholder.value='';picker.append(placeholder);
    for(const d of children){const opt=make('option','',d.name);opt.value=d.key;picker.append(opt);}
    picker.value=selectedKey;picker.addEventListener('change',()=>{if(detailRecord(picker.value))select(picker.value);});
    label.append(picker);return label;
}
function appendDetailPicker(container,parentKey,selectedKey='',prompt){
    const picker=detailObjectPicker(parentKey,selectedKey,prompt);if(picker)container.append(picker);
}
function renderDetailSvg(node,raw,role){
    node.replaceChildren();
    // Reuse the validated, non-scriptable native SVG frame. Never insert editable markup into the application DOM.
    sgNativeSvgFrame(raw,node);
    const frame=node.querySelector('iframe');frame.style.maxWidth=role==='main'?'600px':'100%';frame.style.margin='0 auto';
}
// The frame remains passive. Accessible buttons in the parent own navigation.
function appendTriangleHotspots(node,hotspots){
    if(!hotspots?.length)return;
    Object.assign(node.style,{position:'relative',width:'100%',maxWidth:'600px',margin:'0 auto'});
    for(const {target,x,y,w,h} of hotspots){
        const b=button('',()=>{if(!transition)select(target);},'triangle-hotspot');
        b.dataset.triangleHotspot=target;b.setAttribute('aria-label','Open '+name(target));b.title='Open '+name(target);
        Object.assign(b.style,{position:'absolute',left:x*100+'%',top:y*100+'%',width:w*100+'%',height:h*100+'%',minWidth:'0',minHeight:'0',padding:'0'});
        node.append(b);
    }
}
function detailVisual(d,role){
    const node=make('div','ought-object-svg');
    node.dataset.detailObject=d.key;node.dataset.detailVisual=role;
    if(detailRegistry.lineage(d.key)[0]==='Ought'){node.dataset.oughtObject=d.id||d.key;node.dataset.oughtVisual=role;}
    renderDetailSvg(node,role==='main'?d.main:d.companion,role);if(role==='main')appendTriangleHotspots(node,d.hotspots);return node;
}
// Preserve the active native frame on Companion tab changes; animate only a new detail.
const detailStageRecords=new WeakMap();let detailStageEntry=null;
function queueDetailStageEntry(key,point){detailStageEntry={key,point};}
function renderDetailStage(d,panel){
    if(isNativeOughtDetail(d)){
        panel.hidden=true;panel.replaceChildren();$('stage').classList.remove('dimension-active');C.setAttribute('aria-hidden','false');
        detailStageRecords.delete(panel);detailStageEntry=null;return;
    }
    panel.hidden=false;$('stage').classList.add('dimension-active');C.setAttribute('aria-hidden','true');
    if(detailStageRecords.get(panel)===d&&panel.firstElementChild?.dataset.detailStage===d.key)return;
    const card=make('section','detail-stage-visual');card.dataset.detailStage=d.key;
    if(detailRegistry.lineage(d.key)[0]==='Ought')card.dataset.oughtDetail=d.id||d.key;
    const back=button('Back',()=>visualBack(),'');
    card.append(back,detailVisual(d,'main'));
    if(detailRegistry.lineage(d.key)[0]!=='Ought')appendDetailPicker(card,d.key);panel.replaceChildren(card);detailStageRecords.set(panel,d);
    const entry=detailStageEntry;detailStageEntry=null;
    if(entry?.key===d.key&&!reduced&&typeof card.animate==='function'){
        const panelBox=card.getBoundingClientRect(),canvasBox=C.getBoundingClientRect();
        const point=entry.point, x=point&&panelBox.width?100*(canvasBox.left+point.x-panelBox.left)/panelBox.width:50,y=point&&panelBox.height?100*(canvasBox.top+point.y-panelBox.top)/panelBox.height:50;
        card.animate([{opacity:0,transform:point?'scale(.15)':'scale(.96)',transformOrigin:x+'% '+y+'%'},{opacity:1,transform:'scale(1)',transformOrigin:x+'% '+y+'%'}],{duration:Math.min(entryDuration,650),easing:'cubic-bezier(.2,.7,.2,1)'});
    }
}
function renderAnchorStage(record,panel){
    const k=record.key;
    if(k==='Ought'){panel.hidden=true;panel.replaceChildren();$('stage').classList.remove('dimension-active');C.setAttribute('aria-hidden','false');return;}
    panel.hidden=false;$('stage').classList.add('dimension-active');C.setAttribute('aria-hidden','true');
    const card=make('section','dimension-model');card.dataset.anchorStage=k;card.style.maxWidth='650px';
    if(k!=='root')card.append(button('Back',()=>visualBack(),''));
    const visual=make('div','ought-object-svg');renderDetailSvg(visual,record.svg,'main');appendTriangleHotspots(visual,record.hotspots);
    card.append(make('h3','',name(k)),visual);
    const controls=make('div','lens-buttons');for(const child of data[k]?.nodes??[])controls.append(button('Open '+name(child),()=>{if(!transition)select(child);},''));
    card.append(controls);appendDetailPicker(card,k);panel.replaceChildren(card);
}
function detailPromiseControl(d,visual){
    const doc=new DOMParser().parseFromString(d.companion,'image/svg+xml'),texts=[...doc.querySelectorAll('text')];
    const fact=texts.find(t=>t.textContent==='Promise kept'),standard=texts.find(t=>t.textContent==='Promise broken');
    if(!fact||!standard)return [];
    const controls=make('div','model-switch'),readout=make('p','model-readout');
    const set=kept=>{
        fact.textContent=kept?'Promise kept':'Promise broken';standard.textContent='Keep your promise.';
        const title=doc.querySelector('title');if(title)title.textContent='Fresh-root invariance: '+(kept?'promise kept':'promise broken')+'; standard unchanged';
        renderDetailSvg(visual,new XMLSerializer().serializeToString(doc.documentElement),'companion');
        readout.textContent=(kept?'The standard is fulfilled.':'The standard is violated.')+' In this example the normative profile is fixed.';
        yes.setAttribute('aria-pressed',String(kept));no.setAttribute('aria-pressed',String(!kept));
    };
    const yes=button('Promise kept',()=>set(true),''),no=button('Promise broken',()=>set(false),'');
    controls.append(yes,no);set(false);return [controls,readout];
}
function renderDetailCompanion(d,viewName){
    const view=$(viewName.toLowerCase()+'View');view.replaceChildren();
    const card=make('section','lesson-card');card.dataset.detailCompanion=d.key;
    const anchor=detailRegistry.lineage(d.key)[0];
    if(anchor==='Ought')card.dataset.oughtCompanion=d.id||d.key;
    card.append(make('div','mode-caption',name(anchor).toUpperCase()+' · '+d.scope),make('h2','',d.name));
    if(viewName==='Sources'){
        card.append(make('p','',d.formal));
        if(d.source){const link=make('a','','Read the research dossier');link.href=d.source;link.target='_blank';link.rel='noopener noreferrer';card.append(link);}
    }else if(viewName==='Compare'&&anchor==='Ought'){
        const group=oughtGroupForDetail(d.key),peers=oughtGroupIds(group).map(key=>detailRecord(key)).filter(Boolean);
        card.append(detailVisual(d,'companion'),make('h3','','This construction'),make('p','',d.formal),make('p','small-muted',d.scope));
        for(const peer of peers.filter(p=>p.key!==d.key)){const col=make('div','compare-col');col.append(make('h4','',peer.name),make('p','small-muted',peer.scope),make('p','',peer.formal));card.append(col);}
        card.append(make('p','small-muted','Different scopes and assumptions do not establish equivalent theorems.'));
    }else{
        const visual=detailVisual(d,'companion'),deferVisual=anchor==='Ought'&&viewName==='Practice',worked=make('div','');if(deferVisual){worked.hidden=true;worked.append(visual);}else card.append(visual);
        if(anchor==='Ought'&&viewName!=='Practice'){if(d.example_a)card.append(make('h3','','Situation'),make('p','',d.example_a));if(d.example_b)card.append(make('h3','','Normative contrast'),make('p','',d.example_b));}
        if(viewName==='Learn'&&anchor==='Ought'){card.append(make('h3','','What the construction establishes'),make('p','',d.formal));}else if(d.question)card.append(make('h3','','Check your understanding'),make('p','',d.question));
        if(d.interaction==='promise-invariance')(deferVisual?worked:card).append(...detailPromiseControl(d,visual));
        const answer=make('p','example',d.answer);answer.hidden=true;
        const reveal=button('Reveal answer',()=>{answer.hidden=!answer.hidden;if(deferVisual)worked.hidden=answer.hidden;reveal.textContent=answer.hidden?'Reveal answer':'Hide answer';reveal.setAttribute('aria-expanded',String(!answer.hidden));},'');
        reveal.setAttribute('aria-expanded','false');if(viewName!=='Learn'||anchor!=='Ought'){card.append(reveal,answer);if(deferVisual)card.append(worked);if(viewName!=='Practice')card.append(make('p','small-muted',d.formal));}
    }
    if(anchor!=='Ought'&&!isNativeOughtDetail(d)){appendDetailPicker(card,d.key);appendDetailPicker(card,d.parent,d.key,'Choose a sibling object');}view.append(card);
}

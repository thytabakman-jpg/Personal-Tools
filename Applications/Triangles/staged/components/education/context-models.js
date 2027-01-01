/* ===== education/context-models.js ===== */
// Route exact gallery SVGs into their actual visual context. Unapproved alternatives remain illustrations for review.
function contextualModelKeys(k,focus){
    if(focus&&Object.hasOwn(parent,focus)&&!data[focus])return [focus];
    if(k==='Valence')return ['Valence · Model A','Valence · Model B'];
    if(k==='Arousal'||k==='Dominance')return ['A','B','C'].map(m=>k+' · Model '+m);
    if(structuralPanels.has(k))return [k];
    return [];
}
let contextualSpeed='1',contextualTilt='100';
function syncContextMotion(frame){
    try{frame?.contentWindow?.reviewTest?.setMotion(spin);}catch(e){}
}
function bindReviewMotion(frame){
    const doc=frame.contentDocument,api=frame.contentWindow.reviewTest;
    if(!api||!doc.querySelector('#motion'))return;
    api.setMotion(spin);api.setControls(contextualSpeed,contextualTilt);
    doc.querySelector('#motion').addEventListener('click',()=>{spin=api.motion();if(spin)affectDemoPaused=false;update();});
    doc.querySelector('#speed').addEventListener('input',e=>{contextualSpeed=e.target.value;});
    doc.querySelector('#tilt').addEventListener('input',e=>{contextualTilt=e.target.value;});
}
function contextModelView(keys){
    const wrap=make('section','context-model-view');wrap.dataset.contextModels=keys.join('|');
    wrap.append(make('h3','','Animated model'+(keys.length>1?' alternatives':'')),make('p','small-muted','Illustrative visual models for review. Motion is not a clinical measurement.'));
    const frame=make('iframe','context-model-frame');frame.title='Animated visual model: '+keys.join(', ');frame.setAttribute('scrolling','no');
    frame.srcdoc=recolourTriangleLegacy(terminalReviewHTML).replace('<body>', '<body data-context-model="'+encodeURIComponent(JSON.stringify(keys))+'">');
    frame.addEventListener('load',()=>{try{const main=frame.contentDocument.querySelector('main');const fit=()=>{const h=Math.ceil(main.getBoundingClientRect().height)+4;if(Math.abs(h-frame.clientHeight)>2)frame.style.height=h+'px'};new frame.contentWindow.ResizeObserver(fit).observe(main);fit();bindReviewMotion(frame);}catch(e){frame.style.height='340px';}});
    wrap.append(frame);return wrap;
}




/* ===== education/components.js ===== */
function make(tag, cls, txt) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt !== undefined) e.textContent = txt;
    return e;
}
function button(label, fn, cls) {
    const b=make('button',cls,label);
    b.type='button';
    b.addEventListener('click',fn);
    return b;
}
function setTab(view) {
    activeCompanionView=view;
    updateDimensionPanel(current());
    renderCompanion();
}
function addExample(parentEl, text) {
    if(!text)return;
    const p=make('p','example',text);
    parentEl.append(p);
}
function axisWidget(key) {
    const s=axisSpecs[key], wrap=make('div','current-spectrum'), label=make('label','axis-title'), value=make('span','mode-caption');
    label.append(make('span','',key),value);
    const input=document.createElement('input');
    input.type='range';input.min='0';input.max='100';input.step='1';input.value=axisValues[key];
    input.setAttribute('aria-label',key+' illustrative spectrum');
    input.style.setProperty('--axis-color',color(key));
    const labels=make('div','axis-labels');
    s.slice(0,3).forEach(x=>labels.append(make('span','',x)));
    const desc=make('p','axis-note',s[3]);
    function render(){axisValues[key]=Number(input.value);value.textContent=axisValues[key]<34?s[0]:axisValues[key]>66?s[2]:s[1];}
    input.addEventListener('input',()=>{pauseAffectDemo();render();syncModels(key);});render();
    wrap.append(label,input,labels,desc);
    if(data[key]?.modelNote)wrap.append(make('p','axis-note',data[key].modelNote));
    wrap.append(make('p','small-muted','Illustrative spectrum, not a validated assessment.'));
    return wrap;
}
function modelNote(key) {
    if(!data[key]?.modelNote)return null;
    const n=make('div','model-note');
    n.append(make('strong','','Model structure note'),make('p','',data[key].modelNote));
    return n;
}
function conceptCard(n) {
    const card=make('article','concept-card');
    card.style.setProperty('--accent',color(n));
    const title=make('h4','',n);
    card.append(title);
    if(data[n]?.structureType)card.append(make('div','type-label','Structure: '+data[n].structureType));
    card.append(make('p','',conceptLessons[n]?.definition||'No definition is available.'));
    addExample(card,conceptLessons[n]?.example||'');
    if(data[n]?.modelNote)card.append(make('p','small-muted',data[n].modelNote));
    const actions=make('div','card-actions');
    actions.append(button('Explore',()=>{if(transition||leafTransition?.key)return;if(graphLeaf(n)){select(n);return;}selected=n;selectedRelation=null;setTab('Explore');},''));
    actions.append(button('Compare',()=>{const sibling=data[parent[n]]?.nodes.find(x=>x!==n)||allConcepts.find(x=>x!==n)||'';compareSelection(comparisonId(n),comparisonId(sibling));},''));
    if(data[n])actions.append(button('Enter space',()=>navigate(n),''));
    card.append(actions);
    return card;
}
function relationCard(record, compact=false) {
    const card=make('article',compact?'relation-card':'relation-card');
    const h=make('h4','',record.label);
    card.append(h,make('div','relation-endpoints',record.a+'  ·  '+record.b));
    card.append(relationshipDiagram(record),make('p','small-muted',relationshipSemantics[record.label]||'Conceptual connection'),make('p','',record.explanation));
    if(!compact)addExample(card,record.example);
    const actions=make('div','card-actions');
    actions.append(button('Explore relationship',()=>{selectRelation(record.label);},''));
    if(!compact){
        actions.append(button('Compare endpoints',()=>{compareSelection(comparisonId(record.a),comparisonId(record.b));},''));
    }
    card.append(actions);
    return card;
}
function crossRelevant(k) {
    return relationRecords.filter(r=>r.kind==='cross'&&(k==='root'||r.a===k||r.b===k||parent[r.a]===k||parent[r.b]===k));
}



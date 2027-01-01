/* ===== education/explore.js ===== */

/* The existing relationship selection owns this panel and its back navigation.
   Stable original relationship IDs remain intact for comparisons and stored references. */
function thoughtsProductPanel(){
    const card=make('div','lesson-card');
    card.append(make('h3','','Is × Ought: product space'),make('p','small-muted','Two truth coordinates in a separated model with joint realizability. A realized off-diagonal state supplies a counterexample to the corresponding entailment.'));
    const controls=make('div','select-row'),status=make('p','');
    for(const [key,label] of [['is','Is'],['ought','Ought']]){
        const wrap=make('label','',label),sel=document.createElement('select');
        for(const [v,t] of [['false','False'],['true','True']]){const opt=make('option','',t);opt.value=v;sel.append(opt);}
        sel.value=String(thoughtsProductState[key]);sel.setAttribute('aria-label',label+' truth coordinate');
        sel.addEventListener('change',()=>{thoughtsProductState[key]=sel.value==='true';show();});
        wrap.append(sel);controls.append(wrap);
    }
    function show(){
      const {is,ought}=thoughtsProductState;
      status.textContent=is===ought?(is?'Both true.':'Both false.'):is?'Is true, Ought false: counterexample to descriptive-to-normative entailment.':'Ought true, Is false: counterexample to normative-to-descriptive entailment.';
    }
    status.setAttribute('aria-live','polite');show();card.append(controls,status);return card;
}

function renderExplore(k) {
    const view=$('exploreView');view.replaceChildren();
    view.append(make('h2','','Explore the selected item'));
    view.append(make('p','small-muted',`Active learning context: ${data[k]?.name||k}. Your active space remains unchanged while you explore.`));
    if(selectedRelation){
        const r=relationRecordByLabel.get(selectedRelation);
        if(!r){view.append(make('p','','Select a concept or relationship from the model or Learn view.'));return;}
        const card=make('div','lesson-card');
        card.append(make('div','mode-caption',r.kind==='cross'?'CROSS-SPACE RELATIONSHIP':'WITHIN-SPACE RELATIONSHIP'),make('h3','',r.label),make('p','',r.a+' and '+r.b),make('p','',r.explanation));
        card.append(relationshipDiagram(r),make('p','small-muted',relationshipSemantics[r.label]||'Conceptual connection'));addExample(card,r.example);view.append(card);
        if(k==='Thoughts'&&selectedRelation==='Discrepancy')view.prepend(thoughtsProductPanel());
        const endpoints=make('div','comparison-grid');
        [r.a,r.b].forEach(n=>{
            const c=make('div','compare-col');c.append(make('h4','',n),make('p','',conceptLessons[n]?.definition||''));
            addExample(c,conceptLessons[n]?.example||'');
            c.append(button('Explore '+n,()=>{if(transition||leafTransition?.key)return;if(graphLeaf(n)){select(n);return;}selected=n;selectedRelation=null;renderCompanion();},''));
            endpoints.append(c);
        });
        view.append(make('h3','','Understand the endpoints'),endpoints);
        view.append(button('Compare these concepts',()=>{compareSelection(comparisonId(r.a),comparisonId(r.b));},''));
    } else if(selected) {
        const p=parent[selected], siblings=data[p]?.nodes.filter(n=>n!==selected)||[];
        const card=make('div','lesson-card');card.style.setProperty('--accent',color(selected));
        card.append(make('div','mode-caption','SELECTED CONCEPT · '+(p||'CONCEPT')),make('h3','',selected));
        if(data[selected]?.structureType)card.append(make('div','mode-caption','Structure: '+data[selected].structureType));
        card.append(make('p','',conceptLessons[selected]?.definition||'No definition is available.'));
        addExample(card,conceptLessons[selected]?.example||'');
        const note=modelNote(selected);if(note)card.append(note);
        if(structuralPanels.has(selected))card.append(structuralPanel(selected));else if(dimensionalSpaces.has(selected))card.append(dimensionModel(selected));else if(data[selected])card.append(spaceDiagram(selected));
        view.append(card);
        if(p&&graphLeaf(selected)){const contrast=triangleContrastCard(p);if(contrast)view.append(contrast);}
        if(siblings.length){
            view.append(make('h3','','Distinguish it from its neighbouring concepts'));
            const grid=make('div','comparison-grid');
            siblings.forEach(n=>{
                const c=make('div','compare-col');c.append(make('h4','',n),make('p','',conceptLessons[n]?.definition||''));
                addExample(c,conceptLessons[n]?.example||'');
                c.append(button('Explore '+n,()=>{if(transition||leafTransition?.key)return;if(graphLeaf(n)){select(n);return;}selected=n;selectedRelation=null;renderCompanion();},''));
                grid.append(c);
            });
            view.append(grid);
        }
        const related=relationRecords.filter(r=>r.a===selected||r.b===selected);
        if(related.length){
            view.append(make('h3','','Relationships involving '+selected));
            related.forEach(r=>view.append(relationCard(r,true)));
        }
        const actions=make('div','companion-actions');
        if(p)actions.append(button('Compare with another concept',()=>{compareSelection(comparisonId(selected),comparisonId(siblings[0]||allConcepts.find(n=>n!==selected)||''));},''));
        if(data[selected])actions.append(button('Enter '+selected,()=>navigate(selected),''));
        view.append(actions);
    } else {
        view.append(make('div','lesson-card','',''));
        view.lastChild.append(make('p','','Select a vertex or relationship in the 3D model, or choose Explore on any item in Learn. The explanation will appear here while the active space remains your context.'));
    }
}
let companionComparisonContext='';
function renderCompare(k,focus=null,relationship=null) {
    const view=$('compareView');view.replaceChildren();
    view.append(make('h2','','Compare model objects'));
    view.append(make('p','','Compare any two spaces, concepts or relationships. The active learning context remains unchanged.'));
    const context=companionContextKey(k);
    if(context!==companionComparisonContext){
        companionComparisonContext=context;
        if(focus&&!([compareA,compareB].includes(comparisonId(focus)))){compareA=comparisonId(focus);compareB=comparisonId(data[k].nodes.find(n=>n!==focus)||k);}
        if(relationship&&!([compareA,compareB].includes('relation:'+relationship.label))){compareA='relation:'+relationship.label;compareB=comparisonId(relationship.a);}
        if(!focus&&!relationship&&!([compareA,compareB].includes(comparisonId(k)))){compareA=comparisonId(k);compareB=comparisonId(data[k].nodes[0]||k);}
    }
    if(!compareA||!comparisonItems.some(x=>x.id===compareA))compareA=comparisonId(k);
    if(!compareB||!comparisonItems.some(x=>x.id===compareB)||compareB===compareA){
        const sibling=data[k].nodes.find(n=>comparisonId(n)!==compareA)||allConcepts.find(n=>comparisonId(n)!==compareA)||allConcepts[0];
        compareB=comparisonId(sibling);
        if(compareB===compareA)compareB=comparisonItems.find(x=>x.id!==compareA)?.id||'';
    }
    const row=make('div','select-row');
    function selector(label,value,onchange){
        const wrap=make('label','',label),sel=document.createElement('select');
        const groups=[
            ['Spaces and concepts',comparisonItems.filter(x=>x.kind==='space'||x.kind==='concept')],
            ['Relationships',comparisonItems.filter(x=>x.kind==='relationship')]
        ];
        groups.forEach(([group,items])=>{
            const optgroup=document.createElement('optgroup');optgroup.label=group;
            items.forEach(item=>{const opt=make('option','',`${item.kind==='space'?'Space':item.kind==='relationship'?'Relationship':'Concept'} · ${item.label}`);opt.value=item.id;optgroup.append(opt);});
            sel.append(optgroup);
        });
        sel.value=value;sel.addEventListener('change',()=>onchange(sel.value));wrap.append(sel);return wrap;
    }
    row.append(
        selector('First item',compareA,v=>{compareA=v;if(compareB===v)compareB=comparisonItems.find(x=>x.id!==v)?.id||'';renderCompanion();}),
        selector('Second item',compareB,v=>{compareB=v;if(compareA===v)compareA=comparisonItems.find(x=>x.id!==v)?.id||'';renderCompanion();})
    );
    view.append(row);
    const A=comparisonItem(compareA),B=comparisonItem(compareB);
    if(!A||!B)return;
    const grid=make('div','comparison-grid');
    for(const item of [A,B]){
        const col=make('div','compare-col');
        col.append(make('div','mode-caption',item.kind.toUpperCase()),make('h4','',item.label),make('p','',item.definition||''));
        addExample(col,item.example);
        if(item.kind==='relationship'){
            col.append(make('p','small-muted',`${item.record.a} · ${item.record.b} · ${item.record.kind==='cross'?'Cross-space':'Within-space'}`));
        } else {
            if(item.parent)col.append(make('p','small-muted','Parent space: '+item.parent));
            if(item.notes)col.append(make('p','small-muted',item.notes));
            if(item.children.length)col.append(make('p','small-muted','Contains: '+item.children.join(' · ')));
        }
        grid.append(col);
    }
    view.append(grid);
    const note=make('div','lesson-card');
    note.append(make('h3','','How the model connects them'));
    let message='';
    if(A.kind==='relationship'&&B.kind==='relationship'){
        const shared=[A.record.a,A.record.b].filter(n=>n===B.record.a||n===B.record.b);
        message=shared.length?`These relationships share the concept ${shared.join(', ')}.`:'The model does not identify a shared endpoint between these relationships.';
    } else if(A.kind==='relationship'||B.kind==='relationship'){
        const rel=A.kind==='relationship'?A.record:B.record;
        const other=A.kind==='relationship'?B:A;
        if(other.kind!=='relationship'&&(other.name===rel.a||other.name===rel.b))message=`${other.name} is one of the two endpoints of ${rel.label}.`;
        else if(other.kind==='space'&&(parent[rel.a]===other.name||parent[rel.b]===other.name))message=`At least one endpoint of ${rel.label} belongs to ${other.name}.`;
        else message='The model does not define a direct endpoint connection between these two selected objects.';
    } else if(A.kind==='space'&&B.kind==='space'&&A.name===B.name){
        message='These selections refer to the same space.';
    } else if(A.kind==='space'&&B.kind!=='relationship'&&B.parent===A.name){
        message=`${B.name} is a concept within ${A.name}.`;
    } else if(B.kind==='space'&&A.kind!=='relationship'&&A.parent===B.name){
        message=`${A.name} is a concept within ${B.name}.`;
    } else if(A.kind!=='relationship'&&B.kind!=='relationship'){
        const rel=relationBetween(A.name,B.name);
        if(rel)message=`The concepts are directly connected by ${rel.label}: ${rel.explanation}`;
        else message='The current model does not define a direct relationship between these two concepts. Their descriptions are shown separately rather than inventing a connection.';
    } else message='The selected objects can be compared by their definitions, examples and roles in the model.';
    note.append(make('p','',message));
    if(A.kind!=='relationship'&&B.kind!=='relationship'){
        const rel=relationBetween(A.name,B.name);
        if(rel){note.append(make('h4','',rel.label),make('p','',rel.explanation));addExample(note,rel.example);}
    }
    view.append(note);
}



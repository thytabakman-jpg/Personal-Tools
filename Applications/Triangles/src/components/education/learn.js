/* ===== education/learn.js ===== */
const rootResearchModels=[...rootResearchPart1,...rootResearchPart2];
const rootResearchState=Object.create(null);
function rootResearchCard(m){
 const card=make('article','lesson-card root-research-card');card.dataset.researchModel=m.id;if(m.id==='attitude')card.id='attitudeLesson';
 card.append(make('h3','',m.title),make('p','small-muted',m.author));
 const visual=make('div','root-research-visual');card.append(visual);
 const buttons=[];function draw(){const i=rootResearchState[m.id]||0;visual.innerHTML=recolourTriangleLegacy(m.variants[i]);buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));}
 if(m.choices){const row=make('div','lens-buttons');row.setAttribute('role','group');row.setAttribute('aria-label',m.title+' example');m.choices.forEach((label,i)=>{const b=button(label,()=>{rootResearchState[m.id]=i;draw();},'');buttons.push(b);row.append(b);});card.append(row);}
 draw();card.append(make('p','',m.desc));const a=make('a','',m.sourceLabel);a.href=m.source;a.target='_blank';a.rel='noopener noreferrer';card.append(a);return card;
}

function sharedTriangleLearnVisual(k){
    const template=triangleLearnVisualSource[k];if(!template)return null;
    const visual=make('div','');visual.dataset.triangleLearnVisual=k;
    if(k==='Thoughts')visual.dataset.thoughtsLearnVisual='is-ought-want';
    visual.innerHTML=template.replace(/\{\{([A-Za-z]+)\}\}/g,(_,concept)=>color(concept));
    const svg=visual.querySelector('svg');svg.classList.add('teaching-svg');
    svg.style.cssText='display:block;width:100%;max-width:560px;max-height:none;height:auto;margin:8px auto';
    const viewport=make('div','');viewport.style.overflowX='auto';viewport.style.minWidth='0';viewport.style.maxWidth='100%';viewport.append(svg);
    let enlarged=false;const control=button('Enlarge diagram',()=>{enlarged=!enlarged;svg.style.width=enlarged?'max(100%, 560px)':'100%';svg.style.maxWidth=enlarged?'none':'560px';svg.style.margin=enlarged?'8px 0':'8px auto';control.textContent=enlarged?'Fit diagram to panel':'Enlarge diagram';control.setAttribute('aria-pressed',String(enlarged));if(!enlarged)viewport.scrollLeft=0;},'');control.setAttribute('aria-pressed','false');
    visual.append(control,viewport);
    return visual;
}

// Shared contrastive cases are teaching material, not stage navigation.
const triangleContrastCases={
 Is:['One claim, three modal questions','An appointment is scheduled for tomorrow: actuality. It could have been scheduled today: possibility. An equilateral triangle has equal sides in every case allowed by its definition: necessity. Necessity is invariance across specified alternatives, not certainty or visual prominence.'],
 Ought:['One normative appraisal, three questions','In a difficult conversation I consider the kind of person I aim to be, the action I regard as appropriate, and the reasons relevant to that judgment. Discrepancy, obligation and responsiveness to reasons are related but do not establish one another.'],
 Want:['Three motivational roles','I enjoy learning counselling skills (desire), aim to finish a practice case (goal), and care about helping people competently (value). Attraction, destination and direction can coexist.'],
 Behaviours:['One episode, three modes','A notification draws attention (reactive), checking it is a learned routine (habitual), and silencing it to finish work is a deliberate decision (intentional). These modes can overlap.'],
 Intentional:['Before and during an action','I choose to study, plan to review one topic after dinner, then begin. A change in circumstances can lead me to revise the plan. The dashed route represents anticipated action; the solid route represents enacted action.'],
 Habitual:['Cue, repetition and automaticity','Finishing breakfast is the context; brushing teeth each morning is repetition; reaching for the brush with little deliberation illustrates automaticity. Frequency alone does not establish automaticity.'],
 Reactive:['Different response functions','A sudden sound draws attention (orienting); I move closer to investigate (approach); I brace or step away when I perceive a threat (defence). The same organism can direct attention, move closer or reorganize protectively. Bracing and withdrawal are examples, not an exhaustive classification; protection can also involve active engagement. These responses need not follow a fixed sequence.'],
 Valence:['Neutrality is not mixed affect','A job offer requiring a move can evoke both pleasant and unpleasant feelings. A bipolar midpoint can obscure that combination; separate positive and negative ratings can distinguish high-high from low-low. The moving comparison uses their difference as an illustrative projection; manual ratings remain independent.'],
 Arousal:['Activation is not animation speed','A fatigued person may feel tense, and an energetic person may feel calm. Animation illustrates activation; it is not a physiological measurement. Neural, bodily and felt activation are distinct observations that may diverge. Energy and tension are separate experiential ratings; the moving comparison illustrates their mean, not a clinical conversion.'],
 Dominance:['Felt control versus available control','During an interview I can prepare my response (self), ask to reschedule (situation), and make a request of another person (others). Their response remains their own. The self generates responses, the situation affords or constrains them, and other people can influence them reciprocally. These are contextual lenses rather than PAD subscales. Model A and C share perceived control; the gap from actual control is illustrative.']
};
function triangleContrastCard(k){
 const lesson=triangleContrastCases[k];if(!lesson)return null;
 const card=make('section','lesson-card');card.dataset.triangleContrastCase=k;
 card.append(make('h3','',lesson[0]),make('p','example',lesson[1]));return card;
}

function renderLearn(k,d) {
    const view=$('learnView');view.replaceChildren();
    const head=make('h2','',data[k]?.name||k);
    view.append(head);
    if(k==='Thoughts'){
        const d=make('section','');d.dataset.thoughtsLearnSection='is-ought-want';d.append(sharedTriangleLearnVisual(k));d.append(make('h3','','Descriptive (Is), normative (Ought), motivational (Want)'),make('p','','Is concerns what is, could be, or must be the case. Ought concerns what is judged required or appropriate. Want concerns desires, goals and values. These roles can interact, but none alone logically entails the others.'),make('p','example','Example: I have an exam tomorrow (Is); I believe preparation is important (Ought); I want to pass (Want). Wanting to pass does not establish that the exam is tomorrow or create an obligation by itself.'));view.append(d);
    }
    if(k!=='Thoughts'){const visual=sharedTriangleLearnVisual(k);if(visual)view.append(visual);}
    const overview=make('div','lesson-card');
    overview.append(make('h3','','Why this space matters'));
    if(k==='root'){
        overview.append(make('p','','Thoughts, feelings and behaviours are interacting perspectives on experience, not independent compartments. The following established models explore evaluation, inconsistency, environmental interaction, beliefs, authenticity and engagement.'));
        view.append(overview);
        const group=make('section','root-research-models');group.setAttribute('aria-label','Research models of psychology');rootResearchModels.forEach(m=>group.append(rootResearchCard(m)));view.append(group);
    }else{
        overview.append(make('p','',conceptLessons[k]?.definition||''));addExample(overview,conceptLessons[k]?.example||'');view.append(overview);
    }
    const contrast=triangleContrastCard(k);if(contrast)view.append(contrast);
    view.append(make('h3','',panelSpaces.has(k)?'Illustrative concepts and roles (not components)':'Concepts in this space'));
    const concepts=make('div','concept-grid');d.nodes.forEach(n=>concepts.append(conceptCard(n)));view.append(concepts);
    if(k!=='root'&&!panelSpaces.has(k)){const details=make('details','lesson-card');details.append(make('summary','','Structural explanation'),spaceDiagram(k));view.append(details);}
    const note=modelNote(k);if(note)view.append(note);
    view.append(spaceEvidenceCard(k));
    if(k==='Feelings'){
        view.append(make('h3','','Explore the three PAD dimensions'));
        const group=make('div','axis-group');
        ['Valence','Arousal','Dominance'].forEach(a=>group.append(axisWidget(a)));
        view.append(group);
    } else if(structuralPanels.has(k)) {
        view.append(structuralPanel(k));
    } else if(dimensionalSpaces.has(k)) {
        view.append(dimensionModel(k));
        if(k==='Dominance'){
            const card=make('div','lesson-card');card.append(make('h3','','Felt control, interpersonal agency and motivation'),make('p','','PAD dominance is the reported feeling of control versus being controlled. Interpersonal agency describes dominance–submission in relationships. Desirability of control describes motivation to control events. They may interact, but none is a substitute for the others.'));
            for(const [label,url] of [['Bradley & Lang (1994) · SAM','https://pubmed.ncbi.nlm.nih.gov/7962581/'],['Interpersonal agency and communion','https://pmc.ncbi.nlm.nih.gov/articles/PMC3675800/'],['Burger & Cooper (1979) · Desirability of control','https://scholars.duke.edu/publication/660209']]){const a=make('a','curriculum-source-link',label);a.href=url;a.target='_blank';a.rel='noopener noreferrer';card.append(a,make('div','small-muted',''));}view.append(card);
        }
        const keys=contextualModelKeys(k,null);
        if(keys.length){const alternatives=make('details','lesson-card');alternatives.append(make('summary','','Animated model alternatives'));alternatives.open=true;alternatives.append(contextModelView(keys));view.append(alternatives);}
    }
    view.append(make('h3','',panelSpaces.has(k)?'Interpretive connections (not geometric edges)':'Relationships in this space'));
    d.relationships.forEach(record=>{
        const rec=relationRecordByLabel.get(record.label);
        if(rec)view.append(relationCard(rec));
    });
    const links=crossRelevant(k);
    if(links.length){
        view.append(make('h3','','Connections to other spaces'));
        links.forEach(r=>view.append(relationCard(r)));
    }
    const guided=make('div','guided-card');
    guided.append(make('h3','','Guided exploration'));
    const steps=[
        ['Start with the whole','Read the overview and example before entering any individual concept.'],
        ['Understand the concepts','Explore each concept and notice whether it is a role, a dimension, a context or a process.'],
        ['Understand the relationships','Select each relationship to see what it adds beyond the concepts themselves. A connection does not automatically imply causation.'],
        ['Apply what you learned','Try a short unscored practice question and review the explanation.']
    ];
    if(guidedStep<0){
        guided.append(make('p','','Take a short guided route through this space. You can stop at any point and continue exploring freely.'));
        guided.append(button('Start guided route',()=>{guidedStep=0;renderCompanion();},''));
    } else {
        const [title,desc]=steps[guidedStep];
        guided.append(make('div','small-muted',`GUIDED STEP ${guidedStep+1} OF ${steps.length}`),make('h4','',title),make('p','',desc));
        const bar=make('div','guide-progress');const fill=make('span');fill.style.width=((guidedStep+1)/steps.length*100)+'%';bar.append(fill);guided.append(bar);
        const actions=make('div','companion-actions');
        if(guidedStep>0)actions.append(button('Previous',()=>{guidedStep--;renderCompanion();},''));
        if(guidedStep<steps.length-1)actions.append(button('Next step',()=>{guidedStep++;renderCompanion();},''));
        else actions.append(button('Open practice',()=>{guidedStep=-1;setTab('Practice');},''));
        actions.append(button('Finish tour',()=>{guidedStep=-1;renderCompanion();},''));
        guided.append(actions);
    }
    view.append(guided);
}



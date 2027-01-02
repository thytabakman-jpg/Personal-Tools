/* ===== education/companion.js ===== */
/* AI navigation and ownership
 * Teaching content: thoughtsOughtLegend, terminalTeachingCases, companionFocusCase.
 * Focused lesson rendering: renderTerminalCompanion, renderRelationshipCompanion,
 * renderOughtGroupCompanion, renderCompanion.
 * Interactive teaching labs: jointSpecs, jointLab, jointCrossLab and their state.
 * Reading magnification: final companion controls, independent of Canvas camera.
 * Boundary: this file owns learner presentation, not semantic graph identity,
 * native terminal geometry, Gallery transport or the OBS stage.
 */

function thoughtsOughtLegend(){
  const card=make('div','lesson-card');
  card.append(
    make('h3','','Ought: two research families'),
    make('p','','The Four: root-normative grammar, equivalence closure, fresh-root invariance and quotient image.'),
    make('p','','The Twelve: SDL, G3sdl, Horty–STIT and Watkins, represented for each of three target categories (ought to be, ought to do, reason-sensitive). Each framework keeps its colour across all three peer groups.'),
    make('p','small-muted','The peer groups are an illustrative organization. They do not establish logical equivalence, independent axes or a proved relationship between the two research families. The framework–target cases include different levels of formal support.'),
    make('p','example','Start with a familiar judgment: I regard being reliable as important; I regard keeping a promise as required; I offer respect for commitments as a reason. Be concerns a normative judgment about a person or state, Do concerns an action, and Reason concerns its support. The formal research families examine more specific questions.'),
    make('p','small-muted','Select a group or framework in the 3D stage. This Companion supplies the explanations and teaching diagrams; it is not a second navigation system.')
  );
  return card;
}

// Context-specific teaching: retain the original visual assets and stage navigation.
// === Authored teaching cases and focused source selection ===
const terminalTeachingCases={
 Actuality:['The booking record confirms the room is booked at 2 p.m.','Truth here is distinct from whether it could have been otherwise.'],
 Possibility:['The meeting is booked for Thursday, but Friday is an accessible alternative.','An accessible alternative suffices; actuality and necessity are stronger in a reflexive frame.'],
 Necessity:['Every admissible equilateral triangle has three equal sides.','Necessity concerns all accessible alternatives under the specified definition, not confidence.'],
 Desire:['I would enjoy learning guitar, but have not decided to practise.','Attraction need not become a committed goal.'],
 Goal:['I intend to complete one practice case by Friday.','A goal specifies an intended outcome; a value explains why it matters.'],
 Value:['Being dependable matters to me even when I have no immediate task.','A value can guide several goals without itself being a particular outcome.'],
 Pleasant:['I quietly enjoy the warmth of a cup of tea.','Pleasantness does not require high activation.'],
 Unpleasant:['I feel sad and tired after disappointing news.','Unpleasantness does not require high activation or imply wrongdoing.'],
 Neutral:['I notice a familiar sound with little pleasant or unpleasant feeling.','Low-both affect differs from simultaneous pleasant and unpleasant affect.'],
 Neural:['An alerting cue changes activity in attention-related neural systems.','Neural activity is a biological process, not a direct report of felt arousal.'],
 Bodily:['My pulse rises before speaking although I report feeling calm.','Physiological activation and subjective activation can diverge.'],
 Felt:['I notice feeling keyed up despite having no measurement of my pulse.','Subjective activation is an experience, not a direct physiological measurement.'],
 Self:['I cannot change the delay, but I can regulate my response.','Agency over a response differs from influence over circumstances or other people.'],
 Situation:['I can change the meeting time but not a colleague’s decision.','Control of circumstances differs from interpersonal influence.'],
 Others:['I negotiate with a colleague who remains free to decline.','Interpersonal agency is influence, not entitlement or control over another person.'],
 Choice:['I select walking rather than taking transit.','Selecting an action differs from organizing or performing it.'],
 Planning:['I decide on a route and departure time before leaving.','A plan specifies means; it is not evidence that action occurred.'],
 Execution:['I begin walking and adjust my route around a closure.','Carrying out an intention can include feedback and adaptation.'],
 Context:['Finishing breakfast cues reaching for a toothbrush.','A context supplies a cue; it is not repetition or automaticity.'],
 Repetition:['I repeat the same action after breakfast over several days.','Practice may strengthen learning; repetition alone does not prove automaticity.'],
 Automaticity:['I reach for the toothbrush with little deliberate effort.','Reduced deliberation is a characteristic, not proof of outcome-insensitivity.'],
 Orienting:['I turn toward a sudden noise before deciding what to do.','Orienting directs attention; it need not cause approach or defence.'],
 Approach:['I move toward a friend who waves to me.','Approach concerns engagement; it can coexist with protective responding.'],
 Defence:['I step away from a moving bicycle to protect myself.','Protective responses need not involve aggression or a consciously chosen action.']
};
function companionContextKey(k){return selectedRelation?'relation:'+selectedRelation:graphLeaf(selected)&&parent[selected]===k?'leaf:'+selected:'space:'+k;}
function companionFocusCase(k){return terminalTeachingCases[k]||[conceptLessons[k]?.example||'',data[parent[k]]?.modelNote||''];}
function appendCompanionReveal(card,prompt,answer){if(!prompt||!answer)return;const response=make('p','example',answer);response.hidden=true;const control=button('Reveal answer',()=>{response.hidden=!response.hidden;control.textContent=response.hidden?'Reveal answer':'Hide answer';control.setAttribute('aria-expanded',String(!response.hidden));},'');control.setAttribute('aria-expanded','false');card.append(make('p','',prompt),control,response);}
function companionFocusedSources(view,k,title){
 const card=make('section','lesson-card');card.append(make('h3','',title),make('p','small-muted','These references support the parent framework. They do not independently validate every teaching label or relationship.'));
 const ids=spaceEvidence[k]||spaceEvidence[parent[k]]||[];
 const referencesById=new Map(modelReferences.map(reference=>[reference.id,reference]));
 for(const id of ids){const r=referencesById.get(id);if(!r)continue;const a=make('a','curriculum-source-link',r.authors+' ('+r.year+') · '+r.title);a.href=r.url;a.target='_blank';a.rel='noopener noreferrer';card.append(a,make('p','',r.supports),make('p','small-muted',r.caution));}
 view.append(card);
}
// === Companion lessons: terminal, relationship and Ought group ===
function renderTerminalCompanion(k,leaf,tab){
 if(tab==='Explore'){renderExplore(k);const view=$('exploreView'),card=make('section','lesson-card'),[example,boundary]=companionFocusCase(leaf);card.append(make('h3','','Test the distinction'),make('p','',example));appendCompanionReveal(card,'What makes this an example of '+leaf+' rather than its neighbouring concepts?',boundary);view.append(card);const motion=jointMotionMeaning(leaf);if(motion)view.append(motion);return;}
 if(tab==='Compare'){renderCompare(k,leaf);return;}
 if(tab==='Practice'){renderPractice(k,leaf);return;}
 const view=$(tab.toLowerCase()+'View');view.replaceChildren();const card=make('section','lesson-card');card.style.setProperty('--accent',color(leaf));const [example,boundary]=companionFocusCase(leaf);
 card.append(make('div','mode-caption',name(k)+' · TERMINAL CONCEPT'),make('h2','',name(leaf)),make('p','',conceptLessons[leaf]?.definition||''));
 if(tab==='Sources'){card.append(make('p','small-muted',boundary));view.append(card);companionFocusedSources(view,k,'Evidence and limits for '+leaf);return;}
 card.append(make('h3','','Recognize it in everyday life'),make('p','example',example),make('h3','','What makes it distinct'),make('p','',boundary));view.append(card);
 const related=relationRecords.filter(r=>r.a===leaf||r.b===leaf);if(related.length){view.append(make('h3','','Connections involving '+leaf));related.forEach(r=>view.append(relationCard(r,true)));}
 const next=make('div','companion-actions');next.append(button('Explore the concept',()=>setTab('Explore'),''));view.append(next);
}
function renderRelationshipCompanion(k,r,tab){
 if(tab==='Explore'){renderExplore(k);return;}
 if(tab==='Compare'){renderCompare(k,null,r);return;}
 const view=$(tab.toLowerCase()+'View');view.replaceChildren();const card=make('section','lesson-card');card.append(make('div','mode-caption',tab==='Practice'?'RELATIONSHIP APPLICATION':'RELATIONSHIP · '+r.a+' / '+r.b),make('h2','',tab==='Practice'?'Apply this connection':r.label));
 if(tab==='Practice'){card.append(make('p','',r.example));appendCompanionReveal(card,'Which two concepts are involved, and what is the connection?',r.a+' and '+r.b+': '+r.explanation);}
 else {card.append(make('p','',r.explanation),relationshipDiagram(r),make('p','small-muted',relationshipSemantics[r.label]||'Conceptual connection'));if(tab==='Learn')addExample(card,r.example);}
 view.append(card);
 if(tab==='Sources'){const scopes=[...new Set([data[r.a]?r.a:parent[r.a],data[r.b]?r.b:parent[r.b]].filter(Boolean))];scopes.forEach(s=>companionFocusedSources(view,s,'Related evidence · '+name(s)));}
}
function renderOughtGroupCompanion(group,tab){
 const view=$(tab.toLowerCase()+'View');if(!view)return;view.replaceChildren();
 const objects=oughtGroupIds(group).map(key=>detailRecord(key)).filter(Boolean);
 const card=make('section','lesson-card');card.append(make('h2','',oughtGroupName(group)),make('p','',group==='Four'?'Four distinct formal constructions concerning normative grammar, equivalence, root variation and quotient image. They are not interchangeable claims.':'Compare four frameworks within this normative target. Shared geometry does not establish equivalence.'),make('p','small-muted','Use the 3D stage to enter individual objects. The Companion explains the research without adding another navigation route.'));
 view.append(card);
 if(tab==='Explore'){for(const [i,d] of objects.entries()){const panel=make('details','lesson-card');panel.open=i===0;panel.append(make('summary','',d.name),make('p','small-muted',d.scope));const visual=detailVisual(d,'companion');panel.append(visual);if(d.example_a)addExample(panel,d.example_a);if(d.example_b)addExample(panel,d.example_b);if(d.interaction==='promise-invariance')panel.append(...detailPromiseControl(d,visual));view.append(panel);}return;}
 for(const d of objects){const section=make('section','lesson-card');section.append(make('h3','',d.name),make('p','small-muted',d.scope));if(tab==='Practice'){appendCompanionReveal(section,d.question,d.answer);}else if(tab==='Sources'){section.append(make('p','',d.formal));if(d.source){const a=make('a','','Read research dossier');a.href=d.source;a.target='_blank';a.rel='noopener noreferrer';section.append(a);}}else if(tab==='Compare'){section.append(make('p','',d.formal));if(d.example_b)addExample(section,d.example_b);section.append(make('p','small-muted','Compare the assumptions and the scope, not just the notation.'));}else{if(d.example_a)addExample(section,d.example_a);section.append(make('p','',d.formal));}view.append(section);}
}

// The four existing paths below are copied verbatim from purple-book/scripts/36-modules-view.js.
// === Companion icon primitives and main tab renderer ===
const triangleCompanionIconPaths={
  "Learn": "M3 5h7a3 3 0 0 1 3 3v13c-2-2-5-3-10-2V5Zm18 0h-5a3 3 0 0 0-3 3v13c2-2 5-3 8-2V5ZM6 9h4m-4 4h4",
  "Explore": "M10.5 3a7.5 7.5 0 1 0 0 15 7.5 7.5 0 0 0 0-15ZM16 16l5 5M7 10.5h7m-3.5-3.5v7",
  "Compare": "M4 4h6v16H4z M14 4h6v16h-6z M10 9h4 M14 15h-4",
  "Etymology": "M7 13H6a4 4 0 0 1-.5-8A7 7 0 0 1 18.5 5a4 4 0 0 1-.5 8h-1 M12 7v15 M8 10l4 3 4-3 M4 21l8-5 8 5 M7 19v3m10-3v3",
  "People": "M12.5 7a3.5 3.5 0 1 1-7 0 3.5 3.5 0 1 1 7 0 M2 20v-2a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v2H2ZM16 3.5a3.5 3.5 0 0 1 0 7M18 13a5 5 0 0 1 4 5v2h-3",
  "References": "M12 6C9 3 5 3 2 4v15c3-1 7-1 10 2 3-3 7-3 10-2V4c-3-1-7-1-10 2Zm0 0v15M5 8q2-.5 4 1m-4 3q2-.5 4-1 M15 8q2-.5 4 1m-4 3q2-.5 4-1"
};
function triangleCompanionIcon(id){const svg=document.createElementNS('http://www.w3.org/2000/svg','svg'),path=document.createElementNS('http://www.w3.org/2000/svg','path');svg.setAttribute('viewBox','0 0 24 24');svg.setAttribute('aria-hidden','true');path.setAttribute('d',triangleCompanionIconPaths[id]);svg.append(path);return svg;}
function renderCompanion() {
    const k=current(),d=data[k],detail=activeDetail();
    const group=k==='Ought'&&isNativeOughtGroup(selected)?selected:null;
    const anchor=detail?.key??(selected&&parent[selected]===k?selected:k);
    const rows=sgCompanionTabs('triangle',anchor).filter(t=>t.id!=='Practice').map(t=>t.id==='Sources'?{...t,id:'References',label:'References'}:t),tab=rows.find(t=>t.id===activeCompanionView)??rows[0];
    activeCompanionView=tab.id;
    const strip=document.querySelector('.companion-tabs'),signature=JSON.stringify(rows.map(t=>[t.id,t.label]));
    if(strip.dataset.config!==signature){
        strip.replaceChildren(...rows.map(t=>{const b=button('',()=>setTab(t.id),'');b.append(triangleCompanionIcon(t.id));b.title=t.label;b.setAttribute('aria-label',t.label);b.dataset.view=t.id;b.setAttribute('role','tab');b.setAttribute('type','button');return b;}));strip.dataset.config=signature;
    }
    for(const b of strip.children)b.setAttribute('aria-selected',String(b.dataset.view===tab.id));
    const panelId=tab.content?'customCompanionView':tab.id==='References'?'sourcesView':tab.id.toLowerCase()+'View';
    for(const panel of document.querySelectorAll('#conceptPanel > .companion-view'))panel.hidden=panel.id!==panelId;
    $('crumb').replaceChildren();
    const nativeOughtContext=k==='Ought'&&(!!group||!!(detail&&isNativeOughtDetail(detail)));
    if(nativeOughtContext){
        const currentLabel=detail?name(detail.key):group?oughtGroupName(group):name(k);
        const parentLabel=detail?oughtGroupName(oughtGroupForDetail(detail.key)):name(k);
        $('crumb').append(make('span','crumb-current','Psychology / Thoughts / Ought / '+(detail?parentLabel+' / ':'')+currentLabel));
    }else{
        path.forEach((p,i)=>{if(i)$('crumb').append(' / ');$('crumb').append(button(name(p),()=>{if(transition||leafTransition||oughtNativeMotion||viewModeMotion||deferredTriangleAction)return;if(mapMode){if(p!==k)navigate(p);return;}requestTriangleAction('navigate',p);},''));});
        if(detail)for(const id of objectPath(detail.key).slice(path.length))$('crumb').append(' / ',button(name(id),()=>select(id),''));
    }
    try{
    if(tab.content){const host=$('customCompanionView');sgRenderTabContent(host,tab);if(k!=='Ought'&&!(detail&&isNativeOughtDetail(detail)))appendDetailPicker(host,anchor);return;}
    // Intentionally empty until authored for this anchor through shared Companion data.
    if(tab.id==='Etymology'||tab.id==='People'){$(panelId).replaceChildren();return;}
    const legacyTab=tab.id==='References'?'Sources':tab.id;
    if(detail&&(isNativeOughtDetail(detail)||activeCompanionView!=='Compare')){renderDetailCompanion(detail,legacyTab);return;}
    if(group){renderOughtGroupCompanion(group,legacyTab);return;}
    if(selectedRelation){const r=relationRecordByLabel.get(selectedRelation);if(r){renderRelationshipCompanion(k,r,legacyTab);return;}}
    if(graphLeaf(selected)&&parent[selected]===k){renderTerminalCompanion(k,selected,legacyTab);return;}
    if(activeCompanionView==='Learn'){if(k==='Ought')$('learnView').replaceChildren(thoughtsOughtLegend(),make('p','','Start with a research family in the stage, examine its four cases, and return to compare the family with the others. Be and Do are judgment targets; Reason is a supporting role.'));else renderLearn(k,d);}
    else if(activeCompanionView==='Explore')renderExplore(k);
    else if(activeCompanionView==='Compare')renderCompare(k);
    else if(activeCompanionView==='Practice')renderPractice(k);
    else renderSources(k);
    addCurriculum(k,activeCompanionView);
    if(activeCompanionView==='Explore'&&!detail&&!selectedRelation){const family=data[selected]?selected:k;const view=$('exploreView');const lab=jointLab(family);if(lab)view.append(lab);if(family==='root')view.append(jointCrossLab());else if(['Want','Dominance','Intentional'].includes(family)){const agency=jointLab('Agency');if(agency)view.append(agency);}}
    if(k!=='Ought'&&!detail&&!selectedRelation&&(activeCompanionView==='Learn'||activeCompanionView==='Explore')){
        const anchor=selected&&parent[selected]===k?selected:k;
        appendDetailPicker($(activeCompanionView.toLowerCase()+'View'),anchor);
    }
    }finally{sgBindEducationalContent($(panelId),'triangle',[anchor],()=>tab.id);}

}
// Multi-Object relationship laboratories: teaching only; existing geometry and selection remain owners.
// === Interactive joint labs: definitions, state, diagrams and cross-lab ===
const jointSpecs={
  "root": {
    "title": "A reciprocal psychological episode",
    "type": "reciprocal",
    "intro": "A colleague gives brief feedback. Change the three descriptions independently; a different interpretation, feeling or action can invite a different next step.",
    "inputs": [
      [
        "Thoughts",
        [
          "Useful guidance",
          "Personal rejection"
        ],
        0
      ],
      [
        "Feelings",
        [
          "Calm",
          "Anxious"
        ],
        1
      ],
      [
        "Behaviours",
        [
          "Ask a question",
          "Withdraw"
        ],
        0
      ]
    ]
  },
  "Thoughts": {
    "title": "Reality, standards and desires",
    "type": "roles",
    "intro": "You are preparing for a course. Compare actual practice, the standard you endorse and the amount you want, in minutes this week.",
    "inputs": [
      [
        "Is",
        null,
        40
      ],
      [
        "Ought",
        null,
        70
      ],
      [
        "Want",
        null,
        90
      ]
    ]
  },
  "Feelings": {
    "title": "Three independent affect dimensions",
    "type": "axes",
    "intro": "Change each illustrative rating separately. Similar activation does not imply similar pleasantness or perceived control.",
    "inputs": [
      [
        "Valence",
        null,
        25
      ],
      [
        "Arousal",
        null,
        80
      ],
      [
        "Dominance",
        null,
        30
      ]
    ]
  },
  "Behaviours": {
    "title": "Overlapping action modes",
    "type": "overlap",
    "intro": "Consider preparing a familiar meal while responding to an unexpected sound. More than one mode can describe the same episode.",
    "inputs": [
      [
        "Intentional",
        [
          "Not illustrated",
          "Present"
        ],
        1
      ],
      [
        "Habitual",
        [
          "Not illustrated",
          "Present"
        ],
        1
      ],
      [
        "Reactive",
        [
          "Not illustrated",
          "Present"
        ],
        0
      ]
    ]
  },
  "Is": {
    "title": "Actual, possible and necessary",
    "type": "nested",
    "intro": "Set the truth of a single proposition in the actual world and two accessible alternatives. The actual world belongs to the accessibility frame.",
    "inputs": [
      [
        "Actual world",
        [
          "False",
          "True"
        ],
        1
      ],
      [
        "Alternative A",
        [
          "False",
          "True"
        ],
        0
      ],
      [
        "Alternative B",
        [
          "False",
          "True"
        ],
        1
      ]
    ],
    "colors": [
      "Actuality",
      "Possibility",
      "Necessity"
    ]
  },
  "Ought": {
    "title": "Obligation, enactment and justification",
    "type": "asymmetric",
    "intro": "An explicit agreement calls for returning a borrowed item today. Explore the case without treating enactment as proof of moral correctness.",
    "inputs": [
      [
        "Obligation",
        [
          "Not established",
          "Applies in this example"
        ],
        1
      ],
      [
        "Action",
        [
          "Not returned",
          "Returned on time"
        ],
        0
      ],
      [
        "Reason",
        [
          "Not supplied",
          "Agreement and trust"
        ],
        1
      ]
    ],
    "colors": [
      "Be",
      "Do",
      "Reason"
    ]
  },
  "Want": {
    "title": "Attraction, direction and destination",
    "type": "roles",
    "intro": "Someone wants to learn guitar. Desire, a particular goal and the value behind it can be distinguished.",
    "inputs": [
      [
        "Desire",
        [
          "Absent",
          "Attracted"
        ],
        1
      ],
      [
        "Goal",
        [
          "Not committed",
          "Practice a song"
        ],
        0
      ],
      [
        "Value",
        [
          "Not endorsed",
          "Creativity matters"
        ],
        1
      ]
    ]
  },
  "Valence": {
    "title": "Same net rating, different experience",
    "type": "quadrant",
    "intro": "Use separate pleasantness and unpleasantness ratings in Model B. Two high ratings and two low ratings can share a net difference. The quadrant titles illustrate relative ratings, not clinical cutoffs.",
    "inputs": [
      [
        "Pleasant",
        null,
        80
      ],
      [
        "Unpleasant",
        null,
        80
      ]
    ]
  },
  "Arousal": {
    "title": "Three perspectives on activation",
    "type": "axes",
    "intro": "Choose a qualitative level for each independently described domain. These are not commensurate measurements or additional PAD dimensions.",
    "inputs": [
      [
        "Neural",
        null,
        75
      ],
      [
        "Bodily",
        null,
        80
      ],
      [
        "Felt",
        null,
        25
      ]
    ]
  },
  "Dominance": {
    "title": "Perceived and actual control",
    "type": "quadrant",
    "intro": "Imagine a bounded task with an independently specified opportunity to change it. Compare perceived control with actual available control on an illustrative scale.",
    "inputs": [
      [
        "Perceived control",
        null,
        80
      ],
      [
        "Actual control",
        null,
        30
      ]
    ],
    "colors": [
      "Dominance",
      "Situation"
    ]
  },
  "Intentional": {
    "title": "Action and revisable plans",
    "type": "feedback",
    "intro": "A walking route is blocked. Change the selected goal, plan and observed action independently; feedback may prompt a new plan or choice.",
    "inputs": [
      [
        "Choice",
        [
          "Stay home",
          "Walk to destination"
        ],
        1
      ],
      [
        "Planning",
        [
          "No route",
          "Route prepared"
        ],
        1
      ],
      [
        "Execution",
        [
          "Not started",
          "Route blocked",
          "Alternate route taken"
        ],
        1
      ]
    ]
  },
  "Habitual": {
    "title": "The cue, the practice and the response",
    "type": "convergence",
    "intro": "Think about brushing teeth after breakfast. Describe the context, repetition and observed automaticity separately.",
    "inputs": [
      [
        "Context",
        [
          "Variable",
          "Stable cue"
        ],
        1
      ],
      [
        "Repetition",
        [
          "Little practice",
          "Repeated practice"
        ],
        1
      ],
      [
        "Automaticity",
        [
          "Deliberate",
          "Little deliberation"
        ],
        0
      ]
    ]
  },
  "Reactive": {
    "title": "Attention and competing tendencies",
    "type": "branches",
    "intro": "A dog approaches. Orienting, approach and defence are not mutually exclusive; a person can notice a cue and experience both action tendencies.",
    "inputs": [
      [
        "Orienting",
        [
          "Not illustrated",
          "Attention directed"
        ],
        1
      ],
      [
        "Approach",
        [
          "Not illustrated",
          "Approach tendency"
        ],
        1
      ],
      [
        "Defence",
        [
          "Not illustrated",
          "Protective tendency"
        ],
        1
      ]
    ]
  },
  "Agency": {
    "title": "Agency across the three branches",
    "type": "reciprocal",
    "intro": "Consider applying for a course. Want, perceived control and intentional action can be described separately. Their authored connections are commitment, striving and self-determination.",
    "inputs": [
      [
        "Want",
        [
          "Not desired",
          "Desired"
        ],
        1
      ],
      [
        "Dominance",
        [
          "Low perceived control",
          "High perceived control"
        ],
        0
      ],
      [
        "Intentional",
        [
          "No deliberate step",
          "Application started"
        ],
        0
      ]
    ]
  }
};
Object.assign(jointSpecs,{
  "Reward": {
    "title": "Motivation, reward and engagement",
    "type": "reciprocal",
    "intro": "Someone considers a social activity. Distinguish what is wanted, how pleasant the experience feels and whether engagement occurs.",
    "inputs": [
      [
        "Want",
        [
          "Not desired",
          "Desired"
        ],
        1
      ],
      [
        "Valence",
        [
          "Unpleasant",
          "Neutral",
          "Pleasant",
          "Mixed"
        ],
        3
      ],
      [
        "Approach",
        [
          "Not marked",
          "Engagement"
        ],
        1
      ]
    ],
    "summary": "Want and pleasantness can diverge; approach can occur even in an unpleasant or mixed experience."
  },
  "Demands": {
    "title": "Demands, activation and protection",
    "type": "reciprocal",
    "intro": "Someone expects to give a presentation. Consider the normative judgment, activation and a protective tendency separately.",
    "inputs": [
      [
        "Ought",
        [
          "Flexible standard",
          "Rigid demand"
        ],
        1
      ],
      [
        "Arousal",
        [
          "Low activation",
          "High activation"
        ],
        1
      ],
      [
        "Defence",
        [
          "Not marked",
          "Protective response"
        ],
        1
      ]
    ],
    "summary": "A demand, high activation and a protective response can coexist, but none of these selections proves anxiety or a causal chain."
  },
  "Attention": {
    "title": "Appraisal, activation and attention",
    "type": "reciprocal",
    "intro": "A sudden noise occurs. Describe the current interpretation, attentional orienting and activation without assuming that the cue is dangerous.",
    "inputs": [
      [
        "Is",
        [
          "Cause uncertain",
          "Known ordinary cause"
        ],
        0
      ],
      [
        "Orienting",
        [
          "Not marked",
          "Attention directed"
        ],
        1
      ],
      [
        "Arousal",
        [
          "Low activation",
          "High activation"
        ],
        1
      ]
    ],
    "summary": "Attending to an uncertain stimulus does not establish threat, and activation is not evidence of danger."
  },
  "Decision": {
    "title": "Reasoned decision-making",
    "type": "reciprocal",
    "intro": "Someone decides whether to keep a commitment. Distinguish a descriptive belief, a normative judgment and intentional action.",
    "inputs": [
      [
        "Is",
        [
          "Circumstances uncertain",
          "Circumstances verified"
        ],
        1
      ],
      [
        "Ought",
        [
          "Obligation uncertain",
          "Obligation endorsed"
        ],
        1
      ],
      [
        "Intentional",
        [
          "No decision enacted",
          "A choice enacted"
        ],
        0
      ]
    ],
    "summary": "A verified description alone does not entail a normative judgment; a normative judgment does not establish that the action occurred."
  },
  "Learning": {
    "title": "Standards, feelings and learned responses",
    "type": "reciprocal",
    "intro": "Someone repeatedly responds to a familiar reminder. Compare the judgment, affective experience and habitual response.",
    "inputs": [
      [
        "Ought",
        [
          "No standard marked",
          "Standard endorsed"
        ],
        1
      ],
      [
        "Valence",
        [
          "Unpleasant",
          "Neutral",
          "Pleasant",
          "Mixed"
        ],
        0
      ],
      [
        "Habitual",
        [
          "Not marked",
          "Learned response"
        ],
        1
      ]
    ],
    "summary": "A standard, affective experience and learned response can interact without being identical; repetition or unpleasantness alone does not prove a habit."
  }
});
jointSpecs.Arousal.inputs=[["Neural",["Low","Moderate","High"],2],["Bodily",["Low","Moderate","High"],2],["Felt",["Low","Moderate","High"],0]];
jointSpecs.Valence.colors=["Pleasant","Unpleasant"];jointSpecs.Valence.inputs[0][0]="Pleasantness";jointSpecs.Valence.inputs[1][0]="Unpleasantness";
const jointLabState=Object.create(null);
const jointCrossState={key:'Agency'};
const jointMotionFamilies=[
  {
    "ids": [
      "Be",
      "Do",
      "Reason"
    ],
    "roles": [
      "Compare a current and an ideal state.",
      "Mark an obligation followed by enactment.",
      "Converge grounds toward a judgment."
    ]
  },
  {
    "ids": [
      "Actuality",
      "Possibility",
      "Necessity"
    ],
    "roles": [
      "Keep an actual point stable.",
      "Show alternatives without selecting one.",
      "Preserve an invariant across accessible alternatives."
    ]
  },
  {
    "ids": [
      "Desire",
      "Goal",
      "Value"
    ],
    "roles": [
      "Express attraction without guaranteed action.",
      "Move toward an identifiable intended outcome.",
      "Maintain a direction without a required endpoint."
    ]
  },
  {
    "ids": [
      "Pleasant",
      "Unpleasant",
      "Neutral"
    ],
    "roles": [
      "Mark the positive pole of the valence axis.",
      "Mirror the negative pole without moral implication.",
      "Mark the midpoint; distinguish low both from mixed affect."
    ]
  },
  {
    "ids": [
      "Neural",
      "Bodily",
      "Felt"
    ],
    "roles": [
      "Show signal propagation through a neuron-inspired schematic.",
      "Express bodily activation without depicting a measurement or ECG.",
      "Express subjective intensity rather than physiological signal."
    ]
  },
  {
    "ids": [
      "Self",
      "Situation",
      "Others"
    ],
    "roles": [
      "Express agency over one's response.",
      "Express external constraints and affordances.",
      "Show reciprocal influence, not control over a person."
    ]
  },
  {
    "ids": [
      "Choice",
      "Planning",
      "Execution"
    ],
    "roles": [
      "Select one path while leaving alternatives visible.",
      "Represent anticipated steps.",
      "Represent enactment, not a guarantee of success."
    ]
  },
  {
    "ids": [
      "Context",
      "Repetition",
      "Automaticity"
    ],
    "roles": [
      "Represent a stable contextual cue.",
      "Show recurring activity.",
      "Link a cue with a learned response."
    ]
  },
  {
    "ids": [
      "Orienting",
      "Approach",
      "Defence"
    ],
    "roles": [
      "Shift attention toward a stimulus without required travel.",
      "Close distance to a stimulus.",
      "Express protective bracing or withdrawal by the organism."
    ]
  }
];
function jointReadout(k,v){
 const a=v[0],b=v[1],c=v[2],signed=n=>(n>0?'+':'')+n;
 switch(k){
 case 'root':return 'Interpretation: '+(a?'personal rejection':'useful guidance')+'. Feeling: '+(b?'anxious':'calm')+'. Response: '+(c?'withdraw':'ask a question')+'. The response may generate new information; no causal direction is assumed by the selections.';
 case 'Thoughts':return 'Actual-to-standard gap (minutes): '+signed(b-a)+'. Actual-to-desired gap: '+signed(c-a)+'. Standard-to-desired difference: '+signed(c-b)+'. These are differences in this illustrative example, not measures of distress or logical entailment.';
 case 'Feelings':return 'Valence '+signed(a-50)+' · activation '+b+' · perceived control '+dLabel(c)+'. No emotion is diagnosed from these three ratings.';
 case 'Behaviours':return ([a?'Intentional':'',b?'Habitual':'',c?'Reactive':''].filter(Boolean).join(' + ')+(a+b+c?' ':''))+((a+b+c)>1?'can describe overlapping aspects of this episode.':(a+b+c)===1?'is illustrated here; other modes are not ruled out.':'No mode has been marked; absence of a mark is not evidence of absence.');
 case 'Is':return 'Actual: '+(a?'yes':'no')+' · Possible: '+((a||b||c)?'yes':'no')+' · Necessary: '+((a&&b&&c)?'yes':'no')+' · Contingent: '+((a||b||c)&&!(a&&b&&c)?'yes':'no')+'. These results follow from the specified reflexive frame.';
 case 'Ought':return !a?'No applicable obligation has been established in this example. Enactment alone does not establish one.':(b?'The specified action condition is fulfilled.':'The specified action condition is unfulfilled.')+(c?' A reason is offered; its adequacy remains a separate question.':' No supporting reason is supplied.');
 case 'Want':return (a?'Attraction is reported. ':'No attraction is reported. ')+(b?'A particular goal is endorsed. ':'No particular goal is endorsed. ')+(c?'A value is identified.':'No value is identified.')+' None logically entails the others.';
 case 'Valence':return 'Illustrative net difference: '+signed(a-b)+' · shared minimum (illustrative): '+Math.min(a,b)+'. '+(a>=60&&b>=60?'Both ratings are high: a mixed experience is illustrated.':a<=20&&b<=20?'Both ratings are low: little of either.':a===b?'Balanced ratings, with intensity distinct from net difference.':a>b?'Pleasantness exceeds unpleasantness.':'Unpleasantness exceeds pleasantness.');
 case 'Arousal':return 'Neural '+jointSpecs.Arousal.inputs[0][1][a]+' · bodily '+jointSpecs.Arousal.inputs[1][1][b]+' · felt '+jointSpecs.Arousal.inputs[2][1][c]+'. Divergence is possible; the example does not claim a common measurement scale or infer one observation from another.';
 case 'Dominance':return 'Illustrative calibration difference (perceived minus available): '+signed(a-b)+'. '+(a>b?'Perceived control exceeds the stipulated available control.':a<b?'Available control exceeds perceived control.':'The stipulated ratings align.')+' Actual control requires independent evidence.';
 case 'Intentional':return (a?'Walking is selected. ':'Staying home is selected. ')+(b?'A route is planned. ':'No route is specified. ')+(['No action observed.','An obstacle is observed; consider revising the plan or choice.','An alternate route was taken; compare it with the selected goal.'][c])+' The modes can feed back rather than follow a mandatory sequence.';
 case 'Habitual':return (a?'A stable cue is reported. ':'The context varies. ')+(b?'Practice is repeated. ':'Little practice is reported. ')+(c?'The observed response involves little deliberation.':'The observed response is deliberate.')+' Context and repetition can support learning, but neither proves automaticity.';
 case 'Reactive':return (a?'Attention is directed. ':'Orienting is not marked. ')+(b&&c?'Approach and protective tendencies coexist.':b?'Approach is marked.':c?'Protection is marked.':'Neither action tendency is marked.')+' This is not a fixed sequence or a diagnosis.';
 case 'Agency':return (a?'A desired outcome is present. ':'No desired outcome is marked. ')+(b?'High perceived control is reported. ':'Low perceived control is reported. ')+(c?'A deliberate step is reported.':'No deliberate step is reported.')+' The three may interact, but the selections do not imply a causal law or a single agency score.';
 default:{const s=jointSpecs[k];return s?.summary?s.inputs.map((i,j)=>i[0]+': '+i[1][v[j]]).join(' · ')+'. '+s.summary:'';}
 }
 function dLabel(x){return x<34?'low':x>66?'high':'middle';}
}

function jointDiagram(k,spec,v){
 const s=teachingSvg(spec.title+' — '+jointReadout(k,v),360,210);
 const col=i=>color(spec.colors?.[i]||spec.inputs[i]?.[0]||'Thoughts');
 const value=i=>spec.inputs[i][1]?spec.inputs[i][1][v[i]]:String(v[i]);
 const el=(tag,attrs)=>s.append(diagramEl(tag,attrs));
 const node=(i,x,y,w=108,h=66)=>cnode(s,x,y,w,h,spec.inputs[i][0],value(i),col(i));
 const link=(a,b,both=false)=>nodeLink(s,a,b,both);
 const line=(x1,y1,x2,y2)=>dl(s,x1,y1,x2,y2,'#91ABC8',1.6);
 const dashed=(a,b)=>{const [x1,y1]=nodeBoundary(a,b),[x2,y2]=nodeBoundary(b,a);cpath(s,`M${x1} ${y1} L${x2} ${y2}`,'#91ABC8',true);};
 if(spec.type==='quadrant'){
   const x=68,y=12,w=265,h=160;
   if(k==='Dominance'){
    el('path',{d:`M${x} ${y+h} L${x} ${y} H${x+w} Z`,fill:col(1),'fill-opacity':.09});
    el('path',{d:`M${x} ${y+h} H${x+w} V${y} Z`,fill:col(0),'fill-opacity':.13});
    el('path',{d:`M${x} ${y+h} L${x+w} ${y}`,fill:'none',stroke:'currentColor','stroke-opacity':.65,'stroke-dasharray':'5 4'});
    dt(s,139,32,'More available',10);dt(s,259,154,'More perceived',10);
   }else{
    for(let i=0;i<2;i++)for(let j=0;j<2;j++)el('rect',{x:x+i*w/2,y:y+j*h/2,width:w/2,height:h/2,fill:i===0?col(1):col(0),'fill-opacity':i===j?.07:.14,stroke:'currentColor','stroke-opacity':.18});
    dt(s,134,30,'Unpleasant',11);dt(s,267,30,'Mixed',11);dt(s,134,158,'Low both',11);dt(s,267,158,'Pleasant',11);
   }
   line(x,y,x,y+h);line(x,y+h,x+w,y+h);
   dt(s,x,y+h+12,'0',10);dt(s,x+w,y+h+12,'100',10);dt(s,x-9,y+5,'100',10,'end');
   dt(s,200,202,spec.inputs[0][0]+' →',11);s.append(diagramEl('text',{x:17,y:89,fill:'currentColor','font-size':11,transform:'rotate(-90 17 89)','text-anchor':'middle'},spec.inputs[1][0]+' →'));
   const [xx,yy]=ratingPoint(x,y,w,h,v[0],v[1]);const marker=diagramEl('g',{'aria-label':'Selected illustrative ratings'});marker.append(diagramEl('circle',{cx:xx,cy:yy,r:7.5,fill:'none',stroke:col(0),'stroke-width':1.5}));marker.append(diagramEl('circle',{cx:xx,cy:yy,r:2.2,fill:'#eef5ff'}));s.append(marker);return s;
 }
 if(spec.type==='axes'||k==='Thoughts'){
  for(let i=0;i<3;i++){
   const y=35+i*58,isQual=!!spec.inputs[i][1],rating=isQual?50*v[i]:v[i],signed=k==='Feelings'&&i===0;
   dt(s,10,y-9,spec.inputs[i][0],12,'start');el('rect',{x:12,y,width:300,height:7,rx:3.5,fill:col(i),'fill-opacity':.18});
   if(signed){const px=12+3*rating;el('rect',{x:Math.min(162,px),y,width:Math.abs(px-162),height:7,rx:3.5,fill:col(i),'fill-opacity':.75});line(162,y-4,162,y+11);}
   else el('rect',{x:12,y,width:3*rating,height:7,rx:3.5,fill:col(i),'fill-opacity':.68});
   el('circle',{cx:12+3*rating,cy:y+3.5,r:5.5,fill:col(i),stroke:'currentColor','stroke-width':.8});
   const read=signed?String(v[i]-50):isQual?value(i):k==='Thoughts'?v[i]+' min':String(v[i]);dt(s,350,y-9,read,11,'end');
  }return s;
 }
 if(spec.type==='nested'){
  for(let i=0;i<3;i++)node(i,5+i*118,10,112,62);
  const r=[v.some(Boolean),!!v[0],v.every(Boolean)],names=['Possible','Actual','Necessary'];
  for(let i=0;i<3;i++){const c=col([1,0,2][i]);el('rect',{x:5+i*118,y:119,width:112,height:60,rx:8,fill:c,'fill-opacity':r[i]?.18:.035,stroke:c,'stroke-opacity':.7});dt(s,61+i*118,141,names[i],12);dt(s,61+i*118,160,r[i]?'Yes':'No',12);}
  dt(s,180,99,'Same proposition · specified reflexive frame',11);return s;
 }
 if(spec.type==='overlap'){
  const centers=[[135,76],[225,76],[180,132]];
  for(let i=0;i<3;i++){const [cx,cy]=centers[i];el('circle',{cx,cy,r:65,fill:col(i),'fill-opacity':v[i]?.23:.025,stroke:col(i),'stroke-opacity':v[i]?1:.35,'stroke-dasharray':v[i]?'none':'4 4'});}
  dt(s,109,57,'Intentional',12);dt(s,251,57,'Habitual',12);dt(s,180,172,'Reactive',12);dt(s,180,100,'One episode',11);return s;
 }
 if(spec.type==='reciprocal'){
  const boxes=[[118,5,124,65],[4,140,134,65],[222,140,134,65]];
  if(spec.summary){
   const hub=[150,89,60,31];boxes.forEach(b=>dashed(b,hub));el('rect',{x:150,y:89,width:60,height:31,rx:6,fill:'currentColor','fill-opacity':.05,stroke:'currentColor','stroke-opacity':.3});dt(s,180,108,'Joint case',10);
  }else{
   link(boxes[0],boxes[1],true);link(boxes[0],boxes[2],true);link(boxes[1],boxes[2],true);
   if(k==='Agency'){dt(s,75,101,'Commitment',11);dt(s,284,101,'Striving',11);dt(s,180,132,'Self-determination',10);dt(s,180,107,'Agency',13);}
   else dt(s,180,107,'Feedback',12);
  }
  boxes.forEach((b,i)=>node(i,...b));return s;
 }
 if(spec.type==='asymmetric'){
  const boxes=[[190,7,164,68],[6,130,164,68],[6,7,164,68]],out=[190,130,164,68];
  link(boxes[2],boxes[0]);link(boxes[0],out);link(boxes[1],out);
  boxes.forEach((b,i)=>node(i,...b));
  cnode(s,...out,'Specified fulfilment',!v[0]?'Not established':v[1]?'Fulfilled':'Unfulfilled',col(1));
  dt(s,87,98,'Reason is support,',10);dt(s,87,112,'not proof',10);dt(s,315,105,'Applicable',10);dt(s,315,118,'condition',10);return s;
 }
 if(spec.type==='convergence'||spec.type==='branches'){
  const top=spec.type==='branches'?[0]:[0,1],bottom=spec.type==='branches'?[1,2]:[2];
  const boxes=new Map();top.forEach((i,j)=>boxes.set(i,[top.length===1?116:12+j*208,7,132,66]));bottom.forEach((i,j)=>boxes.set(i,[bottom.length===1?116:12+j*208,137,132,66]));
  for(const a of top)for(const b of bottom)dashed(boxes.get(a),boxes.get(b));
  for(const [i,b] of boxes)node(i,...b);dt(s,180,109,spec.type==='convergence'?'May support learning':'May co-occur',11);return s;
 }
 const boxes=[[5,42,110,80],[125,42,110,80],[245,42,110,80]];
 if(spec.type==='feedback'){link(boxes[0],boxes[1]);link(boxes[1],boxes[2]);el('path',{d:'M300 123 V155 H60 V126',fill:'none',stroke:'currentColor','stroke-opacity':.55,'stroke-dasharray':'5 4'});el('path',{d:'M55 134 L60 126 L65 134',fill:'none',stroke:'currentColor','stroke-opacity':.65,'stroke-width':1.5});dt(s,180,179,'Feedback can revise earlier decisions',11);}
 else {
  line(60,123,60,155);line(180,123,180,155);line(300,123,300,155);line(60,155,300,155);dt(s,180,179,'Distinct roles in one example',11);
  if(k==='Want'){for(const [x,c] of [[60,col(0)],[180,col(1)],[300,col(2)]])el('circle',{cx:x,cy:20,r:13,fill:'none',stroke:c,'stroke-opacity':.6});el('path',{d:'M45 20 Q51 5 60 20 Q69 35 75 20',fill:'none',stroke:col(0),'stroke-width':2});el('circle',{cx:180,cy:20,r:7,fill:'none',stroke:col(1),'stroke-width':2});el('circle',{cx:180,cy:20,r:2.5,fill:col(1)});el('path',{d:'M300 8 L306 30 L300 25 L294 30 Z',fill:col(2)});}
 }
 boxes.forEach((b,i)=>node(i,...b));return s;
}
function jointLab(k,embedded=false){
 const spec=jointSpecs[k];if(!spec)return null;
 const card=make('section',embedded?'':'lesson-card'),body=make('div','structural-diagram'),controls=make('div',''),status=make('p','example');
 if(embedded)card.style.marginTop='16px';
 const state=jointLabState[k]||(jointLabState[k]=spec.inputs.map(i=>i[2]));
 card.dataset.jointLab=k;card.append(make('div','mode-caption','INTERACTIVE RELATIONSHIPS'),make('h3','',spec.title),make('p','',spec.intro),body);
 status.setAttribute('role','status');status.setAttribute('aria-live','polite');
 function draw(){body.replaceChildren(jointDiagram(k,spec,state));status.textContent=jointReadout(k,state);}
 const fields=[];
 const ratingText=(i,n)=>k==='Thoughts'?n+' min':k==='Feelings'&&i===0?((n>50?'+':'')+(n-50)):String(n);
 spec.inputs.forEach(([label,opts],i)=>{
  const field=make('div','axis'),wrap=make('label','axis-title'),input=document.createElement(opts?'select':'input'),val=make('span','mode-caption');
  if(opts){input.className='palette-select';for(const [j,t] of opts.entries()){const option=make('option','',t);option.value=String(j);input.append(option);}}
  else {input.type='range';input.min='0';input.max='100';input.step='1';input.style.setProperty('--axis-color',color(spec.colors?.[i]||label));}
  input.id='joint-'+k+'-'+i;wrap.htmlFor=input.id;input.value=String(state[i]);input.setAttribute('aria-label',label+' illustrative value');val.textContent=opts?'':ratingText(i,state[i]);if(!opts)input.setAttribute('aria-valuetext',ratingText(i,state[i]));
  input.addEventListener(opts?'change':'input',()=>{state[i]=Number(input.value);val.textContent=opts?'':ratingText(i,state[i]);if(!opts)input.setAttribute('aria-valuetext',ratingText(i,state[i]));draw();});
  wrap.append(make('span','',label),val);field.append(wrap,input);if(opts){input.style.width='100%';input.style.maxWidth='100%';}controls.append(field);fields.push([input,val,opts]);
 });
 const presets=make('div','lens-buttons');
 function apply(values){values.forEach((v,i)=>{state[i]=v;fields[i][0].value=String(v);fields[i][1].textContent=fields[i][2]?'':ratingText(i,v);if(!fields[i][2])fields[i][0].setAttribute('aria-valuetext',ratingText(i,v));});draw();}
 if(k==='Valence'){presets.append(button('Low both',()=>apply([5,5]),''),button('Mixed',()=>apply([80,80]),''));}
 if(k==='Dominance'){presets.append(button('Aligned',()=>apply([70,70]),''),button('Overestimate',()=>apply([80,30]),''),button('Underestimate',()=>apply([25,75]),''));}
 if(k==='Agency'){presets.append(button('Ready to act',()=>apply([1,1,1]),''),button('Wants it, feels stuck',()=>apply([1,0,0]),''));}
 presets.append(button('Reset example',()=>apply(spec.inputs.map(i=>i[2])),''));draw();
 card.append(controls,presets,status,make('p','small-muted','Illustrative teaching exercise; not a clinical assessment, validated score or new causal claim. Changes do not alter the main stage or saved model ratings.'));
 return card;
}

function jointMotionMeaning(leaf){
 const family=jointMotionFamilies.find(f=>f.ids.includes(leaf));if(!family)return null;
 const card=make('details','lesson-card');card.append(make('summary','','Compare the visual language'));
 family.ids.forEach((id,i)=>{const p=make('p','');const lead=make('strong','',id+(id===leaf?' (selected)':'')+': ');lead.style.color=color(id);p.append(lead,document.createTextNode(family.roles[i]));card.append(p);});
 card.append(make('p','small-muted','Shared geometry conveys family resemblance; differences in motion convey the concept. The 3D stage remains the visual and navigation owner.'));return card;
}

function jointCrossLab(){
 const card=make('section','lesson-card'),label=make('label','axis-title','Explore a cross-branch case'),select=document.createElement('select'),host=make('div','');
 const keys=['Agency','Reward','Demands','Attention','Decision','Learning'];
 select.className='palette-select';select.id='joint-cross-case';label.htmlFor=select.id;select.setAttribute('aria-label','Cross-branch psychology case');select.style.width='100%';select.style.maxWidth='100%';
 keys.forEach(k=>{const o=make('option','',jointSpecs[k].title);o.value=k;select.append(o);});
 select.value=jointCrossState.key;function draw(){jointCrossState.key=select.value;host.replaceChildren(jointLab(select.value,true));}
 select.addEventListener('change',draw);
 card.append(make('h3','','Across the branches'),make('p','small-muted','Select a case combining three concepts. The cases do not alter the model graph.'),label,select,host);draw();return card;
}

/* Companion reading magnification is independent of all native camera state. */
(function bindCompanionReadingZoom(){
    const panel=$('companion'),out=$('companionZoomOut'),reset=$('companionZoomReset'),inc=$('companionZoomIn'),value=$('companionZoomValue');
    if(!panel||!out||!reset||!inc||!value)return;
    const key='triangle-companion-reading-percent',min=75,max=200,step=25;
    const normalize=n=>Number.isFinite(n)?Math.max(min,Math.min(max,Math.round(n/step)*step)):100;
    let percent=100;
    try{const saved=localStorage.getItem(key);if(saved!==null)percent=normalize(Number(saved));}catch{}
    function apply(next,persist=true){
        percent=normalize(next);
        panel.style.setProperty('--companion-reading-scale',String(percent/100));
        value.textContent=percent+'%';
        out.disabled=percent===min;inc.disabled=percent===max;
        if(persist)try{localStorage.setItem(key,String(percent));}catch{}
    }
    out.addEventListener('click',()=>apply(percent-step));
    inc.addEventListener('click',()=>apply(percent+step));
    reset.addEventListener('click',()=>apply(100));
    // Normal wheel scrolling remains native; a modified wheel/trackpad pinch
    // over this panel changes only reading size, never the stage camera.
    let wheel=0;
    panel.addEventListener('wheel',e=>{
        if(!e.ctrlKey||document.body.classList.contains('study-mode')){wheel=0;return;}
        e.preventDefault();
        const delta=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?panel.clientHeight:1);
        if(wheel&&Math.sign(wheel)!==Math.sign(delta))wheel=0;
        wheel+=delta;
        if(Math.abs(wheel)>=60){apply(percent-Math.sign(wheel)*step);wheel=0;}
    },{passive:false});
    apply(percent,false);
})();

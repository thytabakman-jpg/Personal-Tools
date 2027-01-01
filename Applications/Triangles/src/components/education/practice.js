/* ===== education/practice.js ===== */
const companionPracticeOrders=new Map();
function shuffledPracticeOptions(options,key){
 const cacheKey=JSON.stringify([key,options]);if(companionPracticeOrders.has(cacheKey))return companionPracticeOrders.get(cacheKey).slice();
 const ordered=options.slice();for(let i=ordered.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[ordered[i],ordered[j]]=[ordered[j],ordered[i]];}
 if(companionPracticeOrders.size>=1024)companionPracticeOrders.delete(companionPracticeOrders.keys().next().value);
 companionPracticeOrders.set(cacheKey,ordered);return ordered.slice();
}
function makePracticeQuestion(k,index,focus=null) {
    const d=data[k],round=Math.floor(index/3),mode=index%3;
    if(focus&&d.nodes.includes(focus)){
        const siblings=d.nodes.filter(n=>n!==focus),target=mode===2?siblings[round%siblings.length]||focus:focus;
        const scenario=companionFocusCase(target)[0],detail=mode===1?conceptLessons[target]?.definition:scenario;
        return {id:k+'-'+focus+'-'+index,type:'concept',prompt:k==='Is'&&mode!==1?'Which modal property is strongest on the stated information?':'Which concept best matches the information?',detail:detail||'',correct:target,options:shuffledPracticeOptions(d.nodes,'terminal:'+focus+':'+index),target,mode};
    }
    if(!d.nodes.length&&!d.relationships.length)return null;
    if(d.relationships.length&&(mode===1||!d.nodes.length)){
        const i=round%d.relationships.length,record=d.relationships[i],label=record.label,a=record.a,b=record.b;
        return {id:k+'-'+index,type:'relationship',prompt:`Which relationship connects ${a} and ${b}?`,detail:`Identify the model relationship between ${a} and ${b}.`,correct:label,options:shuffledPracticeOptions(d.relationships.map(r=>r.label),k+':relationship:'+index),record:relationRecordByLabel.get(label)};
    }
    const i=(round+(mode===2?1:0))%d.nodes.length,target=d.nodes[i];
    if(k==='Is'&&mode===2){const examples={Actuality:'The proposition is true at the designated world; nothing has been established about the alternatives.',Possibility:'The proposition is false here but true in an accessible alternative.',Necessity:'The proposition is true in every accessible world, including this one.'};return {id:k+'-'+index,type:'concept',prompt:'Which is the strongest modal property established by this information?',detail:examples[target],correct:target,options:shuffledPracticeOptions(d.nodes,k+':concept:'+index),target,mode};}
    return {id:k+'-'+index,type:'concept',prompt:mode===2?'Which concept best matches this example?':'Which concept is described by this definition?',detail:mode===2?(conceptLessons[target]?.example||''):(conceptLessons[target]?.definition||''),correct:target,options:shuffledPracticeOptions(d.nodes,k+':concept:'+index),target,mode};
}
function renderPractice(k,focus=null) {
    const view=$('practiceView');view.replaceChildren();
    const context=focus?k+':'+focus:k;
    if(practiceSpaceKey!==context){practiceSpaceKey=context;practiceIndex=0;practiceChoice=null;practiceAttempt=null;}
    const q=makePracticeQuestion(k,practiceIndex,focus);
    view.append(make('h2','',focus?'Practice '+focus:'Practice this space'));
    view.append(make('p','','Short, unscored retrieval and application exercises. Submit an answer to receive an explanation, then explore alternatives without changing your original response.'));
    if(!q){view.append(make('p','small-muted','No practice questions are available for this space yet.'));return;}
    const card=make('div','practice-card');card.append(make('div','mode-caption',`QUESTION ${practiceIndex+1} · ${q.type==='concept'?'CONCEPT':'RELATIONSHIP'}`),make('h3','',q.prompt),make('p','',q.detail));
    const choices=make('div','choice-list');
    q.options.forEach(opt=>{
        const b=button(opt,()=>{
            if(practiceAttempt){practiceAttempt.focus=opt;renderCompanion();}
            else {practiceChoice=opt;renderCompanion();}
        },'choice-option');
        b.setAttribute('aria-pressed',String(practiceAttempt?practiceAttempt.focus===opt:practiceChoice===opt));
        if(practiceAttempt&&opt===practiceAttempt.answer)b.classList.add(practiceAttempt.correct?'is-answer':'is-wrong');
        choices.append(b);
    });
    card.append(choices);
    if(!practiceAttempt){
        card.append(button('Check answer',()=>{
            if(!practiceChoice)return;
            practiceAttempt={question:q,answer:practiceChoice,correct:practiceChoice===q.correct,focus:practiceChoice===q.correct?(q.options.find(x=>x!==q.correct)||q.correct):practiceChoice};
            renderCompanion();
        },''));
        card.lastChild.disabled=!practiceChoice;
    } else {
        const fb=make('div','feedback-card '+(practiceAttempt.correct?'correct':'incorrect'));
        fb.setAttribute('role','status');fb.setAttribute('aria-live','polite');
        fb.append(make('div','feedback-title',practiceAttempt.correct?(q.type==='relationship'?'Correct. You identified the intended relationship.':'Correct. You identified the intended concept.'):'Not quite. Here is the distinction.'));
        fb.append(make('p','',practiceAttempt.correct?'Your original response matches the model information.':'The correct response is '+q.correct+'. Your original response was '+practiceAttempt.answer+'.'));
        fb.append(make('div','original-answer','Original submitted response: '+practiceAttempt.answer+' · '+(practiceAttempt.correct?'Correct':'Needs review')+'. Exploring alternatives does not change this response.'));
        const focus=practiceAttempt.focus;
        if(q.type==='concept'){
            const correctCol=make('div','compare-col');correctCol.append(make('h4','',q.correct),make('p','',conceptLessons[q.correct]?.definition||''));addExample(correctCol,conceptLessons[q.correct]?.example||'');
            const focusCol=make('div','compare-col');focusCol.append(make('h4','',focus===q.correct?'Correct concept':focus),make('p','',conceptLessons[focus]?.definition||''));addExample(focusCol,conceptLessons[focus]?.example||'');
            const pair=make('div','compare-pair');pair.append(correctCol,focusCol);
            fb.append(make('h4','','Compare the concepts'),pair);
            if(practiceAttempt.correct)fb.append(make('p','','The definition or example points to '+q.correct+'. You can now examine the other options to see how their meanings differ.'));
            else fb.append(make('p','','Your selected concept describes a different part of the model. Compare its definition with the target concept rather than relying on the label alone.'));
        } else {
            const correctRec=relationRecordByLabel.get(q.correct),focusRec=relationRecordByLabel.get(focus);
            const pair=make('div','compare-pair');
            for(const r of [correctRec,focusRec]){
                const col=make('div','compare-col');col.append(make('h4','',r?.label||'Relationship'),make('p','',r?`${r.a} · ${r.b}`:''),make('p','',r?.explanation||''));addExample(col,r?.example||'');pair.append(col);
            }
            fb.append(make('h4','','Compare the relationships'),pair);
            fb.append(make('p','',practiceAttempt.correct?'This relationship connects the two endpoints named in the prompt.':'The selected relationship connects a different pair of concepts. Compare the endpoints and explanations.'));
        }
        const explore=make('div','companion-actions');explore.append(make('span','small-muted','Explore another option:'));
        q.options.filter(opt=>opt!==focus).forEach(opt=>explore.append(button(opt,()=>{practiceAttempt.focus=opt;renderCompanion();},'')));
        fb.append(explore);
        const review=make('details','option-review');
        review.append(make('summary','','Review every option'));
        q.options.forEach(opt=>{
            const item=make('article','option-review-item');
            const status=opt===q.correct?'Intended answer':opt===practiceAttempt.answer?'Your submitted answer':'Alternative';
            item.append(make('div','mode-caption',status),make('h4','',opt));
            if(q.type==='concept'){
                item.append(make('p','',conceptLessons[opt]?.definition||'No definition is available.'));
                addExample(item,conceptLessons[opt]?.example||'');
            } else {
                const r=relationRecordByLabel.get(opt);
                if(r)item.append(make('p','',r.a+' · '+r.b),make('p','',r.explanation));
                addExample(item,r?.example||'');
            }
            review.append(item);
        });
        fb.append(review);
        card.append(fb);
        card.append(button('Next question',()=>{practiceIndex++;practiceChoice=null;practiceAttempt=null;renderCompanion();},''));
    }
    view.append(card);
}



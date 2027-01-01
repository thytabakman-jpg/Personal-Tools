(function(PB){
'use strict';
(()=>{const profile=PB.config,{shuffle}=PB.util;
function form(){const {book:BOOK,bookMappings:META,nceAdditions:nceAdd}=PB.raw,Q=BOOK.questions,SECTIONS=BOOK.sections,domains=profile.NCE.domains,quotas=profile.NCE.quotas,originalItem=PB.repository.originalItem;const pool=Q.filter(q=>!META[q.id].hold&&!META[q.id].holdOriginal).map(q=>originalItem(q,'NCE'));
        const bank = [...pool, ...nceAdd.map(q => ({ ...q, source: q.source || 'https://www.nbcc.org/exams/nce/' }))], scored = [];
        for (let i = 0; i < domains.length; i++) {
            const p = shuffle(bank.filter(q => q.domain === domains[i] && (domains[i] !== 'Areas of Clinical Focus' || q.id.startsWith(profile.NCE.clinicalFocusBankPrefix))));
            if (p.length < quotas[i])
                throw Error('NCE pool shortage: ' + domains[i]);
            scored.push(...p.slice(0, quotas[i]));
        }
        const ids = new Set(scored.map(q => q.id)), extra = shuffle(bank.filter(q => !ids.has(q.id))).slice(0, profile.NCE.unscored);
        return shuffle([...scored.map(q => ({ ...q, practiceScored: true })), ...extra.map(q => ({ ...q, practiceScored: false }))]);
}

PB.exams.register('NCE',{selection:(q,st)=>q.kind==='IG'?'append':q.multi?'toggle':st.m==='sim'?'toggle-single':'replace',modes:Object.freeze(['learn','sim']),form,book:true,bookDomain:q=>PB.raw.nceMap[q.id].candidate,bookMapping:'Provisional domain mapping',variationMapping:()=> 'Provisional parent-domain mapping; variation classification pending',additional:()=>PB.raw.nceAdditions.map(q=>({...q,family:q.id,competency:q.topic||q.domain,topic:q.topic||q.prompt,depth:1,source:q.source||'https://www.nbcc.org/exams/nce/'})),notices:['Provisional domain classification; practice form not validated.'],describe:m=>m==='learn'?'Breadth-first learning · 6 areas':'200 items · 160 practice-scored · 225 minutes'});})();
})(PB_MODULE("modules/exam-nce.js",["config", "exams", "raw", "repository", "util"],[]));
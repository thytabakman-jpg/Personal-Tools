(function(PB){
'use strict';
(()=>{const profile=PB.config,{shuffle}=PB.util;
function form(){const {book:BOOK,bookMappings:META}=PB.raw,Q=BOOK.questions,SECTIONS=BOOK.sections,originalItem=PB.repository.originalItem;const pool=Q.filter(q=>!META[q.id].hold&&!META[q.id].holdOriginal).map(q=>originalItem(q,'CPCE'));
            let chosen = [];
            for (let sec = 0; sec < profile.CPCE.domains.length; sec++) {
                const p = shuffle(pool.filter(q => q.domain === SECTIONS[sec]));
                if (p.length < profile.CPCE.itemsPerArea)
                    throw Error('CPCE pool shortage');
                chosen.push(...p.slice(0, profile.CPCE.itemsPerArea).map((q, i) => ({ ...q, practiceScored: i < profile.CPCE.scoredPerArea })));
            }
            return shuffle(chosen);
}
PB.exams.register('CPCE',{selection:(q,st)=>q.kind==='IG'?'append':q.multi?'toggle':st.m==='sim'?'toggle-single':'replace',modes:Object.freeze(['archive','sim']),form,archive:true,book:true,bookDomain:q=>PB.raw.book.sections[q.section],variationArea:(original,r)=>r.cpceArea||original.domain,variationMapping:r=>r.cpceArea?'Targeted domain correction; review pending':'Source section retained; variation domain review pending',prefix:q=>q.domain===profile.CPCE.supplement?'Supplemental book material · ':'',describe:m=>m==='learn'?'Breadth-first learning · 8 exam areas + 1 supplemental book lane':'160 items · 136 practice-scored · 225 minutes'});})();
})(PB_MODULE("modules/exam-cpce.js",["config", "exams", "raw", "repository", "util"],[]));
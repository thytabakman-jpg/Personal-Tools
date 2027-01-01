(function(PB){

'use strict';
PB.learning = (() => {
    const { byArea, areasFor, practiceIdentity } = PB.repository, { shuffle } = PB.util;
    const {history,state,bump}=PB.coverage;
    const minimum = PB.util.argmin;
    // One authoritative NCE learning curriculum; general bank and scored forms retain their own mappings.
    const rotationData=PB.util.read('studyRotation');
    const curriculum=rotationData.curriculum;
    const nceDomains=new Map(), approvedNceVariations=new Set(curriculum.approvedVariationIds);
    const originalQuestions=new Map(PB.raw.book.questions.map(q=>[q.id,q]));
    const curriculumAreas=areasFor('NCE'), originalsPerArea=20; // Approved cohort policy.
    if(curriculum.domains.length!==curriculumAreas.length)throw Error('Invalid NCE curriculum domains');
    for(const row of curriculum.domains){
        if(!curriculumAreas.includes(row.domain)||row.originalIds.length!==originalsPerArea)throw Error('Invalid NCE curriculum area');
        for(const id of row.originalIds){
            if(nceDomains.has(id)||!PB.repository.indexes.NCE.has('NCE-B'+id+'-O'))throw Error('Invalid NCE curriculum original '+id);
            nceDomains.set(id,row.domain);
        }
    }
    if(nceDomains.size!==curriculumAreas.length*originalsPerArea||new Set(nceDomains.values()).size!==curriculumAreas.length)throw Error('Invalid NCE curriculum size');
    const nceOriginalIds=Object.freeze([...nceDomains.keys()].map(id=>'NCE-B'+id+'-O'));
    function nceLearningItem(q){
        if(!q||!nceDomains.has(q.originalId))return null;
        const source=originalQuestions.get(q.originalId), originalId='NCE-B'+source.id+'-O';
        if(q.options?.length!==4||q.options.some((o,i)=>o.text!==source.choices[i]))return null;
        const keyed=q.options.flatMap((o,i)=>o.weight===1?[i]:[]);
        if(keyed.length!==1||q.options.some(o=>o.weight!==0&&o.weight!==1))return null;
        if(q.depth===0){if(q.id!==originalId||q.prompt!==source.stem||keyed[0]!==source.key)return null;}
        else {
            const canonical=PB.repository.occurrenceIndexes.NCE.get(q.id);
            if(!approvedNceVariations.has(q.id)||!canonical||canonical.originalId!==q.originalId||canonical.prompt!==q.prompt||canonical.depth!==q.depth||canonical.options.some((o,i)=>o.text!==q.options[i].text||o.weight!==q.options[i].weight)||source.positionSensitive||keyed[0]===source.key||q.prompt===source.stem||!q.prompt?.trim())return null;
        }
        const domain=nceDomains.get(source.id);
        return {...q,domain,title:domain,mappingStatus:'Curated NCE learning domain; independent modern-key review pending',bookPage:source.page,printedQuestion:source.printed};
    }
    for(const id of nceOriginalIds)if(!nceLearningItem(PB.repository.indexes.NCE.get(id)))throw Error('NCE original failed exact-source contract '+id);
    for(const id of approvedNceVariations)if(!nceLearningItem(PB.repository.occurrenceIndexes.NCE.get(id))||PB.repository.occurrenceIndexes.NCE.get(id).depth===0)throw Error('Invalid approved NCE variation '+id);
    const nceLearning=Object.freeze({originalIds:nceOriginalIds,project:nceLearningItem});
    const ncePriorityIds=nceLearning.originalIds;
    // Owner-selected showcase: one exact original per approved domain, in opening order.
    const flagshipSource=curriculum.flagshipOpeningIds;
    if(!Array.isArray(flagshipSource)||flagshipSource.length!==curriculumAreas.length||new Set(flagshipSource).size!==flagshipSource.length||flagshipSource.some(id=>!nceLearning.originalIds.includes(id)))throw Error('Invalid NCE flagship opening cohort');
    const flagshipIds=Object.freeze([...flagshipSource]);
    const flagshipSet=new Set(flagshipIds);
    const flagshipDomains=new Set(flagshipIds.map(id=>nceLearning.project(PB.repository.indexes.NCE.get(id))?.domain));
    if(flagshipDomains.size!==curriculumAreas.length||flagshipDomains.has(undefined))throw Error('Invalid NCE flagship cohort');
    const isFlagship=q=>!!q&&flagshipSet.has(q.id);
    const reserve=rotationData.reserve; // Historical candidates remain preserved, not silently activated.
    const retirementHistory=st=>st.sharedLearningHistory||state(st.e);
    function retired(h){if(!h.studyRetired||typeof h.studyRetired!=='object'||Array.isArray(h.studyRetired))h.studyRetired={};return h.studyRetired;}
    function isRetired(h,q){return !!q&&!isFlagship(q)&&Object.hasOwn(retired(h),practiceIdentity(q));}
    function activeCohort(h){return ncePriorityIds.map(id=>nceLearning.project(PB.repository.indexes.NCE.get(id))).filter(q=>q&&!isRetired(h,q));}
    function rotationStatus(st){const h=retirementHistory(st),active=activeCohort(h);return {retired:Object.entries(retired(h)).map(([key,q])=>({key,...q})),active:areasFor('NCE').map(area=>({area,count:active.filter(q=>q.domain===area).length,approvedReserve:0,candidates:reserve.filter(q=>q.domain===area).length})),currentRetired:isRetired(h,st.items[st.i]),currentFlagship:isFlagship(st.items[st.i]),remaining:active.length};}
    function retireQuestion(st,restoreKey){if(st.e!=='NCE'||st.m!=='learn')return false;const h=retirementHistory(st),rows=retired(h);if(restoreKey!==undefined){if(typeof restoreKey!=='string'||!Object.hasOwn(rows,restoreKey))return false;delete rows[restoreKey];}else{const q=st.items[st.i],key=practiceIdentity(q);if(!q||isFlagship(q)||q.depth!==0||!nceLearning.project(q)||activeCohort(h).length<=1||Object.hasOwn(rows,key)||['__proto__','constructor','prototype'].includes(key))return false;rows[key]={id:q.id,domain:q.domain,prompt:q.prompt};}if(!st.sharedLearningHistory)PB.coverage.save();return true;}

    function choose(e, h = state(e), openingIndex = null) {
        const areas = areasFor(e);
        h.practice ??= {};
        // Ordinary NCE learning never falls through to the full bank or authored additions.
        if(e==='NCE'){
            if(Number.isInteger(openingIndex)&&openingIndex>=0&&openingIndex<flagshipIds.length){
                const q=nceLearning.project(PB.repository.indexes.NCE.get(flagshipIds[openingIndex]));
                h.cursor=(areas.indexOf(q.domain)+1)%areas.length;h.count++;bump(h,q,e);
                return PB.exams.get(e).projection(q);
            }
            const cohort=activeCohort(h);
            if(!cohort.length)throw Error('No active NCE originals. Restore a retired question before continuing.');
            const fresh=cohort.filter(q=>!h.practice[practiceIdentity(q)]),pool=fresh.length?fresh:cohort;
            const offset=areas.findIndex((_,i)=>pool.some(q=>q.domain===areas[(h.cursor+i)%areas.length]));
            const ai=(h.cursor+offset)%areas.length;
            const candidates=minimum(pool.filter(q=>q.domain===areas[ai]),q=>h.practice[practiceIdentity(q)]||0);
            const q=shuffle(candidates)[0];h.cursor=(ai+1)%areas.length;h.count++;bump(h,q,e);return PB.exams.get(e).projection(q);
        }
        const priority=q=>{if(q.depth===0&&q.originalId!=null){const d=PB.raw.learning[q.originalId]?.release_development;return d?.independent_certification===true&&d?.stage==='verified'?2:d?.stage==='editorial_review'?1:0;}if(e==='NCMHCE'&&q.caseId){const c=PB.repository.data[e].find(c=>c.id===q.caseId);return c?.education_debrief?1:0;}return 0;};
        const eligible=q=>priority(q)>0&&!h.practice[practiceIdentity(q)];
        const available=areas.flatMap(a=>byArea[e][a].filter(eligible));
        const best=available.reduce((n,q)=>Math.max(n,priority(q)),0);
        const offset=best?areas.findIndex((_,i)=>byArea[e][areas[(h.cursor+i)%areas.length]].some(q=>eligible(q)&&priority(q)===best)):0;
        const areaIndex=(h.cursor+Math.max(0,offset))%areas.length;
        const area=areas[areaIndex],pool=byArea[e][area],prefix=area+'|';
        if (!pool?.length)
            throw Error('Empty area ' + area);
        let candidates = PB.exams.get(e).learningCandidates(pool,h);const preferred=candidates.filter(q=>eligible(q)&&priority(q)===best);if(preferred.length)candidates=preferred;if(PB.exams.get(e).book){const first=candidates.filter(q=>(q.depth||0)===0&&!h.families[q.family]);if(first.length)candidates=first;}
        // Lexicographic minimum: each criterion breaks ties from the previous one.
        // Preserve the existing priority order and random choice among exact ties.
        const rank = [
            q => Number(!!h.practice[practiceIdentity(q)]),
            q => Number(!!h.objectives[prefix + q.objectiveId]),
            q => Number(!!h.families[q.family]),
            q => h.competencies[prefix + q.competency] || 0,
            q => h.objectives[prefix + q.objectiveId] || 0,
            // Breadth remains dominant; only then prioritize a demonstrated gap.
            q => { const r=PB.mastery.get(e,q); return r&&!r.last.full?0:1; },
            q => h.families[q.family] || 0,
            q => h.practice[practiceIdentity(q)] || 0,
            q => Math.abs((q.depth || 0) - Math.min(2, h.families[q.family] || 0))
        ];
        candidates = rank.reduce(minimum, candidates);
        const q = shuffle(candidates)[0];
        h.cursor = (areaIndex + 1) % areas.length;
        h.count++;
        bump(h,q,e);
        return PB.exams.get(e).projection(q);
    }
    function next(e, openingIndex = null) { const q = choose(e,state(e),openingIndex); PB.coverage.save(); return q; }
    function commit(e, q, a) { PB.exams.get(e).recordLearning(q,a);PB.mastery.record(e,q,a); PB.coverage.complete(e,q); }
    return Object.freeze({ history, state, choose, next, commit, ncePriorityIds, nceLearning, flagshipIds, rotationStatus, retireQuestion, alternate: (...args)=>PB.retry.alternate(...args) });
})();

})(PB_MODULE("modules/learning.js",["coverage", "exams", "mastery", "repository", "retry", "util", "raw"],["learning"]));
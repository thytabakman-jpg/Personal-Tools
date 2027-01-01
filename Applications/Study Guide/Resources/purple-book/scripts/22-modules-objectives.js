(function(PB){

'use strict';
PB.objectives = (() => {
    const {hash,normalize}=PB.util;
    const records=new Map(), mappings=new Map();
    function attach(q){
        const practice=PB.repository.practiceIdentity(q).replace(/^(CPCE|NCE)-(?=B\d+-O$|V-)/,'');
        const candidate=PB.knowledge.concepts.get(q.conceptId);
        // Existing candidate groupings are not independent verification. Only narrowly mapped book topics
        // and targeted author mappings can be used for provisional objective matching.
        const trustedCandidate=candidate && (candidate.scope==='book topic' || (candidate.scope==='variation objective' && candidate.status?.startsWith('targeted author correction')));
        const explicit=q.objectiveTarget&&PB.crpoCompetencies.components.has(q.objectiveTarget);
        const key=explicit?'crpo-component:'+q.objectiveTarget:trustedCandidate ? 'mapped:'+normalize(candidate.title)+'|'+normalize(candidate.competency) : 'item:'+practice;
        const id='O-'+hash(key);
        if(records.has(id)&&records.get(id).key!==key)throw Error('Objective hash collision');
        if(!records.has(id))records.set(id,{id,key,title:explicit?PB.crpoCompetencies.components.get(q.objectiveTarget):trustedCandidate?candidate.title:q.topic||q.title||q.id,status:(explicit||trustedCandidate)?'provisional mapped objective':'item-specific; mapping unverified',practiceIds:new Set(),candidateConceptIds:new Set()});
        const record=records.get(id);record.practiceIds.add(practice);if(q.conceptId)record.candidateConceptIds.add(q.conceptId);
        mappings.set(q.id,id);q.objectiveId=id;q.objectiveStatus=record.status;
        return record;
    }
    for(const items of Object.values(PB.repository.occurrenceIndexes))for(const q of items.values())attach(q);
    const forItem=q=>records.get(q.objectiveId||mappings.get(q.id));
    const same=(a,b)=>!!a.objectiveId&&a.objectiveId===b.objectiveId&&a.objectiveStatus==='provisional mapped objective'&&b.objectiveStatus===a.objectiveStatus;
    return Object.freeze({records,mappings,forItem,same,attach});
})();

})(PB_MODULE("modules/objectives.js",["crpoCompetencies", "knowledge", "repository", "util"],["objectives"]));
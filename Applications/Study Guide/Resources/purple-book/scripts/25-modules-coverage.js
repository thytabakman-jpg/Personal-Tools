(function(PB){

'use strict';
PB.coverage=(()=>{
    const {canonicalId,practiceIdentity}=PB.repository;
    const record = v => v !== null && typeof v === 'object' && !Array.isArray(v);
    const savedHistory = PB.storage.load('history', {});
    const history = record(savedHistory) ? savedHistory : {};
    function state(e) {
        const h = record(history[e]) ? history[e] : (history[e] = {});
        for (const k of ['cursor', 'count']) if (!Number.isSafeInteger(h[k]) || h[k] < 0) h[k] = 0;
        for (const k of ['competencies', 'topics', 'families', 'items', 'cases', 'presented', 'completed', 'concepts', 'practice', 'objectives'])
            if (!record(h[k])) h[k] = {};
        return h;
    }
    // Each coverage measure is a weighted histogram: H(k) = sum of n(q)
    // over occurrences q whose identity in that measure is k.
    function addCount(histogram,key,weight){
        histogram[key]=(histogram[key]||0)+weight;
    }

    // Keep all old item counts and reconstruct only identities backed by known occurrences.
    for (const e of Object.keys(PB.config)) {
        const h=state(e); h.practice ??= {}; h.coverageVersion ??= 0;
        if(h.coverageVersion===38) continue;
        h.legacyCoverage={concepts:{...h.concepts},competencies:{...h.competencies},topics:{...h.topics}};
        h.concepts={};h.competencies={};h.topics={};h.practice={};h.objectives={};
        for (const [id,n] of Object.entries(h.items)) {
            const stable=canonicalId(id), q=PB.repository.occurrenceIndexes[e]?.get(stable);
            if(stable!==id){h.items[stable]=(h.items[stable]||0)+n;delete h.items[id];}
            if(!q) continue;
            // Project the historical occurrence count into each identity space.
            addCount(h.practice,practiceIdentity(q),n);
            addCount(h.objectives,q.domain+'|'+q.objectiveId,n);
            addCount(h.concepts,q.domain+'|'+q.conceptId,n);
            addCount(h.competencies,q.domain+'|'+q.competency,n);
            addCount(h.topics,q.domain+'|'+q.topic,n);
        }
        h.coverageVersion=38;
    }
    function bump(h,q,e){
        if(e)PB.exams.get(e).recordExposure(h,q);
        const prefix=q.domain+'|';
        // A presentation contributes one unit to each of these distinct measures.
        addCount(h.competencies,prefix+q.competency,1);
        addCount(h.topics,prefix+q.topic,1);
        addCount(h.concepts,prefix+q.conceptId,1);
        addCount(h.objectives,prefix+q.objectiveId,1);
        addCount(h.families,q.family,1);
        addCount(h.items,q.id,1);
        addCount(h.presented,q.id,1);
        addCount(h.practice,practiceIdentity(q),1);
    }
    function save(){return PB.storage.save('history',history);}
    function complete(e,q){const h=state(e);addCount(h.completed,q.id,1);save();}
    return Object.freeze({history,state,bump,save,complete});
})();

})(PB_MODULE("modules/coverage.js",["config", "exams", "repository", "storage"],["coverage"]));
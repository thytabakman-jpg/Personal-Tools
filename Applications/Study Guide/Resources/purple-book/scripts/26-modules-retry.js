(function(PB){

'use strict';
PB.retry=(()=>{
    const {practiceIdentity}=PB.repository,{shuffle}=PB.util;
    const minimum=PB.util.argmin;
    function alternate(e, q, exclude = [], mode = 'same') {
        const forbidden=new Set([practiceIdentity(q), ...exclude.map(id=>practiceIdentity(PB.repository.occurrenceIndexes[e]?.get(id)||{id}))]);
        const eligible=PB.repository.banks[e].filter(x=>!forbidden.has(practiceIdentity(x))&&PB.exams.get(e).retryEligible(x));
        const same=eligible.filter(x=>PB.objectives.same(x,q));
        const families=new Set(q.sourceFamilies||[q.family]);
        // Related items share at least one source-family identity: F(x) intersect F(q) is nonempty.
        const sharesSourceFamily=x=>(x.sourceFamilies||[x.family]).some(id=>families.has(id));
        const related=eligible.filter(sharesSourceFamily);
        const familyVariants=[...PB.repository.occurrenceIndexes[e].values()].filter(x=>x.originalId===q.originalId&&x.depth>0&&!forbidden.has(practiceIdentity(x))&&PB.exams.get(e).retryEligible(x));
        // Each mode has its own admissible set. Original mode deliberately bypasses retry exclusions.
        const pool=mode==='family'?familyVariants
            :mode==='original'?PB.repository.banks[e].filter(x=>x.originalId===q.originalId&&x.depth===0)
            :mode==='related'?related.filter(x=>!PB.objectives.same(x,q))
            :same;
        if(!pool.length)return null;
        const h=PB.coverage.state(e);
        const exposure=x=>h.practice[practiceIdentity(x)]||0;
        // Choose randomly from the entire argmin of historical exposure, retaining existing tie order.
        const leastExposed=minimum(pool,exposure);
        const n=shuffle(leastExposed)[0];
        PB.coverage.bump(h,n,e);
        PB.coverage.save();
        return { ...PB.exams.get(e).projection(n), retryRelation:mode==='original'?'Original book question':mode==='family'?'Practice variation; mapping provisional':mode==='same'?'same provisional mapped objective':'related source question; not mastery evidence for prior objective' };
    }
    return Object.freeze({alternate});
})();

})(PB_MODULE("modules/retry.js",["coverage", "exams", "objectives", "repository", "util"],["retry"]));
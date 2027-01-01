(function(PB){
'use strict';
function practice(e){
    const collaborative=window.PB_COLLABORATIVE===true;
    const h=collaborative?structuredClone(PB.coverage.state(e)):PB.coverage.state(e);
    const areas=PB.repository.areasFor(e),all=PB.repository.data[e];
    h.caseCursor??=0;
    const exposure=c=>h.cases[c.id]||0;

    // Select lexicographically: developed and unseen, then current domain,
    // then minimum exposure. A preference only restricts a nonempty pool.
    const developed=all.filter(c=>c.education_debrief&&!exposure(c));
    const available=developed.length?developed:all;
    const targetArea=areas[h.caseCursor%areas.length];
    const matching=available.filter(c=>c.steps.some(q=>q.domain===targetArea));
    const pool=matching.length?matching:available;
    const c=PB.util.shuffle(PB.util.argmin(pool,exposure))[0];

    h.caseCursor++;
    h.cases[c.id]=exposure(c)+1;
    if(!collaborative)PB.coverage.save();
    return PB.clinical.project(e,c,0).map(q=>({...PB.repository.occurrenceIndexes[e].get(q.id),...q}));
}
PB.clinicalSelection=Object.freeze({practice});
})(PB_MODULE("modules/clinical-selection.js",["coverage","repository","util","clinical"],["clinicalSelection"]));

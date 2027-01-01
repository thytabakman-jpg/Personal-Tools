(function(PB){

'use strict';
PB.mastery = (() => {
    const evidence=PB.storage.load('mastery',{});
    function record(e,q,a){
        if(!a?.committed||!q.objectiveId)return;
        const {raw,max}=PB.scoring.scoreItem(q,a);if(!(max>0))return;
        const r=(evidence[e]??={})[q.objectiveId]??={attempts:0,full:0,partial:0,incorrect:0,items:{},last:null};
        const id=PB.repository.practiceIdentity(q), full=raw===max;
        const outcome = full ? 'full' : raw > 0 ? 'partial' : 'incorrect';
        r.attempts++;
        r[outcome]++;
        const item=r.items[id]??={attempts:0,full:0};item.attempts++;if(full)item.full++;item.lastFull=full;
        r.last={id,raw,max,time:Date.now(),full};PB.storage.save('mastery',evidence);
    }
    const get=(e,q)=>evidence[e]?.[q.objectiveId];
    function status(e,q) {
        const r = get(e,q);
        if (!r) return 'No scored evidence';
        if (!r.last.full) return 'Needs further practice';
        const successfulAssessmentCount = Object.values(r.items).filter(item => item.lastFull).length;
        return successfulAssessmentCount >= 2
            ? 'Success on distinct mapped assessments (provisional)'
            : 'One assessment answered successfully';
    }
    return Object.freeze({evidence,record,get,status});
})();

})(PB_MODULE("modules/mastery.js",["repository", "scoring", "storage"],["mastery"]));
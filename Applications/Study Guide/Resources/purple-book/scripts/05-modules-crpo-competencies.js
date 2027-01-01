(function(PB){
'use strict';
PB.crpoCompetencies=(()=>{
    const profile=PB.raw.crpoProfile;
    const components=new Map(Object.values(profile.groups).flatMap(g=>Object.entries(g.components)));
    const audit=new Map(PB.raw.crpoCandidateMappings.map(r=>[r.id,r]));
    const evidence=PB.storage.load('crpoEvidence',{});

    function state(h){h.crpoTargets??={};return h.crpoTargets;}
    function exposure(h,q){
        for(const id of q.competencyIds||[])if(components.has(id))state(h)[id]=(state(h)[id]||0)+1;
    }
    function rank(h,q){
        const ids=q.competencyIds||[];
        return ids.length?Math.min(...ids.map(id=>state(h)[id]||0)):Number.MAX_SAFE_INTEGER;
    }

    // For competency c, R = relevant option indices, S = selected indices,
    // B = beneficial indices in R. Evidence counts are cardinalities of
    // B intersect S, B minus S, and the harmful/neutral subsets of R intersect S.
    function responseCounts(q,selected,multi,max,id){
        const relevant=q.options.map((option,i)=>({option,i}))
            .filter(({option})=>option.competencyIds?.includes(id));
        const beneficial=relevant.filter(({option})=>option.weight>0&&(multi||option.weight===max));
        const chosen=relevant.filter(({i})=>selected.has(i));
        const beneficialSelected=beneficial.filter(({i})=>selected.has(i)).length;
        return {
            beneficialSelected,
            beneficialMissed:beneficial.length-beneficialSelected,
            harmfulSelected:chosen.filter(({option})=>option.weight<0).length,
            neutralSelected:chosen.filter(({option})=>option.weight===0).length,
            selected:chosen.length,
            available:relevant.length
        };
    }

    function record(q,a){
        if(!a?.committed)return;
        const ids=new Set(q.options.flatMap(o=>o.competencyIds||[]));
        const selected=new Set(a.selected);
        const multi=PB.scoring.isMulti(q),max=PB.scoring.scoreItem(q,a).max;
        for(const id of ids){
            if(!components.has(id))continue;
            const counts=responseCounts(q,selected,multi,max,id);
            const r=evidence[id]??={opportunities:0,selectedKeyResponses:0,missedKeyResponses:0,items:{}};
            r.v42??={opportunities:0,beneficialSelected:0,beneficialMissed:0,harmfulSelected:0,neutralSelected:0,items:{}};
            const v=r.v42;
            v.opportunities++;
            v.beneficialSelected+=counts.beneficialSelected;
            v.beneficialMissed+=counts.beneficialMissed;
            v.harmfulSelected+=counts.harmfulSelected;
            v.neutralSelected+=counts.neutralSelected;
            v.items[q.id]={selected:counts.selected,available:counts.available,time:Date.now()};
        }
        PB.storage.save('crpoEvidence',evidence);
    }

    function report(items){
        const scored=items.filter(q=>q.practiceScored!==false);
        const counts=Array(7).fill(0),ids=new Set();
        for(const q of scored){
            if(Number.isInteger(q.area)&&q.area>=0&&q.area<7)counts[q.area]++;
            for(const id of q.options.flatMap(o=>o.competencyIds||[]))if(components.has(id))ids.add(id);
        }
        // Empirical context shares and coverage of the registered competency set.
        const shares=counts.map(n=>n/(scored.length||1));
        const domains=new Set([...ids].map(id=>id[0]));
        const gaps=shares.map((v,i)=>v+1e-9<profile.minimumContextShare[i]?i:null).filter(v=>v!==null);
        const componentCoverage=ids.size/components.size;
        const meetsLocalTargets=!gaps.length&&domains.size===5&&componentCoverage>=profile.practiceComponentCoverageTarget;
        return {scoredSections:scored.length,counts,shares,contextGaps:gaps,components:ids.size,totalComponents:components.size,domains:domains.size,meetsLocalTargets,certified:false};
    }

    return Object.freeze({profile,components,audit,evidence,rank,exposure,record,report});
})();
})(PB_MODULE("modules/crpo-competencies.js",["raw", "scoring", "storage"],["crpoCompetencies"]));

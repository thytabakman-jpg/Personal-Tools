(function(PB){

'use strict';
PB.repository = (() => {
    const { book: BOOK, learning: LEARNING, bookMappings: META } = PB.raw, Q = BOOK.questions, SECTIONS = BOOK.sections, profile = PB.config, data=Object.fromEntries(Object.keys(profile).filter(e=>PB.exams.get(e).clinical).map(e=>[e,PB.exams.get(e).cases().filter(c=>PB.exams.get(e).activeCase(c.id))]));
    const { hash, shuffle } = PB.util;
    const areasFor = e => profile[e].learningAreas;
    const legacyIds = new Map();
    const occurrenceIndexes = {};
    const practiceIdentity = q => q.practiceId || q.id;
    // Ephemeral pair key only; persisted practice and occurrence IDs are unchanged.
    const areaPracticeKey = q => JSON.stringify([String(q.domain),String(q.practiceId)]);
    function foundationalItem(q, e) { const l = LEARNING[q.id], original = l?.items?.find(i => i.kind === 'original'); return { id: q.id, title: PB.exams.get(e).bookDomain(q), domain: PB.exams.get(e).bookDomain(q), context: '', source: profile[e].source, kind: 'MC', prompt: q.stem, positionSensitive: q.positionSensitive, options: q.choices.map((t, i) => ({ text: t, weight: +(q.key === i), reason: l?.concepts?.['ABCD'[i]] || 'See source explanation.' })), explanation: l?.release_development?.stage === "editorial_review" ? original?.reason || q.sourceNote : q.sourceNote, cue: PB.util.distinctCue(original?.cue,q.stem), comparisons: original?.comparisons, mappingStatus: PB.exams.get(e).bookMapping }; }
    function order(q) { return PB.util.optionOrder(q.options.length,q.positionSensitive); }
    function originalItem(q, e) { const base = foundationalItem(q, e), m = META[q.id]; return { ...base, id: e + '-B' + q.id + '-O', originalId: q.id, family: 'B' + q.id, sourceFamilies:['B'+q.id], practiceId:e+'-B'+q.id+'-O', competency: m.competency, topic: m.topic, conceptId: PB.knowledge.bookTopic(q.id)?.id, depth: 0, reviewStatus: 'Draft learning content; original source key retained', mappingStatus: PB.exams.get(e).bookMapping }; }
    function expanded(q, e) {
        const original = originalItem(q, e);
        const l = LEARNING[q.id];
        const vs = [...(l.items || []).filter(v => v.kind !== 'original'), ...(l.person_variations || [])];
        return [...((META[q.id].hold||META[q.id].holdOriginal)?[]:[original]), ...vs.flatMap((v, j) => {
                if(META[q.id].hold&&v.activeSourceCorrection!==true)return [];
                const choices = v.choices || q.choices, k = 'ABCD'.indexOf(v.key);
                if (!v.stem || choices.length !== 4 || k < 0)
                    return [];
                const r = PB.knowledge.variation(q.id,j);
                if (!r) return [];
                const stable = e + '-B' + q.id + '-V-' + hash(JSON.stringify([v.kind, v.stem, v.choices || null, v.key]));
                const group=PB.knowledge.practice[r.practiceId];
                const area=PB.exams.get(e).variationArea(original,r);
                legacyIds.set(e + '-B' + q.id + '-V' + j, stable);
                return [{ ...original, id: stable, practiceId:e+'-'+r.practiceId, sourceFamilies:group.sourceIds.map(id=>'B'+id), sourceOccurrences:group.sourceOccurrences, sourceDomain:original.domain, domain:area, title:area, topic:r.title, competency:r.competency, conceptId:r.conceptId, conceptStatus:r.status, mappingStatus:PB.exams.get(e).variationMapping(r), prompt: v.stem, options: choices.map((text, i) => ({ text, weight: +(i === k), reason: (i === k ? v.reason : v.comparisons?.['ABCD'[i]]) || v.concepts?.['ABCD'[i]] || (!v.choices?l.concepts?.['ABCD'[i]]:undefined) || 'Option-specific explanation not yet available; review needed.' })), positionSensitive: !v.choices && q.positionSensitive, explanation: v.reason, cue: PB.util.distinctCue(v.cue,v.stem), comparisons: v.comparisons, depth: v.practice_kind === 'application and transfer' ? 2 : 1 }];
            })];
    }
    const caseItems=PB.clinical.project;
    const banks = {};
    for(const e of Object.keys(profile)){const a=PB.exams.get(e);banks[e]=a.book?[...Q.flatMap(q=>expanded(q,e)),...a.additional()]:[...a.cases().flatMap((c,i)=>caseItems(e,c,i)),...a.clinicalAdditional()];}
    // Preserve occurrence-specific reasons and links, but use only one exact assessment per area.
    // A shared practice identity prevents cross-area copies from being counted as fresh learning.
    for(const [e,items] of Object.entries(banks)) {
        const all=new Map(), seen=new Set();
        for(const q of items) { if(!all.has(q.id)) all.set(q.id,q); q.practiceId ??= q.id; q.sourceFamilies ??= [q.family]; }
        occurrenceIndexes[e]=all;
        banks[e]=items.filter(q=>{ if(q.caseId&&PB.exams.get(e).clinical&&!PB.exams.get(e).activeCase(q.caseId))return false; const key=areaPracticeKey(q); if(seen.has(key))return false; seen.add(key);return true; });
    }
    const byArea = {};
    for (const e of Object.keys(banks)) {
        byArea[e] = {};
        for (const a of areasFor(e))
            byArea[e][a] = banks[e].filter(q => q.domain === a);
    }
    const indexes = {};
    for (const [e, items] of Object.entries(banks)) {
        indexes[e] = new Map();
        for (const q of items) {
            if (indexes[e].has(q.id))
                throw Error('Duplicate practice ID: ' + q.id);
            if (!q.conceptId)
                q.conceptId = PB.knowledge.concept(e, q.topic, q.competency).id;
            indexes[e].set(q.id, q);
            const concept = PB.knowledge.concepts.get(q.conceptId);
            if (concept) {
                concept.practiceIds ??= {};
                (concept.practiceIds[e] ??= new Set()).add(q.id);
            }
        }
    }
    function canonicalId(id) { return legacyIds.get(id) || id; }
    return Object.freeze({ banks, byArea, areasFor, order, originalItem, caseItems, data, canonicalId, indexes, occurrenceIndexes, practiceIdentity });
})();


})(PB_MODULE("modules/repository.js",["clinical", "config", "exams", "knowledge", "raw", "util"],["repository"]));

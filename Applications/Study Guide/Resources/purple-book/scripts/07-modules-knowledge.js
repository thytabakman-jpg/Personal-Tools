(function(PB){

'use strict';
PB.knowledge = (() => {
    const { book, learning, peopleData: people, sectionData: sections, bookMappings: metadata } = PB.raw;
    // Selected-family development is stored as compact field overlays in the study curriculum.
    // Apply only these educational fields before building indexes; original assessments and source identities remain untouched.
    const curriculum = PB.util.read('studyRotation').curriculum;
    const familyUpdates = curriculum.companionFamilyUpdates;
    if (familyUpdates !== undefined) {
        const selected = new Set(curriculum.domains.flatMap(row => row.originalIds.map(String)));
        const allowed = new Set(['pedagogical_review', 'companion_development', 'pair_distinctions']);
        const permitted = {
            pedagogical_review: new Set(['additional_recall_prompts']),
            companion_development: new Set(['option_profiles','option_profile_review','terminology','references','alternates','related_people']),
            pair_distinctions: new Set(['AB','AC','AD','BC','BD','CD'])
        };
        if (!familyUpdates || typeof familyUpdates !== 'object' || Array.isArray(familyUpdates) ||
            Object.keys(familyUpdates).length !== selected.size) throw Error('Invalid selected-family development coverage');
        for (const [id, fields] of Object.entries(familyUpdates)) {
            if (!selected.has(id) || !Object.hasOwn(learning,id) || !fields || typeof fields !== 'object' || Array.isArray(fields)) throw Error('Invalid family development identity '+id);
            for (const [field, updates] of Object.entries(fields)) {
                if (!allowed.has(field) || !updates || typeof updates !== 'object' || Array.isArray(updates) ||
                    Object.keys(updates).some(key => !permitted[field].has(key))) throw Error('Invalid family development field '+field);
                if (field === 'companion_development' && Object.hasOwn(updates,'related_people')) {
                    const records = updates.related_people;
                    if (!Array.isArray(records) || records.length > 8 || new Set(records.map(r=>r?.id)).size !== records.length || records.some(r=>!r || typeof r !== 'object' || Array.isArray(r) || !Object.hasOwn(people,r.id) || typeof r.title !== 'string' || !r.title.trim() || !Array.isArray(r.labels) || r.labels.length < 2 || r.labels.length > 4 || r.labels.some(label=>typeof label !== 'string' || !label.trim()) || (r.kind !== undefined && !['parenting','parallel'].includes(r.kind)) || Object.keys(r).some(k=>!['id','title','labels','kind'].includes(k)))) throw Error('Invalid related people for '+id);
                }
                learning[id][field] = {...learning[id][field], ...updates};
            }
        }
    }
    const { hash, normalize } = PB.util;
    const questions = new Map(book.questions.map(q => [q.id, q]));
    const concepts = new Map(), questionConcepts = new Map(), personConcepts = new Map(), questionPeople = new Map(), personQuestions = new Map();
    function push(map, key, value) {
        if (!map.has(key))
            map.set(key, []);
        map.get(key).push(value);
    }
    function concept(scope, title, competency = '') {
        const key = normalize(scope) + '|' + normalize(competency) + '|' + normalize(title), id = 'C-' + hash(key);
        if (concepts.has(id) && concepts.get(id).key !== key)
            throw Error('Concept ID collision');
        if (!concepts.has(id))
            concepts.set(id, { id, key, title, competency, scope, questionIds: new Set(), peopleIds: new Set(), notes: [] });
        return concepts.get(id);
    }
    function linkQuestion(c, q) {
        if (!questions.has(q))
            return;
        c.questionIds.add(q);
        if (!(questionConcepts.get(q) || []).includes(c.id))
            push(questionConcepts, q, c.id);
    }
    function linkPerson(c, p) {
        c.peopleIds.add(p);
        if (!(personConcepts.get(p) || []).includes(c.id))
            push(personConcepts, p, c.id);
    }
    for (const [qid, m] of Object.entries(metadata)) {
        const q = Number(qid);
        linkQuestion(concept('book topic', m.topic, m.competency), q);
    }
    function edge(p, q, type) {
        if (!questions.has(q))
            return;
        const old = (questionPeople.get(q) || []).find(e => e.personId === p && e.type === type);
        if (old)
            return;
        const record = { personId: p, questionId: q, type };
        push(questionPeople, q, record);
        push(personQuestions, p, record);
    }
    for (const [id, p] of Object.entries(people)) {
        for (const q of p.exam_core || [])
            edge(id, q, 'core');
        for (const q of p.exam_distractors || [])
            edge(id, q, 'distractor');
        for (const q of p.exam_questions || [])
            if (!(questionPeople.get(q) || []).some(e => e.personId === id))
                edge(id, q, 'indexed');
        for (const t of p.candidate_links || [])
            edge(id, t.id, 'candidate');
        for (const t of p.exam_topics || []) {
            const exact = [...concepts.values()].filter(c => c.scope === 'book topic' && normalize(c.title) === normalize(t.title) && t.ids.some(q => c.questionIds.has(q)));
            const c = exact.length === 1 ? exact[0] : concept('person topic', t.title, id);
            linkPerson(c, id);
            for (const q of t.ids)
                linkQuestion(c, q);
            c.notes.push({ personId: id, text: t.text, basis: t.basis, example: t.example, questionIds: t.ids });
        }
    }
    for (const [q, m] of Object.entries(metadata))
        for (const p of m.candidatePeople || [])
            edge(p, Number(q), 'candidate');
    const variantByQuestion = new Map();
    for (const [qid, records] of Object.entries(PB.raw.practiceRegistry.variants)) {
        const map = new Map();
        for (const r of records) {
            const id = 'CV-' + hash(r.conceptKey);
            if (concepts.has(id) && concepts.get(id).key !== r.conceptKey) throw Error('Variation concept ID collision');
            if (!concepts.has(id)) concepts.set(id, { id, key:r.conceptKey, title:r.title, competency:r.competency, scope:'variation objective', status:r.status, questionIds:new Set(), peopleIds:new Set(), notes:[] });
            const c = concepts.get(id); linkQuestion(c, Number(qid));
            c.notes.push({sourceId:Number(qid),ordinal:r.ordinal,practiceId:r.practiceId,status:r.status,title:r.title});
            map.set(r.ordinal, {...r, conceptId:id});
        }
        variantByQuestion.set(Number(qid),map);
    }
    const variation = (qid, ordinal) => variantByQuestion.get(Number(qid))?.get(ordinal);
    const idsForQuestion = (q, types = ['core', 'candidate']) => [...new Set((questionPeople.get(Number(q)) || []).filter(e => types.includes(e.type)).map(e => e.personId))];
    const topicsForPerson = id => (personConcepts.get(id) || []).flatMap(cid => concepts.get(cid).notes.filter(n => n.personId === id).map(n => ({ ...n, title: concepts.get(cid).title, ids: n.questionIds, conceptId: cid })));
    const bookTopic = q => (questionConcepts.get(Number(q)) || []).map(id => concepts.get(id)).find(c => c.scope === 'book topic');
    return Object.freeze({ questions, learning, people, sections, metadata, concepts, questionConcepts, personConcepts, questionPeople, personQuestions, idsForQuestion, topicsForPerson, bookTopic, concept, variation, practice:PB.raw.practiceRegistry.practice, audit:PB.raw.practiceRegistry.audit });
})();


})(PB_MODULE("modules/knowledge.js",["raw", "util"],["knowledge"]));
(function(PB){
'use strict';
// Archive record and assessment state; no DOM or UI dependencies.
PB.archiveModel=ctx=>{
    const {book:BOOK,learning:LEARNING}=PB.raw, Q=BOOK.questions, letters='ABCD';
    const sequence=[...Q].sort((a,b)=>a.ordinal-b.ordinal||a.section-b.section);
    // Priority is a presentation order only: original IDs, variant occurrences and saved orders are authoritative.
    const priorityRankFor=q=>{const d=LEARNING[q.id]?.release_development;return d?.independent_certification===true&&d?.stage==='verified'?2:d?.stage==='editorial_review'?1:0;};
    const priorityIds=Object.freeze(sequence.filter(q=>priorityRankFor(q)>0&&!PB.raw.bookMappings[q.id]?.hold&&!PB.raw.bookMappings[q.id]?.holdOriginal).sort((a,b)=>priorityRankFor(b)-priorityRankFor(a)).map(q=>q.id));
    const prioritySet=new Set(priorityIds), byId=new Map(Q.map(q=>[q.id,q]));
    if(prioritySet.size!==priorityIds.length||priorityIds.some(id=>!byId.has(id)||PB.raw.bookMappings[id]?.hold))throw Error('Invalid priority family inventory');
    const validOrder=ids=>Array.isArray(ids)&&ids.length===Q.length&&new Set(ids).size===Q.length&&ids.every(id=>byId.has(id));
    function arrange(random,ids){
        let next;
        if(validOrder(ids))next=ids.map(id=>byId.get(id));
        else if(random){
            const pools=BOOK.sections.map((_,i)=>PB.util.shuffle(Q.filter(q=>q.section===i&&!prioritySet.has(q.id))));
            next=priorityIds.map(id=>byId.get(id));
            for(let round=0;round<Math.max(...pools.map(p=>p.length));round++)for(const p of pools)if(p[round])next.push(p[round]);
        }else next=[...Q].sort((a,b)=>a.ordinal-b.ordinal||a.section-b.section);
        sequence.splice(0,sequence.length,...next);
    }
    const priorityRank=id=>priorityIds.indexOf(id)+1;
    const priorityActive=()=>priorityIds.length>0&&priorityIds.every((id,i)=>sequence[i]?.id===id);
        const shuffle=PB.util.shuffle,orderFor=q=>PB.util.optionOrder(4,q.positionSensitive);
    const base = () => sequence[ctx.index()], material = () => LEARNING[base().id], variants = () => [...(material()?.items.filter(i => i.kind === 'variation' || i.kind === 'concept_variation') || []), ...(material()?.person_variations || [])].filter(v=>!PB.raw.bookMappings[base().id]?.hold||v.activeSourceCorrection===true);
    const variantIdFor = (q,i) => { const l=LEARNING[q.id]; const vs=[...(l?.items.filter(x=>x.kind==='variation'||x.kind==='concept_variation')||[]),...(l?.person_variations||[])]; return 'occ:'+q.id+':'+vs.indexOf(i); }; const variantId = i => variantIdFor(base(),i);
    const currentChoices = () => item()?.choices || base().choices;
    const currentConcepts = () => item()?.concepts || material()?.concepts;
    const record = x => x !== null && typeof x === 'object' && !Array.isArray(x);
    const choice = x => Number.isInteger(x) && x >= 0 && x < 4;
    function group() {
        const q = base();
        if (record(ctx.sessions()[q.id])) {
            const saved = ctx.sessions()[q.id], valid = new Set(variants().map(variantId));
            if (saved.active !== 'original' && !valid.has(saved.active))
                saved.active = variants().find(v=>v.preferredSourceCorrection) ? variantId(variants().find(v=>v.preferredSourceCorrection)) : 'original';
            if (!record(saved.attempts)) saved.attempts = {};
            if (!Array.isArray(saved.queue) || saved.queue.some(id => !valid.has(id)) || new Set(saved.queue).size !== saved.queue.length || (saved.queue.length > 0 && saved.queue.length !== valid.size) || !Number.isInteger(saved.cursor) || saved.cursor < -1 || saved.cursor >= saved.queue.length || (saved.cursor !== -1 && saved.active !== saved.queue[saved.cursor])) {
                saved.queue = [];
                saved.cursor = -1;
            }
            return saved;
        }
        const preferred=variants().find(v=>v.preferredSourceCorrection===true); const g = { active: preferred ? variantId(preferred) : 'original', attempts: {}, queue: [], cursor: -1 };
        ctx.sessions()[q.id] = g;
        if (!preferred && !ctx.originalFirst() && variants().length) {
            g.queue = shuffle(variants().map(variantId));
            g.cursor = 0;
            g.active = g.queue[0];
        }
        return g;
    }
    function item() { const g = group(), l = material(); return g.active === 'original' ? l?.items.find(i => i.kind === 'original') : variants().find(i => variantId(i) === g.active); }
    function state() {
        const g = group(), freshOrder = () => item()?.choices ? PB.util.optionOrder(4,false) : orderFor(base());
        if (!record(g.attempts[g.active])) g.attempts[g.active] = { order: freshOrder(), selected: null, focus: null };
        const a = g.attempts[g.active];
        if (!Array.isArray(a.order) || a.order.length !== 4 || new Set(a.order).size !== 4 || !a.order.every(choice)) a.order = freshOrder();
        if (!choice(a.selected)) a.selected = null;
        if (a.focus != null && !choice(a.focus)) a.focus = null;
        return a;
    }
    function focusOf(v = state()) { return v.focus ?? v.selected; }
    function key() { return item() ? letters.indexOf(item().key) : base().key; }
    function restoreSession(){
        const currentRaw=PB.storage.getRaw(ctx.storageKey);
        const priorRaw=PB.storage.getRaw('purple-book-3.8-archive') ?? PB.storage.getRaw('purple-book-3.7-archive');
        let saved = PB.storage.parseRaw(currentRaw ?? priorRaw, null);
        if(currentRaw===null && priorRaw===null && !saved){
            const legacy=PB.storage.readRaw('purple-book-2-session',null);
            if(legacy?.persistence){
                const mapped={};
                for(const [qid,g] of Object.entries(legacy.sessions||{})){
                    const q=Q.find(x=>x.id===Number(qid)); if(!q)continue;
                    const l=LEARNING[q.id]; const vs=[...(l?.items.filter(x=>x.kind==='variation'||x.kind==='concept_variation')||[]),...(l?.person_variations||[])];
                    const ids=new Map([['original','original']]); const ambiguous=new Set();
                    for(const it of vs){const old=it.kind==='person_variation'?'person:'+it.id:it.kind==='concept_variation'?'concept:'+it.id:it.key;if(ids.has(old))ambiguous.add(old);else ids.set(old,variantIdFor(q,it));}
                    for(const a of ambiguous)ids.delete(a);
                    const attempts=Object.fromEntries(Object.entries(g.attempts||{}).filter(([id])=>ids.has(id)).map(([id,v])=>[ids.get(id),v]));
                    const queue=(g.queue||[]).map(id=>ids.get(id)).filter(Boolean);
                    mapped[qid]={...g,active:ids.get(g.active)||'original',attempts,queue,cursor:queue.indexOf(ids.get(g.active))};
                }
                saved={...legacy,sessions:mapped};
            }
        }
        return saved;
    }
    function activateVariant(id){const ids=variants().map(variantId);if(!ids.includes(id))return;const g=group();g.queue=shuffle(ids);g.active=id;g.cursor=g.queue.indexOf(id);delete g.attempts[id];}
    function activateTransfer(){const g=group(),pool=shuffle(variants().filter(i=>i.practice_kind==='application and transfer').map(variantId));if(pool.length)activateVariant(pool.find(id=>id!==g.active)||pool[0]);}
    function selectAnswer(id,v,score,enabled){if(v.selected===null){v.selected=id;if(enabled){score.total++;if(id===key())score.correct++;}}v.focus=id;}
    return Object.freeze({sequence,arrange,validOrder,priorityRank,priorityActive,priorityCount:priorityIds.length,priorityRankFor,base,material,variants,variantIdFor,variantId,currentChoices,currentConcepts,group,item,state,focusOf,key,restoreSession,activateVariant,activateTransfer,selectAnswer});
};

})(PB_MODULE("modules/archive-model.js",["raw", "storage", "util"],["archiveModel"]));
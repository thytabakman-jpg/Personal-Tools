
// Data representation owns exact strings, shared knowledge records and deterministic derivations.
const PB_DATA = (()=>{
 const readRaw=id=>{const node=document.getElementById(id);if(!node)throw Error('Missing dataset '+id);return JSON.parse(node.textContent);};
 const strings=readRaw('sharedText'), rawKnowledge=readRaw('sharedKnowledge'), knowledge=Object.create(null);
 const has=(x,k)=>Object.hasOwn(x,k), one=(x,k)=>Object.keys(x).length===1&&has(x,k);
 function decode(x){
  if(Array.isArray(x))return x.map(decode);
  if(x===null||typeof x!=='object')return x;
  if(one(x,'$s')){const i=x.$s;if(!Number.isInteger(i)||i<0||i>=strings.length)throw Error('Invalid text reference');return strings[i];}
  if(one(x,'$k')){if(!has(knowledge,x.$k))throw Error('Invalid knowledge reference '+x.$k);return knowledge[x.$k];}
  return Object.fromEntries(Object.entries(x).map(([k,v])=>[k,decode(v)]));
 }
 for(const [id,row] of Object.entries(rawKnowledge))knowledge[id]=Object.freeze(decode(row));
 const cache=Object.create(null);
 function read(id){
  if(has(cache,id))return cache[id];const data=decode(readRaw(id));
  if(id==='learning'){
   // Bundled artwork supplies defaults only. Revisioned authored answer blocks win,
   // so a confirmed direct edit survives page reload without a software release.
   const feedback=read('feedbackRichAnswers');
   // Cards for variations whose answers differ from the four original answers, by answer text.
   // Theory & Concepts cards: each library card is stored once, and questions name the cards.
   const {variations={},theory={},library={},...originals}=feedback;
   for(const [qid,answers] of Object.entries(originals)){
    if(!data[qid]?.companion_development)throw Error('Feedback SVG question missing '+qid);
    if(!answers||Object.keys(answers).sort().join('')!=='ABCD')throw Error('Feedback SVG choices invalid '+qid);
    for(const [letter,blocks] of Object.entries(answers)){
     if(!Array.isArray(blocks)||!blocks.length||!blocks.every(b=>b?.type==='svg'&&/^<svg\b/.test(b.value||'')))throw Error('Feedback SVG invalid '+qid+letter);
    }
    data[qid].companion_development.rich_answers={...answers,...(data[qid].companion_development.rich_answers||{})};
   }
   for(const [qid,answers] of Object.entries(variations)){
    if(!data[qid]?.companion_development)throw Error('Variation SVG question missing '+qid);
    for(const [text,blocks] of Object.entries(answers))if(!Array.isArray(blocks)||!blocks.length||!blocks.every(b=>b?.type==='svg'&&/^<svg\b/.test(b.value||'')))throw Error('Variation SVG invalid '+qid+' '+text);
    data[qid].companion_development.variation_answers={...answers,...(data[qid].companion_development.variation_answers||{})};
   }
   for(const [qid,sources] of Object.entries(theory.questions||{})){
    if(!data[qid]?.companion_development)throw Error('Theory card question missing '+qid);
    const blocks=sources.map(source=>({type:'svg',value:theory.cards?.[source]}));
    if(!blocks.length||!blocks.every(b=>/^<svg\b/.test(b.value||'')))throw Error('Theory card invalid '+qid);
    data[qid].companion_development.theory_cards=blocks;
   }
   // The other questions name their Drawing Library cards by path. Nothing is stored here: the
   // placeholder shows until the live card loads, and stays if the library is not available.
   const libraryCard=path=>{
    if(typeof path!=='string'||!/^(?:Drawings|Feedback)\/[^\\/?#%<>&"\u0000-\u001f]+\.svg$/.test(path))throw Error('Library card invalid '+path);
    const name=path.slice(path.indexOf('/')+1,-4).replace(/^Purple Book \d+ - | - Feedback$|^People - | v\d+$|^knowledge-|-knowledge$/g,'').replace(/-/g,' ');
    return {type:'svg',value:'<svg xmlns="http://www.w3.org/2000/svg" data-library-source="'+path+'" viewBox="0 0 163 204" aria-label="'+name+'"><rect x="1" y="1" width="161" height="202" rx="10" fill="#1c3049" stroke="#83b7e8"/><text x="81.5" y="98" fill="#cce5ff" font-family="sans-serif" font-size="11" text-anchor="middle">Drawing Library card</text><text x="81.5" y="114" fill="#cce5ff" font-family="sans-serif" font-size="9" text-anchor="middle">Needs an internet connection</text></svg>'};
   };
   for(const [part,rows] of Object.entries(library)){
    if(!['answers','theory','people'].includes(part))throw Error('Library card group invalid '+part);
    for(const [qid,cards] of Object.entries(rows)){
     if(!data[qid]||!Array.isArray(cards)||!cards.length||part==='answers'&&(cards.length!==4||!cards.every(x=>x.length)))throw Error('Library cards invalid '+qid);
     (data[qid].library_cards??={})[part]=part==='answers'?Object.fromEntries(cards.map((x,i)=>['ABCD'[i],x.map(libraryCard)])):cards.map(libraryCard);
    }
   }
   const book=new Map(read('book').questions.map(q=>[String(q.id),q]));
   for(const [qid,l] of Object.entries(data)){
    const sr=l.source_review,b=sr?.excerpt;
    if(b&&typeof b==='object'&&one(b,'$b')){const note=book.get(qid)?.sourceNote;if(typeof note!=='string'||!Number.isInteger(b.$b)||b.$b< -1||b.$b>note.length)throw Error('Invalid book excerpt '+qid);sr.excerpt=b.$b===-1?note:note.slice(0,b.$b)+'…';}
    for(const item of [...(l.items||[]),...(l.person_variations||[])]){
     const concepts=item.concepts||l.concepts||{};
     for(const [letter,v] of Object.entries(item.comparisons||{}))if(v&&typeof v==='object'&&one(v,'$c')){const [a,b]=v.$c;if(typeof concepts[a]!=='string'||typeof concepts[b]!=='string')throw Error('Invalid comparison '+qid);item.comparisons[letter]=concepts[a]+' '+concepts[b];}
    }
   }
  }
  cache[id]=data;return data;
 }
 return Object.freeze({read,knowledge:Object.freeze(knowledge)});
})();

'use strict';
const PB = Object.create(null);
PB.util = Object.freeze({
    read: PB_DATA.read,
    $: id => document.getElementById(id),
    shuffle(a) {
        a = [...a];
        for (let i = a.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [a[i], a[j]] = [a[j], a[i]];
        }
        return a;
    },
    // Stable argmin: retain all exact minimizers, evaluating each score only once.
    argmin(xs, score) {
        let low = Infinity, result = [];
        for (const x of xs) {
            const value = score(x), numeric = +value;
            if (Number.isNaN(numeric)) return [];
            if (numeric < low) { low = numeric; result = []; }
            if (value === low) result.push(x);
        }
        return result;
    },
    optionOrder(count, positionSensitive) { const ids=Array.from({length:count},(_,i)=>i);return positionSensitive?ids:PB.util.shuffle(ids); },
    hash(s) {
        let a = 2166136261, b = 0x9e3779b9;
        for (let i = 0; i < s.length; i++) {
            a = Math.imul(a ^ s.charCodeAt(i), 16777619);
            b = Math.imul(b ^ s.charCodeAt(i), 2246822519);
        }
        return (a >>> 0).toString(36) + '-' + (b >>> 0).toString(36);
    },
    normalize: s => String(s ?? '').normalize('NFKC').trim().replace(/\s+/g, ' ').toLowerCase(),
    distinctCue(cue, stem) { return typeof cue === 'string' && PB.util.normalize(cue) && PB.util.normalize(cue) !== PB.util.normalize(stem) ? cue : ''; }
});
PB.config = Object.freeze(PB.util.read('blueprints'));
PB.raw = Object.freeze(Object.fromEntries(['book', 'learning', 'peopleData', 'sectionData', 'nceMap', 'nceAdditions', 'bookMappings', 'crpoCases', 'ncmhceCases', 'practiceRegistry','crpoProfile','crpoCandidateMappings','crpoKnowledge','crpoStandaloneBank'].map(id => [id, PB.util.read(id)])));


const PB_MODULE = (name,allowed,owned) => new Proxy(PB, {get(target,key){if(!allowed.includes(key)&&!owned.includes(key))throw Error(name+': undeclared dependency '+String(key));if(!Object.hasOwn(target,key))throw Error(name+': dependency not initialized '+String(key));return target[key];},set(target,key,value){if(!owned.includes(key)||Object.hasOwn(target,key))throw Error(name+': invalid module ownership '+String(key));target[key]=value;return true;},deleteProperty(){throw Error('Cannot remove module');},defineProperty(){throw Error('Cannot redefine module');}});

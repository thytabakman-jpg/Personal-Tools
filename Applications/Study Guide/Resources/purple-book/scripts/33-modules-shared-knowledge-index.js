(function(PB){'use strict';
const cache=new Map(),refs=PB.raw.learning,topics=PB.raw.bookMappings;
const stored=PB.util.read('sharedClinicalLinks');
for(const [itemId,links] of Object.entries(stored))for(const [id,rank] of links){if(!refs[id]||!Number.isFinite(rank))throw Error('Broken candidate knowledge link '+itemId+' → '+id);}
function linked(q){const list=stored[q.id];return list?.length?list.map(([id,rank])=>({id,rank,title:topics[id]?.topic||''})):candidates(q);}

const clean=x=>PB.util.normalize(x).replace(/behaviour/g,'behavior').replace(/counselling/g,'counseling').replace(/\bcbt\b/g,'cognitive behavioral therapy').replace(/[^a-z0-9]+/g,' ').trim();
const contains=(hay,needle)=>(' '+hay+' ').includes(' '+needle+' ');
function candidates(q){const signature=JSON.stringify([q.id,q.topic,q.title,q.prompt,q.context,q.update,...q.options.map(o=>o.text)]);if(cache.has(signature))return cache.get(signature);
        
        const corpus=clean([q.topic,q.title,q.prompt,q.context,q.update,...q.options.map(o=>o.text)].filter(Boolean).join(' '));
        const stop=new Set(['client','therapy','counselling','counseling','assessment','treatment','practice','response','question','clinical','information','professional','model','theory','test','group','risk','change','work','development']);
        const refs=PB.raw.learning, topics=PB.raw.bookMappings, matches=[];

        function terms(text){return clean(text).split(' ').filter(x=>x.length>3&&!stop.has(x));}
        for(const [id,l] of Object.entries(refs)){
            const meta=topics[id]||{}, title=meta.topic||'';const t=clean(title);let rank=t.length>6&&contains(corpus,t)?8:0;
            const m=[...(l.model_reference||[]),...(l.vocabulary_reference||[])].filter(r=>{const x=clean(r.title||r.term);return x.length>3&&!stop.has(x)&&contains(corpus,x);});
            rank+=Math.min(8,m.length*3);const ts=terms(title);if(ts.length>=2&&ts.every(x=>contains(corpus,x)))rank+=3;
            if(rank)matches.push({id,l,title,rank,m});
        }
        matches.sort((a,b)=>b.rank-a.rank||Number(a.id)-Number(b.id));

const links=Object.freeze(matches.map(({id,title,rank})=>Object.freeze({id,title,rank})));if(cache.size>=128)cache.delete(cache.keys().next().value);cache.set(signature,links);return links;}
PB.sharedKnowledgeIndex=Object.freeze({candidates,linked,clean,contains});
})(PB_MODULE("modules/shared-knowledge-index.js",["raw","util"],["sharedKnowledgeIndex"]));
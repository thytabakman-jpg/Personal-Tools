(function(PB){
'use strict';
    function node(tag, text = '', cls = '') {
        const n = document.createElement(tag);
        if (text)
            n.textContent = text;
        if (cls)
            n.className = cls;
        return n;
    }
    function button(text, fn, cls = '') { const b = node('button', text, cls); b.type = 'button'; b.onclick = fn; return b; }

function addSource(to,url,label='Reference'){if(typeof url!=='string'||!/^https?:\/\//i.test(url))return;const a=node('a',label);a.href=url;a.target='_blank';a.rel='noopener noreferrer';const d=node('div','','pb-source');d.append(a);to.append(d);}
// One presentation-state contract for all Companion adapters. This state never writes answers, scores or storage.
const viewIds=Object.freeze({'Feedback':'feedback','All Answers':'answers','Decisive Wording':'wording','Compare':'compare','Knowledge':'knowledge','People':'people','Section Reference':'reference','Recall':'recall','Source Commentary':'source','References':'references','Variations':'variations','Explore Response':'explore-response'});
const viewId=label=>Object.hasOwn(viewIds,label)?viewIds[label]:sgCustomTabId(label)?label:undefined;
function createCompanionState(){
    let key=null,view='feedback',pair=null,focus;
    const select=id=>{if(Object.values(viewIds).includes(id)||sgCustomTabId(id))view=id;return view;};
    return Object.freeze({
        enter(next){if(key!==next){key=next;view='feedback';pair=null;focus=undefined;}return view;},
        reset(){view='feedback';pair=null;focus=undefined;},
        select, view:()=>view, selectLabel:label=>select(viewId(label)),
        label:labels=>labels.find(label=>viewId(label)===view)||(['reference','source','recall'].includes(view)&&labels.includes('References')?'References':labels[0]),
        pair:(order,defaults,nextFocus)=>{
            const usable=values=>values&&values.length===2&&values.every(i=>order.includes(i));
            if(!usable(pair))pair=[...defaults];
            if(view==='compare'&&focus!==undefined&&nextFocus!==undefined&&focus!==nextFocus&&order.includes(nextFocus)){
                if(pair[0]!==nextFocus)pair[1]=nextFocus;
                else if(pair[1]===nextFocus)pair[1]=order.find(i=>i!==nextFocus)??nextFocus;
            }
            focus=nextFocus;return [...pair];
        },
        setPair:(first,second)=>{pair=[first,second];},
        noteFocus:value=>{if(view!=='compare')focus=value;}
    });
}
PB.dom=Object.freeze({node,button,addSource,createCompanionState});
})(PB_MODULE("modules/dom.js",[],["dom"]));
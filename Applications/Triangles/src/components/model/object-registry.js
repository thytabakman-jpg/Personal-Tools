/* AI architecture map: model/object-registry.js
 * Purpose: Validate and index hierarchical detail objects, not terminal glyph identities.
 * Entry point: tdObjectIndex(records, anchors).
 * Inputs: keyed detail records and graph-owned anchor identities.
 * Outputs: validated detail-object lookup and parent/child relationships.
 * Invariants: Graph spaces own anchors; detail content owns descendants;
 * parent validation is iterative rather than depth-limited.
 * Terminal identities and artwork dispatch live in runtime/object-definitions.js;
 * reviewedTerminalGlyph() composes paint state in runtime/object-rendering.js.
 * Navigation: Applications/Triangles/Documentation/Terminal Object Audit.md.
 */
function tdObjectIndex(records,anchors){
    const fail=m=>{throw Error('invalid_triangle_object_registry: '+m);};
    if(!records||typeof records!=='object'||Array.isArray(records))fail('records');
    const byId=new Map(),children=new Map(),anchorReachable=new Set();
    for(const [key,r] of Object.entries(records)){
        if(!/^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$/.test(key)||anchors.has(key)||['__proto__','prototype','constructor'].includes(key))fail('identity');
        if(!r||typeof r!=='object'||Array.isArray(r)||typeof r.parent!=='string'||!r.parent||Object.hasOwn(r,'key'))fail('record '+key);
        byId.set(key,{...r,key});
    }
    // children(p) is the ordered inverse image of p under the parent function.
    for(const [key,r] of byId){
        const parentId=r.parent;
        if(!anchors.has(parentId)&&!byId.has(parentId))fail('missing parent '+key);
        const siblings=children.get(parentId)||[];
        siblings.push(r);
        children.set(parentId,siblings);
    }
    // A valid parent chain terminates at an anchor (or an already verified chain).
    for(const key of byId.keys()){
        const ancestorsOnPath=new Set();
        let ancestor=key;
        while(byId.has(ancestor)&&!anchorReachable.has(ancestor)){
            if(ancestorsOnPath.has(ancestor))fail('cycle '+ancestor);
            ancestorsOnPath.add(ancestor);
            ancestor=byId.get(ancestor).parent;
        }
        for(const id of ancestorsOnPath)anchorReachable.add(id);
    }
    function lineage(key){
        // Domain = registered detail IDs union anchor IDs. Unknown IDs have no lineage.
        if(!byId.has(key)&&!anchors.has(key))return [];
        // For an anchor, the same construction yields the length-one path [key].
        const objectToAnchor=[];
        let ancestor=key;
        while(byId.has(ancestor)){
            objectToAnchor.push(ancestor);
            ancestor=byId.get(ancestor).parent;
        }
        objectToAnchor.push(ancestor);
        return objectToAnchor.reverse();
    }
    return {byId,children,lineage};
}


/*
 * Stable relationship identities. Edges remain semantic records, not
 * navigable detail objects; the native Canvas renderer remains authoritative.
 * Encoding each component prevents collisions from punctuation in labels.
 */
function tdRelationshipIndex(spaces){
    const byId=new Map(),bySpace=new Map();
    const token=value=>encodeURIComponent(value);
    for(const [space,record] of Object.entries(spaces)){
        const edges=[];
        for(const edge of record.relationships||[]){
            if(!edge||typeof edge.label!=='string'||typeof edge.a!=='string'||typeof edge.b!=='string')
                throw Error('invalid_triangle_relationship: '+space);
            const id='relationship:'+token(space)+':'+token(edge.a)+':'+token(edge.b)+':'+token(edge.label);
            if(byId.has(id))throw Error('duplicate_triangle_relationship: '+id);
            const identity={id,type:'relationship',parent:space,navigable:false,...edge};
            byId.set(id,identity);edges.push(identity);
        }
        bySpace.set(space,edges);
    }
    return {byId,bySpace};
}

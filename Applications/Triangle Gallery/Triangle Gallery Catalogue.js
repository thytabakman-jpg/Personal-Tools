// Gallery order, categories and roles. Embedded into the interface at build time.
// === Category & Record Definitions ===
// Physical form is the primary classification. Semantic role is an independent filter.
// Every record has exactly one form; role tags never create duplicate records.
const categories = ['All', 'Triangles & Layers', 'Other 3D Objects', 'Lines & Relationships'];
const roles = ['All roles', 'Terminal concepts', 'Labels & Colours'];
const legacyCategories = {
  'Shapes & Layers':'Triangles & Layers',
  'Terminal Objects':'Other 3D Objects',
  'Lines & Artwork':'Lines & Relationships',
  'Ends':'Other 3D Objects',
  'Transitions':'All'
};
// Gallery presentation order is independent of renderer and graph ownership.
// The graph's ordered child IDs define conceptual depth-first order. Objects
// without a graph route remain visible after routed objects, in source order.
const galleryConceptOrder = (() => {
 const seen=new Set(), ordered=[];
 function visit(id){
  if(seen.has(id))return;
  seen.add(id);ordered.push(id);
  for(const child of data[id]?.nodes||[])visit(child);
 }
 visit('root');
 return new Map(ordered.map((id,index)=>[id,index]));
})();
const galleryRank = name => galleryConceptOrder.get(name) ?? Number.MAX_SAFE_INTEGER;
// Ordering changes presentation only. Each record retains its own renderer identity.
const galleryTerminals = [...terminalIdentities].sort((a,b)=>
 galleryRank(a)-galleryRank(b) || a.localeCompare(b));
const galleryRelationships = Object.entries(data)
 .filter(([space])=>space!=='root')
 .flatMap(([space,d])=>(d.relationships||[])
  .filter(edge=>galleryRelationshipLabels[edge.label])
  .map(edge=>({name:thoughtsVisual.relationLabels[edge.label]||edge.label,
    kind:'relation',edge,space,cats:['Lines & Relationships'],roles:['Labels & Colours']})))
 .sort((a,b)=>galleryRank(a.space)-galleryRank(b.space) ||
   a.name.localeCompare(b.name));
// Section order: foundations -> PAD dimensions -> terminal concepts -> relationships.
// Keep this explicit: cards and inspector navigation both consume recs unchanged.
const recs=[
 {name:'Psychology',kind:'triangle',key:'root',cats:['Triangles & Layers'],roles:['Labels & Colours']},
 {name:'Thoughts',kind:'triangle',key:'Thoughts',cats:['Triangles & Layers'],roles:['Labels & Colours']},
 {name:'Is',kind:'gyro',cats:['Other 3D Objects'],roles:['Terminal concepts','Labels & Colours']},
 {name:'The Four',kind:'tetra',cats:['Other 3D Objects'],roles:['Terminal concepts']},
 {name:'Feelings · PAD',kind:'pad',cats:['Other 3D Objects'],roles:[]},
 ...['Valence','Dominance','Arousal'].map(name=>({name,kind:'axis',key:name,cats:['Lines & Relationships'],roles:[]})),
 ...galleryTerminals.map(name=>({name,kind:'glyph',key:name,cats:['Other 3D Objects'],roles:['Terminal concepts']})),
 ...galleryRelationships
];

// Ordered native Gallery catalogue. Array position is the displayed card order.
// Dynamic groups preserve their source order; filters hide cards without reordering.
// To change teaching sequence, change the sequence here rather than the renderer.
const categories = [
  'All', 'Shapes & Layers', 'Terminal Objects', 'Lines & Artwork',
  'Ends', 'Labels & Colours', 'Transitions'
];
const recs=[
 {name:'Psychology',kind:'triangle',key:'root',cats:['Shapes & Layers','Labels & Colours']},
 {name:'Thoughts',kind:'triangle',key:'Thoughts',cats:['Shapes & Layers','Labels & Colours']},
 {name:'Is',kind:'gyro',cats:['Shapes & Layers','Terminal Objects','Labels & Colours']},
 {name:'The Four',kind:'tetra',cats:['Shapes & Layers','Terminal Objects']},
 {name:'Feelings · PAD',kind:'pad',cats:['Shapes & Layers','Lines & Artwork']},
 ...['Valence','Arousal','Dominance'].map(name=>({name,kind:'axis',key:name,cats:['Lines & Artwork','Ends','Terminal Objects']})),
 ...terminalIdentities.map(name=>({name,kind:'glyph',key:name,cats:['Terminal Objects','Ends']})),
 ...Object.entries(data).flatMap(([space,d])=>d.relationships.filter(e=>galleryRelationshipLabels[e.label]&&space!=='root').map(edge=>({name:thoughtsVisual.relationLabels[edge.label]||edge.label,kind:'relation',edge,space,cats:['Lines & Artwork','Labels & Colours']})))
];

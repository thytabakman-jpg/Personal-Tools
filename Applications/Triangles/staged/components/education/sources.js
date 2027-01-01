/* ===== education/sources.js ===== */
function renderSources(k='root') {
    const view=$('sourcesView');view.replaceChildren();
    view.append(make('h2','',k==='root'?'Sources and model limits':'Sources and model limits · '+name(k)));
    const note=make('div','lesson-card');
    note.append(make('h3','','What this model is'));
    note.append(make('p','','This is a conceptual learning model for exploring relationships among thoughts, feelings and behaviours. It is not a validated clinical classification, diagnostic instrument or individual assessment.'));
    note.append(make('p','','Examples and relationship illustrations are teaching aids. They are not claims that every person experiences these processes in the same way.'));
    view.append(note);
    const counts=make('div','lesson-card');counts.append(make('h3','','Content inventory'));
    [['Relational triangle spaces',Object.keys(data).length-panelSpaces.size],['Dimensional panels',dimensionalSpaces.size],['Structural panels',structuralPanels.size],['Concepts',allConcepts.length],['Within-space and cross-space relationships',relationRecords.length],['Concept lesson records',Object.keys(conceptLessons).length]].forEach(([label,n])=>{
        const row=make('div','model-stat');row.append(make('span','',label),make('strong','',String(n)));counts.append(row);
    });
    const all=k==='root'?view:make('details','lesson-card');if(k!=='root'){all.append(make('summary','','Complete model bibliography and inventory'));view.append(all);}
    all.append(counts,make('h3','','Research references and scope'));
    modelReferences.forEach(ref=>{
        const card=make('article','lesson-card');
        card.append(make('h4','',`${ref.authors} (${ref.year})`));
        const link=make('a','',ref.title);link.href=ref.url;link.target='_blank';link.rel='noopener noreferrer';
        card.append(link,make('p','',ref.supports),make('p','small-muted',ref.caution));
        all.append(card);
    });
    const limitations=make('div','model-note');limitations.append(make('strong','','Interpretive cautions'),make('p','','The three PAD dimensions are the established framework reference. The alternative models draw on published research; the graphics and hypothetical sliders are teaching illustrations, not validated PAD subscales. Local model letters are not authors’ terminology. The Behaviour subdivisions are also overlapping explanatory lenses, not mutually exclusive boxes or a complete taxonomy.'));
    view.append(limitations);
}



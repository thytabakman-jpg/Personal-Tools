// Review state, status controls and export. Embedded into the Gallery interface.
// These snippets share the interface's review, cards and selected state.
/* Review options */
const statusOptions=[['none','Unmarked'],['good','Looks good'],['fix','Needs fixing'],['hide','Hidden from review']];
/* Review persistence */
function persist(){try{localStorage.setItem('triangle-object-gallery-review-v2',JSON.stringify(review))}catch(e){$('sourceInfo').textContent='Browser storage unavailable; export your review to preserve it.'}}
/* Review controls */
function statusSelect(value,fn){const el=document.createElement('select');for(const [v,name] of statusOptions){const option=document.createElement('option');option.value=v;option.textContent=name;el.append(option)}el.value=value;el.setAttribute('aria-label','Object review status');el.onchange=()=>fn(el.value);return el}
function reviewStatus(r,value){r.status=value;review[r.id]={status:value,notes:r.notes};r.card.dataset.status=value;r.statusSelect.value=value;if(selected===r)$('inspectStatus').value=value;persist();update()}
/* Review export */
$('exportReview').onclick=()=>{const payload={version:2,records:cards.filter(r=>r.status!=='none'||r.notes).map(r=>({id:r.id,name:r.name,status:r.status,notes:r.notes,source:sourceName(r)}))};const url=URL.createObjectURL(new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=url;a.download='triangle-object-review.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};

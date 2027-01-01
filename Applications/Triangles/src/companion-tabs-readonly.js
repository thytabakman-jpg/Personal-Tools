// AI navigation contract:
// - sgCompanionRoles and sgValidateCompanionTabs define accepted authored tab identities.
// - sgRichBlocks, sgRichAnchor and sgSvgBlock validate authored educational content.
// - sgResolveCompanionTabs selects scoped defaults/overrides; sgPresentationData reads the live snapshot.
// - sgBindEducationalContent owns DOM substitutions and their cleanup.
// - sgValidateReferences and the reference renderers own bibliographic evidence.
// Keep native IDs, security validation, fallback order and DOM restoration semantics unchanged.
// AI function index (search exact symbol names):
// Validation: sgRichBlocks -> sgRichAnchor / sgSvgBlock -> sgValidateCompanionTabs.
// Runtime tab selection: sgPresentationData -> sgResolveCompanionTabs -> sgRenderTabContent.
// Educational overlays: sgBindEducationalContent -> sgBindContentSlots;
// sgUnbindEducationalContent releases observer and restores original DOM nodes.
// Evidence: sgValidateReferences -> sgReferencesData -> sgRenderReferences.
// Independent authored slots: sgSlotAddress -> sgBindContentSlots.
// For edits, preserve scope fallback, deduplication keys, render order and cleanup.
// One ordered presentation model. Native role IDs are renderer contracts, not labels.
const sgCompanionRoles = Object.freeze({
  triangle: ['Learn', 'Explore', 'Compare', 'Etymology', 'People', 'References', 'Practice', 'Sources'],
  study: ['Feedback', 'All Answers', 'Etymology', 'Compare', 'Knowledge', 'People', 'References'],
  clinical: ['Feedback', 'All Answers', 'Explore Response', 'Compare', 'Knowledge', 'Recall'],
  archive: ['feedback', 'answers', 'wording', 'compare', 'people', 'knowledge', 'variations', 'references']
});
const sgCustomTabId = value => typeof value === 'string' && /^custom:[A-Za-z0-9][A-Za-z0-9_-]{0,63}$/.test(value);
const sgTabRecord = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const sgTabText = (value, maxLength) => typeof value === 'string'
  && value.trim().length > 0
  && value.length <= maxLength
  && !/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/.test(value);
const sgTabTarget = value => sgTabText(value, 128)
  && !['__proto__', 'constructor', 'prototype'].includes(value)
  && !/[<>&]/.test(value);
// One block contract for every educational surface. Strings remain valid legacy data.
// Only this shared renderer handles authored SVG; never insert untrusted HTML.
const sgRichPlain = value => sgTabText(value, 12000)
  && !/<(?:!--|\/?script\b|\/?[a-z][^<>]*>)/i.test(value)
  && !/[\uD800-\uDFFF]/u.test(value);
function sgRichBlocks(value, {legacyText = false} = {}) {
  const fail = () => { throw Error('invalid_rich_content'); };
  if (!Array.isArray(value) || value.length < 1 || value.length > 30) fail();

  return value.map(block => {
    const validShape = sgTabRecord(block)
      && Object.keys(block).length === 2
      && Object.hasOwn(block, 'type')
      && Object.hasOwn(block, 'value');
    if (!validShape) fail();

    if (block.type === 'text'
        && (legacyText ? sgTabText(block.value, 12000) : sgRichPlain(block.value))) {
      return {type: 'text', value: block.value};
    }
    if (block.type === 'svg') {
      return {type: 'svg', value: sgNativeSvg(block.value)};
    }
    fail();
  });
}
function sgRenderRichContent(host, blocks, {inline = false, legacyText = false} = {}) {
  // Stage everything before modifying the live DOM; invalid content leaves it intact.
  try {
    const valid = sgRichBlocks(blocks, {legacyText});
    const fragment = document.createDocumentFragment();

    for (const block of valid) {
      const element = document.createElement(inline ? 'span' : block.type === 'text' ? 'p' : 'div');
      if (inline) element.style.display = 'block';

      if (block.type === 'text') {
        element.textContent = block.value;
        element.style.whiteSpace = 'pre-wrap';
      } else {
        element.className = 'pb-option-visual';
        if (!sgNativeSvgFrame(block.value, element)) return false;
      }
      fragment.append(element);
    }

    host.append(fragment);
    return true;
  } catch {
    return false;
  }
}
function sgTabBlocks(content) {
  if (content.blocks) return content.blocks;
  return [
    ...(content.text ? [{type: 'text', value: content.text}] : []),
    ...(content.svg ? [{type: 'svg', value: content.svg}] : [])
  ];
}
// Exact presentation anchors are scoped by object/question and optional native view.
// This preserves source/assessment strings even when the visible explanation changes.
function sgRichAnchor(row, roles) {
  const validShape = sgTabRecord(row)
    && Object.keys(row).length === 3
    && Object.hasOwn(row, 'view')
    && Object.hasOwn(row, 'source_text')
    && Object.hasOwn(row, 'blocks');
  const validView = validShape
    && (row.view === null || roles.includes(row.view) || sgCustomTabId(row.view));

  if (!validView || !sgTabText(row.source_text, 12000)) {
    throw Error('invalid_rich_anchor');
  }
  return {
    view: row.view,
    source_text: row.source_text,
    blocks: sgRichBlocks(row.blocks)
  };
}
const sgSvgBlockId = value => typeof value === 'string'
  && /^[A-Za-z0-9][A-Za-z0-9_-]{0,95}$/.test(value);
function sgSvgBlock(row, roles) {
  const validShape = sgTabRecord(row)
    && Object.keys(row).length === 3
    && Object.hasOwn(row, 'tab_id')
    && Object.hasOwn(row, 'id')
    && Object.hasOwn(row, 'svg');
  const validIdentity = validShape
    && (roles.includes(row.tab_id) || sgCustomTabId(row.tab_id))
    && sgSvgBlockId(row.id);

  if (!validIdentity) throw Error('invalid_svg_block');
  return {tab_id: row.tab_id, id: row.id, svg: sgNativeSvg(row.svg)};
}
// Validate all authored scopes before exposing them to renderers.
function sgValidateCompanionTabs(data) {
  const fail = () => { throw Error('invalid_companion_tabs'); };
  if (!sgTabRecord(data) || Object.keys(data).length !== Object.keys(sgCompanionRoles).length) fail();

  for (const [scope, roles] of Object.entries(sgCompanionRoles)) {
    const group = Object.hasOwn(data, scope) && data[scope];
    const permittedKeys = ['default', 'overrides', 'rich_text', 'svg_blocks'];
    if (!sgTabRecord(group)
        || Object.keys(group).some(key => !permittedKeys.includes(key))
        || !Object.hasOwn(group, 'default')
        || !Object.hasOwn(group, 'overrides')
        || !sgTabRecord(group.overrides)) fail();

    function validateTabs(rows) {
      if (!Array.isArray(rows) || !rows.length) fail();
      const ids = new Set();

      for (const row of rows) {
        const permittedRowKeys = ['id', 'label', 'content'];
        if (!sgTabRecord(row)
            || !Object.hasOwn(row, 'id')
            || !Object.hasOwn(row, 'label')
            || Object.keys(row).some(key => !permittedRowKeys.includes(key))
            || (!roles.includes(row.id) && !sgCustomTabId(row.id))
            || ids.has(row.id)
            || !sgTabText(row.label, 100)) fail();

        ids.add(row.id);
        if (Object.hasOwn(row, 'content')) {
          if ((scope === 'study' && row.id === 'References')
              || (scope === 'archive' && row.id === 'references')) fail();

          const content = row.content;
          if (!sgTabRecord(content)
              || !Object.keys(content).length
              || Object.keys(content).some(key => !['text', 'svg', 'blocks'].includes(key))) fail();
          if (Object.hasOwn(content, 'blocks')) {
            if (Object.keys(content).length !== 1) fail();
            sgRichBlocks(content.blocks);
          }
          if (Object.hasOwn(content, 'text') && !sgTabText(content.text, 12000)) fail();
          if (Object.hasOwn(content, 'svg')) sgNativeSvg(content.svg);
        } else if (sgCustomTabId(row.id)) {
          fail();
        }
      }
    }

    if (Object.hasOwn(group, 'rich_text')) {
      if (!sgTabRecord(group.rich_text)) fail();
      for (const [target, rows] of Object.entries(group.rich_text)) {
        if (!sgTabTarget(target) || !Array.isArray(rows)
            || !rows.length || rows.length > 300) fail();
        const keys = new Set();
        for (const row of rows) {
          sgRichAnchor(row, roles);
          const key = JSON.stringify([row.view, row.source_text]);
          if (keys.has(key)) fail();
          keys.add(key);
        }
      }
    }

    if (Object.hasOwn(group, 'svg_blocks')) {
      if (!sgTabRecord(group.svg_blocks)) fail();
      for (const [target, rows] of Object.entries(group.svg_blocks)) {
        if (!sgTabTarget(target) || !Array.isArray(rows)
            || !rows.length || rows.length > 300) fail();
        const keys = new Set();
        for (const row of rows) {
          sgSvgBlock(row, roles);
          const key = JSON.stringify([row.tab_id, row.id]);
          if (keys.has(key)) fail();
          keys.add(key);
        }
      }
    }

    validateTabs(group.default);
    for (const [target, rows] of Object.entries(group.overrides)) {
      if (!sgTabTarget(target)) fail();
      validateTabs(rows);
    }
  }
  return data;
}
// Prefer the most specific authored override; fall back to scope defaults.
function sgResolveCompanionTabs(data, scope, ...targets) {
  const group = data[scope];
  // Owner operations resolve the same original-family fallback as practice rendering.
  if (scope === 'study' && targets.length === 1 && typeof targets[0] === 'string') {
    const family = targets[0].match(/^(?:NCE|CPCE)-B(\d+)-/i);
    if (family) targets.push(family[1]);
  }
  for (const target of targets) {
    if (target != null && Object.hasOwn(group.overrides, String(target))) {
      return group.overrides[String(target)];
    }
  }
  return group.default;
}
let sgBrowserCompanionTabs;
// Browser snapshots can change after live component substitution.
function sgPresentationData() {
  // Re-read the embedded snapshot after a host replaces the live component.
  const source = document.getElementById('companionTabsData').textContent;
  if (!sgBrowserCompanionTabs || sgBrowserCompanionTabs.source !== source) {
    sgBrowserCompanionTabs = {
      source,
      data: sgValidateCompanionTabs(JSON.parse(source))
    };
  }
  return sgBrowserCompanionTabs.data;
}
function sgCompanionTabs(scope, ...targets) {
  return sgResolveCompanionTabs(sgPresentationData(), scope, ...targets);
}
function sgRenderTabContent(host, tab) {
  host.replaceChildren();
  const heading = document.createElement('h2');
  heading.textContent = tab.label;
  host.append(heading);
  // Authored blocks and historical text/SVG pairs use the same renderer.
  sgRenderRichContent(host, sgTabBlocks(tab.content), {legacyText: !tab.content.blocks});
}
// Bind once at the educational panel boundary, not at each paragraph or question.
// A subsequent render, tab switch, or dynamically revealed explanation is handled
// by the same renderer. Never search or mutate question/answer controls outside it.
const sgEducationalBindings=new WeakMap();
function sgUnbindEducationalContent(host) {
  const prior = sgEducationalBindings.get(host);
  if (!prior) return;

  prior.disconnect();
  sgEducationalBindings.delete(host);
}
function sgBindEducationalContent(host,scope,targets,view=()=>null,appendHost=host){
 if(!host)return;
 sgUnbindEducationalContent(host);
 const group=sgPresentationData()[scope],table=group.rich_text??{},blockTable=group.svg_blocks??{};
 const chosen=targets.filter(x=>x!=null).map(String);
 const rows=chosen.flatMap(t=>Object.hasOwn(table,t)?table[t]:[]);
 const blocks=chosen.flatMap(t=>Object.hasOwn(blockTable,t)?blockTable[t]:[]);
 const slots=sgBindContentSlots(host,scope,chosen,view,rows);
 if(!rows.length&&!blocks.length&&!slots)return;
 let appended=null,appendSignature=null;
 function appendVisuals(current){
  // The most specific target wins only for the same stable identity, while
  // other family-level blocks continue to supplement that view.
  const seen=new Set(),visible=blocks.filter(row=>row.tab_id===current&&!seen.has(row.id)&&seen.add(row.id));
  if(!visible.length){if(appended)appended.remove();appended=null;appendSignature=null;return;}
  const signature=JSON.stringify(visible);
  if(signature!==appendSignature){
   const section=document.createElement('section');section.setAttribute('data-sg-svg-blocks','true');
   for(const row of visible){
    const item=document.createElement('div');item.setAttribute('data-sg-svg-block-id',row.id);
    if(sgRenderRichContent(item,[{type:'svg',value:row.svg}]))section.append(item);
   }
   if(appended)appended.remove();appended=section;appendSignature=signature;
  }
  // Renderers may clear the entire panel or add further material; always
  // leave the independently authored block section at the end without loops.
  if(appended.childNodes.length&&appendHost.lastChild!==appended)appendHost.append(appended);
 }
 const eligible='p,li,dd,dt,blockquote,td,th,div,span';
 const excluded='button,select,option,input,textarea,label,a,summary,svg,iframe,[role="button"],[role="status"],[aria-live],.tag,.outcome,.small-status,.view-title,.pb-question,.pb-answer,[data-sg-protected],[data-sg-rich-rendered],[data-sg-svg-blocks]';
 const originals=new Map();
 function apply(){
  const current = view();
  const matches = new Map();
  // Specific target and specific view take priority over broader matches.
  const specific = rows.filter(row =>
   !row.source_text.startsWith(sgSlotPrefix) && row.view === current && current !== null
  );
  const general = rows.filter(row =>
   !row.source_text.startsWith(sgSlotPrefix) && row.view === null
  );
  for (const row of specific.concat(general)) {
   if (!matches.has(row.source_text)) matches.set(row.source_text, row);
  }
  for(const [el,entry] of originals){
   if(!host.contains(el)){originals.delete(el);continue;}
   const changed = !el.hasAttribute('data-sg-rich-rendered')
    || entry.rendered.some((node, index) => el.childNodes[index] !== node)
    || el.childNodes.length !== entry.rendered.length;
   if (changed) {
    el.removeAttribute('data-sg-rich-rendered');
    originals.delete(el);
    continue;
   }
   if(matches.get(entry.source)!==entry.row){
    el.replaceChildren(...entry.children);el.removeAttribute('data-sg-rich-rendered');originals.delete(el);
   }
  }
  appendVisuals(current);
  slots?.apply(current);
  if(!matches.size)return;
  for(const el of host.querySelectorAll(eligible)){
   if(!host.contains(el)||el.closest(excluded)||el.querySelector(excluded)||!el.childNodes.length)continue;
   // Whole authored text block only; never replace an entire compound card or a control.
   if([...el.children].some(c=>!['EM','STRONG','B','I','U','SMALL','BR','SUP','SUB'].includes(c.tagName)))continue;
   const source=el.textContent,row=matches.get(source);if(!row)continue;
   const staging=document.createElement('span');
   if(!sgRenderRichContent(staging,row.blocks,{inline:true}))continue;
   const children = [...el.childNodes];
   el.replaceChildren(...staging.childNodes);
   el.setAttribute('data-sg-rich-rendered', 'true');
   originals.set(el, {source, row, children, rendered: [...el.childNodes]});
  }
 }
 const observer=new MutationObserver(apply);
 const binding = {
  disconnect() {
   observer.disconnect();
   slots?.disconnect();
   for (const [el, entry] of originals) {
    if (host.contains(el) && el.hasAttribute('data-sg-rich-rendered')) {
     el.replaceChildren(...entry.children);
     el.removeAttribute('data-sg-rich-rendered');
    }
   }
   originals.clear();
   if (appended) appended.remove();
  }
 };
 sgEducationalBindings.set(host,binding);apply();
 observer.observe(host,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['data-pb-mirror-view']});
}

// One References data contract and renderer for practice and original-book views.
// Bibliographic/source records are independent of claim text and all DOM markup.
const sgReferenceId=id=>typeof id==='string'&&/^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$/.test(id)&&sgTabTarget(id);
const sgReferenceStatus = value => ['verified', 'unverified'].includes(value);
const sgReferenceUrl=v=>typeof v==='string'&&/^https:\/\/[^\s<>]+$/i.test(v)&&!/[\u0000-\u001f]/.test(v);
const sgReferenceTabs = ['Feedback', 'All Answers', 'Etymology', 'Compare', 'Knowledge', 'People'];
function sgValidateReferences(data){
 const fail=()=>{throw Error('invalid_study_guide_references');};
 if(!sgTabRecord(data)||!['sources','claims','textbooks'].every(k=>sgTabRecord(data[k]))||Object.keys(data).some(k=>!['sources','claims','textbooks'].includes(k)))fail();
 const sources=data.sources,claims=data.claims,textbooks=data.textbooks,allIds=new Set();
 for(const [id,r] of Object.entries(sources)){
  if(!sgReferenceId(id)||!sgTabRecord(r)||r.id!==id||!Array.isArray(r.authors)||!r.authors.length||!r.authors.every(v=>sgRichPlain(v))||
    !(Number.isInteger(r.year)&&r.year>=1||typeof r.year==='string'&&sgRichPlain(r.year))||!sgRichPlain(r.title)||!(r.publication===null||r.publication===''||sgRichPlain(r.publication))||
    !['edition','pages'].every(k=>r[k]===null||r[k]===''||sgRichPlain(r[k])||Number.isInteger(r[k])&&r[k]>=0)||
    !(r.doi===null||r.doi===''||typeof r.doi==='string'&&/^10\.\d{4,9}\/[^\s\u0000-\u001f]+$/.test(r.doi))||
    !(r.url===null||r.url===''||sgReferenceUrl(r.url))||!sgReferenceStatus(r.verification_status))fail();
 }
 for(const [qid,rows] of Object.entries(claims)){
  if(!sgTabTarget(qid)||!Array.isArray(rows))fail();
  for(const r of rows){
   if(!sgTabRecord(r)||!sgReferenceId(r.id)||allIds.has(r.id)||String(r.question_id)!==qid||!sgRichPlain(r.claim_text)||
     !sgReferenceTabs.includes(r.originating_tab)||!Array.isArray(r.source_ids)||new Set(r.source_ids).size!==r.source_ids.length||
     !r.source_ids.every(id=>Object.hasOwn(sources,id))||!['direct','interpretive','unsupported'].includes(r.support_type)||!sgReferenceStatus(r.verification_status))fail();
   // A claim marked verified can neither be unsupported nor cite an unverified source.
   if(r.verification_status==='verified'&&(r.support_type==='unsupported'||!r.source_ids.length||r.source_ids.some(id=>sources[id].verification_status!=='verified')))fail();
   allIds.add(r.id);
  }
 }
 for(const [qid,r] of Object.entries(textbooks)){
  if(!sgTabTarget(qid)||!sgTabRecord(r)||!Object.hasOwn(sources,r.source_id)||
    !['quoted','paraphrased','unverified'].includes(r.commentary_type)||
    !(r.commentary===null||r.commentary===''||sgRichPlain(r.commentary))||
    !['question_number','page'].every(k=>r[k]===null||typeof r[k]==='string'&&sgRichPlain(r[k])||Number.isInteger(r[k])&&r[k]>=0))fail();
 }
 return data;
}
let sgReferenceDataCache;
function sgReferencesData(){
 const source=document.getElementById('studyGuideReferences')?.textContent;
 if(!source)return {sources:{},claims:{},textbooks:{}};
 if(sgReferenceDataCache?.source!==source)sgReferenceDataCache={source,data:sgValidateReferences(JSON.parse(source))};
 return sgReferenceDataCache.data;
}
function sgReferenceNode(tag,text='',cls=''){const n=document.createElement(tag);if(text)n.textContent=text;if(cls)n.className=cls;return n;}
function sgReferenceCitation(host,r,{link=true}={}){
 const {authors,year,title,publication,edition,pages,doi,url}=r;
 const names=authors.length<2?authors[0]:authors.slice(0,-1).join(', ')+', & '+authors.at(-1);
 const paren=edition?' ('+edition+')':'';
 const period=t=>/[.?!]$/.test(t)?t:t+'.';
 const journal=typeof publication==='string'&&publication.match(/^(.+),\s*(\d+)(\([^)]*\))?$/);
 const chapter=typeof publication==='string'&&/^In\s/.test(publication);
 const dictionary=typeof publication==='string'&&/dictionary|lexicon/i.test(publication);
 const redundantPublisher=authors.length===1&&publication?.trim().toLowerCase()===authors[0].trim().toLowerCase();
 host.append(document.createTextNode(names+' ('+year+'). '));
 if(journal){
  host.append(document.createTextNode(period(title)+' '),sgReferenceNode('em',journal[1]+', '+journal[2]),document.createTextNode((journal[3]||'')+(pages?', '+pages:'')+'. '));
 }else if(chapter||dictionary){
  host.append(document.createTextNode(period(title)+' '),sgReferenceNode(dictionary?'em':'span',publication),document.createTextNode((pages?' (pp. '+pages+')':'')+'. '));
 }else{
  host.append(sgReferenceNode('em',title),document.createTextNode(paren+'. '+(!redundantPublisher&&publication?period(publication)+' ':'')+(pages?' '+period(String(pages))+' ':'')));
 }
 const verified=r.verification_status==='verified';
 // Older DOIs can legitimately contain angle brackets. Link them by URL-encoding
 // the identifier, not interpolating it into markup.
 const address=doi?'https://doi.org/'+encodeURIComponent(doi).replace(/%2F/gi,'/'):url;
 if(link&&verified&&sgReferenceUrl(address)){const a=sgReferenceNode('a',address);a.href=address;a.target='_blank';a.rel='noopener noreferrer';host.append(a);}
 if(!verified)host.append(sgReferenceNode('p','Source metadata or link pending verification.','small'));
}
// Existing textbook notes and review fields remain source data; only this one
// renderer decides how to group provenance, claims and evidence. No claim
// evidence is inferred from a general citation or the original exam key.
function sgRenderReferences(host,{questionId,variant=false,book=null,domain='',competency='',section=null,learning=null,editorial='',researchReference='',appendReview=null}={}){
 const wrap=sgReferenceNode('section');wrap.setAttribute('data-sg-references','true');host.append(wrap);
 const n=(tag,text='',cls='')=>sgReferenceNode(tag,text,cls),paragraph=(to,v,cls='')=>{if(typeof v==='string'&&v.trim())to.append(n('p',v,cls));};
 wrap.append(n('h2','References','view-title'));
 let records;
 try {
  records = sgReferencesData();
 } catch {
  wrap.append(n('p', 'References data could not be verified. Sources pending verification.', 'note'));
  records = {sources: {}, claims: {}, textbooks: {}};
 }
 const key=String(questionId??''),rows=Object.hasOwn(records.claims,key)?records.claims[key]:[],textbook=Object.hasOwn(records.textbooks,key)?records.textbooks[key]:null;
 if(variant)paragraph(wrap,'The evidence below refers to the original question family. The current variation may make additional claims that have not been independently checked.','small');
 const textbookSection=n('section','','note');textbookSection.append(n('h3','Original textbook and provenance'));
 if(book){
  const source=(textbook&&records.sources[textbook.source_id])||records.sources['rosenthal-2017-4e'];
  if(source){const citation=n('p');sgReferenceCitation(citation,source);textbookSection.append(citation);}
  else paragraph(textbookSection,'Howard Rosenthal, Encyclopedia of Counseling, fourth edition (imported source identification; publication details not independently verified).');
  paragraph(textbookSection,'Printed question '+(book.printed??'not available')+' · PDF page '+(book.page??'not available')+'. Page from imported question record; not independently checked.','small');
  if(variant)paragraph(textbookSection,'This commentary belongs to the original question, not the current variation.','small');
  if (textbook?.commentary) {
   const provenance = textbook.commentary_type === 'paraphrased'
    ? 'Paraphrased textbook commentary:'
    : textbook.commentary_type === 'quoted'
     ? 'Quoted textbook commentary:'
     : 'Commentary provenance pending verification.';
   paragraph(textbookSection, provenance, 'small');
   paragraph(textbookSection, textbook.commentary);
  }
  if (book.sourceNote) {
   const details = n('details');
   details.append(
    n('summary', 'Read the original imported commentary'),
    n('p', 'Verbatim imported source text; not independently compared against the printed edition. It is historical provenance, not independent confirmation.', 'small'),
    n('p', book.sourceNote)
   );
   textbookSection.append(details);
  }
  else paragraph(textbookSection,'No imported source explanation is available.','small');
 }else paragraph(textbookSection,'Author-created practice item. No source textbook question is assigned.','small');
 if(domain)paragraph(textbookSection,'Study domain: '+domain);
 if(competency&&competency!==domain)paragraph(textbookSection,'Competency: '+competency);
 paragraph(textbookSection,'The source key is not independent evidence of the correctness of the Study Guide.','small');
 wrap.append(textbookSection);
 const sources=new Set(rows.flatMap(r=>r.source_ids));
 const textbookSourceId=textbook?.source_id||(book&&records.sources['rosenthal-2017-4e']?'rosenthal-2017-4e':null);
 if(textbookSourceId)sources.add(textbookSourceId);
 const independent=[...sources].filter(id=>id!==textbookSourceId).map(id=>records.sources[id]).filter(Boolean);
 const scholarship=n('section');scholarship.append(n('h3','Foundational scholarship'));
 if(!independent.length)paragraph(scholarship,'Sources pending verification.','note');
 else{
  const list = n('ul');
  for (const source of independent) {
   const status = source.verification_status === 'verified'
    ? 'verified source metadata' : 'verification pending';
   const item = n('li', source.id + ' · ' + source.title + ' (' + source.year + ') — ' + status);
   list.append(item);
  }
  scholarship.append(list);
 }
 wrap.append(scholarship);
 const evidence=n('section');evidence.append(n('h3','Claim-level evidence'));
 if(!rows.length)paragraph(evidence,'Sources pending verification for this question.','note');
 else{
  paragraph(evidence,'Mapped claims below are traced to source IDs by originating tab. A verified source does not by itself verify a particular claim.','small');
  for(const role of sgReferenceTabs){
   const group=n('section'),matches=rows.filter(r=>r.originating_tab===role);group.append(n('h4',role));
   if(!matches.length)paragraph(group,'Claims in this tab pending verification.','small');
   for(const row of matches){
    const card=n('article','','note');card.setAttribute('data-sg-claim-id',row.id);
    card.append(n('p',row.claim_text),n('p',row.id+' · '+row.support_type+' support · '+(row.verification_status==='verified'?'verified':'unverified'),'small'));
    paragraph(card,row.source_ids.length?'Source IDs: '+row.source_ids.join(', '):'No verified source assigned.','small');
    if(row.support_type==='unsupported')paragraph(card,'Unsupported or disputed: do not treat this claim as established.','small');
    group.append(card);
   }
   evidence.append(group);
  }
 }
 wrap.append(evidence);
 const qualifications=n('section');qualifications.append(n('h3','Clinical qualifications, disputed and pending claims'));
 const sr=learning?.source_review,pr=learning?.pedagogical_review;
 for(const t of [sr?.limitations,sr?.evidence_status,learning?.review?.semantic,pr?.specific_caveat,pr?.mastery_status,pr?.additional_source_caveat,...(pr?.review_flags||[])])paragraph(qualifications,t);
 if(learning?.practice_coverage)paragraph(qualifications,'Independent reviewer certification remains open in the imported practice record.');
 const caveats=rows.filter(r=>r.verification_status!=='verified'||r.support_type==='unsupported');
 if(caveats.length){const list=n('ul');for(const r of caveats)list.append(n('li',r.id+': '+r.claim_text));qualifications.append(list);}
 if(!rows.length)paragraph(qualifications,'No claim-level audit has been recorded.','small');
 if(editorial){const details=n('details');details.append(n('summary','Editorial commentary (not a source quotation)'),n('p',editorial));qualifications.append(details);}
 const development=learning?.companion_development;
 paragraph(qualifications,development?.interpretation);
 if(researchReference)paragraph(qualifications,'Previously recorded practice reference (unverified in this audit): '+researchReference,'small');
 if(development?.references?.length){const d=n('details');d.append(n('summary','Previously linked reading (claim-level status not inferred)'));for(const ref of development.references){paragraph(d,ref.title||String(ref));paragraph(d,ref.scope);paragraph(d,ref.url,'small');}qualifications.append(d);}
 if(section){const d=n('details');d.append(n('summary','Read the broader imported section reference'));const write=x=>{if(typeof x==='string')paragraph(d,x);else if(Array.isArray(x))x.forEach(write);else if(x&&typeof x==='object')Object.values(x).forEach(write);};write(section);qualifications.append(d);}
 if(appendReview){const d=n('details');d.append(n('summary','Original editorial review and related knowledge'));appendReview(d);if(d.childNodes.length>1)qualifications.append(d);}
 wrap.append(qualifications);
 const bibliography=n('section');bibliography.append(n('h3','APA 7 bibliography'));
 if(!sources.size)paragraph(bibliography,'No independently verified bibliography entries yet.','small');
 const list=n('ol'),seen=new Set();
 const ordered=[...sources].map(id=>records.sources[id]).filter(Boolean).sort((a,b)=>a.authors[0].localeCompare(b.authors[0])||String(a.year).localeCompare(String(b.year))||a.title.localeCompare(b.title));
 for(const r of ordered){
  const identity=(r.doi||[r.authors.join(';'),r.year,r.title].join('|')).toLowerCase();if(seen.has(identity))continue;seen.add(identity);
  const ids=ordered.filter(s=>(s.doi||[s.authors.join(';'),s.year,s.title].join('|')).toLowerCase()===identity).map(s=>s.id);
  const item=n('li');item.setAttribute('data-sg-source-id',r.id);item.append(n('p',ids.join(', '),'small'));sgReferenceCitation(item,r);list.append(item);
 }
 if(list.childNodes.length)bibliography.append(list);wrap.append(bibliography);
}

// Address one occurrence within its teaching panel. The original content fingerprint
// guards against applying the edit to a different item after a layout or focus change.
const sgSlotPrefix='@sg-component/1/';
const sgSlotProtected='button,input,textarea,select,a,summary,[contenteditable=true],[role=button],[aria-live],[data-sg-protected],[data-sg-rich-rendered],.pb-question,.pb-answer,.tag,.outcome,.small-status,.view-title';
const sgSlotEligible='p,li,dd,dt,blockquote,h2,h3,h4,h5,span,figcaption,iframe[data-companion-custom-diagram],svg';
function sgSlotAddress(host,node){
 const path=[];
 for(let el=node;el!==host;el=el.parentElement){
  if(!el?.parentElement)return null;
  path.unshift(Array.prototype.indexOf.call(el.parentElement.children,el));
 }
 const body=node.localName==='iframe'?(sgFrameSource.get(node)||node.srcdoc):node.outerHTML;
 let hash=2166136261;
 for(let i=0;i<body.length;i++)hash=Math.imul(hash^body.charCodeAt(i),16777619);
 return sgSlotPrefix+path.join('.')+'/'+node.localName+'/'+body.length+'-'+(hash>>>0).toString(16);
}
function sgBindContentSlots(host,scope,targets,view,rows){
 const editing=false;
 const entries=rows.filter(r=>r.source_text.startsWith(sgSlotPrefix));
 if(!targets.length||(!editing&&!entries.length))return null;
 const mounted=new Map();
 function allowed(node){
  if(!node||node===host||!host.contains(node)||!node.matches(sgSlotEligible)||node.closest(sgSlotProtected)||node.querySelector(sgSlotProtected))return false;
  if(node.matches('svg,iframe[data-companion-custom-diagram]'))return true;
  // A text occurrence is a leaf teaching block. Never replace a compound card or layout.
  return Boolean(node.textContent.trim())&&[...node.children].every(el=>/^(EM|STRONG|B|I|U|SMALL|BR|SUP|SUB)$/.test(el.tagName));
 }
 function apply(current){
  const visible=new Map();
  for(const row of entries)if(row.view===current&&!visible.has(row.source_text))visible.set(row.source_text,row);
  for(const [key,item] of mounted){
   if(!host.contains(item.wrapper)){mounted.delete(key);continue;}
   if(visible.get(key)!==item.row){item.wrapper.replaceWith(item.original);mounted.delete(key);}
  }
  for(const [key,row] of visible){
   if(mounted.has(key))continue;
   const path=key.slice(sgSlotPrefix.length).split('/')[0];
   if(!/^\d+(\.\d+)*$/.test(path))continue;
   let node=host;for(const index of path.split('.'))node=node?.children[Number(index)];
   if(!allowed(node)||node.closest('[data-sg-component]')||sgSlotAddress(host,node)!==key)continue;
   const wrapper=document.createElement(node.localName==='span'?'span':'div');wrapper.style.display='block';wrapper.dataset.sgComponent=key;
   if(!sgRenderRichContent(wrapper,row.blocks))continue;
   node.replaceWith(wrapper);mounted.set(key,{original:node,wrapper,row});
  }
 }

 return {apply,disconnect(){for(const item of mounted.values())if(host.contains(item.wrapper))item.wrapper.replaceWith(item.original);mounted.clear();}};
}

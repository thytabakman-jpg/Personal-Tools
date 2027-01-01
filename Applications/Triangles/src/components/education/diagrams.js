/* ===== education/diagrams.js ===== */
// Dimensional models and teaching diagrams; SVG elements are real, offline and accessible.
const dimensionState={model:'A',pleasant:70,unpleasant:70};
const diagramNS='http://www.w3.org/2000/svg';
function diagramEl(tag,attrs={},txt){const el=document.createElementNS(diagramNS,tag);for(const [k,v] of Object.entries(attrs))el.setAttribute(k,String(v));if(txt!==undefined)el.textContent=txt;return el;}
function teachingSvg(label,w=360,h=150){const s=diagramEl('svg',{viewBox:`0 0 ${w} ${h}`,class:'teaching-svg',role:'img','aria-label':label});s.append(diagramEl('title',{},label));return s;}
function dt(s,x,y,t,size=12,anchor='middle',fill='currentColor'){s.append(diagramEl('text',{x,y,fill,'font-size':size,'text-anchor':anchor},t));}
function dl(s,x1,y1,x2,y2,stroke='#8fa9c6',width=2){s.append(diagramEl('line',{x1,y1,x2,y2,stroke,'stroke-width':width}));}
function dotSvg(s,x,y,c='#69d4df'){s.append(diagramEl('circle',{cx:x,cy:y,r:6,fill:c,stroke:'#eef5ff','stroke-width':1.5}));}
// Both bivariate teaching models use the same affine map from ratings to SVG space.
function ratingPoint(x,y,w,h,horizontal,vertical){
    return [x+w*horizontal/100,y+h*(1-vertical/100)];
}
function ratingQuadrants(s,x,y,w,h,labels,diagonal,fontSize,strokeWidth){
    labels.forEach((label,i)=>{
        const col=i%2,row=Math.floor(i/2);
        const fill=(diagonal ? row===col : (row+col)%2!==0)?'#27445a':'#1a3044';
        s.append(diagramEl('rect',{x:x+col*w/2,y:y+row*h/2,width:w/2,height:h/2,fill,stroke:'#59718a',...(strokeWidth===undefined?{}:{'stroke-width':strokeWidth})}));
        dt(s,x+(col+.5)*w/2,y+(row+.5)*h/2,label,fontSize);
    });
}
function spectrumDiagram(k){
 const spec=axisSpecs[k],poles=affectPoleColours(k),s=teachingSvg(k+' illustrative continuum',360,95);
 dl(s,30,35,180,35,poles.low,3);dl(s,180,35,330,35,poles.high,3);
 for(const [x,c] of [[30,poles.low],[180,poles.mid],[330,poles.high]])dl(s,x,29,x,41,c,2);
 dotSvg(s,30+3*axisValues[k],35,affectAxisColour(poles.low,poles.high,(axisValues[k]-50)/50,poles.mid));
 dt(s,30,59,k==='Dominance'?'Low control':spec[0],11,'start',poles.low);
 dt(s,180,59,spec[1],11,'middle',poles.mid);
 dt(s,330,59,k==='Dominance'?'High control':spec[2],11,'end',poles.high);
 return s;
}
function bivariateDiagram(){
 const s=teachingSvg('Separate pleasantness and unpleasantness ratings; high both means mixed, low both means little of either',360,225);
 const x=62,y=18,w=268,h=166,xcol=valencePolarityColour('pleasant'),ycol=valencePolarityColour('unpleasant');
 ratingQuadrants(s,x,y,w,h,['Unpleasant','Mixed','Low both','Pleasant'],true,12,.7);
 dl(s,x,y+h,x+w,y+h,xcol,2.5);dl(s,x,y+h,x,y,ycol,2.5);
 dt(s,x+w/2,210,'Pleasantness →',12,'middle',xcol);
 const t=diagramEl('text',{x:17,y:100,fill:ycol,'font-size':12,transform:'rotate(-90 17 100)','text-anchor':'middle'},'Unpleasantness →');s.append(t);
 dotSvg(s,...ratingPoint(x,y,w,h,dimensionState.pleasant,dimensionState.unpleasant),affectAxisColour(ycol,xcol,(dimensionState.pleasant-dimensionState.unpleasant)*.16));
 return s;
}
function dimensionModel(k,main=false){const box=make('div','dimension-model');box.dataset.dimension=k;box.dataset.main=String(main);const content=make('div','dimension-content');box.append(content);paintDimension(box);return box;}
const researchModels={
 Arousal:{A:['PAD continuum','Conventional subjective activation, low to high. A single report cannot distinguish calm alertness from fatigue or establish a single bodily mechanism.','Example: anticipating an exam.',['pad-mehrabian-1995','sam-1994']],B:['Energy × tension','Thayer distinguishes energetic arousal (tired–alert) and tense arousal (calm–tense). Separate ratings do not imply universal statistical independence. In the moving demonstration only, overall activation illustrates their mean; this is not a validated scoring rule. Manual ratings remain independent.','Calm energy: focused reading; tense energy: anticipation; tense tiredness: exhausted worry; calm tiredness: ready for sleep.',['thayer-test-2002','relaxation-2024']],C:['Measurement domains','Subjective, behavioural, peripheral physiological and central nervous system measurements can diverge. The four domains are measurement families, not independent subscales or comparable units. Compare the Neural, Bodily and Felt lenses without assuming that any one predicts the others.','Someone can feel calm despite a raised heart rate or rapid movement.',['arousal-domains-2025','arousal-critique-2025']]},
 Dominance:{A:['PAD continuum','Felt control or influence versus feeling controlled (PAD/SAM). Not objective resources, social rank, desire for control or interpersonal agency (dominance–submission in the interpersonal circumplex). These are distinguishable constructs.','Two people face the same exam but feel differently in control.',['pad-mehrabian-1995','sam-1994','fontaine-2007']],B:['Coping appraisal','Component process model checks: controllability (can the outcome change?), power/resources (can I change it?), adjustment (can I adapt?). These are related appraisal checks, not PAD subscales. Compare Self (resources and adaptive response), Situation (external opportunities and limits), and Others (interpersonal influence); the lenses do not add up to a control score.','A cancelled flight cannot be reversed, but a passenger may be able to rebook and adapt.',['appraisal-2019','coping-2021']],C:['Perceived vs actual','Teaching synthesis based on Skinner: perceived control can diverge from actual control over the same specified outcome. The matrix is not a validated instrument.','Someone can underestimate their options, or feel in control of an unpredictable event.',['skinner-1996']]}
};
const researchState={Arousal:{model:'A',energy:70,tension:20,subjective:25,behaviour:65,peripheral:85,central:50},Dominance:{model:'A',control:20,power:65,adjustment:85,actual:20,get perceived(){return axisValues.Dominance;},set perceived(v){axisValues.Dominance=v;}}};
function researchAxes(k,m=researchState[k].model){if(m==='A')return [[k+' position','position']];return k==='Arousal'?(m==='B'?[['Energy','energy'],['Tension','tension']]:[['Subjective report','subjective'],['Behaviour','behaviour'],['Peripheral physiology','peripheral'],['Central nervous system','central']]):(m==='B'?[['Controllability','control'],['Power / resources','power'],['Adjustment','adjustment']]:[['Actual control','actual'],['Perceived control','perceived']]);}
function researchValue(k,key){return key==='position'?axisValues[k]:researchState[k][key];}
function researchSvg(k,m=researchState[k].model){
 const a=researchState[k];if(m==='A')return spectrumDiagram(k);
 const ar=k==='Arousal';
 if(ar&&m==='B'||!ar&&m==='C'){
  const s=teachingSvg(ar?'Energetic and tense arousal quadrants':'Perceived and actual control: illustrative matrix',360,220),x=60,y=15,w=280,h=165;
  const labs=ar?['Tense tiredness','Tense energy','Calm tiredness','Calm energy']:['Overestimated','High both','Low both','Underestimated'];
  const {x:xcol,y:ycol}=affectModelBAxisColours(k);
  ratingQuadrants(s,x,y,w,h,labs,false,11);
  dl(s,x,y+h,x+w,y+h,xcol,2.5);dl(s,x,y+h,x,y,ycol,2.5);
  dt(s,200,205,ar?'Energy →':'Actual control →',12,'middle',xcol);
  s.append(diagramEl('text',{x:16,y:97,fill:ycol,'font-size':11,transform:'rotate(-90 16 97)','text-anchor':'middle'},ar?'Tension →':'Perceived control →'));
  if(!ar){
   const p=ratingPoint(x,y,w,h,a.actual,a.perceived),e=ratingPoint(x,y,w,h,a.actual,a.actual);
   const diagonal=diagramEl('line',{x1:x,y1:y+h,x2:x+w,y2:y,stroke:affectAxisColour(ycol,xcol,0),'stroke-width':1,'stroke-dasharray':'4 4',opacity:.6});
   s.append(diagonal);dl(s,e[0],e[1],p[0],p[1],'#DB9046',2.5);
  }
  const horizontal=ar?a.energy:a.actual,vertical=ar?a.tension:a.perceived;
  dotSvg(s,...ratingPoint(x,y,w,h,horizontal,vertical),affectAxisColour(ycol,xcol,(horizontal-vertical)*.0016));
  return s;
 }
 const rows=researchAxes(k,m),s=teachingSvg(ar?'Hypothetical separate measurement indicators, not comparable scores':'Separate appraisal prompts, not PAD scores',360,rows.length*39+35);
 rows.forEach(([label,key],i)=>{const y=20+i*39;dt(s,7,y+4,label,10,'start');dl(s,130,y,330,y,'#526881',5);dl(s,130,y,130+2*a[key],y,color(k),5);dotSvg(s,130+2*a[key],y,color(k));});
 dt(s,130,rows.length*39+12,'Low',10,'start');dt(s,330,rows.length*39+12,'High',10,'end');return s;
}
// Alternatives stay visible and keep their own controls; selection only highlights a model.
function paintResearch(box){paintDimension(box);}
const valenceModels={A:['Bipolar continuum','One bipolar continuum represents overall pleasantness, from unpleasant through neutral to pleasant.','A single rating cannot distinguish mixed from low-both experiences. In the moving demonstration only, Model A illustrates the difference between the two ratings; this is not a validated conversion.',['russell-1980']],B:['Separate intensities','Rate pleasantness and unpleasantness separately; high both can represent mixed feelings.','Graduation can feel joyful and sad at the same time.',['larsen-2001']]};
function modelState(k){return k==='Valence'?dimensionState:researchState[k];}
function modelInfo(k){return k==='Valence'?valenceModels:researchModels[k];}
function modelAxes(k,m){return k==='Valence'?(m==='A'?[[k+' position','position']]:[['Pleasantness','pleasant'],['Unpleasantness','unpleasant']]):researchAxes(k,m);}
function modelValue(k,key){return key==='position'?axisValues[k]:modelState(k)[key];}
function modelSvg(k,m){return k==='Valence'?(m==='A'?spectrumDiagram(k):bivariateDiagram()):researchSvg(k,m);}
function modelReadout(k,m){const value=modelAxes(k,m).map(([l,key])=>`${l} ${modelValue(k,key)}/100`).join(' · ');if(k!=='Dominance'||m!=='C')return value;const gap=researchState[k].perceived-researchState[k].actual;return value+' · Perception gap '+(gap>0?'+':'')+gap+' points';}
function syncModels(k){for(const box of document.querySelectorAll(`[data-dimension="${k}"]`)){for(const card of box.querySelectorAll('[data-model-card]')){const m=card.dataset.modelCard;card.classList.toggle('focused-model',modelState(k).model===m);card.querySelector('[data-model]').setAttribute('aria-pressed',String(modelState(k).model===m));card.querySelector('.dimension-diagram').replaceChildren(modelSvg(k,m));card.querySelector('.model-readout').textContent=modelReadout(k,m);card.querySelectorAll('input[data-axis]').forEach(i=>{i.value=modelValue(k,i.dataset.axis);i.setAttribute('aria-valuetext',i.value+' out of 100, illustrative rating');});}}}
function paintDimension(box){const k=box.dataset.dimension,content=box.querySelector('.dimension-content');content.replaceChildren();const models=modelInfo(k),grid=make('div','all-models');
 for(const [m,info] of Object.entries(models)){const card=make('article','dimension-card');card.dataset.modelCard=m;const focus=button('Model '+m+' · '+info[0],()=>{modelState(k).model=modelState(k).model===m?null:m;syncModels(k);},'model-title');focus.dataset.model=m;focus.setAttribute('aria-pressed',String(modelState(k).model===m));card.classList.toggle('focused-model',modelState(k).model===m);card.append(focus,make('p','model-description',info[1]));const d=make('div','dimension-diagram');d.append(modelSvg(k,m));card.append(d,make('p','model-readout',modelReadout(k,m)));
 for(const [label,key] of modelAxes(k,m)){const l=make('label','',label),i=document.createElement('input');i.type='range';i.min=0;i.max=100;i.value=modelValue(k,key);i.dataset.axis=key;i.setAttribute('aria-label',label);i.setAttribute('aria-valuetext',i.value+' out of 100, illustrative rating');i.oninput=()=>{if(key==='position')axisValues[k]=Number(i.value);else modelState(k)[key]=Number(i.value);pauseAffectDemo();syncModels(k);};l.append(i);card.append(l);}
 card.append(make('p','small-muted',info[2]));const ev=make('details','research-references');ev.append(make('summary','','Evidence and limitations'));const referencesById=new Map(modelReferences.map(reference=>[reference.id,reference]));for(const id of info[3]){const ref=referencesById.get(id);if(!ref)continue;const link=make('a','',`${ref.authors} (${ref.year})`);link.href=ref.url;link.target='_blank';link.rel='noopener noreferrer';ev.append(link,make('p','small-muted',ref.supports+' '+ref.caution));}card.append(ev);grid.append(card);}
 content.append(grid,make('p','small-muted','Compare the alternatives. These are teaching illustrations, not validated scores.'));const lenses=make('div','lens-buttons');data[k].nodes.forEach(n=>lenses.append(button(n,()=>{if(!companionOpen)setCompanion(true);select(n);},'')));content.append(lenses);
}
function updateDimensionPanel(k){const panel=$('dimensionPanel'),detail=activeDetail();if(detail){renderDetailStage(detail,panel);return;}const anchor=activeAnchorVisual(k);if(anchor){renderAnchorStage(anchor,panel);return;}panel.hidden=true;panel.replaceChildren();$('stage').classList.remove('dimension-active');C.setAttribute('aria-hidden','false');}
function spaceDiagram(k){if(structuralPanels.has(k))return structuralDiagram(k);if(k==='Is'){const s=teachingSvg('In a reflexive modal frame, necessary implies actual and actual implies possible. These are not three disjoint parts.',360,175);for(const [x,y,w,h,label] of [[15,8,330,155,'Possible'],[55,38,250,115,'Actual'],[98,69,164,70,'Necessary']]){s.append(diagramEl('rect',{x,y,width:w,height:h,rx:10,fill:'#17293b',stroke:'#a4b6ce'}));dt(s,180,y+19,label,12);}dt(s,180,126,'Under reflexive assumptions',10);return s;}const d=data[k],s=teachingSvg((d.name||k)+' conceptual connections',360,144);const pts=[[180,29],[65,112],[295,112]];for(const r of d.relationships){const a=pts[d.nodes.indexOf(r.a)],b=pts[d.nodes.indexOf(r.b)];if(a&&b)dl(s,...a,...b,'#718aa4',1.5);}for(let i=0;i<3;i++){const [x,y]=pts[i];s.append(diagramEl('rect',{x:x-54,y:y-14,width:108,height:28,rx:7,fill:'#16283a',stroke:color(d.nodes[i])}));dt(s,x,y+4,d.nodes[i],12);}return s;}
function relationshipDiagram(r){
 const kind=relationshipVisualKinds[r.label]||'association',meaning=relationshipSemantics[r.label]||'Conceptual connection';
 const direction=kind.endsWith('reverse')?`${r.b} to ${r.a}`:kind.endsWith('forward')?`${r.a} to ${r.b}`:kind==='reciprocal'?'both directions':'no directional claim';
 const s=teachingSvg(`${r.label}: ${r.a} and ${r.b}. ${meaning}; ${direction}. Arrows express the authored relation, not a causal guarantee.`,360,100);
 s.dataset.relationVisual=kind;
 const stroke='#a4b9cf',line=(x1,y1,x2,y2,dash)=>{const e=diagramEl('line',{x1,y1,x2,y2,stroke,'stroke-width':2,'stroke-linecap':'round'});if(dash)e.setAttribute('stroke-dasharray',dash);s.append(e);};
 const arrow=(x1,x2,y,dash)=>{line(x1,y,x2,y,dash);const sign=Math.sign(x2-x1);s.append(diagramEl('path',{d:`M${x2-sign*7} ${y-5} L${x2} ${y} L${x2-sign*7} ${y+5}`,fill:'none',stroke,'stroke-width':2,'stroke-linecap':'round','stroke-linejoin':'round'}));};
 if(kind==='reciprocal'){arrow(123,237,38,'5 3');arrow(237,123,48,'5 3');}
 else if(kind==='forward'||kind==='reverse'||kind.startsWith('entails')){const rev=kind.endsWith('reverse');arrow(rev?237:123,rev?123:237,43,kind.startsWith('entails')?null:'5 3');}
 else if(kind==='comparison'||kind==='competition'){line(123,43,153,43,'3 3');line(207,43,237,43,'3 3');dt(s,180,48,kind==='competition'?'← →':'compare',12);}
 else if(kind==='joint'||kind==='cooccurrence'){line(123,43,167,43);line(193,43,237,43);s.append(diagramEl('circle',{cx:175,cy:43,r:9,fill:'none',stroke:color(r.a),'stroke-width':2}),diagramEl('circle',{cx:185,cy:43,r:9,fill:'none',stroke:color(r.b),'stroke-width':2}));}
 else {line(123,43,237,43,'2 5');}
 for(const [x,n] of [[60,r.a],[300,r.b]]){s.append(diagramEl('rect',{x:x-58,y:28,width:116,height:30,rx:6,fill:'#17293b',stroke:color(n)}));dt(s,x,47,n,11);}
 dt(s,180,17,r.label,12);dt(s,180,78,meaning,10);return s;
}



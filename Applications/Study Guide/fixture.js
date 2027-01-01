// Original synthetic fixture input. No production records, state, endpoints or host.
const fixtureQuestion = {id:'fixture-1',domain:'Fictional practice',family:'fixture-family',title:'Shape recognition',prompt:'Which shape has three sides?',kind:'MC',options:[{text:'Triangle',weight:1,reason:'A triangle has three sides.'},{text:'Square',weight:0,reason:'A square has four sides.'},{text:'Circle',weight:0,reason:'A circle has no straight sides.'}],depth:0,originalId:1,competency:'Shapes',topic:'Polygons',area:0};
const fixtureVariant={...fixtureQuestion,id:'fixture-2',depth:1,prompt:'Which polygon is made of three line segments?'};
const fixtureCase={id:'fixture-case',title:'Shape workshop',context:'Fictional exercise',steps:[fixtureQuestion]};
const fixtureBank=[fixtureQuestion,fixtureVariant];
const fixtureIds=new Map(fixtureBank.map(q=>[q.id,q]));
const fixtureMemory=new Map();
const PB={
 config:{CRPO:{target:[1,0,0,0,0,0,0],learningAreas:['Fictional practice']}},
 raw:{crpoProfile:{groups:{},contexts:[[]],sourceRegistry:{},minimumContextShare:[0,0,0,0,0,0,0],practiceComponentCoverageTarget:0},
 crpoCandidateMappings:[],crpoKnowledge:{dossiers:[],groups:[],source_registry:[],clinical_modules:[],community_observations:[]},
 book:{questions:[],sections:[]},learning:{},peopleData:{},sectionData:[],bookMappings:{},practiceRegistry:{variants:{},practice:{},audit:{}}},
 util:{hash:x=>String(x).split('').reduce((h,c)=>(Math.imul(h,31)+c.charCodeAt(0))>>>0,0).toString(16),normalize:x=>String(x??'').toLowerCase().trim(),read:id=>({studyRotation:{curriculum:{}},sharedClinicalLinks:{}}[id]),shuffle:a=>[...a],argmin:(a,key)=>{const v=Math.min(...a.map(key));return a.filter(x=>key(x)===v)}},
 storage:{load:(k,f)=>fixtureMemory.get(k)??f,save:(k,v)=>fixtureMemory.set(k,v)},
 repository:{practiceIdentity:q=>q.id,canonicalId:id=>id,occurrenceIndexes:{CRPO:fixtureIds},banks:{CRPO:fixtureBank},data:{CRPO:[fixtureCase]},areasFor:()=>['Fictional practice']},
 learning:{next:()=>fixtureQuestion}
};
function PB_MODULE(name,requires,provides){return PB;}
function sgCustomTabId(){return false;}
function fixtureSetup(){
 PB.exams.register('CRPO',{modes:['learn','case'],clinical:true});
 fixtureQuestion.objectiveId='fixture-objective';fixtureQuestion.objectiveStatus='provisional mapped objective';
 fixtureVariant.objectiveId=fixtureQuestion.objectiveId;fixtureVariant.objectiveStatus=fixtureQuestion.objectiveStatus;
}
function fixtureVerify(){
 fixtureSetup();
 const answer={committed:true,selected:[0]};
 const score=PB.scoring.scoreItem(fixtureQuestion,answer);
 const bad=PB.scoring.scoreItem(fixtureQuestion,{committed:true,selected:[1]});
 const dup=PB.scoring.scoreItem(fixtureQuestion,{committed:true,selected:[0,0,99]});
 const inspected=PB.reasoning.inspect(fixtureQuestion,answer);
 const validation=PB.clinicalValidation.inspect([fixtureCase]);
 PB.mastery.record('CRPO',fixtureQuestion,answer);
 PB.coverage.bump(PB.coverage.state('CRPO'),fixtureQuestion);
 PB.coverage.save();
 const alternate=PB.retry.alternate('CRPO',fixtureQuestion);
 let bound=false;PB.navigation.bind({go:()=>{bound=true;}});PB.navigation.invoke('go');
 if(score.raw!==1||score.max!==1||bad.raw!==0||dup.raw!==1||!inspected.full||validation.errors.length||!PB.mastery.get('CRPO',fixtureQuestion)||alternate?.id!==fixtureVariant.id||!bound||PB.forms.makeItems('CRPO','learn')[0]!==fixtureQuestion)throw Error('Synthetic assessment contract failed '+JSON.stringify({score,bad,dup,inspected,validation,mastery:PB.mastery.get('CRPO',fixtureQuestion),alternate,bound,form:PB.forms.makeItems('CRPO','learn')[0]===fixtureQuestion}));
 return 'PASS: synthetic scoring, clinical validation, reasoning, coverage, mastery, alternate selection and navigation';
}

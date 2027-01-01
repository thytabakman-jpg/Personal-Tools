// Integration fixture for the real data decoder, question repository and learning rotation.
// The only inputs are invented shape questions and isolated in-memory storage.
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
import assert from 'node:assert/strict';
const root=path.dirname(fileURLToPath(import.meta.url));
const contents=p=>readFileSync(path.join(root,p),'utf8');
const domain='Fixture geometry';
const questions=Array.from({length:20},(_,i)=>({id:900001+i,section:0,ordinal:i+1,stem:'Fixture '+(i+1)+': Which shape has three sides?',choices:['Triangle','Square','Circle','Hexagon'],key:0,sourceNote:'Original invented shape exercise.'}));
const first=questions[0],variant={kind:'variation',stem:'Which shape has four sides?',key:'B',reason:'Four sides form a quadrilateral.'};
const learning=Object.fromEntries(questions.map(q=>[q.id,{items:[{kind:'original',key:'A'},...(q===first?[variant]:[])],concepts:{A:'Triangle',B:'Square',C:'Circle',D:'Hexagon'}}]));
const mappings=Object.fromEntries(questions.map(q=>[q.id,{topic:'Shapes',competency:'Polygons'}]));
const config={CPCE:{domains:[domain],learningAreas:[domain],itemsPerArea:1,scoredPerArea:1},NCE:{domains:[domain],learningAreas:[domain],quotas:[1],unscored:0},CRPO:{learningAreas:[domain],target:[1,0,0,0,0,0,0]}};
const rotation={curriculum:{domains:[{domain,originalIds:questions.map(q=>q.id)}],approvedVariationIds:[],flagshipOpeningIds:['NCE-B'+first.id+'-O']},reserve:[]};
const inputs={sharedText:[],sharedKnowledge:{},blueprints:config,book:{questions,sections:[domain]},learning,feedbackRichAnswers:{},peopleData:{},sectionData:[],nceMap:Object.fromEntries(questions.map(q=>[q.id,{candidate:domain}])),nceAdditions:[],bookMappings:mappings,crpoCases:[],ncmhceCases:[],practiceRegistry:{variants:{[first.id]:[{ordinal:0,conceptKey:'fixture-shapes-variation',title:'Polygons',competency:'Polygons',status:'targeted author correction',practiceId:'fixture-variation'}]},practice:{'fixture-variation':{sourceIds:[first.id],sourceOccurrences:[]}},audit:{}},crpoProfile:{groups:{},contexts:[[]],sourceRegistry:{},minimumContextShare:[0,0,0,0,0,0,0],practiceComponentCoverageTarget:0},crpoCandidateMappings:[],crpoKnowledge:{dossiers:[],groups:[],source_registry:[],clinical_modules:[],community_observations:[]},crpoStandaloneBank:[],studyRotation:rotation,sharedClinicalLinks:{}};
const document={getElementById:id=>Object.hasOwn(inputs,id)?{textContent:JSON.stringify(inputs[id])}:null};
const ctx=vm.createContext({console,document,window:{},structuredClone,fixtureRotation:rotation,fixtureVariant:variant,fixtureFirst:first});
const modules=JSON.parse(contents('owned-source.json'));
function load(n){const p=modules.find(p=>p.includes('/'+n+'-')&&p.endsWith('.js'));if(!p)throw Error('Missing module '+n);vm.runInContext(contents(p),ctx,{filename:p});}
load('01');
vm.runInContext("fixtureRotation.curriculum.approvedVariationIds.push('NCE-B'+fixtureFirst.id+'-V-'+PB.util.hash(JSON.stringify([fixtureVariant.kind,fixtureVariant.stem,fixtureVariant.choices||null,fixtureVariant.key]))); PB.storage={load:(k,v)=>v,save:()=>{},getRaw:()=>null,parseRaw:(s,v)=>v,readRaw:(k,v)=>v};",ctx);
for(const n of ['02','03','05','06','07','09','14','15','16','17','18','19','21','22','23','24','25','26','27','28','29','30','32','33','34'])load(n);
const result=vm.runInContext(`(()=>{PB.exams.verify();const item=PB.learning.next('NCE',0),answer={selected:[0],committed:true};const score=PB.scoring.scoreItem(item,answer);PB.learning.commit('NCE',item,answer);const variant=PB.learning.alternate('NCE',item,[],'family');const archive=PB.archiveModel({index:()=>0,sessions:()=>({}),originalFirst:()=>true});return {id:item.id,score,variant:variant?.id,variantScore:variant?PB.scoring.scoreItem(variant,{selected:[1],committed:true}):null,archiveKey:archive.key(),nceForm:PB.exams.get('NCE').form().length,cpceForm:PB.exams.get('CPCE').form().length,mastery:PB.mastery.status('NCE',item)}})()`,ctx);
assert.equal(result.id,'NCE-B900001-O');assert.equal(result.score.raw,1);assert.equal(result.score.max,1);assert.match(result.variant,/^NCE-B900001-V-/);assert.equal(result.variantScore.raw,1);assert.equal(result.archiveKey,0);assert.equal(result.nceForm,1);assert.equal(result.cpceForm,1);assert.equal(result.mastery,'One assessment answered successfully');
console.log('PASS: real bootstrap, decoder, repository, exact synthetic cohort, original/variation, archive and scoring');

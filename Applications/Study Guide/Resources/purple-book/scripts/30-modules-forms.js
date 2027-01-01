(function(PB){
'use strict';
PB.forms=Object.freeze({makeItems:(e,m,choice)=>{const a=PB.exams.get(e);if(!PB.exams.modes(e).includes(m)||m==='archive')throw Error('Unsupported mode '+m+' for '+e);if(m==='learn')return [PB.learning.next(e)];const custom=a.sessionItems(m,choice);if(custom)return custom;if(m==='case'&&a.clinical)return PB.clinicalSelection.practice(e);if(m==='sim')return a.form();throw Error('Unsupported mode '+m+' for '+e);},basicItems:e=>PB.exams.get(e).form(),ncmForm:()=>PB.exams.get('NCMHCE').form(),allocateNCM:cs=>PB.exams.get('NCMHCE').allocateNCM(cs)});

})(PB_MODULE("modules/forms.js",["clinicalSelection", "exams", "learning"],["forms"]));
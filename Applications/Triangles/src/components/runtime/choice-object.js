/* Choice: authored terminal artwork. Uses the shared camera and scene state. */
function paintChoiceObject(state){
 const {t,cyc,lab,drawModalAlternatives}=state;

   // Same branch set; one committed option retains visible alternatives.
   drawModalAlternatives('Choice',reduced?1:cyc(t*.13));
   lab([0,.82],'One selected option');
   
}

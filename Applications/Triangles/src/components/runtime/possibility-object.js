/* Possibility: authored terminal artwork. Uses the shared camera and scene state. */
function paintPossibilityObject(state){
 const {lab,drawModalAlternatives}=state;

   // Unselected branch set: accessibility without commitment.
   drawModalAlternatives('Possibility');
   lab([0,.82],'Available alternatives');
   
}

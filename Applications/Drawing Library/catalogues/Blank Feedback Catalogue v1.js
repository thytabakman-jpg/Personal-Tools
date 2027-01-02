// Deterministic index of blank Feedback SVGs. Existing questions are excluded to preserve their artwork.
// Generated from the 1,100-question Purple Book bank (four options per question).
const LIBRARY_BLANK_FEEDBACK = (() => {
  const existingQuestionIds = new Set([12,15,25,70,72,78,87,108,112,115,116,139,140,165,169,182,191,193,209,213,223,289,290,291,305,306,312,313,319,328,341,348,355,361,369,385,394,396,398,408,423,425,434,435,448,450,451,455,480,481,483,485,498,499,500,557,567,572,580,585,588,593,610,619,621,631,634,660,666,667,676,679,687,692,696,707,721,811,813,816,825,826,827,828,832,835,838,845,857,862,863,866,886,887,901,920,935,961,978,985,1026,1027,1029,1034,1036,1037,1039,1043,1046,1049,1051,1054,1055,1077,1078,1085,1094,1095,1097,1100]);
  const records = [];
  for (let id = 1; id <= 1100; id++) {
    if (existingQuestionIds.has(id)) continue;
    for (const [optionIndex, option] of ['A','B','C','D'].entries()) {
      const file = `Purple Book ${id} - Option ${option} - Feedback.svg`;
      records.push({file, source:'By Question', title:`Purple Book ${id} - Option ${option}`, words:'', svg:null, questions:[], sourceUrl:'Feedback/'+encodeURIComponent(file), bookQuestion:id, optionIndex, artworkStatus:'blank', placeholder:true});
    }
  }
  return records;
})();

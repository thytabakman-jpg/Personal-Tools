(function(PB){

'use strict';
PB.scoring = (() => {
    function isMulti(q) { return q.kind === 'IG' || q.multi === true; }
    function scoreItem(q, a) {
        // Maximum available credit: sum of positive weights for multiple selections,
        // or the largest positive weight for a single selection.
        const positiveWeights = q.options.filter(o => o.weight > 0).map(o => o.weight);
        const max = isMulti(q)
            ? positiveWeights.reduce((sum, weight) => sum + weight, 0)
            : Math.max(0, ...positiveWeights);

        // A committed response is an ordered set of valid option indices.
        const committedIndices = a?.committed && Array.isArray(a.selected) ? a.selected : [];
        const distinctValidIndices = [...new Set(committedIndices)]
            .filter(i => Number.isInteger(i) && i >= 0 && i < q.options.length);
        const scoredIndices = isMulti(q) ? distinctValidIndices : distinctValidIndices.slice(0, 1);
        const raw = scoredIndices.reduce((sum, i) => sum + q.options[i].weight, 0);
        return { raw, max };
    }
    function total(st, kind) {
        return st.items.reduce((r, q, i) => {
            if (kind && q.kind !== kind)
                return r;
            if (!PB.exams.get(st.e).includeScore(st,q))
                return r;
            const x = PB.exams.get(st.e).score(q,st.answers[i],scoreItem);
            r.raw += x.raw;
            r.max += x.max;
            return r;
        }, { raw: 0, max: 0 });
    }
    ;
    function scoreText(x) {
        const percentage = x.max ? Math.round(x.raw / x.max * 100) : 0;
        return `${x.raw} / ${x.max} (${percentage}%)`;
    }
    ;
    return Object.freeze({ isMulti, scoreItem, total, scoreText });
})();


})(PB_MODULE("modules/scoring.js",["exams"],["scoring"]));
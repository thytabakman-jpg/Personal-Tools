/*
 * AI architecture map: model/detail-topology.js
 * Purpose: Graph-to-detail object identity and path adapter.
 * Entry points: detailAnchors, detailRegistry, detailInSpace, objectPath and name.
 * Dependencies: Graph data and tdObjectIndex registry are loaded before this adapter; runtime navigation consumes its paths.
 * Invariant: Preserve one anchor per path, parent ancestry order and unknown-identity behaviour.
 * Loaded into the Triangle bundle in manifest order; do not move declarations across modules.
 */
/* ===== model/detail-topology.js ===== */
// Browser graph/detail projection. Loaded after graph, registry and visual definitions.
// Detail-object topology is derived from the same graph anchors.

// Every authored space and child may anchor a detail object.
const detailAnchors = new Set([
    ...Object.keys(data),
    ...Object.values(data).flatMap(space => space.nodes)
]);
const detailRegistry = tdObjectIndex(triangleVisualDefinitions.detailObjects, detailAnchors);
// Stable semantic-edge lookup; separate from navigation and Canvas rendering.
const relationshipRegistry = tdRelationshipIndex(data);

// Detail lookup and immediate graph-space membership.
const detailRecord = k => detailRegistry.byId.get(k) || null;

function detailInSpace(k, space) {
    const anchor = detailRegistry.lineage(k)[0];
    return !!anchor && (anchor === space || parent[anchor] === space);
}

// Complete object path = graph path to its anchor, followed by descendants.
// The anchor occurs once. Unknown identities have no path.
function objectPath(k) {
    const lineage = detailRegistry.lineage(k);
    return lineage.length
        ? [...pathTo(lineage[0]), ...lineage.slice(1)]
        : [];
}

// Display-name resolution favours a detail record, then a graph space.
const name = k => detailRecord(k)?.name || data[k]?.name || k;

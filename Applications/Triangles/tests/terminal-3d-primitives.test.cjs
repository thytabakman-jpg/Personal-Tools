// Experimental helper tests only. These assertions do not exercise the production
// reviewedTerminalGlyph() painter, host camera integration, Gallery transport,
// or the published Triangles application. See
// ../Documentation/Terminal Object Audit.md for the production boundary.
const test = require('node:test');
const assert = require('node:assert/strict');
const g = require('../staged/components/runtime/terminal-3d-primitives.js');

test('origin projects to origin', () => {
  assert.deepEqual(g.project([0, 0, 0], {}, { origin: [12, 34] }), {
    x: 12, y: 34, z: 0, f: 1
  });
});

test('depth changes perspective', () => {
  const near = g.project([1, 0, -1]);
  const far = g.project([1, 0, 1]);
  assert.ok(near.x > far.x);
});

test('yaw reveals z dimension', () => {
  const front = g.project([0, 0, 1], { yaw: 0 });
  const turned = g.project([0, 0, 1], { yaw: Math.PI / 2 });
  assert.ok(Math.abs(front.x) < 1e-10);
  assert.ok(turned.x > 0);
});

test('pitch reveals y from depth', () => {
  assert.ok(g.project([0, 0, 1], { pitch: Math.PI / 2 }).y < 0);
});

test('rejects invalid coordinates', () => {
  assert.throws(() => g.project([0, NaN, 1]), /finite xyz/);
});

test('near plane clips instead of dividing by zero', () => {
  assert.equal(g.project([1, 0, -4.8]), null);
});

test('face projection and painter ordering', () => {
  const far = g.face([[0, 0, 1], [1, 0, 1], [0, 1, 1]]);
  const near = g.face([[0, 0, -1], [1, 0, -1], [0, 1, -1]]);
  assert.deepEqual(g.sortFaces([near, far]), [far, near]);
});

test('source vertices remain unchanged', () => {
  const vertices = [[0, 0, 0], [1, 0, 0], [0, 1, 0]];
  g.face(vertices, { yaw: .4 });
  assert.deepEqual(vertices, [[0, 0, 0], [1, 0, 0], [0, 1, 0]]);
});

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const source = fs.readFileSync(path.join(__dirname, '../staged/components/model/object-registry.js'), 'utf8');
const index = vm.runInNewContext(source + '\\n tdRelationshipIndex');

test('relationship identity is stable, typed and non-navigable', () => {
  const spaces = { Thoughts: { relationships: [
    { label: 'A/B', a: 'Is', b: 'Want', explanation: 'example' }
  ] } };
  const first = index(spaces), second = index(spaces);
  const edge = [...first.byId.values()][0];
  assert.equal(edge.id, [...second.byId.keys()][0]);
  assert.equal(edge.type, 'relationship');
  assert.equal(edge.parent, 'Thoughts');
  assert.equal(edge.navigable, false);
  assert.equal(edge.label, 'A/B');
  assert.equal(first.bySpace.get('Thoughts')[0], edge);
});

test('duplicate authored relationships are rejected', () => {
  const edge = { label: 'same', a: 'A', b: 'B' };
  assert.throws(() => index({ root: { relationships: [edge, edge] } }), /duplicate_triangle_relationship/);
});

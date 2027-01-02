'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { test } = require('node:test');

test('Gallery remounts when canonical component source changes, not for camera frames', () => {
  const mounts = [];
  const root = {
    TriangleComponentTransport: {
      mount({ componentId, sourceUrl, sourceRevision }) {
        const instance = { componentId, sourceUrl, sourceRevision, disposed: false, states: [], times: [] };
        mounts.push(instance);
        return {
          getError: () => null, isReady: () => true,
          setState: state => instance.states.push(state),
          seek: time => instance.times.push(time),
          dispose: () => { instance.disposed = true; }
        };
      }
    }
  };
  class HTMLElement { querySelector(){ return {style:{}}; } }
  vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../src/component-gallery-adapter.js'), 'utf8'), { window: root, HTMLElement });
  const host = new HTMLElement();
  const record = { kind: 'glyph', key: 'Choice', canvas: host, yaw: 0 };
  const source = (revision, url = '/component.html') => ({ sourceUrl: url, sourceRevision: revision });
  root.NativeTriangleGallery.render(record, 0, source('a'));
  root.NativeTriangleGallery.render(record, 1, source('a'));
  assert.equal(mounts.length, 1);
  assert.deepEqual(mounts[0].times, [0, 1]);
  root.NativeTriangleGallery.render(record, 2, source('b'));
  assert.equal(mounts.length, 2);
  assert.equal(mounts[0].disposed, true);
  root.NativeTriangleGallery.render(record, 3, source('b', '/new-component.html'));
  assert.equal(mounts.length, 3);
  assert.equal(mounts[1].disposed, true);
  root.NativeTriangleGallery.dispose(host);
  assert.equal(mounts[2].disposed, true);
});

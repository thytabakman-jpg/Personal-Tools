// Production geometry contract tests, not the isolated experimental 3D helper.
// Extract only the production projection functions from the manifest-owned source.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, '../src/components/runtime/geometry.js'), 'utf8');
function extract(start, end) {
  const a = source.indexOf(start), b = source.indexOf(end, a + start.length);
  assert.ok(a >= 0 && b > a, 'production function boundaries exist: ' + start);
  return source.slice(a, b);
}
// Evaluate the production rotation implementation, not a simplified test double.
// A private duplicate could conceal a regression in the shared motion engine.
const motionSource = fs.readFileSync(path.join(__dirname, '../src/components/runtime/state.js'), 'utf8');
const motionStart = motionSource.indexOf('function motionRotateVector(');
const motionEnd = motionSource.indexOf('// Arc-length sampler', motionStart);
assert.ok(motionStart >= 0 && motionEnd > motionStart, 'production rotation boundaries exist');
const motionContext = {};
vm.createContext(motionContext);
vm.runInContext(motionSource.slice(motionStart, motionEnd), motionContext);
const rotation = motionContext.motionRotateVector;
const context = {
  motionRotateVector: rotation, parentTumbleAngle: 0, parentSpinAngle: 0,
  sceneScale: () => 120, stageCentreY: () => 250, W: 800,
};
vm.createContext(context);
vm.runInContext(
  extract('function cameraVector(', 'function labelBands()') +
  extract('function project(v, camera)', 'function coords('), context
);
const camera = {yaw: 0, pitch: 0, zoom: 1};
const local = (v, c=camera) => context.projectCameraVector(v, c, {x:400,y:250}, 120);
const scene = (v, c=camera) => context.project(v, c);
function close(a, b) { assert.ok(Math.abs(a-b)<1e-9, a+' differs from '+b); }
test('production scene and terminal projectors have identical coordinates', () => {
  for (const c of [camera, {yaw:.7,pitch:-.4,zoom:1}, {yaw:-1.1,pitch:.6,zoom:1}]) {
    for (const v of [[0,0,0],[.8,.4,-.6],[-.2,.7,.5]]) {
      const a=local(v,c), b=scene(v,c);
      for (const k of ['x','y','z','f']) close(a[k],b[k]);
    }
  }
});
test('caller anchor and radius control glyph scale without double zoom', () => {
  const v=[.6,.2,.3], c={yaw:.3,pitch:.2,zoom:3,panX:55,panY:-21};
  const a=context.projectCameraVector(v,c,{x:10,y:20},40);
  const b=context.projectCameraVector(v,c,{x:70,y:90},80);
  close(b.x-70,2*(a.x-10)); close(b.y-90,2*(a.y-20));
  close(b.f,a.f);
  const global=scene(v,c);
  close(global.x,400+55+(a.x-10)*9);
  close(global.y,250-21+(a.y-20)*9);
});
test('yaw reveals depth and pitch preserves finite projection', () => {
  const v=[0,0,1];
  close(local(v).x,400);
  assert.notEqual(local(v,{yaw:Math.PI/2,pitch:0}).x,400);
  for(const angle of [-1,-.5,0,.5,1]) {
    const q=local(v,{yaw:angle,pitch:angle});
    assert.ok(Object.values(q).every(Number.isFinite));
  }
});
test('rotation preserves world-space distance before perspective', () => {
  const v=[.2,-.4,.9], norm=x=>Math.hypot(...x);
  for(const c of [{yaw:0,pitch:0},{yaw:.8,pitch:-.5},{yaw:-1.2,pitch:.4}]) {
    close(norm(context.cameraVector(v,c)),norm(v));
  }
});

test('shared production rotation preserves norm for all principal axes', () => {
  const v=[.27,-.64,.91], norm=Math.hypot(...v);
  for(const axis of [[1,0,0],[0,1,0],[0,0,1]]) {
    for(const angle of [-2.4,-.8,0,.6,2.1]) {
      const rotated=rotation(v,axis,angle);
      close(Math.hypot(...rotated),norm);
      for(const value of rotated) assert.ok(Number.isFinite(value));
    }
  }
});
test('camera parent spin and tumble use the shared rotation implementation', () => {
  const v=[.2,.6,-.4], camera={yaw:.4,pitch:-.3};
  context.parentTumbleAngle=.7;
  context.parentSpinAngle=-.9;
  const actual=context.cameraVector(v,camera);
  let expected=rotation(v,[1,0,0],.7);
  expected=rotation(expected,[0,1,0],.9);
  expected=rotation(expected,[0,1,0],-.4);
  expected=rotation(expected,[1,0,0],-.3);
  actual.forEach((n,i)=>close(n,expected[i]));
  context.parentTumbleAngle=0;
  context.parentSpinAngle=0;
});

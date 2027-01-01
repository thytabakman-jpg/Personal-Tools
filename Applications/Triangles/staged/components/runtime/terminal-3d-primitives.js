/* EXPERIMENTAL / NON-PRODUCTION: additive, pure terminal-object 3D geometry helpers.
 * No Canvas, DOM, global camera, frame clock or Gallery ownership.
 * Not included in the production manifest. Its rotate/project implementations duplicate
 * native cameraVector/project in staged/components/runtime/geometry.js; do not wire
 * this module into production without consolidating with that authoritative projector.
 * See Applications/Triangles/Documentation/Terminal Object Audit.md for the pilot disposition.
 * API contract: rotate/project/path/face/sortFaces are isolated experiment utilities;
 * callers must not assume equivalence with host camera roll, parent tumble, pan or
 * viewport scaling. This module is intentionally NOT the canonical runtime API.
 * Function contracts:
 *   vector/camera validate finite inputs and positive zoom.
 *   rotate applies local yaw and pitch only, not native parent tumble/spin.
 *   project uses caller-supplied focal, scale and origin; returns null behind
 *   the near plane. path returns per-point projections (possibly null).
 *   face returns null if any vertex is clipped; sortFaces orders far to near.
 * These are testable experimental semantics, not evidence of production parity.
 * Pedagogical scope: face winding, depth sorting and perspective here are
 * geometry experiments, not authored definitions of Possibility, Choice,
 * Necessity or any other terminal. The production renderer owns that meaning.
 * A successful isolated projection test does not prove native camera,
 * Gallery, reduced-motion or OBS parity.
 * Migration decision: keep the isolated experiment intact until callers and
 * tests are audited; never register it as a second native projector.
 * Production camera work belongs to native geometry.js. No production consumer
 * is established by this experiment or its tests; audit actual imports before
 * promoting, replacing or deleting these helpers.
 */
(function(root,factory){
  const api=factory();
  if(typeof module==='object'&&module.exports)module.exports=api;
  else root.TriangleTerminal3D=api;
})(typeof globalThis==='object'?globalThis:this,function(){
  'use strict';
  const finite=(v)=>typeof v==='number'&&Number.isFinite(v);
  function vector(v){if(!Array.isArray(v)||v.length!==3||!v.every(finite))throw Error('terminal3d: expected finite xyz');return v;}
  function camera(c={}){
    const yaw=c.yaw??0,pitch=c.pitch??0,zoom=c.zoom??1;
    if(![yaw,pitch,zoom].every(finite)||zoom<=0)throw Error('terminal3d: invalid camera');
    return {yaw,pitch,zoom};
  }
  function rotate(v,c={}){
    const [x,y,z]=vector(v),a=camera(c),cy=Math.cos(a.yaw),sy=Math.sin(a.yaw),cp=Math.cos(a.pitch),sp=Math.sin(a.pitch);
    const xx=x*cy+z*sy,zz=-x*sy+z*cy;
    return [xx, y*cp-zz*sp, y*sp+zz*cp];
  }
  // Matches the native renderer's perspective denominator and zoom convention.
  function project(v,c={},opts={}){
    const a=camera(c),q=rotate(v,a),focal=opts.focal??4.8,scale=opts.scale??1,origin=opts.origin??[0,0];
    if(!finite(focal)||focal<=0||!finite(scale)||scale<=0||!Array.isArray(origin)||origin.length!==2||!origin.every(finite))throw Error('terminal3d: invalid projection');
    const denom=focal+q[2];
    if(denom<=0.001)return null; // Behind near plane; never emit infinite coordinates.
    const f=focal/denom;
    return {x:origin[0]+q[0]*scale*a.zoom*f,y:origin[1]+q[1]*scale*a.zoom*f,z:q[2],f};
  }
  function path(points,c={},opts={}){
    if(!Array.isArray(points)||points.length<2)throw Error('terminal3d: path requires two points');
    return points.map(v=>project(v,c,opts));
  }
  function face(vertices,c={},opts={}){
    if(!Array.isArray(vertices)||vertices.length<3)throw Error('terminal3d: face requires three vertices');
    const projected=vertices.map(v=>project(v,c,opts));
    if(projected.some(v=>v===null))return null;
    const a=projected[0],b=projected[1],d=projected[2];
    const winding=(b.x-a.x)*(d.y-a.y)-(b.y-a.y)*(d.x-a.x);
    return {points:projected,depth:projected.reduce((s,p)=>s+p.z,0)/projected.length,winding};
  }
  // Native camera uses increasing depth as farther away. Painter order: far to near.
  function sortFaces(faces){return [...faces].filter(Boolean).sort((a,b)=>b.depth-a.depth);}
  return Object.freeze({rotate,project,path,face,sortFaces});
});

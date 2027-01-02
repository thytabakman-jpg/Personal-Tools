/* Drawing Library consumer adapter. The UI owns its existing review IDs,
 * notes, filters, camera controls and timeline. Native renderers own painting.
 * No dependency on Study Guide HTML or private repository credentials.
 * Canonical geometry: src/components/runtime/geometry.js (cameraVector, project); src/components/runtime/object-rendering.js (reviewedTerminalGlyph).
 * Navigation: Applications/Triangles/README.md and Documentation/Terminal Object Audit.md.
 * This adapter forwards camera and timeline state; it is not a second glyph renderer.
 * API: nativeId maps identities; mount owns transport; render reuses by host;
 * dispose releases the host. UI controls and native painter geometry live elsewhere.
 */
(function(root){
  'use strict';
  // Host identity is the lifecycle key: one isolated transport per DOM viewport.
  const views=new WeakMap();

  // === Identity mapping ===
  // Contract: never transmit an incomplete or ambiguous identity to the iframe.
  // A malformed Gallery record is a data error, not a request for a default scene.
  function identityPart(value, field) {
    if (typeof value !== 'string' || !value.trim() || value !== value.trim() ||
        value.includes(':')) {
      throw TypeError('Invalid Gallery identity field: ' + field);
    }
    return value;
  }
  function nativeId(r){
    if (!r || typeof r.kind !== 'string') throw TypeError('Gallery record kind is required');
    switch(r.kind){
      case 'triangle': return 'space:' + identityPart(r.key, 'key');
      case 'gyro': return 'space:Is';
      case 'tetra': return 'group:Ought:Four';
      case 'pad': return 'space:Feelings';
      case 'axis': return 'axis:Feelings:' + identityPart(r.key, 'key');
      case 'glyph': return 'glyph:' + identityPart(r.key, 'key');
      case 'relation':
        if (!r.edge || typeof r.edge !== 'object') throw TypeError('Gallery relation requires an edge');
        return 'edge:' + identityPart(r.space, 'space') + ':' +
          identityPart(r.edge.a, 'edge.a') + ':' + identityPart(r.edge.b, 'edge.b');
      default: throw Error('No canonical viewer identity: ' + r.kind);
    }
  }
  // === Mount and state forwarding (component-transport.js) ===
  // Each host gets one transport instance; revision and identity changes remount it.
  function mount(host,record,options){
    const id=nativeId(record);
    const controller=root.TriangleComponentTransport.mount({element:host,componentId:id,
      sourceUrl:options.sourceUrl,sourceRevision:options.sourceRevision,mode:'isolated'});
    const frame=host.querySelector('iframe');
    if (!frame) throw Error('Native component transport did not mount a frame: '+id);
    frame.loading='eager';
    frame.style.pointerEvents='none';
    frame.tabIndex=-1;
    let lastState='',lastTime=null;
    function render(r,t){
      const error=controller.getError();
      if(error)throw Error(error);
      if(!controller.isReady())return;
      const finite=(value,fallback)=>Number.isFinite(value)?value:fallback;
      const state={yaw:finite(r.yaw,0),pitch:finite(r.pitch,0),roll:finite(r.roll,0),zoom:finite(r.zoom,1),panX:finite(r.panX,0),panY:finite(r.panY,0)};
      const key=JSON.stringify(state);
      if(key!==lastState){controller.setState(state);lastState=key;}
      // Use the existing gallery's shared timeline, including global speed,
      // per-object playback rate, pause, restart and exact frame stepping.
      if(t!==lastTime){controller.seek(t);lastTime=t;}
    }
    return {id,sourceUrl:options.sourceUrl,sourceRevision:options.sourceRevision,controller,render,dispose(){controller.dispose();}};
  }
  // === Render lifecycle and disposal ===
  // Remount only when identity or qualified source changes; otherwise forward state.
  // The WeakMap prevents one inspector from stealing another card's controller.
  function render(record,time,options){
    const host=record.canvas,id=nativeId(record);
    if (!(host instanceof HTMLElement)) throw TypeError('Gallery record requires a viewport element');
    let view=views.get(host);
    if(view&&(view.id!==id||view.sourceUrl!==options.sourceUrl||view.sourceRevision!==options.sourceRevision)){
      view.dispose();views.delete(host);view=null;
    }
    if(!view){view=mount(host,record,options);views.set(host,view);}
    view.render(record,time);
  }
  function dispose(host){
    const view=views.get(host);
    if(!view)return;
    view.dispose();
    views.delete(host);
  }
  root.NativeTriangleGallery=Object.freeze({nativeId,mount,render,dispose});
})(window);

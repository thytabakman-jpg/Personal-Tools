/* Native Triangle component bridge.
 * Inject into the canonical Triangle lexical bundle before bundle-suffix.js.
 * Each sandboxed document owns its own Canvas, navigation and animation state.
 * This is not a replacement painter; the canonical renderer draws every frame.
 */
(function installNativeTriangleComponentBridge() {
  const params = new URLSearchParams(location.search);
  const componentId = params.get('componentId');
  const revision = params.get('revision');
  const token = params.get('token');
  if (!componentId || !token || !/^[a-f0-9]{40,64}$/i.test(revision || '')) return;
  const PROTOCOL = 'triangle-component-v1';
  const embeddedRevision = document.querySelector('meta[name="triangle-component-source"]')?.content;
  if (embeddedRevision !== revision) {
    window.parent.postMessage({protocol: PROTOCOL, token, type: 'error',
      message: 'Renderer source revision mismatch'}, '*');
    return;
  }
  const parts = componentId.split(':');
  const isolatedMode = params.get('mode') === 'isolated';
  let isolated = null;
  let isolatedRecord = null;
  let disposed = false;
  let pendingSeek = null;
  function applyIdentity() {
    const kind = parts[0], space = parts[1], name = parts.slice(2).join(':');
    if (kind === 'space' && data[space]) {
      path = pathTo(space); selected = null; selectedRelation = null;
    } else if (kind === 'node' && data[space] && data[space].nodes.includes(name)) {
      path = pathTo(space); selected = name; selectedRelation = null;
    } else if (kind === 'group' && space === 'Ought' && isNativeOughtGroup(name)) {
      path = pathTo(space); selected = name; selectedRelation = null;
    } else if (kind === 'detail' && data[space] && detailInSpace(name, space) && isNativeOughtDetail(detailRecord(name))) {
      path = pathTo(space); selected = name; selectedRelation = null;
    } else if (kind === 'edge' && data[space]) {
      path = pathTo(space);
      selected = null;
      const a = parts[2], b = parts[3];
      const record = (data[space].relationships || []).find(edge =>
        (edge.a === a && edge.b === b) || (edge.from === a && edge.to === b));
      if (!record) throw new Error('Unknown native relationship: ' + componentId);
      selectedRelation = record.label || null;
      isolatedRecord = record;
    } else if (isolatedMode && kind === 'axis' && space === 'Feelings' && data.Feelings.nodes.includes(name)) {
      path = pathTo(space); selected = name; selectedRelation = null;
    } else if (isolatedMode && kind === 'glyph' && Object.hasOwn(TERMINAL_MOTION_SCALE,space)) {
      path = pathTo(parent[space]); selected = space; selectedRelation = null;
    } else {
      throw new Error('Unsupported native component identity: ' + componentId);
    }
    transition = null;
    leafTransition = null;
    if(space === 'Ought' && (isNativeOughtGroup(selected) || isNativeOughtDetail(detailRecord(selected)))) {
      oughtNativeView = selected; oughtNativeMotion = null;
    }
    yaw = 0; pitch = .91; zoom = 1; panX = 0; panY = 0;
    if (space === 'Feelings') feelingsMode = 'pad';
    spin = false;
    affectDemoPaused = true;
    update();
    if(isolatedMode)isolated=installTriangleIsolatedView({kind,space,name:kind==='glyph'?space:name,record:isolatedRecord});
  }
  function receive(event) {
    if (disposed || event.source !== window.parent) return;
    const message = event.data;
    if (!message || message.protocol !== PROTOCOL || message.token !== token) return;
    const payload = message.payload || {};
    try {
      switch (message.method) {
        case 'setState':
          if(isolated){isolated.setState(payload);break;}
          if (typeof payload.yaw === 'number' && Number.isFinite(payload.yaw)) yaw = payload.yaw;
          if (typeof payload.pitch === 'number' && Number.isFinite(payload.pitch)) pitch = clamp(payload.pitch, -.99, .99);
          if (typeof payload.zoom === 'number' && Number.isFinite(payload.zoom)) zoom = clamp(payload.zoom, .25, 4);
          if (typeof payload.panX === 'number' && Number.isFinite(payload.panX)) panX = clamp(payload.panX, -W, W);
          if (typeof payload.panY === 'number' && Number.isFinite(payload.panY)) panY = clamp(payload.panY, -H, H);
          if (typeof payload.feelingsMode === 'string' && current() === 'Feelings' &&
              ['pad', 'triangle'].includes(payload.feelingsMode)) feelingsMode = payload.feelingsMode;
          break;
        case 'play': spin = true; affectDemoPaused = false; break;
        case 'pause': spin = false; affectDemoPaused = true; break;
        case 'seek':
          if (Number.isFinite(payload.time) && payload.time >= 0) pendingSeek = payload.time;
          break;
        case 'step':
          if(isolated&&Number.isInteger(payload.frames)&&Math.abs(payload.frames)<=300)isolated.step(payload.frames);
          break;
        case 'resize':
          if (typeof resize === 'function') resize();
          break;
        default: return;
      }
      if (pendingSeek !== null) {
        if(isolated)isolated.seek(pendingSeek);
        else {padPhase = pendingSeek * AFFECT_DEMO_SPEED;isGyroPhase = pendingSeek * SEMANTIC_PHASE_RATE;}
        pendingSeek = null;
      }
    } catch (error) {
      window.parent.postMessage({protocol: PROTOCOL, token, type: 'error',
        message: String(error && error.message || error)}, '*');
    }
  }
  try { applyIdentity(); }
  catch (error) {
    window.parent.postMessage({protocol: PROTOCOL, token, type: 'error',
      message: String(error && error.message || error)}, '*');
    return;
  }
  addEventListener('message', receive);
  addEventListener('pagehide', () => {
    disposed = true;
    removeEventListener('message', receive);
  }, {once: true});
  window.parent.postMessage({protocol: PROTOCOL, token, type: 'ready', revision}, '*');
})();

/* Triangle component viewer transport, independent of the production stage.
 * The renderer page uses the canonical standalone Triangles runtime in
 * Applications/Triangles/src/components/, assembled by src/manifest.json.
 * ICC-System owns separate private Study Guide compatibility inputs.
 * This adapter never draws substitute geometry and never embeds Study Guide.
 * Contract version 1. A renderer page must explicitly implement this protocol.
 */
(function (root) {
  'use strict';
  const PROTOCOL = 'triangle-component-v1';
  const METHODS = new Set(['setState', 'play', 'pause', 'seek', 'resize', 'step']);
  let serial = 0;

  // === Inputs and validation ===
  function mount({ element, componentId, sourceUrl, sourceRevision, initialState = {}, mode = 'object' }) {
    if (!(element instanceof HTMLElement)) throw new TypeError('mount.element must be an HTMLElement');
    if (typeof componentId !== 'string' || !componentId.trim()) throw new TypeError('componentId is required');
    if (typeof sourceRevision !== 'string' || !/^[a-f0-9]{40,64}$/i.test(sourceRevision)) {
      throw new TypeError('A pinned source revision is required');
    }
    const url = new URL(sourceUrl, root.location.href);
    if (url.protocol !== 'https:' && !(url.protocol === 'http:' && url.hostname === 'localhost')) {
      throw new TypeError('Only HTTPS or local development renderer URLs are allowed');
    }
    // === Frame creation and instance state ===
    const token = 'triangle-view-' + (++serial);
    url.searchParams.set('componentId', componentId);
    url.searchParams.set('revision', sourceRevision);
    url.searchParams.set('mode', mode);
    const frame = root.document.createElement('iframe');
    frame.title = 'Triangle component: ' + componentId;
    frame.loading = 'lazy';
    frame.referrerPolicy = 'no-referrer';
    frame.setAttribute('sandbox', 'allow-scripts');
    frame.style.cssText = 'display:block;width:100%;height:100%;border:0';
    let ready = false;
    let disposed = false;
    const pending = [];
    let lastError = null;
    // === Protocol handshake and commands (component-native-bridge.js) ===
    function fail(message) {
      if (lastError) return;
      lastError = message;
      ready = false;
      pending.length = 0;
      frame.dataset.componentError = message;
      frame.dispatchEvent(new CustomEvent('triangle-component-error', {detail: {componentId, message}}));
    }
    const onMessage = event => {
      if (disposed || event.source !== frame.contentWindow || event.origin !== 'null') return;
      const data = event.data;
      if (!data || data.protocol !== PROTOCOL || data.token !== token) return;
      if (data.type === 'error') {
        fail(data.message || 'Native component renderer failed');
        return;
      }
      if (data.type === 'ready' && data.revision !== sourceRevision) {
        fail('Renderer source revision mismatch');
        return;
      }
      if (data.type === 'ready' && data.revision === sourceRevision && !ready && !lastError) {
        ready = true;
        send('setState', initialState);
        while (pending.length) {
          const [method, payload] = pending.shift();
          send(method, payload);
        }
      }
    };
    function send(method, payload = {}) {
      if (disposed || lastError) return;
      if (!METHODS.has(method)) throw new TypeError('Unsupported renderer method: ' + method);
      if (!ready) { pending.push([method, payload]); return; }
      frame.contentWindow.postMessage({protocol: PROTOCOL, token, method, payload}, '*');
    }
    root.addEventListener('message', onMessage);
    url.searchParams.set('token', token);
    frame.src = url.href;
    element.appendChild(frame);
    // === Public controller and disposal ===
    return Object.freeze({
      setState: state => send('setState', state),
      play: () => send('play'),
      pause: () => send('pause'),
      seek: time => send('seek', {time}),
      step: frames => send('step', {frames}),
      isReady: () => ready && !disposed,
      resize: dimensions => send('resize', dimensions),
      getRevision: () => sourceRevision,
      getError: () => lastError,
      dispose: () => {
        if (disposed) return;
        disposed = true;
        pending.length = 0;
        root.removeEventListener('message', onMessage);
        frame.remove();
      }
    });
  }
  root.TriangleComponentTransport = Object.freeze({protocol: PROTOCOL, mount});
})(window);

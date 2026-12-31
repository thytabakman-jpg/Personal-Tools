// Drawing Library integration: the renderer is generated from the public Study Guide release.
// The legacy inventory remains available; the animated gallery is the primary 3D view.
(function () {
  // === Existing library integration ===
  const host = document.getElementById('g');
  const legacy = window.renderTriangle3DObjects;
  if (!host || typeof legacy !== 'function') return;

  const categories = {
    '3d-terminal': 'Terminal Objects',
    '3d-lines': 'Lines & Artwork',
    '3d-ends': 'Ends',
    '3d-transitions': 'Transitions',
    '3d-layers': 'Shapes & Layers',
    '3d-labels': 'Labels & Colours'
  };

  // === Embedded gallery controls ===
  const panel = document.createElement('section');
  panel.style.cssText = 'grid-column:1/-1;min-width:0;display:none';

  const toolbar = document.createElement('div');
  toolbar.style.cssText = 'display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:8px';

  const link = document.createElement('a');
  link.textContent = 'Open animated gallery full screen';
  link.target = '_blank';
  link.rel = 'noopener';

  const toggle = document.createElement('button');
  toggle.className = 'btn';
  toggle.type = 'button';
  toggle.textContent = 'Show previous graph inventory';

  toolbar.append(link, toggle);
  panel.append(toolbar);
  host.prepend(panel);

  // === Gallery state ===
  let iframe = null;
  let active = '';
  let query = '';
  let status = '';
  let previous = false;

  // === Gallery synchronisation ===
  function sync() {
    const category = categories[active];
    if (!category) return;

    const url = 'Triangle%20Gallery.html?' +
      new URLSearchParams({category, q: query, v: 'rotation-1'}).toString();
    link.href = url;

    if (!iframe) {
      iframe = document.createElement('iframe');
      iframe.title = 'Interactive Triangle object gallery';
      iframe.allowFullscreen = true;
      iframe.style.cssText =
        'display:block;width:100%;height:84vh;min-height:0;border:0;border-radius:8px;background:#081322';
      if (window.matchMedia('(max-width:700px)').matches) iframe.style.height = '78dvh';
      iframe.src = url;
      iframe.addEventListener('load', () => {
        if (window.matchMedia('(max-width:700px)').matches) {
          try { iframe.contentDocument?.documentElement.classList.add('embedded-gallery'); } catch (e) {}
        }
        sync();
      });
      panel.append(iframe);
    }

    try {
      iframe.contentWindow.gallerySetFilter?.(category, query, status);
    } catch (e) {}
  }

  // === Legacy inventory toggle ===
  toggle.onclick = () => {
    previous = !previous;
    toggle.textContent = previous
      ? 'Hide previous graph inventory'
      : 'Show previous graph inventory';
    legacy(previous ? active : '', query);
  };

  // === Public Drawing Library rendering hook ===
  window.renderTriangle3DObjects = function (tab, term) {
    active = tab;
    query = term || '';
    status = document.getElementById('st')?.value || '';

    if (!categories[tab]) {
      panel.style.display = 'none';
      if (iframe) {
        iframe.remove();
        iframe = null;
      }
      return legacy('', query);
    }

    panel.style.display = 'block';
    sync();

    queueMicrotask(() => {
      if (active !== tab) return;
      document.getElementById('viewHelp').textContent =
        categories[tab] + ' · Source-derived animated objects. Use gallery controls to review individual objects.';
      document.getElementById('pt').textContent = 'Review status inside gallery';
      document.getElementById('pf').style.width = '0%';
    });

    legacy(previous ? tab : '', query);
    return 1; // One gallery container; its own count reports matching objects.
  };

  // The existing app may have rendered before this extension loaded.
  if (typeof render === 'function') render();
})();

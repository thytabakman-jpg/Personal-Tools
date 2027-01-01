// === Combined Study Guide and Triangle shell bridge ===
// AI navigation contract:
// This bridge owns study/triangle mode transitions and companion visibility only.
// Public integration surface: window.StudyGuideShell and study-guide-modechange.
// Keep source-owned question eligibility, native controls and OBS boundary intact.
(function(){
'use strict';
const $ = id => document.getElementById(id);
const body = document.body;
const brand = document.querySelector('header .brand-link');
const h1 = document.querySelector('header h1');
const sub = document.querySelector('header p');
const toggle = $('companionToggle');
const originalLogo = document.querySelector('header .brand-link svg');
const purpleLogoSrc = originalLogo.getAttribute('data-purple-book-logo');
const originalLogoHTML = originalLogo.outerHTML;
const studyGuideLogoHref = brand.getAttribute('href');
const standaloneTrianglesHref = 'https://thytabakman-jpg.github.io/Personal-Tools/Triangles/';
// Preserve the Triangle preference independently from Study Guide question state.
let triCompanionWasOpen = true;
let lastKey = null;
let lastAnswered = null;
let studyOpen = null;
let applying = false;
// Mode and companion state are intentionally owned by the combined shell.
const studying = () => body.classList.contains('study-mode');
const isOpen = () => toggle.getAttribute('aria-expanded') === 'true';
const setOpen = value => {
  if (isOpen() === !!value) return;
  const disabled = toggle.disabled;
  toggle.disabled = false;
  toggle.click();
  toggle.disabled = disabled;
};
const activeMain = () => [...document.querySelectorAll('#pbRoot main.layout')].find(main => !main.hidden);
const activeCompanion = () => {
  const main = activeMain();
  return main && document.querySelector('#pbCompanionHost>[data-for="' + main.id + '"]');
};
function swapLogo(html) {
  const current = brand.querySelector('svg');
  const wrapper = document.createElement('div');
  wrapper.innerHTML = html;
  const next = wrapper.firstElementChild;
  if (next && current) {
    next.setAttribute('class', 'brand');
    current.replaceWith(next);
  }
}
function syncHosts() {
  for (const host of document.querySelectorAll('#pbCompanionHost>[data-for]')) {
    const main = $(host.dataset.for);
    host.hidden = !main || main.hidden;
  }
}
// The shell alone owns visibility preference. Question renderers publish eligibility and identity.
function reflect(main, open) {
  if (!main) return;
  const next = !!open && !main.classList.contains('pb-question-only');
  applying = true;
  try {
    studyOpen = next;
    main.classList.toggle('pb-show-companion', next);
    if (studying()) setOpen(next);
  } finally {
    applying = false;
  }
}
function refresh() {
  syncHosts();
  const main = activeMain();
  if (!main) return;

  const key = main.id + ':' + (main.dataset.readingKey || '');
  const questionOnly = main.classList.contains('pb-question-only');
  const answered = !main.classList.contains('pb-unanswered');
  const newQuestion = key !== lastKey;
  const transition = answered !== lastAnswered;

  lastKey = key;
  lastAnswered = answered;
  if (studying()) toggle.disabled = questionOnly;
  if (questionOnly) {
    reflect(main, false);
    return;
  }
  if (newQuestion || transition || studyOpen === null) {
    reflect(main, answered);
  } else if (studying() && isOpen() !== studyOpen) {
    reflect(main, studyOpen);
  }
}
function setStudyCompanion(open) {
  refresh();
  reflect(activeMain(), open);
}
function syncModeSwitch() {
  const control = $('studyModeSwitch');
  if (!control) return;
  control.textContent = studying() ? 'Explore Triangles' : 'Open Study Guide';
  control.setAttribute('aria-label', studying() ? "Open Tzvi's Triangles" : "Open Tzvi's Study Guide");
}
function setMode(study, initialise = false) {
  if (!initialise && studying() === study) {
    syncModeSwitch();
    return;
  }

  if (study) {
    const workspace = $('triangleVisual').closest('.workspace');
    if (document.fullscreenElement === workspace) {
      document.exitFullscreen().catch(() => {});
    }
    if (workspace.classList.contains('pb-expanded')) $('stageFullscreen').click();

    triCompanionWasOpen = isOpen();
    body.classList.add('study-mode');
    h1.textContent = "Tzvi's Study Guide";
    sub.hidden = false;
    sub.textContent = 'Counselling practice and interactive learning';
    swapLogo(purpleLogoSrc);
    brand.setAttribute('href', standaloneTrianglesHref);
    brand.setAttribute('aria-label', "Open Tzvi's Triangles");
    brand.title = "Open Tzvi's Triangles";
    refresh();
  } else {
    for (const dialog of document.querySelectorAll('#pbRoot dialog[open]')) dialog.close();
    body.classList.remove('study-mode');
    toggle.disabled = false;
    h1.textContent = h1.dataset.triangleTitle || "Tzvi's Triangles";
    sub.hidden = false;
    sub.textContent = sub.dataset.triangleSubtitle || '';
    swapLogo(originalLogoHTML);
    brand.setAttribute('href', studyGuideLogoHref);
    brand.setAttribute('aria-label', "Open Tzvi's Study Guide");
    brand.title = "Open Tzvi's Study Guide";
    setOpen(triCompanionWasOpen);
  }

  syncModeSwitch();
  window.dispatchEvent(new Event('study-guide-modechange'));
}
brand.addEventListener('click', event => {
  // In Study Guide mode the logo is an ordinary external link.
  // The embedded Triangle half still uses the original return-to-study action.
  if (studying()) return;
  event.preventDefault();
  setMode(true);
});
$('studyModeSwitch').addEventListener('click', () => setMode(!studying()));
syncModeSwitch();
document.addEventListener('keydown', event => {
  if (event.altKey && event.key.toLowerCase() === 'p') {
    event.preventDefault();
    setMode(!studying());
  }
});

// The actual Triangle companion control remains the sole visible toggle.
for (const button of [toggle, $('closeCompanion')]) {
  button.addEventListener('click', () => {
    if (studying() && !applying) {
      const main = activeMain();
      if (main) reflect(main, isOpen());
    }
  });
}
const observer = new MutationObserver(() => {
  if (!applying) refresh();
});
for (const main of document.querySelectorAll('#pbRoot main.layout')) {
  observer.observe(main, {
    attributes: true,
    attributeFilter: ['class', 'hidden', 'data-reading-key']
  });
}
refresh();
window.StudyGuideShell = Object.freeze({
  studying,
  setMode,
  activeMain,
  activeCompanion,
  setStudyCompanion,
  companionOpen: () => studying() ? isOpen() : !!studyOpen
});
// Open the study half on ordinary loads. OBS retains its audience-only surface.
if (body.dataset.obsOutput !== 'true' && new URLSearchParams(location.search).get('obs') !== '1') setMode(true, true);
else setMode(false, true);
})();

/* ===== runtime/bootstrap.js ===== */
// Browser entry and shared canvas handles.
'use strict';

const $ = id => document.getElementById(id);
const C = $('space');
const ctx = C.getContext('2d');

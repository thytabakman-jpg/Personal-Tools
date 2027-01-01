/* ===== model/visual-definitions.js ===== */
// Load the shared visual model once, before colour and runtime consumers.
// Also owns RELATION_GLYPH_PATHS: authored relationship silhouettes consumed
// by animation.js for frame choreography and geometry.js for Canvas painting.
const triangleVisualDefinitions=JSON.parse(document.getElementById('triangleVisualData').textContent);

// === Relationship glyph path registry ===
// Relationship line symbols: shared normalized paths, one semantic design per authored
// non-root relationship. The map uses the same shape; no new graph edges or axes.
const RELATION_GLYPH_PATHS = {
 "Discrepancy": [
  "M-0.85 -0.85H0.85V0.85H-0.85Z M0 -0.85V0.85 M-0.85 0H0.85",
  "M-0.7 -0.7H-0.15V-0.15H-0.7Z M0.15 0.15H0.7V0.7H0.15Z"
 ],
 "Unfulfilled desire": [
  "M-1 0Q-0.35 -0.85 0.28 0 M0.57 0 A0.37 0.37 0 1 0 1.31 0 A0.37 0.37 0 1 0 0.57 0",
  "M-0.8 0Q-0.35 -0.5 0.28 0 L0.04 -0.23 M0.28 0L-0.04 0.12"
 ],
 "Tension": [
  "M-1 0H-0.2L-0.46 -0.26 M-0.2 0L-0.46 0.26",
  "M1 0H0.2L0.46 -0.26 M0.2 0L0.46 0.26"
 ],
 "Affective agency": [
  "M-0.95 0A0.55 0.55 0 1 0 0.15 0A0.55 0.55 0 1 0 -0.95 0 M-0.4 0H0.9",
  "M0.2 -0.65Q0.8 0 0.2 0.65 M0.6 -0.85Q1.2 0 0.6 0.85"
 ],
 "Activated agency": [
  "M-1 0Q-0.75 -0.25 -0.5 0T0 0Q0.25 -0.7 0.5 0T1 0",
  "M-0.85 0.55L0.88 -0.55 M0.56 -0.57L0.88 -0.55L0.78 -0.23"
 ],
 "Affective activation": [
  "M-1 0Q-0.75 -0.85 -0.5 0T0 0T0.5 0T1 0",
  "M-1 0Q-0.75 0.38 -0.5 0T0 0T0.5 0T1 0"
 ],
 "Readjustment": [
  "M-0.7 -0.35A0.68 0.68 0 1 1 -0.45 0.53 M-0.7 -0.35L-0.78 -0.02 M-0.7 -0.35L-0.37 -0.33",
  "M-0.2 0Q0.2 0.05 0.95 -0.65 M0.64 -0.6L0.95 -0.65L0.91 -0.32"
 ],
 "Automatic responding": [
  "M-1 0H-0.55L-0.32 -0.65L0.03 0.65L0.28 0H1",
  "M0.5 0H1L0.73 -0.25 M1 0L0.73 0.25"
 ],
 "Modulation": [
  "M-1 0Q-0.75 -1 -0.5 0T0 0Q0.25 -0.35 0.5 0T1 0",
  "M0 -0.78V0.78 M0.17 -0.46V0.46"
 ],
 "Normative agency": [
  "M-0.8 -0.65V0.5H0.7 M-0.8 -0.65H-0.45",
  "M-0.65 0.35L-0.1 -0.2L0.22 0.05L0.95 -0.62 M0.65 -0.62H0.95V-0.32"
 ],
 "Justification": [
  "M-0.85 0.65H0.85 M-0.64 0.25H0.64 M-0.4 -0.15H0.4",
  "M0 0.65V-0.8 M-0.22 -0.5L0 -0.8L0.22 -0.5"
 ],
 "Grounding": [
  "M-0.9 0.7H0.9 M-0.65 0.7V0.3H0.65V0.7 M-0.4 0.3V-0.15H0.4V0.3",
  "M0 -0.15V-0.75 M-0.2 -0.5L0 -0.75L0.2 -0.5"
 ],
 "Contingency": [
  "M-1 0H-0.35Q0.1 0 0.8 0.65",
  "M-0.35 0Q0.1 0 0.8 -0.65"
 ],
 "Constraint": [
  "M-1 -0.75L0.3 -0.2H1 M-1 0.75L0.3 0.2H1",
  "M-0.8 0H0.95"
 ],
 "Necessary truth": [
  "M-0.87 0A0.87 0.87 0 1 0 0.87 0A0.87 0.87 0 1 0 -0.87 0",
  "M-0.45 0L-0.12 0.35L0.48 -0.4"
 ],
 "Goal formation": [
  "M-1 -0.6Q-0.25 -0.6 0.45 0 M-1 0.6Q-0.25 0.6 0.45 0",
  "M0.48 0A0.25 0.25 0 1 0 0.98 0A0.25 0.25 0 1 0 0.48 0"
 ],
 "Self-concordance": [
  "M-0.95 0A0.65 0.65 0 1 0 0.35 0A0.65 0.65 0 1 0 -0.95 0",
  "M-0.35 0A0.65 0.65 0 1 0 0.95 0A0.65 0.65 0 1 0 -0.35 0 M-0.2 0L0 0.22L0.24 -0.22"
 ],
 "Preference": [
  "M-1 0H-0.45L0.9 -0.65 M-0.45 0L0.9 0.65",
  "M-0.45 0L0.9 -0.65 M0.59 -0.66L0.9 -0.65L0.74 -0.38"
 ],
 "Ambivalence": [
  "M-0.9 0Q-0.5 -0.9 0 0T0.9 0",
  "M-0.9 0Q-0.5 0.9 0 0T0.9 0"
 ],
 "Negative contrast": [
  "M-1 0H1 M-0.7 0V0.72H0V0",
  "M-0.7 0V0.72H0"
 ],
 "Positive contrast": [
  "M-1 0H1 M0 0V-0.72H0.7V0",
  "M0 0V-0.72H0.7"
 ],
 "Mastery": [
  "M-0.9 0A0.45 0.45 0 1 0 0 0A0.45 0.45 0 1 0 -0.9 0 M0.12 -0.7V0.7H0.95V-0.7Z",
  "M-0.45 0H0.55L0.32 -0.22 M0.55 0L0.32 0.22"
 ],
 "Influence": [
  "M-0.9 0H0.9 M-0.72 -0.55Q0 0.4 0.72 -0.55 M-0.72 0.55Q0 -0.4 0.72 0.55",
  "M-0.72 -0.55Q0 0.4 0.72 -0.55"
 ],
 "Interpersonal agency": [
  "M-0.9 0A0.32 0.32 0 1 0 -0.26 0A0.32 0.32 0 1 0 -0.9 0 M0.26 0A0.32 0.32 0 1 0 0.9 0A0.32 0.32 0 1 0 0.26 0",
  "M-0.55 -0.45Q0 -0.95 0.55 -0.45 M0.55 0.45Q0 0.95 -0.55 0.45"
 ],
 "Autonomic regulation": [
  "M-1 0Q-0.8 -0.65 -0.6 0T-0.2 0 M0.2 0Q0.4 -0.65 0.6 0T1 0",
  "M-0.2 0Q0 -0.35 0.2 0 M0.2 0Q0 0.35 -0.2 0"
 ],
 "Interoception": [
  "M-0.85 0L-0.6 -0.5L-0.25 0.5L0 0 M0.18 0A0.4 0.4 0 1 0 0.98 0A0.4 0.4 0 1 0 0.18 0",
  "M-0.6 0.7Q0.05 0.9 0.58 0.45"
 ],
 "Conscious activation": [
  "M-0.95 0L-0.5 -0.55L0 0L-0.5 0.55Z M0 0L0.55 -0.55L0.95 0L0.55 0.55Z",
  "M-0.5 0H0.55"
 ],
 "Strategizing": [
  "M-1 0H-0.5L0.1 -0.65H0.95 M-0.5 0L0.1 0.65H0.95 M-0.5 0H0.95",
  "M-1 0H-0.5L0.1 -0.65H0.95"
 ],
 "Implementation": [
  "M-1 0H-0.5V-0.4H0V-0.7H0.95 M-1 0.5H0.95",
  "M-1 0.5L-0.5 0.15L0 -0.15L0.95 -0.7"
 ],
 "Volition": [
  "M-1 0H1 M-0.25 -0.55V0.55 M0.25 -0.55V0.55",
  "M-0.8 0L0.92 0L0.63 -0.26 M0.92 0L0.63 0.26"
 ],
 "Consistent practice": [
  "M-0.95 0Q-0.7 -0.6 -0.45 0T0.05 0T0.55 0T1 0",
  "M-0.95 0Q-0.7 0.6 -0.45 0T0.05 0T0.55 0T1 0"
 ],
 "Habit formation": [
  "M-0.95 -0.6Q0.95 -0.6 0.95 0Q0.95 0.6 -0.95 0.6",
  "M-0.95 0Q-0.52 -0.42 -0.1 0T0.75 0"
 ],
 "Triggering": [
  "M-0.95 -0.55V0.55 M-0.95 0H-0.58",
  "M-0.58 0H-0.1L0.1 -0.6L0.3 0.6L0.5 0H1"
 ],
 "Opportunity recognition": [
  "M-0.95 0Q-0.35 -0.7 0.25 0Q-0.35 0.7 -0.95 0Z M-0.35 -0.23A0.23 0.23 0 1 0 -0.35 0.23A0.23 0.23 0 1 0 -0.35 -0.23",
  "M0.25 0H0.95L0.7 -0.25 M0.95 0L0.7 0.25"
 ],
 "Competition": [
  "M-0.95 -0.55L0.62 0.45L0.31 0.42 M0.62 0.45L0.48 0.16",
  "M0.95 -0.55L-0.62 0.45L-0.31 0.42 M-0.62 0.45L-0.48 0.16"
 ],
 "Threat detection": [
  "M-0.95 0Q-0.4 -0.7 0.15 0Q-0.4 0.7 -0.95 0Z M0.4 0.55L0.72 -0.55L1.04 0.55Z",
  "M0.72 -0.25V0.12 M0.72 0.3V0.38"
 ],
 "Striving": [
  "M-1 0.65Q-0.55 0.2 0 -0.05T0.95 -0.65",
  "M0.58 -0.66L0.95 -0.65L0.86 -0.29"
 ],
 "Self-determination": [
  "M-0.95 0A0.5 0.5 0 1 0 0.05 0A0.5 0.5 0 1 0 -0.95 0 M0.05 0H0.95",
  "M-0.45 0L0.8 0L0.5 -0.25 M0.8 0L0.5 0.25"
 ],
 "Commitment": [
  "M-0.95 0H0.95 M-0.55 -0.45H0.55V0.45H-0.55Z",
  "M-0.35 0L-0.08 0.22L0.36 -0.25"
 ],
 "Monitoring": [
  "M-0.8 -0.45H0.8V0.45H-0.8Z M-0.65 0H0.65",
  "M-0.65 0.3Q-0.2 -0.55 0.25 0.1T0.65 -0.3"
 ],
 "Valuation": [
  "M-0.95 0H0.95 M0 -0.65V0.65 M-0.7 0.45L0.7 -0.45",
  "M-0.7 0.45L0.7 -0.45 M0.43 -0.46L0.7 -0.45L0.65 -0.2"
 ],
 "Impulse management": [
  "M-0.95 0Q-0.72 -0.95 -0.48 0T0 0 M0 -0.68V0.68 M0 0H0.95",
  "M0.25 0Q0.45 -0.22 0.65 0T0.95 0"
 ]
};

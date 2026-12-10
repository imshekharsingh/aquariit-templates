// The hiding step of TEXT CLEAR ("picture B", scripts/showreel/textclear.mjs), in one place so scripts/qa/textclear-test.mjs runs the same code.
// Fix (10 Dec 2026): color, -webkit-text-fill-color and text-shadow are inherited, so hiding an ancestor of a [data-subject] / [data-ui] element
// also blanked the subject's own text, which is exempt (false TEXT-CLEAR hits on tech ear-note v2). keepSubject() copies each exempt element's
// real computed values into custom properties BEFORE the style goes in, and the last rule of HIDE puts them back on the subject and its descendants.
export const HIDE = 'body *:not([data-subject]):not([data-subject] *):not([data-ui]):not([data-ui] *){color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}'
  + '[data-subject],[data-subject] *,[data-ui],[data-ui] *{color:var(--tc-c)!important;-webkit-text-fill-color:var(--tc-f)!important;text-shadow:var(--tc-s)!important}'
  + 'svg text{fill:transparent!important;stroke:none!important}';
// run in the page, before HIDE is added (and again each moment: colours animate)
export const keepSubject = () => {
  for (const e of document.querySelectorAll('[data-subject],[data-subject] *,[data-ui],[data-ui] *')) {
    const cs = getComputedStyle(e);
    e.style.setProperty('--tc-c', cs.color); e.style.setProperty('--tc-f', cs.webkitTextFillColor || cs.color); e.style.setProperty('--tc-s', cs.textShadow);
  }
};
export const dropKept = () => {
  for (const e of document.querySelectorAll('[data-subject],[data-subject] *,[data-ui],[data-ui] *')) for (const k of ['--tc-c', '--tc-f', '--tc-s']) e.style.removeProperty(k);
};

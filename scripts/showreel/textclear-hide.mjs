// TEXT CLEAR picture B: the style that hides overlay text (scripts/showreel/textclear.mjs) and the page step that puts it in.
// color and -webkit-text-fill-color are inherited, so hiding an ancestor of [data-subject] / [data-ui] would also hide the subject's own
// labels (found 10 Dec on showreel-tech-ear-note-v2's case face). The exempt subtrees get the fill back (currentColor), and each exempt root
// gets its own colour as drawn in picture A pinned before the style goes in, so its descendants inherit what they inherited in A.
export const HIDE = 'body *:not([data-subject]):not([data-subject] *):not([data-ui]):not([data-ui] *){color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}'
  + '[data-subject],[data-subject] *,[data-ui],[data-ui] *{-webkit-text-fill-color:currentColor!important}'
  + 'svg text{fill:transparent!important;stroke:none!important}';   // SVG text is left out everywhere, as before
// runs in the page (p.evaluate(hideText, HIDE)): pins each exempt root's colour, then adds the style as #__tc
export const hideText = (css) => {
  window.__noText = true;
  const roots = [...document.querySelectorAll('[data-subject],[data-ui]')].filter((e) => !e.parentElement || !e.parentElement.closest('[data-subject],[data-ui]'));
  const pin = roots.map((e, i) => { e.setAttribute('data-tc-pin', i); return `[data-tc-pin="${i}"]{color:${getComputedStyle(e).color}!important}`; }).join('');
  const s = document.createElement('style'); s.id = '__tc'; s.textContent = css + pin; document.head.appendChild(s);
};
// undoes hideText before the next moment's picture A
export const showText = () => {
  window.__noText = false; const s = document.getElementById('__tc'); if (s) s.remove();
  for (const e of document.querySelectorAll('[data-tc-pin]')) e.removeAttribute('data-tc-pin');
};

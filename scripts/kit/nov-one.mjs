// `starter.mjs web <slug> --nov --one` (28 Dec 2026): puts the sections of nov-one.html (css, object, topic, hook) into the November starter page.
// Every place must be found, or it throws: a starter that silently kept the old object would be copied into a reel.
export function onePart(page, src) {
  const S = Object.fromEntries([...src.matchAll(/^@@(\w+)\n([\s\S]*?)(?=^@@)/gm)].map((m) => [m[1], m[2]]));
  const put = (html, re, text, what) => { if (!re.test(html)) throw new Error(`nov-one: no place for the ${what} in nov-starter.html`); return html.replace(re, () => text); };
  let h = put(page, /#pic\{[\s\S]*?(?=\/\* the deck under)/, S.css, 'css');
  h = put(h, /  <div id="pic"[\s\S]*?Add to cart<\/div>\n/, S.object, 'object');
  h = put(h, /  \/\/ CHANGE: TEXT =[\s\S]*?(?=  \/\/ ==== THE GRAMMAR)/, S.topic, 'topic');
  h = put(h, />LAYOUT<\/div>/, '>MOTION</div>', 'side label');
  return put(h, /<span class="ln"><span>Why[\s\S]*?(?=<\/div>\n<div id="scr")/, S.hook.trim(), 'question');
}

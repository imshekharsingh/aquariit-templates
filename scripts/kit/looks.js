// ---- Channel looks kit (scripts/kit/looks.js, 11 Dec 2026; design/colour-system.md section 4) ----
// The looks the client chose on 11 Dec 2026 as PK presets, and the channel default for NEW reels: PK.preset('web') -> 'web/aubergine'
// ("C Aubergine glow"), PK.preset('tech') -> 'tech/copper' ("C Copper night"), PK.preset('c3') -> 'c3/burgundy' ("C Burgundy theatre").
// Its own file and markers (/*looks:begin*/, filled by node scripts/channel3/kit-inline.mjs), right after the premium kit: only scenes from
// node scripts/starter.mjs carry it, so a reel built before keeps PK.preset exactly as it was (an old look stays reachable by name: 'dark',
// 'light', 'l2', 'v2'). Hex values = scripts/kit/looks.json (scripts/qa/looks-test.mjs checks they match). Each look keeps its channel's grid,
// type and hierarchy; it changes the palette, the light pool, the caption pill and (Turns Out) dark-ground hierarchy.
(function(){
  if (typeof PK === 'undefined' || !PK.presets || PK.__looks) return;
  var P0 = PK.presets, clone = function(o){ return JSON.parse(JSON.stringify(o)); };
  var LOOKS = {
    'web/aubergine': { from: 'web/dark', ch: 'web', name: 'web-aubergine',
      palette: { bg: '#1c0f26', pool: '#2e1840', surface: '#43275a', surface2: '#4f2f68', line: '#5e3d78', text: '#fff6ee', text2: '#c9b6d2', accent: '#ff8a5b', alert: '#ff5a6e', support: '#ffd3a8' },
      pool: '75% 18%', caption: { bg: 'rgba(67,39,90,.94)', edge: 'inset 0 0 0 1px rgba(255,211,168,.16)', text: '#fff6ee' }, shadow: '18,6,26' },
    'tech/copper': { from: 'tech/l2', ch: 'tech', name: 'tech-copper',
      palette: { bg: '#1a0f0a', pool: '#2e1b12', surface: '#42291c', surface2: '#4e3224', line: '#6a4634', text: '#fff4ea', text2: '#d2bba8', accent: '#5ee6c0', alert: '#ff6a5a', support: '#f0c089', material: '#c46a3c' },
      pool: '50% 35%', caption: { bg: 'rgba(66,41,28,.9)', edge: 'inset 0 1px 0 rgba(240,192,137,.22)', text: '#fff4ea' }, shadow: '14,6,3' },
    'c3/burgundy': { from: 'c3/v2', ch: 'c3', name: 'c3-burgundy', dark: true,
      palette: { bg: '#2a0b12', pool: '#45131f', surface: '#5e1e2c', surface2: '#6b2636', line: '#7e3443', text: '#fff3e2', text2: '#d9b9b4', accent: '#f7c873', alert: '#f0856a', support: '#9ed0c5' },
      pool: '50% 30%', caption: { bg: 'rgba(94,30,44,.94)', edge: 'inset 0 0 0 1px rgba(247,200,115,.18)', text: '#fff3e2' }, shadow: '22,4,10' }
  };
  var DEFAULT = { web: 'aubergine', tech: 'copper', c3: 'burgundy' };
  Object.keys(LOOKS).forEach(function(k){ var L = LOOKS[k], P = clone(P0[L.from]);
    P.palette = clone(L.palette); P.light.pool = L.pool; P.light.shadow.color = L.shadow; P.caption.bg = L.caption.bg; P.caption.edge = L.caption.edge; P.caption.text = L.caption.text;
    if (L.dark) { P.dark = true; P.hierarchy = clone(P0['web/dark'].hierarchy); P.light.highlight = 'inset 0 1px 0 rgba(255,243,226,.14)'; P.light.rim = 'inset 0 0 0 1px rgba(255,243,226,.08)'; P.light.sweep = .22; P.caption.mark = 'color'; }
    P.lookName = L.name; P0[k] = P; });
  var base = PK.preset;
  // PK.preset(channel) -> the channel's chosen look; PK.preset(channel, 'dark' | 'light' | 'l2' | 'v2') -> the old preset, unchanged
  PK.preset = function(ch, look, o){ var c = String(ch || '').toLowerCase(); if (c === 'turnsout' || c === 'turns-out' || c === 'channel3') c = 'c3';
    var lk = look == null || look === '' ? DEFAULT[c] : String(look).replace(/^(web|tech|c3)-/, ''), key = c + '/' + lk;
    if (!LOOKS[key]) return base(ch, look, o);
    if (c === 'web') { var Pw = base('web', lk, o); Pw.lookName = LOOKS[key].name; return Pw; }
    var fixed = c === 'tech' ? 'tech/l2' : 'c3/v2', keep = P0[fixed]; P0[fixed] = P0[key];
    try { var P = base(c, null, o); } finally { P0[fixed] = keep; }
    P.name = key; P.look = lk; P.lookName = LOOKS[key].name; return P; };
  PK.looks = { list: Object.keys(LOOKS), defaults: DEFAULT };
  PK.__looks = true;
})();

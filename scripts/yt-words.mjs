// Pure helpers of the YouTube Shorts uploader (scripts/yt-publish.mjs), kept apart so scripts/qa/auto-post-test.mjs can test them without a network.
// ytWords: templates/studio/shorts.json first; else the caption's first line as title and the caption as description, "Follow" -> "Subscribe", without
// Instagram's "Tomorrow:" line. YouTube refuses < and > in both, so tags like <a> become ‹a›.
const safe = (t) => String(t || '').replace(/</g, '\u2039').replace(/>/g, '\u203a');
export const ytWords = (m, w = {}) => {
  const sub = (t) => String(t || '').split('\n').filter((l) => !/^\s*Tomorrow:/i.test(l)).join('\n').replace(/\n{3,}/g, '\n\n').replace(/\bFollow\b/g, 'Subscribe').replace(/\bfollow\b/g, 'subscribe');
  const first = String(m.caption || '').split('\n')[0].replace(/\s+#\S+/g, '').trim();
  let title = w.title || (first ? first + ' #Shorts' : '');
  if (title.length > 100) {   // keep the whole sentences that fit, never half of one (25 Dec 2026: three web titles went up ending in "...")
    let keep = ''; for (const x of title.replace(/ #Shorts$/, '').match(/[^.?!]+[.?!]+(?:[\s\p{Extended_Pictographic}\uFE0F\u200D]*(?=\s|$))?/gu) || []) { if ((keep + x).trim().length > 92) break; keep += x; }
    if (keep.trim()) title = keep.trim() + ' #Shorts';
  }
  if (title.length > 100) title = title.slice(0, 90).replace(/\s+\S*$/, '') + '\u2026 #Shorts';
  const tags = (m.hashtags || []).filter((x) => /^#\w+$/.test(x) && !/^#shorts$/i.test(x)).slice(0, 3).concat('#Shorts').join(' ');
  return { title: safe(title), description: safe(w.description || [sub(m.caption).trim(), tags].filter(Boolean).join('\n\n')).slice(0, 4900) };
};
// is a title already on the channel the same Short as ours? Same words, or the same first sentence (25+ letters): a hand upload often carries a longer
// title than ours. A "[test] " upload never counts as the real one.
const plain = (t) => String(t || '').toLowerCase().replace(/#\w+/g, '').replace(/[^\p{L}\p{N}?!.\s]/gu, '').replace(/\s+/g, ' ').trim();
const sentence = (t) => plain(t).split(/[?!.]/)[0].trim();
export const sameShort = (theirs, ours) => !/^\s*\[test\]/i.test(theirs || '') && !!plain(ours)
  && (plain(theirs) === plain(ours) || (sentence(ours).length >= 25 && sentence(theirs) === sentence(ours)));

// Read-only, branch only: may the sixth key list direct messages? Prints yes or an error code, never a count, a name, a word or a key.
const t = process.env.INSTAGRAM_TOKEN_6; if (!t) { console.log('KEY 6: missing'); process.exit(1); }
const r = await fetch('https://graph.instagram.com/me/conversations?platform=instagram&limit=1&fields=id', { headers: { Authorization: 'Bearer ' + t } }).catch(() => null), j = r && await r.json().catch(() => null);
console.log(r && r.ok && j && Array.isArray(j.data) ? 'KEY 6: may read messages' : 'KEY 6: refused, code ' + (Number(j && j.error && j.error.code) || (r && r.status) || 'network'));

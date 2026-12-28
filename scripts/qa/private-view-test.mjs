// scripts/private-view.mjs: what a public log may hold, and that only the asking session can open it
import { newKey, keyId, guard, openLog, filesOf, strays, goodKey, lock, unlock, noKeys } from '../private-view.mjs';
import { randomBytes } from 'node:crypto';
import { spawnSync } from 'node:child_process';
const bad = [], ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) bad.push(m); };
const me = newKey(), other = newKey(), jpg = Buffer.concat([Buffer.from([0xff, 0xd8]), randomBytes(90000)]), vid = Buffer.concat([Buffer.from('0000001866747970', 'hex'), randomBytes(70000)]), v64 = vid.toString('base64'), cut = 48000;
const lines = ['FILE: v/x.mp4 12 bytes', 'SHEET v/x.mp4@1.5 ' + jpg.toString('base64'), 'VID v/x.mp4@video 2 ' + v64.slice(cut), 'VID v/x.mp4@video 1 ' + v64.slice(0, cut)];
const log = lines.flatMap((l) => guard(l, me.pub)).map((l) => '2026-12-24T10:00:00.0Z ' + l).join('\n'), pem = (id) => (id === keyId(me.pub) ? me.pem : null);
ok(goodKey(me.pub) && !goodKey('') && !goodKey('abc'), 'a key is 43 characters'); ok(log.includes('FILE: v/x.mp4') && !log.includes(jpg.toString('base64').slice(100, 200)) && !log.includes('SHEET'), 'text stays, the picture and its name are locked');
const f = filesOf(openLog(log, pem)); ok(f['v_x.mp4_1.5.jpg'] && f['v_x.mp4_1.5.jpg'].equals(jpg), 'the asker gets the exact picture back'); ok(f['v_x.mp4_video.mp4'] && f['v_x.mp4_video.mp4'].equals(vid), 'a film in parts comes back whole');
ok(strays(openLog(log, pem)) === 0 && strays([lines[1].slice(0, 5000), lines[1].slice(5000)]) === 1, 'a picture line broken in two is noticed');
let no = false; try { openLog(log, () => other.pem); } catch { no = true; } ok(no, 'another key cannot open it');
no = false; try { openLog(log.replace(/(LOCK \S+ \S+\.1\/\d+ .{500})./, (m, p) => p + (m.endsWith('A') ? 'B' : 'A')), pem); } catch { no = true; } ok(no, 'a changed log is refused');
for (const k of ['', 'nonsense']) { const r = spawnSync('node', ['scripts/private-view.mjs', 'lock'], { input: lines.join('\n'), env: { ...process.env, VIEW_KEY: k }, encoding: 'utf8' }).stdout; ok(/FILE: v\/x/.test(r) && (r.match(/NOT SHOWN/g) || []).length === 3 && !/[A-Za-z0-9+/]{300}/.test(r), `key "${k}": nothing is printed, only a note`); }
ok(spawnSync('node', ['scripts/private-view.mjs', 'need'], { env: { ...process.env, VIEW_KEY: '' } }).status === 1, 'frames without a key are refused');
{ const K = 'IGAAfake' + 'x1Y_-'.repeat(30), page = { data: [{ text: 'hello' }], paging: { next: 'https://graph.instagram.com/v1/me?access_token=' + K + '&limit=5' }, access_token: K }, j = JSON.stringify(page);
  const back = unlock(lock(j, me.pub), me.pem); ok(!back.includes('IGAAfake') && JSON.parse(back).data[0].text === 'hello' && back.includes('&limit=5'), 'an access key never reaches a locked text: not in a "next" link, not as a field');
  ok(!guard('x ' + j, me.pub).join('').includes('IGAAfake') && !noKeys(JSON.stringify(j)).includes('IGAAfake') && !noKeys('u?access_token%3D' + K).includes('IGAAfake'), 'nor a plain line, a text in a text, or an encoded link');
  ok(unlock(lock(Buffer.from('raw'), me.pub), me.pem) === 'raw', 'bytes stay as they are'); }
console.log('PRIVATE VIEW TEST: ' + (bad.length ? 'FAIL' : 'PASS')); process.exit(bad.length ? 1 : 0);

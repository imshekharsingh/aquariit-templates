"""Put only the changed pictures into a finished film; every other second stays the very same data (31 Dec 2026).
    python3 scripts/join-part.py <old.mp4> <new.mp4> <out.mp4>                        new = the whole film made again: the changed pictures are found here
    python3 scripts/join-part.py <old.mp4> <new.mp4> <out.mp4> <first> <last> <at>    new = only a stretch, its first picture is number <at> of the film; first..last (counted
                                                                                      from 0) change, the pictures drawn beside them must look like the old ones
    add --sound new to take the new film's sound (whole films only); otherwise the old sound stays, data for data.
A film is stored in blocks that start with a full picture (at most 250). Blocks without a change are copied; a block with a change is packed again, once, from the old
and the new pictures. Then the result is read back. It stops when a picture outside those blocks, the sound, or the length differs, or when a join would show.
Needs ffmpeg, numpy and av."""
import hashlib, os, re, subprocess, sys, tempfile
import av
import numpy as np

# What counts as a change, of 255: this much in the mean of a spot 4, 32 or 128 pixels wide (words; an object; a soft change of light). Film grain and packing alone stay
# at 12, 1.1 and 0.25 (measured 31 Dec 2026 on a web film and a 3D film); light only 4 % brighter gives 1.2 in the widest spot.
LIMITS = ((1, 16), (8, 2), (32, .6))
stop = lambda why: sys.exit('::error::' + why)


def packets(path):
    """The picture packets in stored order as (number of the picture, starts a block, data), and the stream."""
    f = av.open(path)
    s = f.streams.video[0]
    p = [(q.pts, q.is_keyframe, bytes(q)) for q in f.demux(s) if q.size]
    order = {t: i for i, t in enumerate(sorted(t for t, _, _ in p))}
    return f, s, [(order[t], k, d) for t, k, d in p]


def pictures(path, a=0, b=None):
    """Pictures a..b-1 as raw yuv420p."""
    f = av.open(path)
    f.streams.video[0].codec_context.thread_type = 'AUTO'
    for i, fr in enumerate(f.decode(video=0)):
        if b is not None and i >= b:
            break
        if i >= a:
            yield i, fr


def how(pk):
    """The packing settings x264 wrote into the film's first packet: preset (told by subme) and crf."""
    note = pk[0][2][:4000].decode('latin1')
    crf, sub = re.search(r'crf=([\d.]+)', note), re.search(r'subme=(\d+)', note)
    if not crf or not sub:
        stop('the film does not say how it was packed')
    p = {'6': 'fast', '7': 'medium', '8': 'slow', '9': 'slower', '10': 'veryslow'}.get(sub[1], 'slow')
    return [(p, crf[1])] + [(q, crf[1]) for q in ('slow', 'medium') if q != p]


raw = lambda fr: fr.to_ndarray(format='yuv420p')


def small(fr):
    y = raw(fr)[:fr.height].astype(np.float32)
    h, w = y.shape[0] // 4 * 4, y.shape[1] // 4 * 4
    return y[:h, :w].reshape(h // 4, 4, w // 4, 4).mean((1, 3))


def differs(a, b):
    """How far two pictures are apart: 1 or more = a real change."""
    d, worst = small(a) - small(b), 0
    for k, limit in LIMITS:
        h, w = d.shape[0] // k * k, d.shape[1] // k * k
        worst = max(worst, abs(d[:h, :w].reshape(h // k, k, w // k, k).mean((1, 3))).max() / limit)
    return float(worst)


def main(old, new, out, first=None, last=None, at=0, sound='old'):
    f, s, pk = packets(old)
    n, rate, starts = len(pk), s.average_rate, sorted(i for i, k, _ in pk if k)
    w, h, tags = s.codec_context.width, s.codec_context.height, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_range,color_space,color_transfer,color_primaries,chroma_location,sample_aspect_ratio', '-of', 'default=nw=1', old], text=True)
    _, ns, np_ = packets(new)
    if (ns.codec_context.width, ns.codec_context.height, ns.average_rate) != (w, h, rate):
        stop(f'the new pictures are {ns.codec_context.width}x{ns.codec_context.height} at {ns.average_rate}, the film is {w}x{h} at {rate}')
    if first is None:
        if len(np_) != n:
            stop(f'the new film has {len(np_)} pictures, the old one {n}: a change of length can not be joined')
        change = {i for (i, a), (_, b) in zip(pictures(old), pictures(new)) if differs(a, b) >= 1}
        if not change and sound == 'old':
            stop('nothing changed')
    else:
        if not 0 <= first <= last < n or at > first or at + len(np_) <= last:
            stop(f'pictures {first} to {last} do not fit: the film has {n}, the new stretch holds {at} to {at + len(np_) - 1}')
        change = set(range(first, last + 1))
        # the new pictures drawn beside the stretch must look like the old ones, or the change is longer than said and the join would show
        for (i, a), (_, b) in zip(pictures(old, at, at + len(np_)), pictures(new)):
            if i not in change and differs(a, b) >= 1:
                stop(f'picture {i} ({float(i / rate):.2f} s) lies outside {first} to {last} but has changed too: take a longer stretch')
        if (first and at == first) or (last < n - 1 and at + len(np_) - 1 == last):
            stop('draw a few pictures more on both sides of the stretch, so the join can be checked')
    if not change:
        print('NOTE: no picture differs enough to be seen; if one should, the change did not reach this film')
    ends = starts[1:] + [n]
    touched, runs = [(a, b) for a, b in zip(starts, ends) if any(i in change for i in range(a, b))], []
    for a, b in touched:
        if runs and runs[-1][1] == a:
            runs[-1][1] = b
        else:
            runs.append([a, b])
    tmp, parts = tempfile.mkdtemp(), {}
    key = {'color_range': 'range', 'color_space': 'colorspace', 'color_transfer': 'color_trc', 'color_primaries': 'color_primaries'}
    tag = dict(l.split('=') for l in tags.split())
    look = ':'.join(f'{key[k]}={v}' for k, v in tag.items() if k in key and v not in ('unknown', 'unspecified', 'N/A'))
    like = ['-vf', ','.join(['setsar=' + tag['sample_aspect_ratio'].replace(':', '/')] * (tag['sample_aspect_ratio'] != 'N/A') + ['setparams=' + look] * bool(look)) or 'null']
    def pack(part, preset, crf, place):
        return subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{w}x{h}', '-r', str(rate), '-i', '-', *like, '-c:v', 'libx264', '-preset', preset, '-crf', crf, '-pix_fmt', 'yuv420p', *place, part], stdin=subprocess.PIPE)

    # a block must carry the same settings as the film around it: found with two empty pictures
    for preset, crf in how(pk):
        for place in ([], ['-chroma_sample_location', tag['chroma_location']]):
            pack(f'{tmp}/try.mp4', preset, crf, place).communicate(bytes(w * h * 3))
            if packets(f'{tmp}/try.mp4')[1].codec_context.extradata == s.codec_context.extradata:
                break
        else:
            continue
        break
    else:
        stop('the film was packed with other settings than our workflows use: it can not be joined without packing all of it again')
    for a, b in runs:
        part = f'{tmp}/{a}.mp4'
        enc, fresh = pack(part, preset, crf, place), pictures(new, max(0, a - at), b - at)
        j, nf = next(fresh)
        for i, fr in pictures(old, a, b):
            while j + at < i and (x := next(fresh, None)):
                j, nf = x
            enc.stdin.write(raw(nf if i in change else fr).tobytes())
        enc.stdin.close()
        _, ps, pp = packets(part) if enc.wait() == 0 else stop('packing failed')
        if len(pp) != b - a or ps.codec_context.extradata != s.codec_context.extradata:
            stop(f'{len(pp)} pictures packed, not {b - a}, or with other settings')
        parts[a] = [(i + a, k, d) for i, k, d in pp]
    keep, final = lambda i: not any(a <= i < b for a, b in runs), []
    block = {}
    for i, k, d in pk:                             # stored order: a block's packets follow its first picture
        cur = i if k else cur
        if i < cur:
            stop('the blocks of this film lean on each other')
        block.setdefault(cur, []).append((i, k, d))
    for a in starts:
        if keep(a):
            final += block[a]
        elif a in parts:
            final += parts[a]
    src = av.open(new if sound == 'new' else old)
    o = av.open(out, 'w', options={'movflags': '+faststart'})
    vs = o.add_stream_from_template(s)
    as_ = o.add_stream_from_template(src.streams.audio[0]) if src.streams.audio else None
    late = max(j - i for j, (i, _, _) in enumerate(final))          # how far a picture is stored behind its place
    tb, both = 1 / rate, []
    for j, (i, k, d) in enumerate(final):
        q = av.Packet(d)
        q.stream, q.time_base, q.pts, q.dts, q.duration, q.is_keyframe = vs, tb, i, j - late, 1, k
        both.append((float((j - late) * tb), 0, q))
    if as_:
        for q in src.demux(src.streams.audio[0]):
            if q.size:
                both.append((float(q.dts * q.time_base), 1, q))
                q.stream = as_
    for _, _, q in sorted(both, key=lambda x: x[:2]):
        o.mux(q)
    o.close()
    check(old, new, out, change, runs, rate, n, at, sound)


def check(old, new, out, change, runs, rate, n, at, sound):
    same = worst = 0
    outside, fresh = 0, pictures(new)
    j, nf = next(fresh)
    count = 0
    for (i, a), (_, b) in zip(pictures(old), pictures(out)):
        count += 1
        if not any(x <= i < y for x, y in runs):
            outside += 1
            same += hashlib.md5(raw(a).tobytes()).digest() == hashlib.md5(raw(b).tobytes()).digest()
            continue
        if i in change:
            while j + at < i:
                j, nf = next(fresh)
            a = nf
        worst = max(worst, differs(a, b))
    ff = lambda p, *x: subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, *x, '-'])
    a1, a2 = (hashlib.sha256(ff(p, '-map', '0:a?', '-c', 'copy', '-f', 'adts')).hexdigest() for p in (new if sound == 'new' else old, out))
    list_ = sorted(change)
    spans = [[x, x] for x in list_[:1]]
    for x in list_[1:]:
        if x - spans[-1][1] <= rate / 4:
            spans[-1][1] = x
        else:
            spans.append([x, x])
    print('CHANGED:', ', '.join(f'{float(x / rate):.2f} to {float((y + 1) / rate):.2f} s' for x, y in spans) or 'no picture')
    print(f'JOINED: {count} of {n} pictures; {same} of {outside} outside the packed blocks identical; {n - outside} packed again, furthest from its source {worst:.2f} (a visible change is 1); sound {"new" if sound == "new" else "old"}, {"identical" if a1 == a2 else "CHANGED"}')
    if count != n or same != outside or worst >= 1 or a1 != a2:
        os.remove(out)
        stop('the joined film is not the old film with only the new pictures in it')
    print(f'ALL ELSE IDENTICAL: yes. OLD sha256 {hashlib.sha256(open(old, "rb").read()).hexdigest()[:16]} -> NEW sha256 {hashlib.sha256(open(out, "rb").read()).hexdigest()[:16]}')


if __name__ == '__main__':
    args = sys.argv[1:]
    snd = 'old'
    if '--sound' in args:
        k = args.index('--sound')
        snd = args[k + 1]
        del args[k:k + 2]
    if len(args) not in (3, 6) or (len(args) == 6 and snd == 'new'):
        sys.exit(__doc__)
    main(*args[:3], *map(int, args[3:]), sound=snd)

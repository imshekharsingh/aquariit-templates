# Kit proof: missing pieces, side by side with Ref 42 (study session, 12 Dec 2026)

Brief step 4 asks for each missing piece to be built in the shared kit and proven on a 3-second clip side by side with the matching Ref 42 moment,
picture and sound, with the cost of each clip asked first. This study session was told to change no gate and no rulebook and to build no reels, and
it has no render budget. So: the SOUND pieces are proven here offline (synthesised in a scratch script, compared on spectrograms against the Ref 42
WAV, no change to scripts/showreel/sound.py); the PICTURE pieces are specified with their side-by-side target and a cost line for the owner chat to
ask the client.

## Proven offline: sound

Proof image: review/refs/ref-42/spectra/proof-droplet-and-rise-side-by-side.png (four rows: Ref 42 8.5-9.6 s, ours; Ref 42 55.8-56.8 s, ours).

| piece | Ref 42 moment | result | what still differs |
|---|---|---|---|
| droplet x2 + glass fall | M08 8.905-9.60 s | MATCHES in timing and pitch: plip 2.28 -> 2.50 kHz (35 ms glide), second plip 2.05 -> 2.18 kHz 50 ms later, 8 partials falling 4.0 -> 1.48 kHz entering every 35 ms, ringing out | Ref 42's partials ring a little longer (to the 9.6 s edge) and its top partials reach 8 kHz faintly; ours stops at 4 kHz. Needs a listen with the voice mixed in. |
| turn (section rise) | M44 56.00-56.30 s | MATCHES in shape: one arc 0.9 -> 3.45 kHz in 90 ms, curving down to 1.5 kHz by 250 ms, harmonics at 2x and 3x as Ref 42 shows | Our tail holds flat after 0.25 s and stops at 0.4 s; Ref 42 fades fully by 0.3 s. Shorten the tail (tau 50 ms) before use. |

Recipe code (offline, study only; to be ported to sound.py as new cue kinds only after the client's yes, each as its own seeded kind so old reels
render the same):

```python
SR = 48000
def droplet(f0=2280, f1=2500, glide=.035, dur=.16, tau=.03, h2=.06, g=1):
    n = int(dur*SR); t = np.arange(n)/SR
    f = f0 + (f1-f0)*(1-np.exp(-t/(glide/3)))            # fast upward glide that settles
    ph = 2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph) + h2*np.sin(2*ph)) * np.exp(-t/tau) * np.clip(t/.002, 0, 1) * g

def glass_fall(top=4000, bottom=1480, steps=8, gap=.035, ring=.18, dur=.6, g=1):
    n = int(dur*SR); t = np.arange(n)/SR; m = np.zeros(n)
    for j, f in enumerate(np.geomspace(top, bottom, steps)):
        tj = np.clip(t - j*gap, 0, None)
        m += np.sin(2*np.pi*f*t + j) * (t >= j*gap) * np.clip(tj/.003, 0, 1) * np.exp(-tj/ring) * (.6 + .4*j/steps)
    return m/steps*2*g

def turn(g=1):   # once per reel, on the section change
    n = int(.40*SR); t = np.arange(n)/SR
    up = 900*(3450/900)**np.sin(np.clip(t/.09, 0, 1)*np.pi/2)
    dn = 3450*(1500/3450)**(np.clip((t-.09)/.16, 0, 1)**1.6)
    ph = 2*np.pi*np.cumsum(np.where(t < .09, up, dn))/SR
    return (np.sin(ph) + .35*np.sin(2*ph) + .15*np.sin(3*ph)) * np.clip(t/.004, 0, 1) * np.exp(-np.clip(t-.09, 0, None)/.05) * g
```

Placement rule of thumb from Ref 42 (study note, not a rule): droplet onset = contact frame - 60 ms; glass fall 0.1-0.2 s after contact, in the
voice gap; peaks 10-20 dB under the voice peak (the turn at the voice peak).

Not yet proven: the step-pop series (3.40 s), the tick train (64.9 s), the sparkle (32.7 s): their recipes are in design-language.md; they
are close to our existing blip/tick with pitch steps.

## To prove on a 3 s clip (picture): needs the client's yes on cost

Each clip: one small scene from the starter, one Draft (no render), shown side by side with the Ref 42 strip named, at full speed with sound.
Estimate per clip about $1-2 of builder time (Sonnet builder) plus one Opus look at the side-by-side; all five about $6-9. The owner chat asks.

| # | piece | kit home | side-by-side target | done when |
|---|---|---|---|---|
| P1 | inner world: orbit + live chart inside a card | PK.orbit, PK.liveGraph (new) | M05 5.6-6.4 s (strip: sheet frames 5.60-6.40) | the body orbits a dashed ellipse at about 1 turn / 2.5 s and the chart keeps drawing through a 2 s hold |
| P2 | scrolling text inside a window, current line lit | PK.scrollText (new) | M14/M19 (teleprompter 18.2-20.0 s, 24.1-25.8 s) | a line rises about every 0.5 s, current line white, others grey, clipped by the window |
| P3 | shed the frame: chat card -> own window -> icon, inner world never stops | PK.morph + new "shed" | M07 7.20-8.27 s (strip5) | chrome fades up in 8 frames while the inner orbit keeps moving; icon grows from below with a warm glow |
| P4 | ground light that follows the hero | PL.ground option follow (new) | M07-M08 7.4-9.3 s | the ground's brightest point stays within 5 % of the hero centre, lag 2-4 frames |
| P5 | drawn dashed path + promised slot + droplet before touch | PL.travel option path (new) + droplet cue | M08 8.53-9.60 s (strip2) | path drawn before the flight, contact = burst frame, droplet 60 ms before contact, glass fall after |

Ground rule 8 holds for all of them: a piece that misbehaves is fixed, never switched off.

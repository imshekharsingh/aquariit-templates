// Motion floor (client, 19 Dec 2026 on Turns Out parking-signs graded 43: "I don't think it should get more than 40. Looks like all of our reels are
// just reducing their motion and no clear improvements"; design/core.md principle 5, design/grade-sheet.md "Motion floor").
// After the 18 Dec pace map, still share rose from 0.06-0.11 (web 76/78/79, tech skydive) to 0.27-0.38 (web 81/82, tech safari-dark), and
// parking-signs moved at a 0.75 s median (Ref 42 0.37 s, Ref 48 0.50 s). The references the client rates high run 2.5-4.3 picture actions a second,
// median move 0.43-0.53 s, still share about 0.06. A draft that misses ANY line of the floor cannot be graded 40/50 or more.
// Reads the draft's LAB lines from its review file (the lab writes them on every draft): "still share X", "against Y picture actions",
// "median move Z s" (OWNERCHECK N7). Missing numbers = not measured = the floor is not met (paste the draft run's LAB lines into the review file).
export const FLOOR = { still: 0.15, move: 0.55, actions: 2.5 };
const last = (text, re) => { let m, v = null; const g = new RegExp(re.source, 'g'); while ((m = g.exec(text))) v = +m[1]; return v; };
export function readLab(text) {
  return { still: last(text, /still share ([0-9]*\.?[0-9]+)/), actions: last(text, /against ([0-9]*\.?[0-9]+) picture actions/), move: last(text, /median move ([0-9]*\.?[0-9]+) s/) };
}
export function motionFloor(text) {
  const m = readLab(text || ''), bad = [];
  if (m.still == null) bad.push('still share not measured'); else if (m.still > FLOOR.still) bad.push(`still share ${m.still} (floor ${FLOOR.still} or less; references ~0.06)`);
  if (m.move == null) bad.push('median move not measured'); else if (m.move > FLOOR.move) bad.push(`median move ${m.move} s (floor ${FLOOR.move} s or quicker; Ref 42 0.37 s)`);
  if (m.actions == null) bad.push('picture actions not measured'); else if (m.actions < FLOOR.actions) bad.push(`${m.actions} picture actions a second (floor ${FLOOR.actions} or more)`);
  return { ok: bad.length === 0, bad, m };
}

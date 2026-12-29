// Copy to reels/<name>.js. u = seconds in sir's recording. See example-expired-goods.js for finished scenes.
const CUTS = { hook: .3, main: 2.3, end: 5 };        // when each part starts; 'end' = where the reel stops
const ids = Object.keys(CUTS), CLIPS = Object.fromEntries(ids.slice(0, -1).map((k, i) => [k, [CUTS[k], CUTS[ids[i + 1]]]]));
const CAP = [[.3, 'पहली *line*'], [2.3, 'दूसरी *line*']];   // approved captions, *word* = highlighted
const NAVY = null;                                    // [from, to] seconds for one dramatic dark part, or null
const voice = (id, draw) => ({ id, clip: CLIPS[id], dur: CLIPS[id][1] - CLIPS[id][0], enter: 'cut', draw(t, d, T) { const u = clamp(t, 0, d - .001) + CLIPS[id][0], navy = NAVY ? P(u, NAVY[0], .45, 'inOut') - P(u, NAVY[1], .45, 'inOut') : 0;
  TAKE = { u, navy, out: P(u, CLIPS[id][1] - .2, .2, 'in'), zoom: 1.02 + .015 * Math.sin(u * .4) }; this.dark = navy > .5; draw(this.V, u, T, d); g.globalAlpha = 1; captions(CAP, u, 1510); TAKE = null } });
const REEL = { name: '_template', tag: 'GST', coverAt: 1.6, voice: true,
  scenes: [
    voice('hook', (V, u) => { presenter(V, { behind() { line('HOOK लाइन', 525, 500, 150, u, .4, { mark: true, align: 'center' }) } }) }),
    voice('main', (V, u) => { presenter(V, { behind() { tile('factory', 525, 480, u, 2.4, { s: 1.5 }) } }); tile('chips', 200, 560, u, 2.7, { label: 'Chips' }) })
  ],
  cues: [['hook', .5, 'swipe', .5], ['main', 2.4, 'pop', .6]],   // scene, time, sound, volume
  bed: ['main'] };                                    // music turns hopeful here

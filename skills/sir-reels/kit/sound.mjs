// Sound effects and music bed, generated here so there is no music copyright to worry about.
export function makeSound(info, musicGain = 1) {
const SR = 48000, N = Math.round(info.dur * SR), A = new Float32Array(N); let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 1073741823 - 1;
const add = (t, d, f) => { const s = Math.round(t * SR); let lp = 0; for (let i = 0; i < d * SR && s + i < N; i++) { const x = i / SR; const n = rnd(); lp += .12 * (n - lp); A[s + i] += f(x, n, lp) } };
const S = Math.sin, E = Math.exp, tau = Math.PI * 2;
const fx = {
  thud: (t, v) => add(t, .4, (x, n, l) => v * .7 * (S(tau * (55 * x + 3 * (1 - E(-x * 30)))) * E(-x * 12) + l * E(-x * 30))),
  stamp: (t, v) => add(t, .5, (x, n, l) => v * (.8 * S(tau * (48 * x + 4 * (1 - E(-x * 35)))) * E(-x * 9) + .5 * n * E(-x * 70) + l * E(-x * 20))),
  whoosh: (t, v) => add(t, .45, (x, n, l) => v * .9 * l * S(Math.PI * x / .45) ** 2), swipe: (t, v) => add(t, .3, (x, n, l) => v * .28 * (n - l) * S(Math.PI * x / .3) ** 2),
  pop: (t, v) => add(t, .16, x => v * .4 * S(tau * (420 * x + 900 * x * x)) * E(-x * 28)), tick: (t, v) => add(t, .2, x => v * .3 * (S(tau * 1250 * x) + .5 * S(tau * 1870 * x)) * E(-x * 35)),
  low: (t, v) => add(t, .9, x => v * .35 * S(tau * (150 * x - 45 * x * x)) * S(Math.PI * x / .9)), swell: (t, v) => [220, 277.2, 329.6, 440].forEach(f => add(t, 2.2, x => v * .11 * S(tau * f * x) * Math.min(1, x * 12) * E(-x * 1.8))),
  rattle: (t, v) => { for (let i = 0; i < 6; i++) add(t + i * .07, .06, (x, n) => v * .35 * n * E(-x * 90)) }, unlock: (t, v) => { add(t, .08, (x, n) => v * .5 * n * E(-x * 80)); add(t + .09, .7, x => v * .25 * (S(tau * 880 * x) + S(tau * 1318.5 * x)) * E(-x * 6)) },
  alert: (t, v) => [0, .16].forEach(o => add(t + o, .25, x => v * .3 * S(tau * 660 * x) * E(-x * 14))), send: (t, v) => add(t, .28, x => v * .35 * S(tau * (600 * x + 1500 * x * x)) * E(-x * 10))
};
for (const [t, k, v] of info.sfx) fx[k](t, v);
const beds = { tense: [[110, 130.8, 164.8], [98, 123.5, 146.8]], hope: [[130.8, 164.8, 196], [146.8, 174.6, 220], [110, 130.8, 164.8], [87.3 * 1.5, 174.6, 220]] };
for (const [a, z, k] of info.music) { const ch = beds[k]; for (let t = a, i = 0; t < z; t += 2, i++) { const d = Math.min(2.3, z - t), c = ch[i % ch.length];
  c.forEach(f => add(t, d, x => musicGain * .05 * (S(tau * f * x) + .4 * S(tau * f * 2.003 * x)) * Math.min(1, x * 4, (d - x) * 4)));
  for (let j = 0; j < 8; j++) if (t + j * .25 < z) { const f = c[(j * 2) % 3] * 2; add(t + j * .25, .24, x => musicGain * .06 * S(tau * f * x) * E(-x * 14) * Math.min(1, x * 300)) } } }
const peak = A.reduce((m, x) => Math.max(m, Math.abs(x)), 0), wav = Buffer.alloc(44 + N * 2);
wav.write('RIFF'); wav.writeUInt32LE(36 + N * 2, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(SR, 24); wav.writeUInt32LE(SR * 2, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(N * 2, 40);
for (let i = 0; i < N; i++) wav.writeInt16LE(Math.round(Math.tanh(A[i] / peak * 1.3) / Math.tanh(1.3) * 27000), 44 + i * 2);
return wav;
}

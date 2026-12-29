// CMU発音辞書 → CZ式の発音記号。使い方: node make_dict.mjs <cmu index.js> <出力txt>
import fs from 'fs'; import path from 'path';
const { dictionary } = await import(path.resolve(process.argv[2]));
const M = { AA:'a',AE:'@',AH:'u',AO:'9',AW:'8',AY:'I',EH:'e',ER:'3',EY:'A',IH:'i',IY:'E',OW:'O',OY:'Q',UH:'6',UW:'o',HH:'h',JH:'j' };
const out = [];
for (const [w, p] of Object.entries(dictionary)) {
  if (!/^[a-z][a-z'-]*$/.test(w) && !/^'[a-z]+$/.test(w)) continue;
  out.push(w + ' ' + p.split(' ').map(x => x === 'AH0' ? 'x' : (M[x.replace(/\d/, '')] || x.toLowerCase())).join('.'));
}
fs.writeFileSync(process.argv[3], out.join('\n')); console.log(out.length);

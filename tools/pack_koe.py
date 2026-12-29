"""UTAU音源フォルダ → .koe（@onjmin/koe 形式）
使い方: python3 pack_koe.py <wavのあるフォルダ> <oto.iniのあるフォルダ> <出力.koe>
同じwavから切り出す区間の重なりは1回だけ書き込み、ファイルを小さくする。
"""
import sys, os, json, struct, wave, pathlib
import numpy as np
from scipy.signal import resample_poly
FS = 48000
ms = lambda v: int(round(v / 1000 * FS))

def read(p):
    w = wave.open(str(p)); n = w.getnframes(); ch = w.getnchannels(); assert w.getsampwidth() == 2, p
    x = np.frombuffer(w.readframes(n), '<i2').astype(float).reshape(-1, ch).mean(1)
    r = w.getframerate(); assert r == 44100, (p, r)
    return resample_poly(x, 160, 147)

def frq(p):
    if not p.exists(): return None
    b = p.read_bytes()
    if b[:8] != b'FREQ0003': return None
    hop = struct.unpack_from('<i', b, 8)[0]; a = np.frombuffer(b, '<f8', offset=40, count=(len(b) - 40) // 16 * 2).reshape(-1, 2)
    return hop / 44100 * 1000, a

def main(wavroot, otoroot, out):
    ph, chunks, pos, short, skipped = {}, [], 0, [], []
    for ini in sorted(pathlib.Path(otoroot).rglob('oto.ini')):
        d = pathlib.Path(wavroot) / ini.parent.relative_to(otoroot); by = {}
        for l in ini.read_text('cp932').splitlines():
            if '=' not in l: continue
            w, r = l.strip().split('=', 1); a, *v = r.split(','); by.setdefault(w, []).append((a or w[:-4], [float(x or 0) for x in v]))
        for w, es in by.items():
            if not (d / w).exists(): skipped.append(w); continue
            x = read(d / w); f = frq(d / (w[:-4] + '_wav.frq')); segs = []
            for a, (off, con, cut, pre, ov) in es:
                s = min(max(ms(off), 0), len(x)); e = s + ms(-cut) if cut < 0 else len(x) - ms(cut); e = min(max(e, s), len(x))
                if e - s < 4096: short.append(a); e = min(len(x), s + 4200)   # worldline の下限
                p = 0
                if f:
                    k0, k1 = int((off + max(pre, con)) / f[0]), int(e / FS * 1000 / f[0]) + 1; q = f[1][k0:k1]; q = q[q[:, 0] > 0]
                    if len(q): p = float(np.average(q[:, 0], weights=np.maximum(q[:, 1], 1e-6)))
                segs.append((s, e, a, pre, con, ov, p))
            segs.sort(); runs = []
            for s, e, *_ in segs:
                if runs and s <= runs[-1][1]: runs[-1][1] = max(runs[-1][1], e)
                else: runs.append([s, e])
            base = []
            for s, e in runs:
                y = x[s:e]; y = np.clip(np.round(y - y.mean()), -32768, 32767).astype('<i2').tobytes(); base.append((s, e, pos)); chunks.append(y); pos += len(y)
            for s, e, a, pre, con, ov, p in segs:
                o = next(b + (s - bs) * 2 for bs, be, b in base if bs <= s and e <= be); L = e - s
                assert a not in ph, a
                ph[a] = dict(offset=o, length=L, pre=min(max(ms(pre), 0), L), overlap=min(max(ms(ov), 0), L), consonant=min(max(ms(con), 0), L), pitch=round(p, 2))
    j = json.dumps(dict(sampleRate=FS, referencePitch=220, phonemes=ph), ensure_ascii=False, separators=(',', ':')).encode()
    with open(out, 'wb') as g:
        g.write(b'KOE\0' + struct.pack('<I', len(j)) + j)
        for c in chunks: g.write(c)
    print(out, len(ph), '音素', os.path.getsize(out) / 1e6, 'MB / 短い', short, '/ wavなし', skipped)
main(*sys.argv[1:4])

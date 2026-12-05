# -*- coding: utf-8 -*-
"""Hazir bir videonun yalniz ilk slayt anlatimini yeniler; gerisini yeniden kodlamadan kopyalar.

    python tools/video/giris_degistir.py 02 agt:05 ...

Kayitli anlatimin (tools/video/<on_ek>NN.json) ilk slayt metniyle yeni ses uretilir. Eski videoda ikinci
slaytin basladigi an sahne degisiminden bulunur. Yeni giris = baslik karesi + yeni ses; ardindan eski videonun
ikinci slayttan sonraki ilk anahtar kareye kadarki kismi yeniden kodlanir, kalan kisim akis kopyasiyla eklenir.
YouTube metnindeki zaman damgalari aradaki fark kadar kaydirilir. Eski video .eski.mp4 olarak saklanmaz.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ds_bolum as d  # noqa: E402
import make_video as m  # noqa: E402

ff = m.ffmpeg()
GAP = 0.8                      # slayt sonu sessizligi (compose ile ayni)


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])
    return r


def scene_times(mp4, limit):
    r = subprocess.run([ff, '-hide_banner', '-t', str(limit), '-i', mp4, '-vf', "select='gt(scene,0.05)',showinfo",
                        '-an', '-f', 'null', '-'], capture_output=True, text=True)
    return [float(x) for x in re.findall(r'pts_time:([0-9.]+)', r.stderr)]


def keyframes(mp4, start, span=30):
    r = subprocess.run([ff, '-hide_banner', '-ss', str(start), '-t', str(span), '-skip_frame', 'nokey', '-i', mp4,
                        '-vf', 'showinfo', '-an', '-f', 'null', '-'], capture_output=True, text=True)
    return [start + float(x) for x in re.findall(r'pts_time:([0-9.]+)', r.stderr)]


def hms(t):
    t = int(round(t))
    return '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else '%d:%02d' % (t // 60, t % 60)


def parse(t):
    p = [int(x) for x in t.split(':')]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def one(arg):
    course, nn = (arg.split(':') + [None])[:2] if ':' in arg else ('ds', arg)
    nn = nn.zfill(2) if nn.isdigit() else nn
    d.use(course)
    cfg = json.load(open(os.path.join(HERE, '%s%s.json' % (d.C['prefix'], nn)), encoding='utf-8'))
    base = os.path.splitext(os.path.basename(cfg['deck']))[0]
    mp4 = os.path.join(d.DEST, base + '.mp4')
    txt = os.path.join(d.DEST, base + '.txt')
    seg0 = cfg['segments'][0]
    assert 'text' in seg0, 'ilk slayt adimli'
    tmp = tempfile.mkdtemp(prefix='giris_')
    try:
        # 1) eski ilk slaytin bitisi: ilk sahne degisimi
        sc = [t for t in scene_times(mp4, 120) if t > 2]
        t1 = sc[0]
        # 2) yeni ses
        m.tts({'voice': cfg['voice'], 'segments': [{'slide': 1, 'text': seg0['text']}]}, tmp)
        wav = os.path.join(tmp, 'g.wav')
        run([ff, '-y', '-i', os.path.join(tmp, 'seg_000.mp3'), '-af', 'apad=pad_dur=%.3f' % GAP,
             '-ar', '24000', '-ac', '1', wav])
        new1 = m.wav_len(wav)
        # 3) baslik karesi
        png = os.path.join(tmp, 'k.png')
        run([ff, '-y', '-ss', '1', '-i', mp4, '-frames:v', '1', png])
        # 4) kesim noktasi: t1'den sonraki ilk anahtar kare
        k = [x for x in keyframes(mp4, t1) if x >= t1 - 0.01]
        cut = k[0] if k else None
        enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage', '-crf', '20', '-pix_fmt', 'yuv420p',
               '-r', '30', '-video_track_timescale', '15360', '-c:a', 'aac', '-b:a', '128k', '-ar', '24000', '-ac', '1',
               '-threads', '2']
        # A: yeni giris + eski videonun t1..cut parcasi (yeniden kodlanir)
        a = os.path.join(tmp, 'a.mp4')
        low = getattr(subprocess, 'BELOW_NORMAL_PRIORITY_CLASS', 0)
        if cut - t1 < 0.1:
            # kodlayici sahne degisiminde anahtar kare koymus: eski parcaya gerek yok
            cut = t1
            run([ff, '-y', '-loop', '1', '-t', '%.3f' % new1, '-i', png, '-i', wav, '-vf', 'scale=1920:1080,setsar=1',
                 '-shortest'] + enc + [a], creationflags=low)
        else:
            fc = ('[0:v]scale=1920:1080,fps=30,format=yuv420p,setsar=1[v0];[2:v]fps=30,format=yuv420p,setsar=1[v1];'
                  '[1:a]aformat=sample_rates=24000:channel_layouts=mono[a0];[3:a]aformat=sample_rates=24000:channel_layouts=mono[a1];'
                  '[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]')
            run([ff, '-y', '-loop', '1', '-t', '%.3f' % new1, '-i', png, '-i', wav,
                 '-ss', '%.3f' % t1, '-to', '%.3f' % cut, '-i', mp4, '-ss', '%.3f' % t1, '-to', '%.3f' % cut, '-i', mp4,
                 '-filter_complex', fc, '-map', '[v]', '-map', '[a]'] + enc + [a], creationflags=low)
        # B: kalan kisim, akis kopyasi
        b = os.path.join(tmp, 'b.mp4')
        # akis kopyasi en yakin onceki anahtar kareden baslar: yuvarlama onceki kareye dusmesin diye kucuk pay
        run([ff, '-y', '-ss', '%.3f' % (cut + 0.02), '-i', mp4, '-c', 'copy', '-avoid_negative_ts', 'make_zero', b])
        lst = os.path.join(tmp, 'l.txt')
        open(lst, 'w').write("file 'a.mp4'\nfile 'b.mp4'\n")
        out = os.path.join(tmp, 'yeni.mp4')
        run([ff, '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out], cwd=tmp)
        old_total, new_total = m.dur(mp4), m.dur(out)
        delta = new1 - t1
        if abs((new_total - old_total) - delta) > 1.0:
            raise SystemExit('%s: sure tutmuyor (eski %.1f, yeni %.1f, beklenen fark %.1f)' % (base, old_total, new_total, delta))
        shutil.move(out, mp4)
        # 5) YouTube metni: ilk isaretten sonrakileri kaydir
        lines = open(txt, encoding='utf-8').read().split('\n')
        i0 = lines.index('Bölümler') + 1
        for i in range(i0 + 1, len(lines)):
            mo = re.match(r'^(\d+(?::\d\d){1,2}) (.*)$', lines[i])
            if not mo:
                break
            lines[i] = '%s %s' % (hms(parse(mo.group(1)) + delta), mo.group(2))
        open(txt, 'w', encoding='utf-8').write('\n'.join(lines))
        print('%s: giris %.1f sn -> %.1f sn, kesim %.1f, video %s' % (base, t1, new1, cut, hms(new_total)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        one(a)

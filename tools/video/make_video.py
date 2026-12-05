# -*- coding: utf-8 -*-
"""Bir sunumdan anlatimli video: slayt goruntuleri + sentez ses + konusan resim (SadTalker) + birlestirme.

    python tools/video/make_video.py tools/video/ds_ch01_pilot.json shots    # slayt PNG'leri
    python tools/video/make_video.py tools/video/ds_ch01_pilot.json tts      # her parca icin MP3 (edge-tts)
    python tools/video/make_video.py tools/video/ds_ch01_pilot.json compose  # MP4 (avatar varsa sag sutunda)
    python tools/video/make_video.py tools/video/ds_ch01_pilot.json avatar   # SadTalker -> avatar.mp4, sonra yine compose
    (SadTalker ortami bir kez: sh tools/video/setup_sadtalker.sh)

Ciktilar tools/video/build/<json adi>/ altinda. Avatar videosu (SadTalker) ayri bir Python 3.10 ortaminda
uretilir ve build/<ad>/avatar.mp4 olarak konur; yoksa duragan profil fotografi kullanilir.
JSON alanlari: deck, voice, segments; istege bagli layout ("side" | "full"), avatar (false = resim yok),
avatar_size, gap_step, gap_slide. Adimli slaytta segment {"slide": n, "steps": [...]}: her adim ayri goruntu ve ses.
Video 1920x1080, slayt 1440x1080 (4:3). compose ayrica bolumler.txt (slayt baslangic zamanlari) yazar.
"""
import functools
import http.server
import json
import os
import subprocess
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.stdout.reconfigure(encoding='utf-8')


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def serve():
    H = http.server.SimpleHTTPRequestHandler
    H.extensions_map.update({'.html': 'text/html; charset=utf-8', '.js': 'application/javascript; charset=utf-8',
                             '.css': 'text/css; charset=utf-8'})
    H.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=REPO))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def items(cfg):
    """Anlatim parcalari: adimsiz slayt bir parca; adimli slaytta her adim ayri parca (o adim ekrandayken okunur).
    JSON'da segment ya {"slide": n, "text": "..."} ya da {"slide": n, "steps": ["...", ...]}."""
    out = []
    for seg in cfg['segments']:
        if 'steps' in seg:
            n = len(seg['steps'])
            for k, text in enumerate(seg['steps'], 1):
                out.append({'slide': seg['slide'], 'step': k, 'text': text, 'last': k == n})
        else:
            out.append({'slide': seg['slide'], 'step': 0, 'text': seg['text'], 'last': True})
    return out


JUMP = "(i)=>{const j=document.getElementById('ds-deck-jump');j.value=String(i);j.dispatchEvent(new Event('change'))}"
NEXT_STEP = "()=>{const b=document.querySelector('.ds-deck__slide.is-active .ds-deck__stepnav [data-step=\"1\"]');if(b)b.click();return !!b}"
STEP_NOW = "()=>{const c=document.querySelector('.ds-deck__slide.is-active .ds-deck__stepcount');return c?c.textContent:''}"


def shots(cfg, out):
    from playwright.sync_api import sync_playwright
    srv = serve()
    url = 'http://127.0.0.1:%d/%s' % (srv.server_address[1], cfg['deck'])
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        pg = b.new_page(viewport={'width': 900, 'height': 700}, device_scale_factor=1.8, color_scheme='light')
        # Dosyalari yerel sunucudan degil dogrudan diskten ver: antivirus yerel HTTP baglantisini tarayip
        # buyuk sayfalari yarida kesiyordu (slayt menusu gelmiyor, sunum baslamiyordu).
        import mimetypes
        import urllib.parse
        base = 'http://127.0.0.1:%d/' % srv.server_address[1]

        def from_disk(route):
            rel = urllib.parse.unquote(urllib.parse.urlparse(route.request.url).path).lstrip('/')
            f = os.path.join(REPO, rel)
            if not os.path.isfile(f):
                return route.fulfill(status=404, body='')
            ct = mimetypes.guess_type(f)[0] or 'application/octet-stream'
            if ct.startswith('text/') or ct in ('application/javascript', 'application/json'):
                ct += '; charset=utf-8'
            route.fulfill(path=f, content_type=ct)
        pg.route(base + '**', from_disk)
        for attempt in range(20):                       # yerel sunucuda baglanti ara sira kopuyor: yeniden dene
            try:
                pg.goto(url, wait_until='networkidle')
            except Exception as e:
                print('yukleme hatasi:', e)
            if pg.locator('#ds-deck-jump option').count():
                break
            pg.wait_for_timeout(2000 + 500 * attempt)
        else:
            sys.exit('sunum yuklenemedi: ' + url)
        # sunum cubugu, ilerleme cizgisi, adim dugmeleri ve gecis animasyonlari goruntuye girmesin
        pg.add_style_tag(content='.ds-deck__bar,.ds-deck__progress{display:none!important}'
                                 '.ds-deck__stepnav{visibility:hidden!important}'
                                 '*{transition:none!important;animation:none!important}')
        pg.mouse.move(1, 1)
        cur = (None, 0)
        for i, it in enumerate(items(cfg)):
            if it['slide'] != cur[0]:
                pg.evaluate(JUMP, it['slide'] - 1)      # slayta gidince adim 1'e doner
                cur = (it['slide'], 1)
            while it['step'] > cur[1]:
                if not pg.evaluate(NEXT_STEP):
                    sys.exit('slayt %d: adim dugmesi yok' % it['slide'])
                cur = (cur[0], cur[1] + 1)
            if it['step']:
                now = pg.evaluate(STEP_NOW)
                if not now.startswith('Adım %d /' % it['step']) and not now.startswith('Step %d /' % it['step']):
                    sys.exit('slayt %d adim %d: sunum "%s" gosteriyor' % (it['slide'], it['step'], now))
            pg.wait_for_timeout(250)
            f = os.path.join(out, 'img_%03d.png' % i)
            pg.locator('#ds-deck-stage').screenshot(path=f)
        print(len(items(cfg)), 'goruntu')
        b.close()
    srv.shutdown()


def tts(cfg, out):
    import asyncio
    import edge_tts
    voice = cfg.get('voice', 'en-US-AndrewNeural')
    sem = asyncio.Semaphore(4)
    # AVG antivirus HTTPS'i araya girerek aciyor; edge-tts certifi paketini kullandigi icin AVG kokunu de ekle
    import certifi
    av = r'C:\ProgramData\AVG\Antivirus\wscert.pem'
    if os.path.exists(av):
        bundle = os.path.join(HERE, 'build', 'ca-bundle.pem')
        os.makedirs(os.path.dirname(bundle), exist_ok=True)
        orig = getattr(certifi, '_orig_where', certifi.where)    # ikinci cagrida paketi kendi uzerine yazma
        certifi._orig_where = orig
        data = open(orig(), 'rb').read() + b'\n' + open(av, 'rb').read()
        with open(bundle, 'wb') as fh:
            fh.write(data)
        certifi.where = lambda: bundle
        import edge_tts.communicate as ec
        if hasattr(ec, 'certifi'):
            ec.certifi.where = lambda: bundle
        import ssl
        for name in ('SSL_CTX', '_SSL_CTX'):
            if hasattr(ec, name):
                setattr(ec, name, ssl.create_default_context(cafile=bundle))

    async def one(i, text):
        f = os.path.join(out, 'seg_%03d.mp3' % i)
        if os.path.exists(f) and os.path.getsize(f) > 0:
            return
        async with sem:
            for attempt in range(8):
                try:
                    await edge_tts.Communicate(text, voice).save(f + '.part')
                    os.replace(f + '.part', f)
                    return
                except Exception as e:                  # ag kesintisi: bekle, yeniden dene
                    print('seg %d: %s, yeniden' % (i, e))
                    await asyncio.sleep(3 + attempt * 5)
            raise RuntimeError('seg %d uretilemedi' % i)

    async def run():
        await asyncio.gather(*(one(i, it['text']) for i, it in enumerate(items(cfg))))
    asyncio.run(run())
    print(len(items(cfg)), 'ses parcasi')


def dur(f):
    r = subprocess.run([ffmpeg(), '-i', f], capture_output=True, text=True)
    import re
    h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def wav_len(f):
    import wave
    with wave.open(f) as w:
        return w.getnframes() / w.getframerate()


def compose(cfg, out):
    ff = ffmpeg()
    its = items(cfg)
    gap_step, gap_slide = cfg.get('gap_step', 0.35), cfg.get('gap_slide', 0.8)
    # 1) her parca WAV'a (kesin sure icin), ardina sessizlik; adim icinde kisa, slayt sonunda uzun
    for g in (gap_step, gap_slide):
        f = os.path.join(out, 'sil_%d.wav' % round(g * 1000))
        subprocess.run([ff, '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(g), '-c:a', 'pcm_s16le', f],
                       capture_output=True, check=True)
    lst, vl = os.path.join(out, 'audio.txt'), os.path.join(out, 'slides.txt')
    with open(lst, 'w') as fa, open(vl, 'w') as fv:
        for i, it in enumerate(its):
            w = os.path.join(out, 'seg_%03d.wav' % i)
            if not os.path.exists(w):
                subprocess.run([ff, '-y', '-i', os.path.join(out, 'seg_%03d.mp3' % i), '-ar', '24000', '-ac', '1',
                                '-c:a', 'pcm_s16le', w], capture_output=True, check=True)
            g = gap_slide if it['last'] else gap_step
            fa.write("file 'seg_%03d.wav'\nfile 'sil_%d.wav'\n" % (i, round(g * 1000)))
            fv.write("file 'img_%03d.png'\nduration %.3f\n" % (i, wav_len(w) + g))
        fv.write("file 'img_%03d.png'\n" % (len(its) - 1))
    audio = os.path.join(out, 'narration.wav')
    subprocess.run([ff, '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'pcm_s16le', audio],
                   capture_output=True, check=True, cwd=out)
    total = wav_len(audio)
    # 2) sahne: arka plan, slayt; istenirse avatar (video ya da fotograf)
    use_avatar = cfg.get('avatar', True)
    avatar = os.path.join(out, 'avatar.mp4')
    photo = os.path.join(REPO, 'images', 'profile.jpg')
    inputs = ['-f', 'concat', '-safe', '0', '-i', vl, '-i', audio]
    if use_avatar:
        if os.path.exists(avatar):
            inputs += ['-i', avatar]
        else:
            inputs += ['-loop', '1', '-t', '%.3f' % total, '-i', photo]
    # yerlesim: 'side' = slayt solda, avatar sag sutunda; 'full' = slayt ortada tam yukseklik, avatar slaytin sag alt kosesinde
    S = cfg.get('avatar_size', 400)
    if cfg.get('layout') == 'full' or not use_avatar:
        sx, ax, ay = 240, 240 + 1440 - S - 28, 1080 - S - 28
    else:
        sx, ax, ay = 0, 1480, 620
    r = S // 2
    fc = ('color=c=0xf4f6fa:s=1920x1080:d=%.3f[bg];'
          '[0:v]scale=1440:1080:force_original_aspect_ratio=decrease,pad=1440:1080:(ow-iw)/2:(oh-ih)/2:color=0xf4f6fa[sl];'
          % total)
    if use_avatar:
        fc += ('[2:v]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,format=rgba,'
               "geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-%d,Y-%d),%d),255,0)'[av];"
               '[bg][sl]overlay=%d:0[t1];[t1][av]overlay=%d:%d:shortest=1,fps=30,format=yuv420p[v]'
               % (S, S, S, S, r, r, r - 2, sx, ax, ay))
    else:
        fc += '[bg][sl]overlay=%d:0,fps=30,format=yuv420p[v]' % sx
    mp4 = os.path.join(out, 'video.mp4')
    r = subprocess.run([ff, '-y'] + inputs + ['-filter_complex', fc, '-map', '[v]', '-map', '1:a', '-c:v', 'libx264',
                                              '-preset', cfg.get('preset', 'veryfast'), '-tune', 'stillimage', '-crf', '20',
                                              '-threads', str(cfg.get('threads', 2)),
                                              '-c:a', 'aac', '-b:a', '128k', '-t', '%.3f' % total, mp4],
                       capture_output=True, text=True,
                       # dusuk oncelik: uzun tam yukte bilgisayar donuyordu
                       creationflags=getattr(subprocess, 'BELOW_NORMAL_PRIORITY_CLASS', 0))
    if r.returncode:
        print(r.stderr[-2500:])
        sys.exit(1)
    chapters(cfg, out)
    print(mp4, '%.1f s' % total)


def chapters(cfg, out):
    """bolumler.txt: her slaytin baslangic zamani (YouTube aciklamasi icin). Yalniz <section> basliklari sayilir;
    simulasyonlarin icindeki data-title'lar slayt degildir."""
    import html
    import re
    its = items(cfg)
    gap_step, gap_slide = cfg.get('gap_step', 0.35), cfg.get('gap_slide', 0.8)
    titles = re.findall(r'<section[^>]*?data-title="([^"]*)"', open(os.path.join(REPO, cfg['deck']), encoding='utf-8').read())
    t, seen, lines = 0.0, set(), []
    for i, it in enumerate(its):
        if it['slide'] not in seen:
            seen.add(it['slide'])
            lines.append('%d:%02d %s' % (int(t) // 60, int(t) % 60, html.unescape(titles[it['slide'] - 1])))
        t += wav_len(os.path.join(out, 'seg_%03d.wav' % i)) + (gap_slide if it['last'] else gap_step)
    open(os.path.join(out, 'bolumler.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(os.path.join(out, 'bolumler.txt'), len(lines), 'slayt')


def avatar(cfg, out):
    """SadTalker ile konusan resim: profil fotografi + slayt basina ses -> avatar.mp4 (once compose calismis olmali)."""
    # Hafif calisma: her slayt parcasi ayri islenir (parca + sessizlik), iyilestirici yok, parcalar arasi
    # soguma beklemesi. Biten parca (avatar_NN.mp4) atlanir; kesintiden sonra kaldigi yerden surer.
    import glob
    import shutil
    import time
    ff = ffmpeg()
    st = os.path.join(HERE, 'build', 'sadtalker')
    py = os.path.join(st, 'venv', 'Scripts', 'python.exe')
    # SadTalker sesi eklerken PATH'te 'ffmpeg' arar
    bindir = os.path.join(st, 'bin')
    os.makedirs(bindir, exist_ok=True)
    if not os.path.exists(os.path.join(bindir, 'ffmpeg.exe')):
        shutil.copy(ff, os.path.join(bindir, 'ffmpeg.exe'))
    env = dict(os.environ, PATH=bindir + os.pathsep + os.environ['PATH'])
    # slayt basina bir parca: o slaytin ses parcalari ve araliklari (compose'un yazdigi seg_NNN.wav, sil_*.wav)
    groups = []
    for i, it in enumerate(items(cfg)):
        if not groups or groups[-1][0] != it['slide']:
            groups.append((it['slide'], []))
        g = cfg.get('gap_slide', 0.8) if it['last'] else cfg.get('gap_step', 0.35)
        groups[-1][1] += ['seg_%03d.wav' % i, 'sil_%d.wav' % round(g * 1000)]
    parts = []
    for k, (slide, files) in enumerate(groups):
        part = os.path.join(out, 'avatar_%02d.mp4' % k)
        parts.append(part)
        if os.path.exists(part):
            continue
        wav = os.path.join(out, 'part_%02d.wav' % k)
        with open(os.path.join(out, 'part.txt'), 'w') as fh:
            fh.writelines("file '%s'\n" % f for f in files)
        subprocess.run([ff, '-y', '-f', 'concat', '-safe', '0', '-i', 'part.txt', '-ar', '16000', '-ac', '1', wav],
                       capture_output=True, check=True, cwd=out)
        res = os.path.join(out, 'sadtalker', '%02d' % k)
        shutil.rmtree(res, ignore_errors=True)
        cmd = [py, 'inference.py', '--driven_audio', wav, '--source_image', os.path.join(REPO, 'images', 'profile.jpg'),
               '--result_dir', res, '--preprocess', cfg.get('preprocess', 'crop'), '--size', '256',
               '--batch_size', '1', '--still']
        if cfg.get('enhancer'):
            cmd += ['--enhancer', cfg['enhancer']]
        t0 = time.time()
        subprocess.run(cmd, cwd=os.path.join(st, 'SadTalker'), check=True, env=env)
        mp4 = [f for f in sorted(glob.glob(os.path.join(res, '**', '*.mp4'), recursive=True), key=os.path.getmtime)
               if not os.path.basename(f).startswith('temp_')][-1]
        shutil.copy(mp4, part)
        print('parca %d: %.0f s' % (k, time.time() - t0), flush=True)
        if k < len(groups) - 1:
            time.sleep(cfg.get('cooldown', 30))
    lst = os.path.join(out, 'avatar.txt')
    with open(lst, 'w') as fh:
        fh.writelines("file '%s'\n" % os.path.basename(p) for p in parts)
    subprocess.run([ff, '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-an', '-c:v', 'libx264', '-crf', '18',
                    os.path.join(out, 'avatar.mp4')], capture_output=True, check=True, cwd=out)
    print(os.path.join(out, 'avatar.mp4'))


def main():
    cfg_path, step = sys.argv[1], sys.argv[2]
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    out = os.path.join(HERE, 'build', os.path.splitext(os.path.basename(cfg_path))[0])
    os.makedirs(out, exist_ok=True)
    {'shots': shots, 'tts': tts, 'compose': compose, 'chapters': chapters, 'avatar': avatar}[step](cfg, out)


if __name__ == '__main__':
    main()

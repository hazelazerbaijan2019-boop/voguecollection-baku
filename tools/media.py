# Şablonun şəkil/videolarını @voguecollection_baku Instagram materialı ilə əvəz edir.
# Mənbə: insta voguecollection_baku 60  -> Downloads/Yuklemeler/voguecollection_baku
# İşlətmə: python3 -I tools/media.py   (yalnız media/ və manifest blur/kb dəyərlərini dəyişir)
import base64, json, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
SRC = pathlib.Path('/mnt/c/Users/User/Downloads/Yuklemeler/voguecollection_baku')
APP = next((SITE / 'assets').glob('app-*.js'))
TMP = pathlib.Path(tempfile.mkdtemp())
ESRGAN = pathlib.Path.home() / '.venvs/esrgan/bin/python'  # torch CPU venv, bax tools/upscale.py

# id: (mənbə, şaquli kəsim nöqtəsi 0=yuxarı .5=orta 1=aşağı)
# mənbə: 'VIDEOID@saniyə' (videodan kadr) və ya 'SHORTCODE_n' (jpg)
IMG = {
    # 20 gəlinlik (siluet/parça şablon datasına yaxın seçilib)
    'd01-1': ('DemwUquN6LA@4.0', .35), 'd01-2': ('DemwUquN6LA@5.6', .4),
    'd02-1': ('DekR56YN9zF@2.7', .4), 'd02-2': ('DekR56YN9zF@3.78', .4), 'd02-3': ('DekR56YN9zF@1.62', .35),
    'd03-1': ('DehS8QGtl80@6.54', .3), 'd03-2': ('DehS8QGtl80@2.18', .35),
    'd04-1': ('DeOkUa0CbEt@4.64', .35), 'd04-2': ('DeOkUa0CbEt@9.94', .35),
    'd05-1': ('DgIph_6ON5G@33.49', .35), 'd05-2': ('DgIph_6ON5G@27.67', .35),
    'd06-1': ('DgIph_6ON5G@30.58', .4), 'd06-2': ('DgIph_6ON5G@1.46', .4),
    'd07-1': ('Dg75DC7okXf@7.9', .4), 'd07-2': ('Dg75DC7okXf@14.68', .3),
    'd08-1': ('Daf0nvLiOFx@1.34', .4), 'd08-2': ('Daf0nvLiOFx@14.74', .2), 'd08-3': ('Daf0nvLiOFx@20.09', .4),
    'd09-1': ('DbGjK8CCBcI@5.59', .4), 'd09-2': ('DbGjK8CCBcI@10.07', .3), 'd09-3': ('DbGjK8CCBcI@16.78', .4), 'd09-4': ('DbGjK8CCBcI@7.83', .4),
    'd10-1': ('Dg74DtoI7JA@17.97', .3), 'd10-2': ('Dg74DtoI7JA@8.17', .3), 'd10-3': ('Dg74DtoI7JA@4.9', .5),
    'd11-1': ('DgIph_6ON5G@10.19', .35),
    'd12-1': ('Dg0LgeANYs6_1', .5),
    'd13-1': ('DfsMGKSNK0O@2.31', .4), 'd13-2': ('DfsMGKSNK0O@10.02', .3), 'd13-3': ('DfsMGKSNK0O@11.56', .45), 'd13-4': ('DfsMGKSNK0O@8.48', .3),
    'd14-1': ('Df90IM5tB20@11.67', .2), 'd14-2': ('Df90IM5tB20@8.08', .2),
    'd15-1': ('DgzWxdsjTe6_2', .5), 'd15-2': ('DgzWxdsjTe6_3', .5),
    'd16-1': ('DeNRsnoi1hF@21.21', .45),
    'd17-1': ('Da0SQ5wCT4R@0.92', .3), 'd17-2': ('Da0SQ5wCT4R@12.0', .3),
    'd18-1': ('DgIph_6ON5G@36.4', .4),
    'd19-1': ('DgIph_6ON5G@13.11', .4), 'd19-2': ('DgIph_6ON5G@18.93', .3),
    'd20-1': ('DgzWxdsjTe6_1', .5),
    # real gəlinlər
    'b01': ('DgsE4-bDbQO_1', .4), 'b20': ('DgsE4-bDbQO_2', .4), 'b21': ('DgsE4-bDbQO_3', .4),
    'b24': ('DgsE4-bDbQO_4', .3), 'b25': ('DgsE4-bDbQO_5', .4), 'b26': ('DgsGB1eDeCQ_1', .4),
    'b27': ('DgsGB1eDeCQ_2', .4), 'b30': ('DgsGB1eDeCQ_3', .4), 'b31': ('DgsGB1eDeCQ_4', .4),
    'b34': ('Dg75DC7okXf@12.42', .3), 'b36': ('Dg75DC7okXf@16.94', .3), 'b37': ('Dg74DtoI7JA@11.44', .3),
    'b93': ('Dg74DtoI7JA@21.24', .3), 'b94': ('Dg74DtoI7JA@24.51', .3), 'b95': ('Df90IM5tB20@13.47', .2),
    'b96': ('Df90IM5tB20@0.9', .2), 'b97': ('DdZq3mGgot6@1.06', .4), 'b99': ('DdZq3mGgot6@13.75', .4),
    'b100': ('DfsMGKSNK0O@6.94', .3), 'b102': ('DehS8QGtl80@3.64', .3), 'b103': ('DeOkUa0CbEt@0.66', .3),
    'b104': ('DemwUquN6LA@2.4', .4),
    # butik, sərgi, dizayn eskizləri
    'e57': ('DgffJe6gupb_1', .5), 'e59': ('DgffJe6gupb_2', .5), 'e61': ('Dd3YOe9Cs7Z_1', .5),
    'e62': ('Dd3YcSjCD9z_1', .5), 'e63': ('Dd3YntTC8Gn_1', .5), 'e65': ('Dd3YsFjCpfo_1', .5),
    'e68': ('Dd3YTP9CXQt_1', .5), 'e72': ('Da0SQ5wCT4R@8.31', .3), 'e74': ('Daf0nvLiOFx@4.02', .4),
    'e75': ('Daf0nvLiOFx@9.38', .3), 'e76': ('Da0SQ5wCT4R@13.84', .3), 'e77': ('DbGjK8CCBcI@1.12', .4),
    'e82': ('DgDNnU7igbL@6.56', .4), 'e83': ('DeNRsnoi1hF@40.49', .4), 'e84': ('DeNRsnoi1hF@13.5', .35),
    'e85': ('Da0SQ5wCT4R@10.15', .4), 'e89': ('DemwUquN6LA@10.39', .4),
    # kasting sualı (Toyunuz necə olacaq?): məkan sözünə uyğun şəkillər
    'q-palace': ('DgneiBlKHjg@9', .35),
    'q-restaurant': ('stock:restaurant-pexels-12876506.jpg', .5),
    'q-outdoor': ('stock:outdoor-pexels-40577279.jpg', .6),
    'q-family': ('stock:family-pexels-40953347.jpg', .5),
    # Üç gecə səhifəsi (uc-gece): nişan / xına / toy
    'g-nisan': ('DgsGB1eDeCQ_3', .3), 'g-nisan2': ('DgsE4-bDbQO_4', .2),
    'g-xina': ('Dc1Oj-8orTS@3', .3), 'g-xina2': ('Dc9MEjsRLFZ@7', .25),
    'g-toy': ('Df90IM5tB20@9', .25), 'g-toy2': ('Dg75DC7okXf@3', .35),
    's00': ('Da0SQ5wCT4R@6.46', .3), 's35': ('DgsE4-bDbQO_6', .5), 's58': ('DgDNnU7igbL@12.19', .4),
    's60': ('DgsE4-bDbQO_7', .5), 's64': ('DeQ8lurMcfD@27.25', .5), 's98': ('Dg74DtoI7JA@14.71', .3),
}
# id: (video, başlanğıc, müddət)
VID = {
    'hero': ('Daf0nvLiOFx', 0, 9), 'showroom': ('DgIph_6ON5G', 0, 12),
    'story-1': ('Dg75DC7okXf', 0, 18), 'story-2': ('DdZq3mGgot6', 0, 16), 'story-3': ('Dg74DtoI7JA', 0, 26),
    'story-4': ('DgsD3HLKbtO', 0, 26), 'story-5': ('Df90IM5tB20', 0, 14), 'story-6': ('DehS8QGtl80', 0, 11),
    'story-7': ('Da0SQ5wCT4R', 0, 14),
}
POSTER_AT = {'story-3': '11.4', 'story-1': '4'}  # story-3: çantanın yaxın planı; story-1: pərdə açılandan sonra


def run(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def src_file(code):
    if code.startswith('stock:'):  # tools/stock/: Pexels lisenziyalı şəkillər (pulsuz, müəllif adı tələb olunmur)
        return ROOT / 'tools' / 'stock' / code[6:]
    hits = sorted(SRC.glob(f'*_{code}.*')) or sorted(SRC.glob(f'*_{code}_1.mp4'))
    if not hits:
        sys.exit(f'mənbə tapılmadı: {code}')
    return hits[0]


def sharpest(path, t, win=.3):
    # verilən anın ±win saniyəsində hərəkət bulanıqlığı ən az olan kadrı seçir (ffmpeg blurdetect)
    s = max(0, t - win)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{s:.3f}', '-t', f'{2 * win:.3f}', '-i', str(path),
                        '-vf', 'blurdetect,metadata=print:file=-', '-f', 'null', '-'],
                       capture_output=True, text=True, check=True).stdout
    best, bt = None, t
    for m in re.finditer(r'pts_time:([\d.]+)\s+lavfi\.blur=([\d.]+)', r):
        pt, b = float(m.group(1)), float(m.group(2))
        if best is None or b < best:
            best, bt = b, s + pt
    return bt


def frame(spec):
    out = TMP / (re.sub(r'[^A-Za-z0-9_.-]', '_', spec) + '.png')
    if out.exists():
        return out
    if '@' in spec:
        vid, t = spec.split('@')
        t = sharpest(src_file(vid), float(t))
        run('ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', str(src_file(vid)), '-frames:v', '1', str(out))
    else:
        run('ffmpeg', '-v', 'error', '-y', '-i', str(src_file(spec)), str(out))  # foto və ya stock:fayl
    return out


def blur(png_or_webp, aspect):
    out = TMP / 'blur.webp'
    h = max(1, round(16 / aspect))
    run('ffmpeg', '-v', 'error', '-y', '-i', str(png_or_webp), '-vf', f'scale=16:{h}', '-quality', '40', str(out))
    return 'data:image/webp;base64,' + base64.b64encode(out.read_bytes()).decode()


app = APP.read_text(encoding='utf-8')
manifest = {m.group(1): (int(m.group(2)), int(m.group(3)), m.group(4))
            for m in re.finditer(r'"([a-z0-9-]+)":\{"w":(\d+),"h":(\d+),"sizes":\[[^\]]*\],"blur":"([^"]+)"', app)}
missing = [k for k in IMG if k not in manifest]
assert not missing, f'manifestdə yoxdur: {missing}'

ONLY = set(sys.argv[1:])  # boşdursa hamısı; verilsə yalnız bu şəkillər, video yox; 'video' = yalnız videolar
if ONLY == {'video'}:
    IMG = {}
else:
    IMG = {k: v for k, v in IMG.items() if not ONLY or k in ONLY}
    if ONLY:
        VID = {}
swap = {}  # köhnə blur -> yeni blur (HTML-də də təkrarlanır)
for key, (spec, oy) in IMG.items():
    w, h, old_blur = manifest[key]
    aspect = w / h
    src = frame(spec)
    # şablonun nisbətinə kəs: əvvəl genişlik, lazım olsa hündürlük
    vf = (f"crop='min(iw,ih*{aspect})':'min(ih,iw/{aspect})':"
          f"'(iw-min(iw,ih*{aspect}))/2':'(ih-min(ih,iw/{aspect}))*{oy}'")
    crop, up = TMP / f'{key}-crop.png', TMP / f'{key}-up.png'
    run('ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vf', vf, str(crop))
    run(str(ESRGAN), str(ROOT / 'tools' / 'upscale.py'), str(crop), str(up))  # 4x Real-ESRGAN, sonra lanczos ilə kiçildilir
    for size in (480, 900, 1400):
        dst = SITE / 'media' / 'img' / f'{key}-{size}.webp'
        assert dst.exists(), dst
        run('ffmpeg', '-v', 'error', '-y', '-i', str(up), '-vf', f"scale='min({size},iw)':-2:flags=lanczos",
            '-quality', '88', str(dst))
    crop.unlink(); up.unlink()  # 4x PNG ~30 MB: /tmp tmpfs (2 GB) dolmasın
    swap[old_blur] = blur(SITE / 'media' / 'img' / f'{key}-480.webp', aspect)
    print('img', key, '<-', spec)

for key, (vid, start, dur) in VID.items():
    dst = SITE / 'media' / 'video' / f'{key}.mp4'
    # tam ekran videolar 1080p, story kartları 720p; bitreyt tavanı səhifəni yüngül saxlayır
    W, H, cap = (1080, 1920, '4M') if key in ('hero', 'showroom') else (720, 1280, '2500k')
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(start), '-t', str(dur), '-i', str(src_file(vid)),
        '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps=30',
        '-c:v', 'libx264', '-profile:v', 'high', '-crf', '23', '-maxrate', cap, '-bufsize', '8M', '-preset', 'slow', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(dst))
    poster = SITE / 'media' / 'video' / f'{key}.webp'
    run('ffmpeg', '-v', 'error', '-y', '-ss', POSTER_AT.get(key, '0.5'), '-i', str(dst), '-frames:v', '1', '-quality', '86', str(poster))
    m = re.search(r'%s:\{src:`/media/video/%s\.mp4`,poster:`[^`]*`,blur:`([^`]+)`,kb:(\d+)\}' % (re.escape(key) if '-' not in key else f'"{key}"', key), app)
    assert m, f'video manifest tapılmadı: {key}'
    swap[m.group(1)] = blur(poster, 9 / 16)
    kb = dst.stat().st_size // 1024
    app = app.replace(m.group(0), m.group(0).replace(f'kb:{m.group(2)}}}', f'kb:{kb}}}'))
    print('vid', key, '<-', vid, f'{kb}kb')

APP.write_text(app, encoding='utf-8')
n = 0
for f in SITE.rglob('*'):
    if f.suffix in ('.html', '.js', '.css'):
        s0 = s = f.read_text(encoding='utf-8')
        for a, b in swap.items():
            s = s.replace(a, b)
        if s != s0:
            n += 1
            f.write_text(s, encoding='utf-8')
print('blur yeniləndi, fayl:', n)

# 「30秒でわかる 権藤鉄男」動画版（12/3 ボス「A」：今ある動画＋静止画をつなぐ・クレジット0）
# 王者になるまで（#46まで）を含むので、12/5 19時以降に出す
import subprocess, os, sys, numpy as np
from PIL import Image, ImageEnhance, ImageDraw
sys.argv = ['x']
src = open(os.path.dirname(os.path.abspath(__file__)) + '/recap.py').read().replace('\nrun()', '')
exec(src)

def frame_of(src, ax, t, dur):
    # 12/3 ボス「反復横跳びやめて」→ 横揺れ・ドン寄りをやめ、ゆっくり寄るだけ
    z = 1.05 + 0.06 * t / dur
    cs = max(W / src.width, H / src.height) * z
    im = src.resize((int(src.width * cs), int(src.height * cs)), Image.BILINEAR)
    cx = int((im.width - W) * ax); cy = int((im.height - H) * 0.2)
    return im.crop((cx, cy, cx + W, cy + H)).convert('RGBA')
V = R + 'video/'
# (種類, ファイル, 横位置, 開始秒, 小見出し, 2行, 秒)
SEG = [
    ('old', P + 'ep38/38-2_natsumatsuri_1979.png', 0.95, 0, '1979年・昭和', ['ケンカ最強の男', '権藤鉄男'], 2.0),
    ('slip', P + '2026-10-22/shibuya.png', 0.35, 0, '', [], 1.0),
    ('img', P + '2026-10-22/shibuya.png', 0.35, 0, '目が覚めたら2026年', ['令和の渋谷に', 'タイムスリップ'], 2.4),
    ('img', P + '2026-10-23/scout2.png', 0.35, 0, 'ケンカの強さを見込まれ', ['格闘技の', '世界へスカウト'], 2.7),
    ('img', P + '2026-10-27/ko.png', 0.45, 0, 'デビュー戦', ['狂犬ZEROを', '昭和ゲンコツ一発KO'], 2.7),
    ('img', P + '2026-10-26/haru_photo.png', 0.3, 0, '銭湯で再会したのは', ['47年前に別れた', '幼なじみのハルさん'], 2.8),
    ('img', P + 'ep23/23-3_hantei.png', 0.6, 0, '無敗の王者・鬼塚に挑むも', ['初めての', '完敗'], 2.7),
    ('vid', V + 'dance/rope_final.mp4', 0.5, 3.0, 'ガリガリの体を鍛え直す', ['地獄の', '昭和特訓'], 2.7),
    ('vid', V + 'fight/buzuto_ko_1080_v1.mp4', 0.5, 4.0, '生まれ変わった体で', ['強敵を', '次々KO'], 2.7),
    ('vid', V + 'fight/ep45_naguriai_raw.mp4', 0.5, 2.5, 'そして', ['王者・鬼塚と', '因縁の再戦'], 2.9),
    ('vid', V + 'fight/ep46_ko_edit.mp4', 0.5, 2.3, '残り10秒の昭和ゲンコツで', ['ついに', '王者になった'], 4.5),
]
SHOTS = SEG  # 進み具合バー用
END = 2.6

def vid_frames(path, ss, dur, ax):
    n = int(dur * FPS)
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path, '-t', str(dur + 0.2),
           '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}',
           '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fs = [Image.frombytes('RGB', (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(len(raw) // (W * H * 3))]
    while len(fs) < n: fs.append(fs[-1])
    return fs[:n]

def run2():
    tmp = OUT + '_recap2_v.mp4'
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', tmp], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    T = 0.0; last = None
    for idx, (kind, f, ax, ss, label, lines, dur) in enumerate(SEG):
        if kind in ('img', 'old', 'slip'):
            s = Image.open(f).convert('RGB'); frames = None
            if kind == 'old':  # 昔の写真っぽく（セピア）
                g = s.convert('L'); s = Image.merge('RGB', [g.point(lambda v: min(255, v * 1.08 + 18)), g.point(lambda v: v * 0.95 + 8), g.point(lambda v: v * 0.78)])
            if kind == 'slip':
                g = old_img.convert('L'); oldf = Image.merge('RGB', [g.point(lambda v: min(255, v * 1.08 + 18)), g.point(lambda v: v * 0.95 + 8), g.point(lambda v: v * 0.78)])
        else:
            frames = vid_frames(f, ss, dur, ax)
        for i in range(int(dur * FPS)):
            t = i / FPS
            if kind == 'slip':
                k = t / dur
                fr = Image.blend(frame_of(oldf, 0.95, 2.0 + t, 3.0), frame_of(s, ax, 0, 2.4), min(1, k * 1.3))
                d = ImageDraw.Draw(fr); yr = str(int(1979 + (2026 - 1979) * min(1, k * 1.15)))
                ff = font(260); d.text(((W - d.textlength(yr, font=ff)) / 2, 760), yr, font=ff, fill=Y, stroke_width=14, stroke_fill='black')
                p.stdin.write(fr.convert('RGB').tobytes()); continue
            fr = frame_of(s, ax, t, dur) if kind != 'vid' else frames[i].convert('RGBA')
            if kind == 'old': old_img = Image.open(f).convert('RGB')
            last = fr
            fr = Image.alpha_composite(fr, overlay(label, lines, t, idx))
            pass
            p.stdin.write(fr.convert('RGB').tobytes())
        T += dur
    e = ImageEnhance.Brightness(last.convert('RGB')).enhance(0.35); d = ImageDraw.Draw(e)
    for tx, y, sz, col in [('王者の次の戦いは', 700, 90, 'white'), ('毎日19時', 830, 150, Y), ('本編で', 1020, 110, 'white'), ('フォローして待っとけ', 1220, 76, Y)]:
        ff = fit(d, tx, sz); d.text(((W - d.textlength(tx, font=ff)) / 2, y), tx, font=ff, fill=col, stroke_width=9, stroke_fill='black')
    b = e.tobytes()
    for _ in range(int(END * FPS)): p.stdin.write(b)
    T += END
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-c:v', 'copy', '-movflags', '+faststart', OUT + 'recap30_v2.mp4'], check=True)
    os.remove(tmp); print('done', T)

run2()

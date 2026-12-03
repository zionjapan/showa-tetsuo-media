# 「30秒でわかる 権藤鉄男」動画版（12/3 ボス「A」：今ある動画＋静止画をつなぐ・クレジット0）
# 王者になるまで（#46まで）を含むので、12/5 19時以降に出す
import subprocess, os, sys, numpy as np
from PIL import Image, ImageEnhance, ImageDraw
sys.argv = ['x']
src = open(os.path.dirname(os.path.abspath(__file__)) + '/recap.py').read().replace('\nrun()', '')
exec(src)
V = R + 'video/'
# (種類, ファイル, 横位置, 開始秒, 小見出し, 2行, 秒)
SEG = [
    ('img', P + '2026-10-22/shibuya.png', 0.35, 0, '1979年', ['昭和の男が', '令和の渋谷に落ちてきた'], 2.6),
    ('img', P + '2026-10-27/ko.png', 0.45, 0, '鉄檻デビュー', ['狂犬ZEROを', '昭和ゲンコツ一発KO'], 2.6),
    ('img', P + 'ep23/23-3_hantei.png', 0.6, 0, '無敗の王者・鬼塚', ['初めての黒星', 'ガリガリじゃ勝てねぇ'], 2.8),
    ('vid', V + 'dance/shadow_final.mp4', 0.5, 2.0, '地獄の昭和特訓', ['雨の河川敷で', '1人シャドー'], 2.4),
    ('vid', V + 'dance/rope_final.mp4', 0.5, 3.0, '修行の成果', ['ガリガリが', 'バキバキになった'], 2.4),
    ('vid', V + 'fight/buzuto_ko_1080_v1.mp4', 0.5, 4.0, 'YouTuber格闘家', ['煽ってきた相手を', '一撃で沈める'], 2.8),
    ('vid', V + 'fight/yamaarashi_ko10.mp4', 0.5, 6.5, '200kgの元力士', ['巨体も', '昭和ゲンコツで倒れた'], 2.8),
    ('vid', V + 'fight/ep45_naguriai_raw.mp4', 0.5, 2.5, '王者・鬼塚と再戦', ['足を止めて', '殴り合い'], 2.8),
    ('vid', V + 'fight/ep46_ko_edit.mp4', 0.5, 2.0, '残り10秒', ['昭和ゲンコツ', '新王者誕生'], 4.0),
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
        if kind == 'img':
            s = Image.open(f).convert('RGB'); frames = None
        else:
            frames = vid_frames(f, ss, dur, ax)
        for i in range(int(dur * FPS)):
            t = i / FPS
            fr = frame_of(s, ax, t, dur) if kind == 'img' else frames[i].convert('RGBA')
            last = fr
            fr = Image.alpha_composite(fr, overlay(label, lines, t, idx))
            if t < 0.07 and idx > 0: fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), 0.55)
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

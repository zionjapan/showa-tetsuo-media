# 本編の動画の「最初の1秒」を「昭和から来た男 #番号」の大きい表紙にした版を作る（ボス 11/4）
# そのまま投稿すれば表紙になる。出力：video/tt/<日付>_tiktok<番号>_cover.mp4
import subprocess, sys, glob, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
R = '/home/claude/showa-tetsuo-media/'; W, H = 1080, 1920
F = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; Y = (255, 210, 60)
TITLES = {15: '47年、雨の中で待っていた人', 16: '昭和の男、令和のジムで吹っ飛ぶ', 17: '昭和の男、ネカフェで力尽きる', 18: 'ハルさんの指に、あの日の指輪',
          19: '会長から届いた挑戦状', 20: '無敗の王者、鬼塚現る', 21: '王者の特訓が異次元', 22: '王座戦ゴング、王者の豪腕', 23: '昭和の男、初めての黒星',
          24: '負けた夜、ハルさんの一言', 25: '地獄の昭和特訓', 26: '修行の成果がすごすぎた', 27: 'YouTuber格闘家が煽ってきた', 28: '会見で配信者を一喝',
          29: '配信者との決着は一撃', 30: '元力士と大食い対決', 31: '体重差150kgの計量', 32: '200kgの巨体が倒れた', 33: '鬼塚ジムの無敗の天才',
          34: '天才がデータで丸裸に', 35: '残り10秒、昭和ゲンコツ',
          36: '鬼塚との再戦が決まった', 37: '再戦会見で王者が宣言', 38: 'ハルさんと1979年の夏', 39: '天才が教えた王者の弱点',
          40: '雪の中の昭和特訓', 41: '再戦前日の計量', 42: '再戦ゴング、今度は見えてる', 43: '1R終了、王者の目が変わる',
          44: '金網際、ジジイは笑う', 45: '最終ラウンド、残り10秒', 46: '昭和ゲンコツで王座奪取', 47: '王者になった夜、ハルさんと', 48: '王者に届いた挑戦状', 49: '弟子に倒された王者', 50: '拳ひとつじゃ令和は渡れねぇ', 51: '王者、80歳に投げられる', 52: '朝5時、受け身だけの稽古', 53: '倒されるなら、先に倒せ', 54: '寝技の達人と、前日計量', 55: '33人目の獲物', 56: '受け身千回の答え', 57: '王者、初防衛', 58: '黒船、来る', 59: '英語ができねぇ', 60: '世界の洗礼', 61: '英語で受け身', 62: '湯船で息止め', 63: '舎弟を背負って石段', 64: '大晦日の挑戦者', 65: '昭和のクリスマス', 66: '元王者の宣戦布告', 67: '舎弟の偵察', 68: '大掃除特訓', 69: '源さんの手ぬぐい', 70: '大晦日前日の計量', 71: '入場とゴング', 72: '大晦日、決着', 73: '元日、大凶と大吉', 74: '書き初め対決', 75: '公開練習'}
# 11/29 ボス「やる」：表紙は中身の一言を大きく、#番号は小さく（フォロー外の人に何の動画か一目で分かるように）
HOOKS = {40: '雪の中、/裸で走るジジイ', 41: '計量で王者と/にらみ合うジジイ', 42: '王者の豪腕を/見切るジジイ',
         43: '無敗の王者が/本気になった', 44: '連打されても/笑うジジイ', 45: '残り10秒、/殴り合うジジイ',
         46: '昭和ゲンコツ、/最後の一発', 47: 'ベルトより/大事な人', 48: '王者になった翌週、/挑戦状が届いた', 49: '王者、/弟子に倒される', 50: '王者、/初めて弱音を吐く', 51: '王者、/80歳に投げられる', 52: '王者、/朝5時の受け身千本', 53: '生まれた、/昭和タックル', 54: '寝かせてやるよ、/ジジイ', 55: '王者、/締め落とされる', 56: '33人目には、/ならねぇ', 57: '王者、/初防衛', 58: '銭湯に、/黒船が来た', 59: '王者、/英語に負ける', 60: '昭和？/骨董品か', 61: 'アッポー！/……3個', 62: '源さん、/まだ潜ってる', 63: '舎弟を背負って、/石段300段', 64: '大晦日、/あの男が帰ってくる', 65: 'クリスマスに、/杵を振る', 66: '大晦日、/因縁の3戦目', 67: '舎弟、/鬼塚のジムをのぞく', 68: '大掃除が、/特訓だった', 69: '源さんの、/45年前の手ぬぐい', 70: '大晦日前日、/計量', 71: '大晦日、/ゴングが鳴る', 72: '大晦日、/決着の夜', 73: '元日、/ファンが来た', 74: '正月二日、/書き初め対決', 75: 'ハヤトが、/跳んだ'}

def draw_title(d, n):
    def t(txt, y, sz, col):
        f = ImageFont.truetype(F, sz)
        while d.textlength(txt, font=f) > 1010: sz -= 4; f = ImageFont.truetype(F, sz)
        d.text(((W - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=col, stroke_width=12, stroke_fill='black')
    if n in HOOKS:
        lines = HOOKS[n].split('/')  # 11/30 ボス「番号で分かるようになってたのに」→ 番号も大きく
        t('昭和から来た男', 875, 70, 'white'); t(f'#{n}', 950, 230, Y)
        for i, ln in enumerate(lines): t(ln, 1205 + i * 140, 120, 'white')
    else:
        t('昭和から来た男', 900, 130, 'white'); t(f'#{n}', 1050, 260, Y); t(TITLES.get(n, ''), 1380, 80, 'white')

HOLD = 1.0  # 表紙を出す秒数（0.3秒だと表紙に拾われなかった）

def cover(n, src, out):
    # 動画の2秒目のコマを背景にして、下半分を黒帯で覆って文字を入れる
    tmp = out + '.bg.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '2.0', '-i', src, '-frames:v', '1', '-vf', f'scale={W}:{H}', tmp], check=True)
    im = ImageEnhance.Brightness(Image.open(tmp).convert('RGB')).enhance(0.85).convert('RGBA'); os.remove(tmp)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, 840, W, 1700), fill=(0, 0, 0, 255))
    im = Image.alpha_composite(im, ov).convert('RGB'); d = ImageDraw.Draw(im)
    draw_title(d, n)
    im.save(out, quality=92)

def bake(n):
    src = glob.glob(R + f'video/tt/*_tiktok{n}.mp4')[0]
    jpg = R + f'video/covers/cover_{n}_series.jpg'; cover(n, src, jpg)
    out = src.replace('.mp4', '_cover.mp4')
    has_a = 'audio' in subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout
    fc = f'[0:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p[c];[1:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p[v];'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(HOLD), '-i', jpg, '-i', src]
    if has_a:
        cmd += ['-f', 'lavfi', '-t', str(HOLD), '-i', 'anullsrc=r=44100:cl=stereo']
        fc += '[c][2:a][v][1:a]concat=n=2:v=1:a=1[ov][oa]'; maps = ['-map', '[ov]', '-map', '[oa]', '-c:a', 'aac']
    else:
        fc += '[c][v]concat=n=2:v=1:a=0[ov]'; maps = ['-map', '[ov]']
    subprocess.run(cmd + ['-filter_complex', fc] + maps + ['-c:v', 'libx264', '-crf', '20', '-movflags', '+faststart', out], check=True)
    print('done', out)

for n in [int(a) for a in sys.argv[1:]]: bake(n)

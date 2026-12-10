# 本編 #19〜#47（初黒星編〜再戦編）TikTok縦版
import sys, subprocess
sys.path.insert(0, '/tmp/claude-0/-home-claude/9d5ec005-9cc8-52f5-9eca-474a40bf5cb4/scratchpad')
import tt2
from tt2 import *
P = '/home/claude/showa-tetsuo-media/posts/'
POSTER = 'poster'
EP = {
 19: ('会長から/届いた挑戦状', [
   ('ep19/19-1_kaichoshitsu.png', 0.5, ['呼び出しとは', '偉くなったな、龍二']),
   ('ep19/19-2_keiyakusho.png', 0.5, ['鉄檻の王者、鬼塚と戦え', '……上等だ']),
   ('ep19/19-3_kaerimichi.png', 0.5, ['相手は無敗の王者ですよ!?', '知らねぇな', '強ぇ奴ほど燃えるだろ'])]),
 20: ('無敗の王者、/鬼塚現る', [
   ('ep20/20-3_kaiken.png', 0.5, ['見上げてやるよ', '首は疲れるけどな']),
   ('ep20/20-1_onizuka.png', 0.5, ['王者・鬼塚', '24戦24勝、全部KO']),
   ('ep20/20-2_kawara_zero.png', 0.5, ['師匠、あいつはヤバい！', '耳くそのほうがヤバい'])]),
 21: ('王者の特訓が/異次元', [
   ('ep21/21-3_onizuka_tire.png', 0.5, ['300kgのタイヤを', 'ひとりで']),
   ('ep21/21-4_kawara_mitt.png', 0.5, ['昭和の特訓は', '気合いでやるんだよ']),
   ('ep21/vs_onizuka.png', POSTER, [])]),
 22: ('王座戦ゴング、/王者の豪腕', [
   ('ep22/22-2_faceoff.png', 0.5, ['ジジイ、立ってられるか', 'てめぇこそな']),
   ('ep22/22-1_nyujo_b.png', 0.5, ['入場曲は演歌', '47年遅れの挑戦者']),
   ('ep22/22-3_r1_miss.png', 0.5, ['1R', '当たれば終わる豪腕'])]),
 23: ('昭和の男、/初めての黒星', [
   ('ep23/23-1_r2_down.png', 0.5, ['2R', '王者が初めて膝をついた']),
   ('ep23/23-2_r3_boroboro.png', 0.5, ['3R', '倒れねぇ……', 'オレは倒れねぇ']),
   ('ep23/23-3_hantei.png', 0.5, ['判定', '勝者、鬼塚']),
   ('ep23/23-4_hikaeshitsu.png', 0.5, ['……', 'すまねぇ、ハルさん'])]),
 24: ('負けた夜、/ハルさんの一言', [
   ('ep24/24-1_sento_haru.png', 0.5, ['お疲れさま、鉄ちゃん', '……負けちまった', '負けた人の顔じゃないね']),
   ('ep24/24-2_yatai_ryuji.png', 0.5, ['強くなりたきゃ', 'もう一回、昭和に戻れ'])]),
 25: ('地獄の/昭和特訓', [
   ('ep25/25-0_dawn_start.png', 0.5, ['強くなりたきゃ', 'もう一回、昭和に戻れ']),
   ('ep25/25-1_tire_run.png', 0.5, ['夜明け前', 'タイヤ引き10km']),
   ('ep25/25-2_ishidan.png', 0.5, ['石段300段', 'ZEROを背負って']),
   ('ep25/25-3_ishidan_top.png', 0.5, ['師匠……もう無理っす', '明日も朝5時だ'])]),
 26: ('修行の成果が/すごすぎた', [
   ('ep26/26-0_sandbag.png', 0.5, ['特訓、最終日', '師匠……バケモンだ']),
   ('ep26/26-1_mirror.png', 0.5, ['……誰だ、こいつ', 'オレだ']),
   ('ep26/26-2_mitsu.png', 0.5, ['鬼塚に再挑戦したいなら', 'この3人に勝て']),
   ('ep26/26-3_neon_walk.png', 0.5, ['3人まとめて', '上等だ'])]),
 27: ('YouTuber格闘家が/煽ってきた', [
   ('ep27/27-0_zero_phone.png', 0.5, ['師匠、ネットで晒されてます！', '……なんだ、この板っきれは']),
   ('ep27/27-1_buzuto_haishin.png', 0.5, ['見てこれ', '鬼塚にボコられたジジイ']),
   ('ep27/27-2_kawara_ranyu.png', 0.5, ['本人来ちゃいました〜', '……失せろ']),
   ('ep27/27-3_phone.png', 0.5, ['……配信だか何だか知らねぇが', 'リングで黙らせてやる'])]),
 28: ('会見で/配信者を一喝', [
   ('ep28/28-0_entrance.png', 0.5, ['会見場に', '昭和の男、入場']),
   ('ep28/28-1_kaiken.png', 0.5, ['ジジイ、目線ちょうだい', '板っきれ越しじゃ', '目も合わせられねぇのか']),
   ('ep28/28-3_glare.png', 0.5, ['口だけ達者な小僧だな', 'リングで会おうぜ']),
   ('ep28/vs_buzuto.png', POSTER, [])]),
 29: ('配信者との決着は/一撃', [
   ('ep29/29-0_selfie.png', 0.5, ['見てる〜？', 'ジジイ秒で終わらせまーす']),
   ('ep29/29-1_faceoff.png', 0.5, ['配信中で〜す！', '……黙ってろ']),
   ('ep29/29-2_ko.png', 0.5, ['一撃', '令和のバズより', '昭和のゲンコツ']),
   ('ep29/29-3_hand.png', 0.5, ['立てるか', 'リングの上じゃ、カメラはいらねぇ'])]),
 30: ('元力士と/大食い対決', [
   ('ep30/30-0_heya_gate.png', 0.5, ['2人目の刺客', '相撲部屋だと？']),
   ('ep30/30-1_chanko.png', 0.5, ['おかわり！', '負けるか！']),
   ('ep30/30-3_manpuku.png', 0.5, ['もう……食えねぇ', 'ごっつぁんです']),
   ('ep30/30-2_teppo_b.png', 0.5, ['2人目の相手', '体重200kgの元力士'])]),
 31: ('体重差150kgの/計量', [
   ('ep31/31-0_sento_scale.png', 0.5, ['計量前夜', '……ちっとは増えたか']),
   ('ep31/31-1_keiryo.png', 0.5, ['体重差150kg', '見ろ、この力こぶ']),
   ('ep31/31-3_nirami.png', 0.5, ['見下ろしてられるのも', '今のうちだ']),
   ('ep31/vs_yamaarashi.png', POSTER, [])]),
 32: ('200kgの巨体が/倒れた', [
   ('ep32/32-1_kawasu.png', 0.5, ['闘牛かよ', 'オーレ']),
   ('ep32/32-2_ketchaku.png', 0.5, ['200kgが', '倒れた']),
   ('ep32/32-3_te.png', 0.5, ['いい相撲だった', 'ちゃんこ、また食わせろよ'])]),
 33: ('鬼塚ジムの/無敗の天才', [
   ('ep33/33-1_himuro_shadow.png', 0.5, ['3人目', '鬼塚ジムの天才、氷室']),
   ('ep33/33-0_monitors.png', 0.5, ['弱点は、全部ここにある', '昭和の遺物が']),
   ('ep33/33-2_teisatsu.png', 0.5, ['……データ通りだ', '見てんじゃねぇよ']),
   ('ep33/33-3_geta_run.png', 0.5, ['データなんざ関係ねぇ', '昭和は気合いだ！'])]),
 34: ('天才がデータで/丸裸に', [
   ('ep34/34-0_analysis.png', 0.5, ['拳の軌道、癖、すべて', '計算済みです']),
   ('ep34/34-1_kaiken_tablet.png', 0.5, ['勝率98.7%', 'あなたは昭和の遺物です', '……ナウくねぇな']),
   ('ep34/34-3_leave.png', 0.5, ['残りの1.3%', 'それが昭和だ']),
   ('ep34/vs_himuro.png', POSTER, [])]),
 35: ('残り10秒、/昭和ゲンコツ', [
   ('ep35/35-1_hiza.png', 0.5, ['データ通り、もう立てない', '……昭和を', 'なめんな']),
   ('ep35/35-2_gyakuten_ko.png', 0.5, ['残り10秒', '昭和ゲンコツ！！']),
   ('ep35/35-3_kanaami_onizuka.png', 0.5, ['待ってろ、鬼塚', '次は、てめぇだ'])]),
 36: ('鬼塚との再戦が/決まった', [
   ('ep36/36-1_hikaeshitsu.png', 0.5, ['3人抜き、見事だ', '鬼塚との再戦、受けるか', '待ってたぜ、この紙']),
   ('ep36/36-2_onizuka_phone.png', 0.5, ['……来たか', 'ジジイ']),
   ('ep36/36-3_yatai_kanpai.png', 0.5, ['バズ斗、山嵐、氷室', '昨日の敵は今日の飲み仲間', '乾杯！'])]),
 37: ('再戦会見で/王者が宣言', [
   ('ep37/37-1_kaiken.png', 0.5, ['前回は判定だった', '今度はKOで終わらせる']),
   ('later/rematch_kaiken.png', 0.5, ['よく戻ってきたな', '忘れ物を', '取りに来ただけだ']),
   ('ep37/37-2_faceoff.png', 0.5, ['前と同じだと思うなよ', '……面白ぇ'])]),
 38: ('ハルさんと/1979年の夏', [
   ('ep38/38-1_sento_bench.png', 0.5, ['これ、覚えてる？', '1979年の夏祭り']),
   ('ep38/38-2_natsumatsuri_1979.png', 0.5, ['あの夏、あんたがくれた', 'この指輪']),
   ('ep38/38-3_hands.png', 0.5, ['勝っても負けても', '帰っておいで', '……おう'])]),
 39: ('天才が教えた/王者の弱点', [
   ('ep39/39-1_tablet.png', 0.5, ['鬼塚さんの試合', '全部分析しました', '……なんでオレに']),
   ('ep39/39-2_weakpoint.png', 0.5, ['右を打つ瞬間', '左あごが空く']),
   ('ep39/39-3_miokuri.png', 0.5, ['データじゃ勝てなかった', 'だから、あなたに賭けます', '……ナウいじゃねぇか'])]),
 40: ('雪の中の/昭和特訓', [
   ('ep40/40-1_snow_tire.png', 0.5, ['再戦まで、あと3日', 'タイヤ、もう1本だ']),
   ('ep40/40-2_snow_three.png', 0.5, ['師匠、雪っす！', '雪は', 'ただの白い汗だ']),
   ('ep40/40-3_asa.png', 0.5, ['……生きてるか？', 'これが', '昭和の朝飯前だ'])]),
 41: ('再戦前日の/計量', [
   ('ep41/41-2_chikarakobu.png', 0.5, ['計量、パス', '昭和の筋肉', '仕上がったぞ']),
   ('ep41/41-1_nirami.png', 0.5, ['ジジイ、まだ生きてたか', '今度は倒れねぇ', 'てめぇがな']),
   ('ep41/vs_onizuka_rematch.png', POSTER, [])]),
 42: ('再戦ゴング、/今度は見えてる', [
   ('VIDEO:video/fight/nyujo_raw.mp4', 0.5, ['挑戦者', '昭和から来た男', '今度は、迷わねぇ']),
   ('ep42/42-1a_onizuka_nyujo.png', 0.5, ['王者、鬼塚', '24戦24勝', '1敗も許さねぇ']),
   ('ep42/42-1b_niramiai.png', 0.5, ['因縁の再戦', '……', 'ゴング！！']),
   ('ep42/42-2_kawasu.png', 0.5, ['王者の豪腕を', 'かわす', '見えてるぜ']),
   ('ep42/42-3_hook.png', 0.5, ['右を打つ瞬間', '空いた左あご', 'そこだ！！'])]),
 43: ('1R終了、/王者の目が変わる', [
   ('ep43/43-1_corner_zero.png', 0.5, ['師匠、効いてます！', '左あご、赤くなってる']),
   ('VIDEO:video/fight/ep43_a.mp4', 0.5, ['……まだ1ラウンドだ']),
   ('VIDEO:video/fight/ep43_b.mp4', 0.5, ['無敗の王者が', '初めて', '本気の目をした']),
   ('VIDEO:video/fight/ep43_c.mp4', 0.5, ['2ラウンド', 'ここからが', '本当の鬼塚だ'])]),
 44: ('金網際、/ジジイは笑う', [
   ('ep44/44-1_hiza.png', 0.5, ['王者の', 'ヒザ']),
   ('VIDEO:video/fight/ep44_a.mp4', 0.5, ['金網に追いつめられ', 'ガードの上から', '連打、連打']),
   ('VIDEO:video/fight/ep44_b.mp4', 0.5, ['……効いてねぇぞ', '来いよ', 'ヒヨッコ'])]),
 45: ('最終ラウンド、/残り10秒', [
   ('VIDEO:video/fight/ep45_naguriai_raw.mp4', 0.5, ['最終ラウンド', '足を止めて、打ち合い', '相打ち！！']),
   ('ep45/45-3_tame.png', 0.5, ['残り10秒', '最後の一発', '昭和の拳だ'])]),
 46: ('昭和ゲンコツで/王座奪取', [
   ('ep45/45-3_tame.png', 0.5, ['残り10秒', '最後の一発は……']),
   ('VIDEO:video/fight/ep46_ko_edit.mp4', 0.5, ['', '昭和ゲンコツ！！', 'KO！！']),
   ('ep46/46-2_belt.png', 0.5, ['勝者', '権藤鉄男', '新王者、誕生']),
   ('ep46/46-3_akushu.png', 0.5, ['強ぇな、ジジイ', 'お前もな', 'また、やろうぜ'])]),
 47: ('王者になった夜、/ハルさんと', [
   ('ep47/47-1_sento_belt.png', 0.5, ['ハルさん、見てくれ', '47年かかったけどな', '……おかえり']),
   ('ep47/47-2_kaerimichi.png', 0.5, ['気をつけて帰んなよ', 'おう、また明日な']),
   ('ep47/47-3_tsuki.png', 0.5, ['昭和の男、王者になる', '……誰だ', 'あいつは'])]),
 48: ('王者に届いた/挑戦状', [
   ('ep48/48-1_chousenjo.png', 0.5, ['師匠！大変っす！', '王者に', '挑戦状っす！']),
   ('ep48/48-2_tegami.png', 0.5, ['寝技ありの総合ルール？', '面白ぇ', '誰だろうと受けて立つ']),
   ('ep48/48-3_janumaa.png', 0.5, ['寝技の達人、蛇沼', '投げた相手は', '一人も立ち上がれねぇ'])]),
 49: ('弟子に倒された/王者', [
   ('ep49/49-1_kamae.png', 0.5, ['蛇沼のタックルを', 'まねしてみろ', '……いきますよ、師匠']),
   ('ep49/49-2_taoreru.png', 0.5, ['……え？', '倒されたら', '何もできねぇ']),
   ('ep49/49-3_kobushi.png', 0.5, ['立て、殴らせろ', 'が、通じねぇ', 'ゲンコツが届かねぇ'])]),
 50: ('拳ひとつじゃ/令和は渡れねぇ', [
   ('ep50/50-1_yatai.png', 0.5, ['拳ひとつで', '47年、やってきた', '……倒されたら、何もできねぇ']),
   ('ep50/50-2_haru.png', 0.5, ['強い人ほど', '教わるのが下手なんだよ', '……ハルさん']),
   ('ep50/50-3_kesshin.png', 0.5, ['拳ひとつじゃ', '令和は渡れねぇ', 'なら、覚えてやる'])]),
 51: ('王者、/80歳に投げられる', [
   ('ep51/51-1_gensan.png', 0.5, ['常連の源さん', '昔、柔道で日本一', '……このじいさんが？']),
   ('ep51/51-2_nagerare.png', 0.5, ['一瞬だった', '気づいたら', '天井を見てた']),
   ('ep51/51-3_onegai.png', 0.5, ['教えてくだせぇ', '……朝5時に来い', '遅れたら帰れ'])]),
 52: ('朝5時、/受け身だけの稽古', [
   ('ep52/52-1_asa5ji.png', 0.5, ['朝5時', '……眠ぃ', '投げる前に、落ちる練習だ']),
   ('ep52/52-2_ukemi.png', 0.5, ['受け身、千回', '落ち方を知らねぇ奴は', '立ち上がれねぇ']),
   ('ep52/52-3_daiji.png', 0.5, ['……もう一回', '源さんが', '少しだけ笑った'])]),
 53: ('倒されるなら、/先に倒せ', [
   ('ep53/53-1_ashiwaza.png', 0.5, ['倒されるなら', '先に倒しゃいい', '源さんの足技を見て盗め']),
   ('ep53/53-2_tackle_z.png', 0.5, ['柔道の足技に', '昭和の体当たり', '名付けて……']),
   ('ep53/53-3_taoshita.png', 0.5, ['昭和タックル', '……悪くねぇ', '待ってろ、蛇沼'])]),
 54: ('寝技の達人と、/前日計量', [
   ('ep54/54-1_keiryo.png', 0.4, ['前日計量', '寝技の達人・蛇沼', '締め落とした相手、32人']),
   ('ep54/54-2_nirami.png', 0.3, ['ジジイ', '寝かせてやるよ', '……']),
   ('ep54/54-3_niyari.png', 0.3, ['寝かされ方なら', 'もう千回', '練習してきた'])]),
 55: ('33人目の獲物', [
   ('ep55/55-1_tackle.png', 0.35, ['王者・初防衛戦', 'ゴングと同時に', '足を取られた']),
   ('ep55/55-2_shime.png', 0.3, ['33人目だ', 'ジジイ', '……']),
   ('ep55/55-3_gensan.png', 0.3, ['金網の外で', '源さんは', '一歩も動かなかった'])]),
 56: ('受け身千回の答え', [
   ('ep56/56-0_kamae.png', 0.4, ['首の力を抜いて', '転がって、抜けた', 'まだ寝ねぇよ']),
   ('VIDEO:video/fight/ep56_tackle_raw.mp4', 0.5, ['蹴りで崩して', '低く、もっと低く', '昭和タックル！！'])]),
 57: ('王者、初防衛', [
   ('ep57/57-1_kachinanori.png', 0.35, ['勝者', '権藤鉄男', '初防衛']),
   ('ep57/57-2_belt.png', 0.35, ['5勝1敗', '寝技の達人に', '寝かされなかった']),
   ('ep57/57-3_gyunyu.png', 0.3, ['源さん「……悪くねぇ」', '明日も5時に', '来ていいっすか'])]),
}

def render(n):
    title, shots = EP[n]
    tt2.TITLES[n] = title.replace('/', '')
    _sp = tt2.split2
    tt2.split2 = lambda t: title.split('/') if '/' in title else _sp(t)
    globals()['split2'] = tt2.split2
    out = fname(n); p = pipe(OUT + out); SEC = 6
    fr = None
    for si, (f, ax, lines) in enumerate(shots):
        if f.startswith('VIDEO:'):
            vp = '/home/claude/showa-tetsuo-media/' + f[6:]
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', vp, '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            fs = W * H * 3; nfr = len(raw) // fs
            for i in range(nfr):
                fr = Image.frombytes('RGB', (W, H), raw[i * fs:(i + 1) * fs]).convert('RGBA')
                if si == 0 and i < int(1.5 * FPS):
                    big_title(fr, n); p.stdin.write(fr.convert('RGB').tobytes()); continue
                fr.alpha_composite(band(n)); fr = fr.convert('RGB')
                d = ImageDraw.Draw(fr)
                shown = lines[:1 + min(len(lines) - 1, int(i / (nfr / len(lines))))]
                subs(d, lines, shown)
                p.stdin.write(fr.tobytes())
            continue
        src = Image.open(P + f).convert('RGB')
        if ax == POSTER:
            img = src.resize((W, H)); b = img.tobytes()
            for _ in range(3 * FPS): p.stdin.write(b)
            fr = img; continue
        nfr = SEC * FPS
        for i in range(nfr):
            z = 1.0 + 0.10 * i / nfr
            cs = max(W / src.width, H / src.height) * z
            im = src.resize((int(src.width * cs), int(src.height * cs)), Image.BILINEAR)
            cx = int((im.width - W) * ax); cy = int((im.height - H) * 0.15)
            fr = im.crop((cx, cy, cx + W, cy + H)).convert('RGBA')
            if si == 0 and i < int(1.5 * FPS):
                big_title(fr, n); p.stdin.write(fr.convert('RGB').tobytes()); continue
            fr.alpha_composite(band(n)); fr = fr.convert('RGB')
            d = ImageDraw.Draw(fr)
            shown = lines[:1 + min(len(lines) - 1, int(i / (nfr / len(lines))))]
            subs(d, lines, shown)
            p.stdin.write(fr.tobytes())
    endcard(fr, p)
    p.stdin.close(); p.wait(); print('done', out)

if __name__ == '__main__':
    for a in sys.argv[1:]: render(int(a))

# 12/1 ボス「このイメージでデビューしよか」：ベアナックル新星紹介の型（上に白い札の見出し、真ん中に試合映像、下に名前の札）
import subprocess
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/showa-tetsuo-media/'; W,H=1080,1920; BY,BH=600,760
F='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
# 12/6：鬼塚再戦（#45・#46、12/5に出た）のKOを足して4勝1敗に。12/8 12時に出す
segs=[('nyujo_raw',2.5,4.0,0.12),('buzuto_faceoff_720',3.0,2.0,0.3),('buzuto_ko_1080_v1',1.0,3.0,0.25),('buzuto_ko_1080_v1',4.5,2.0,0.45),
      ('yamaarashi_ko10',0.5,2.5,0.3),('yamaarashi_ko10',7.0,3.0,0.4),('ep44_a',0.5,3.0,0.3),('ep44_b',0.0,3.4,0.25),
      ('ep45_naguriai_raw',0.5,2.5,0.3),('ep46_ko_edit',0.5,4.0,0.3)]
def frame():
    im=Image.new('RGBA',(W,H),(0,0,0,255)); im.paste((0,0,0,0),(0,BY,W,BY+BH)); d=ImageDraw.Draw(im)
    def box(lines,y,sz):
        f=ImageFont.truetype(F,sz,index=0); ws=[d.textlength(l,font=f) for l in lines]; bw=max(ws)+60; lh=sz+14; bh=lh*len(lines)+30
        x=(W-bw)/2; d.rectangle((x,y,x+bw,y+bh),fill='white',outline='black',width=4)
        for i,l in enumerate(lines): d.text(((W-ws[i])/2,y+15+i*lh),l,font=f,fill='black')
    box(['昭和から来た','4勝1敗の新王者'],260,92)
    box(['権藤 "昭和" 鉄男'],1440,84)
    return im
frame().save('/tmp/hl_overlay.png')
parts=[]
for i,(n,ss,t,yf) in enumerate(segs):
    out=f'/tmp/hl_{i}.mp4'
    vf=f"scale={W}:-2,crop={W}:{BH}:0:'(ih-{BH})*{yf}',fps=30,setsar=1"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(t),'-i',R+f'video/fight/{n}.mp4','-vf',vf,'-an','-c:v','libx264','-crf','18',out],check=True); parts.append(out)
open('/tmp/hl_list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/hl_list.txt','-c','copy','/tmp/hl_band.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=black:s={W}x{H}:r=30','-i','/tmp/hl_band.mp4','-i','/tmp/hl_overlay.png',
  '-filter_complex',f'[0:v][1:v]overlay=0:{BY}:shortest=1[a];[a][2:v]overlay=0:0',
  '-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',R+'video/single/highlight_debut.mp4'],check=True)
print('done')

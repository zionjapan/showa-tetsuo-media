import sys
from PIL import Image, ImageDraw, ImageFont
src,head,out=sys.argv[1:4]
fp='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
im=Image.open(src).convert('RGB')
W,H=1080,1920; s=max(W/im.width,H/im.height)
im=im.resize((round(im.width*s),round(im.height*s)))
l=(im.width-W)//2; t=(im.height-H)//2; im=im.crop((l,t,l+W,t+H))
ov=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(ov).rectangle((0,1280,1080,1660),fill=(0,0,0,170))
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im)
def c(txt,y,sz,col):
    f=ImageFont.truetype(fp,sz); w=d.textlength(txt,font=f)
    while w>W-80 and sz>40:
        sz-=4; y+=2; f=ImageFont.truetype(fp,sz); w=d.textlength(txt,font=f)
    d.text(((W-w)/2,y),txt,font=f,fill=col,stroke_width=6,stroke_fill=(0,0,0))
c('明日の予告',1340,64,(255,255,255)); c(head,1440,96,(255,210,60)); c('明日19時',1570,64,(255,255,255))
im.save(out,quality=92)

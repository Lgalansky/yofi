import base64
from PIL import Image,ImageDraw,ImageFilter,ImageChops
AS='/home/claude/yofi/build-skill/assets/'
K=5; src=Image.open('/tmp/gd.png').convert('RGB')
big=src.resize((1000,1000),Image.LANCZOS).filter(ImageFilter.UnsharpMask(5,140,2))
def mask(poly,blur=2.2):
    m=Image.new('L',(1000,1000),0);ImageDraw.Draw(m).polygon([(x*K,y*K) for x,y in poly],fill=255);return m.filter(ImageFilter.GaussianBlur(blur))
# shield outline + ears and head crown
SH=[(18.3,54),(28,50),(35,45),(41,38),(50,34),(64,31.5),(66,20),(70,7),(74,1),(78,.6),(84,5),(91,15),(95,22),(97.5,28.5),(108,30),(117,29.5),(119,24),(126,17),(134,9),(141,4),(145,8),(147.3,20),(147.3,35),(158,38.5),(163,45),(170,50),(181,54),(182,70),(180,90),(173,115),(162,140),(146,162),(127,180),(113,190),(100,196),(86,190),(72,180),(53,162),(37,140),(26,115),(19,90),(17,70)]
DG=[(66,33),(66,20),(70,7),(74,1),(78,.6),(84,5),(91,15),(95,22),(97.5,28.5),(108,30),(117,29.5),(119,24),(126,17),(134,9),(141,4),(145,8),(147,20),(146.500,35),(143,54),(141.5,60),(144.5,69),(145,80),(144.5,88),(141,95),(145,99),(146,105),(152,122),(151,140),(142,160),(120,180),(100,183),(80,180),(58,160),(49,140),(47,124),(51,112),(57,100),(64,95),(63,90),(57,84),(59.5,71),(65,60),(66,52),(64,42)]
def cut(poly):
    im=big.convert('RGBA');im.putalpha(mask(poly));return im
sh=cut(SH);dg=cut(DG);dg.putalpha(dg.getchannel('A').filter(ImageFilter.MinFilter(9)));sh.save('gd/shield.png');dg.save('gd/dog.png')
# A) reel tile, the frame of the old one with the corgi painted out
old=Image.open('/tmp/g_shield.png').convert('RGB').resize((968,960),Image.LANCZOS)
W,H=968,960;t=old.copy();d=ImageDraw.Draw(t)
inner=Image.new('L',(W,H),0);ImageDraw.Draw(inner).rounded_rectangle((44,26,W-44,H-40),118,fill=255);inner=inner.filter(ImageFilter.GaussianBlur(5))
cream=Image.new('RGB',(W,H));cd=ImageDraw.Draw(cream)
for y in range(H): k=y/H;cd.line((0,y,W,y),fill=(int(250-10*k),int(240-14*k),int(222-20*k)))
gold=Image.new('RGB',(W,H));g=ImageDraw.Draw(gold)
for y in range(H): k=y/H;g.line((0,y,W,y),fill=(255,int(205-35*k),int(45-20*k)))
t=gold;rim=Image.new('L',(W,H),0);ImageDraw.Draw(rim).rounded_rectangle((34,16,W-34,H-30),126,fill=255);t.paste((206,138,20),(0,0),rim.filter(ImageFilter.GaussianBlur(3)));t.paste(cream,(0,0),inner)
def put(base,im,box):
    im=im.crop(im.getbbox()) ;w=box[2];im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    s=Image.new('L',base.size,0);s.paste(im.getchannel('A'),(box[0],box[1]+16));base.paste((70,45,10),(0,0),s.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.45)));base.paste(im,(box[0],box[1]),im)
put(t,sh,(94,28,780));t=t.resize((484,480),Image.LANCZOS);t.save('gd/tile.png');t.save('gd/tile.webp',quality=88)
# C) the pop: dog behind the frame, tan paws on the front
l0=lambda r,g,b:r*.3+g*.59+b*.11
f=Image.open(AS+'away_dog_front.webp').convert('RGBA');px=f.load()
for y in range(f.height):
    for x in range(f.width):
        r,g_,b_,a=px[x,y]
        if a and x<166 and y<262 and x-100<(y-225)*.4+40 and y<256: px[x,y]=(0,0,0,0); continue
        if 262<x<310 and 255<y<286 and r-b_>40: px[x,y]=(0,0,0,0); continue
        if a and ((110<x<228 and 215<y<318) or (345<x<445 and 215<y<282)):
            l=min(.93,(r*.3+g_*.59+b_*.11)/255)
            px[x,y]=(min(255,int(70+175*l**1.25)),min(255,int(30+125*l**1.35)),min(255,int(8+58*l**1.6)),a)
u=Image.new('RGBA',f.size,(0,0,0,0));ImageDraw.Draw(u).polygon([(250,281),(330,266),(330,279),(250,294)],fill=(246,246,246,255));u.alpha_composite(f);f=u
f.save('gd/front.webp',quality=92);f.save('gd/front.png')
body=Image.new('RGBA',f.size,(0,0,0,0));w=244;q=dg.crop(dg.getbbox());q=q.resize((w,int(q.height*w/q.width)),Image.LANCZOS).rotate(6,Image.BICUBIC,expand=1);body.alpha_composite(q.crop((0,0,q.width,300)),(128,4))
print(q.size);body.save('gd/body.png');body.save('gd/body.webp',quality=90)
C=Image.new('RGB',(1500,520),'#8fc4ff');C.paste(t,(0,10));p=body.copy();C.paste(p,(500,0),p);C.paste(f,(500,0),f);o=Image.open(AS+'away_dog_body.webp').convert('RGBA');of=Image.open(AS+'away_dog_front.webp').convert('RGBA');C.paste(o,(1000,0),o);C.paste(of,(1000,0),of);C.save('gd/see.png')

import os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
asset=root/'assets'
fontdir=Path(os.environ['SERIF_DIR'])
signfont=os.environ.get('SIGNATURE_FONT')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, wave,subprocess as sp,functools,sys
from math import *
W,H=1920,1080
rng=np.random.default_rng(37)
y,x=np.mgrid[:H,:W];k=y/H;g=np.exp(-((x-822)/820)**2-((y-628)/610)**2)
bg=Image.fromarray(np.uint8(np.stack([4+22*k+8*g,9+51*k+43*g,25+130*k+60*g],2)+rng.normal(size=(H,W,1))*1.3))
shade=Image.fromarray(np.uint8(255*np.clip((y-648)/476,0,1)**1.4))
stars=rng.uniform([0,0,1],[1920,1080,3],(155,3))
C='#89e4ff';B='#4978ae';R='#ed5949'
@functools.lru_cache(None)
def font(n,i):
 return ImageFont.truetype(str(fontdir/'SourceHanSerifCN-')+('Heavy' if i==0 else 'Bold')+'.otf',n)
def txt(x,y,s,n=40,c='white',i=1):
 d.text((x,y),s,font=font(n,i),anchor='mm',fill=c,stroke_width=1 if i==9 else 0)
def sat(t):return max(0,min(1,t))
def ease(t):return 1-(1-sat(t))**3
def glow(x,y,r,c=(76,194,255)):
 im.paste(c,(int(x)-r,int(y)-r,int(x)+r,int(y)+r),halo(r))
@functools.lru_cache(None)
def halo(r):
 y,x=np.mgrid[-r:r,-r:r];return Image.fromarray(np.uint8(160*np.maximum(0,1-np.hypot(x,y)/r)**2))
def dot(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
def box(x,y,w,h,on=False):
 if on:glow(x,y,int(w*.85))
 d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),17,'#185493' if on else '#102444','#adf3ff' if on else '#52739a',2)
def person(x,y,r):
 d.pieslice((x-r,y,x+r,y+r*1.65),180,360,fill=C)
 dot(x,y-r*.52,r*.45,'#eaffff')
from pathlib import Path
import sys
k=sys.argv[1];learning=k=='x';p='batch/'+k
name='学习目标' if learning else '认识自己'
caps=[]
for line in open(p+'.cap'):
 a,*b=line.split();caps.append((float(a),*(b+['',''])[:3]))
books=[Image.open(asset/('book%d.png'%i)).convert('RGBA') for i in range(1,22)]
fig=[Image.open(asset/('p%d.png'%i)).convert('RGBA') for i in range(2)]
spans=[(1.9,6.88),(14.18,19.88),(30.9,39.68),(49.36,54.72)] if learning else [(4.88,10.76),(11.74,15.42),(26.54,33.36),(37.8,46.16),(48.92,53.72)]
exec(open(root/'scripts/foley.py').read())
a=np.frombuffer(wave.open(p+'.wav').readframes(2**31-1),'<i2').astype(float)
N=len(a)//1920
a=np.pad(a,(0,14*1920));F=np.zeros((len(a),2))
for l,r in spans:
 emit(l-.22,.43,'swish',670);emit(l,.4,'drop',1230)
for t,s,b,e in caps:
 if e:emit(t,.22,'pen',383)
if learning:
 for j in range(10):emit(1.94+.12*j,.11,'click',1230,-.4+j*.08,.8+.05*j)
 emit(3.36,.58,'drain',1160)
 for j in range(6):
  emit(14.4+j*.41,.12,'click',1420)
  emit(31.1+j*.26 if j<5 else 37.3,.15,'pop',1910,0,.7+.08*j)
 emit(37.53,.7,'glass',960);emit(49.45,2.3,'flow',365)
else:
 for j in range(3):emit(5.12+j*.31,.19,'pop',1900,0,.76+.16*j)
 for j in range(7):emit(11.74+.19*j,.12,'click',1110)
 emit(27,2.74,'flow',360)
 for j in range(6):emit(38+j*.14,.18,'pop',1460,0,.88+.09*j)
 emit(50.82,.74,'glass',943)
out=a[:,None]+F
out*=28500/np.max(abs(out))
if '--preview' in sys.argv: pass
elif Path(p+'mix.wav').exists(): raise FileExistsError(p+'mix.wav')
assert '--preview' in sys.argv or not Path(p+'mix.wav').exists(), 'Use a fresh project or version name'
with wave.open(p+('preview.wav' if '--preview' in sys.argv else 'mix.wav'),'wb') as w:
 w.setparams((2,2,48000,0,'NONE',''));w.writeframes(out.astype('<i2').tobytes())
@functools.lru_cache(12)
def model(i):
 return Image.open(asset/('brain%d.png'%(i*5))).convert('RGBA')
def place(asset,x,y):
 im.paste(asset,(round(x-asset.width/2),round(y-asset.height/2)),asset)
def brain(x,y,size,v):
 a=20*sat(v);i=int(a)
 pic=Image.blend(model(i),model(min(i+1,20)),a-i).resize((size,size),Image.Resampling.LANCZOS)
 glow(x,y,int(size*.78))
 sh=pic.getchannel('A').filter(ImageFilter.GaussianBlur(9))
 im.paste((3,11,49),(round(x-size/2),round(y-size/2)+13),sh)
 place(pic,x,y)
@functools.lru_cache(32)
def polish(w,h,style):
 yy,xx=np.mgrid[:h,:w];X=xx/w;Y=yy/h;r=min(w,h)*(.32 if style==2 else .118)
 u=abs(xx-w/2+.5)-w/2+r;v=abs(yy-h/2+.5)-h/2+r
 dist=r-np.hypot(u.clip(0),v.clip(0))-np.minimum(np.maximum(u,v),0)
 shine=(.65+.33*np.cos(8*X+5*Y))*np.exp(-((dist-1.4)/1.45)**2)+.17*np.exp(-(dist/9)**2)
 if style==2:
  shine+=.48*np.exp(-((Y-.13-.23*(X-.5)**2)/.062)**2)*np.exp(-((X-.31)/.31)**2)+.4*np.exp(-((dist-6)/2.5)**2)*Y
  base=[(10,69,189),(84,192,255)]
 elif style==1:base=[(9,44,111),(44,145,222)]
 else:base=[(7,13,30),(56,69,90)]
 a=.75*(1-Y)**2+.21*np.sin(6*X+3*Y)+.23*X
 z=np.stack([l+(b-l)*a+210*shine for l,b in zip(*base)]+[dist.clip(0,1)*(255 if style else 212)],2)
 return Image.fromarray(z.clip(0,255).astype('uint8'))
def panel(x,y,w,h,on=False):
 if on:glow(x,y,int(w*.84))
 place(polish(w,h,int(on)),x,y)
def bubble(x,y,w,angle):
 a=Image.new('RGBA',(200,172));p=ImageDraw.Draw(a)
 p.polygon([(52,105),(45,156),(108,109)],'#1966cb');p.line([(46,155),(100,117)],'#79ddff',4)
 a.alpha_composite(polish(190,126,2),(5,5))
 for xx in [55,100,145]:
  p.ellipse((xx-13,57,xx+13,84),'#0b4291');p.ellipse((xx-12,54,xx+12,78),'#e6ffff')
 q=a.resize((w,int(w*.86)),Image.Resampling.LANCZOS).rotate(angle,Image.Resampling.BICUBIC,expand=True)
 im.paste((0,8,32),(int(x-q.width/2),int(y-q.height/2)+7),q.getchannel('A').filter(ImageFilter.GaussianBlur(6)))
 place(q,x,y)
yy,xx=np.mgrid[:H,:W];U=xx+.47*yy
beam=np.maximum(0,np.cos(U/92)+.44*np.sin(U/38)+.14*np.sin(U/14))**2*11*(1-yy/H)
bg=Image.fromarray(np.minimum(255,np.array(bg)+beam[:,:,None]*[.62,.82,1.55]).astype('uint8'))
def render(t,source):
 global d,im
 im=source
 full=any(a<=t<b for a,b in spans)
 if True:
  im=source.copy()
  skin=im.crop((648,121,1500,735))
  a=np.asarray(skin,dtype=np.float32);r,g,b=a.transpose(2,0,1)
  smooth=np.asarray(skin.filter(ImageFilter.GaussianBlur(3.3)),dtype=np.float32)
  delta=smooth-a
  weight=np.clip((r-g-6)/21,0,1)*np.clip((r-b-5)/17,0,1)*np.clip((g-54)/54,0,1)*np.clip((251-g)/39,0,1)
  weight*=1/(1+(delta[:,:,1]/15)**2)
  mask=Image.fromarray((weight*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))
  adjusted=Image.fromarray(np.clip(a+.37*delta+[5,8,8],0,255).astype('uint8'))
  im.paste(adjusted,(648,121),mask)
  face=im.copy()
  if not full: im.paste((0,2,9),(0,0,W,H),shade)
 if full:im=bg.copy()
 d=ImageDraw.Draw(im)
 cyan='#a4e9ff';warm='#ffda9e'
 if full:
  for j,(x,y,r) in enumerate(stars):
   if j%10==0:glow(x,(y-t*10)%H,18)
   dot(x,(y-t*10)%H,r*.65,'#83aed5')
 def book(x,y,w,u):
  pic=books[round(20*sat(u))]
  place(pic.resize((w,w),Image.Resampling.LANCZOS),x,y)
 def man(x,y,h,j=0):
  place(fig[j].resize((round(h*.76),h),Image.Resampling.LANCZOS),x,y)
 def orbit(x,y,r,u):
  for j in range(3):
   h=u+j*2*pi/3;X=x+r*cos(h);Y=y+.79*r*sin(h)
   glow(X,Y,48);dot(X,Y,7,warm)
 if full:
  if learning:
   if t<7:
    txt(722,142,'计划背一百个单词',62)
    for j in range(100):
     X=322+j%20*42;Y=277+j//20*64
     if j<=t*64:
      c=warm if t>=3.36 and j<5 else '#345481' if t>=3.36 else cyan
      d.rounded_rectangle((X,Y,X+32,Y+48),5,c)
    if t>=3.36:txt(722,685,'实际完成五个',71,warm,0)
   elif t<22:
    book(395,489,461,(t-14.18)*1.45)
    for j in range(min(30,int(max(0,t-14.4)*12))):
     X=755+85*(j%5);Y=211+76*(j//5)
     d.rounded_rectangle((X,Y,X+62,Y+53),8,'#123660',cyan,2);txt(X+31,Y+25,'5',35,warm)
    if t>=15.3:txt(723,745,'一个月一百五十个',56)
   elif t<40:
    for j in range(6):
     u=t-30.9-.26*j if j<5 else t-37.05
     if u<0:continue
     X=285+j*174;Y=654-j*68
     d.rounded_rectangle((X-78,Y,X+78,744),9,'#174274',cyan,2)
     txt(X,Y+42,str(j+1),47,warm)
     book(X,Y-140+75*ease(u*2),214,u*1.45)
    txt(714,154,'先稳定完成' if t<36 else '再增加一个',64,warm,0)
   else:
    u=t-49.36
    for j in range(3):
     h=-pi/2+j*2*pi/3;X=725+422*cos(h);Y=465+290*sin(h)
     d.arc((303,175,1147,755),-90+j*120,-90+j*120+min(113,int(u*95)),cyan,6)
     glow(X,Y,136);txt(X,Y,['完成','肯定','再尝试'][j],56)
    book(725,468,369,u*.8);orbit(725,465,297,t*1.5)
  else:
   if t<11 or t>=48:
    u=t-(4.88 if t<11 else 48.92)
    for j in range(3):
     X=320+j*401;v=ease(u*1.5-j*.4)
     if v<=0:continue
     Y=408+round((1-v)*168)
     glow(X,Y,219)
     if j==0:man(X,Y,298,1)
     if j==1:brain(X,Y,322,.5+.4*sin(t))
     if j==2:
      for h in [-1,1,0]:man(X+h*102,Y-abs(h)*62,220 if h else 263,0 if h else 1)
     txt(X,662,['生理自我','心理自我','社会自我'][j],56,warm if u>1.5+j*1.45 or t>48 else 'white')
    if t>=50.8:txt(720,134,'我是谁',74)
   elif t<21:
    man(601,445,570,0)
    for j in range(23):
     Y=716-24*j;d.line((274,Y,348 if j%5==0 else 308,Y),cyan,4)
    Y=716-543*ease((t-11.74)/2);d.line((271,Y,827,Y),warm,3);glow(827,Y,46)
    for j,l in enumerate(['身高','体重','体态']):
     if t>=11.74+1.16*j:txt(1023,287+148*j,l,63)
   elif t<36:
    brain(717,452,451,.5+.46*sin(t*.91))
    for j,l in enumerate(['气质','性格','压力','承受力']):
     h=j*pi/2+.18*sin(t);X=723+493*cos(h);Y=445+303*sin(h)
     glow(X,Y,117);txt(X,Y,l,57,warm if t>=[26.54,28.16,29.68,31.68][j] else 'white')
    orbit(717,452,358,t)
   else:
    for j in range(6):
     h=j*pi/3+.13*t;r=493*ease((t-37.8)*1.6-j*.17)
     X=720+r*cos(h);Y=455+.59*r*sin(h)
     d.line((720,455,X,Y),cyan,3);man(X,Y,179)
     u=(t*.56+j/6)%1;glow(720+(X-720)*u,455+(Y-455)*u,32)
    man(720,455,312,1)
  art=im.copy()
 if full:
  a,b=next((a,b) for a,b in spans if a<=t<b)
  u=(t-a)/(b-a)
  def key(keys):
   for (ta,va),(tb,vb) in zip(keys,keys[1:]):
    if ta<=u<=tb:
     f=(u-ta)/(tb-ta);return va+(vb-va)*f*f*(3-2*f)
   return keys[-1][1]
  sc=key([(0,.87),(.067,1.018),(.115,1),(.92,1), (1,.94)])
  pipoff=off=key([(0,61),(.072,-3),(.124,0),(.93,0),(1,21)])
  alpha=min(1,.25+(t-a)*6,.22+(b-t)*6)
  zoom=key([(0,1),(.48,1.046),(1,1.085)])
  w,h=round(438*sc),round(416*sc)
  x,y=1810-w,round(970-h+off)
  cx=1015;cy=482
  r=500/zoom
  portrait=face.crop((cx-r,cy-r*.95,cx+r,cy+r*.95)).resize((w,h),Image.Resampling.LANCZOS)
  tile=Image.new('RGBA',(w+128,h+128));q=ImageDraw.Draw(tile)
  q.rounded_rectangle((59,74,w+69,h+86),50,(0,5,24,203))
  tile=tile.filter(ImageFilter.GaussianBlur(21));q=ImageDraw.Draw(tile)
  q.rounded_rectangle((52,52,w+76,h+76),51,(89,154,212,104),outline=(182,223,255,190),width=2)
  q.rounded_rectangle((59,59,w+69,h+69),44,(5,22,50,225),outline=(220,251,255,240),width=2)
  mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),39,255)
  tile.paste(portrait,(64,64),mask)
  k=116+(w-103)*(.5-.5*cos(2*pi*u))
  for j in range(-48,49):q.line((k+j,52,k+j,55),(233,250,255,round(244*(1-abs(j)/50))))
  im.paste(tile,(x-64,y-64),tile.getchannel('A').point(lambda v:v*alpha))
 start,s,b,e=next(z for z in caps[::-1] if t>=z[0])
 Y=894 if full else 901
 layer=Image.new('RGBA',(W,196));d=ImageDraw.Draw(layer)
 n=79;m=57
 x=(735 if full else 960)-(len(s)*m+len(b)*n)/2
 anchorY=Y;Y=82
 txt(x+len(s)*m/2,Y,s,m,'white',4)
 xx=x+len(s)*m+len(b)*n/2
 if e and signfont:
  sign=Image.new('RGBA',(1000,300))
  sf=ImageFont.truetype(signfont,134)
  sd=ImageDraw.Draw(sign);sd.text((485,145),e,font=sf,fill='#f44f38',anchor='mm',stroke_width=1)
  sign=sign.crop(sign.getbbox());w=min(321,int(sign.width*.65))
  sign=sign.resize((w,53),Image.Resampling.LANCZOS).rotate(7,Image.Resampling.BICUBIC,expand=True)
  layer.alpha_composite(sign,(int(xx-sign.width/2),Y+26))
 if b:
  a1=Image.new('RGBA',(W,150))
  ImageDraw.Draw(a1).text((xx+3,73),b,font=font(n,0),anchor='mm',fill=C if full else 'white')
  a1=a1.transform(a1.size,Image.Transform.AFFINE,(1,.18,-13,0,1,0),Image.Resampling.BICUBIC)
  layer.alpha_composite(a1,(0,Y-75))
 rect=(0,Y-80,W,Y+105);z=layer.crop(rect);p=ease((t-start)*5)
 if p<1:z=z.filter(ImageFilter.GaussianBlur(3.4*(1-p)))
 mask=z.getchannel('A').filter(ImageFilter.GaussianBlur(3)).point(lambda i:i*.76)
 off=anchorY-80+int(17*(1-p))
 im.paste((0,0,0),(1,off+4,W+1,off+189),mask)
 im.paste(z,(0,off),z)
 v=vertical.copy()
 if full:
  panelart=art.crop((60,0,1380,890)).resize((1080,728));v.paste(panelart,(0,124),blendmask)
  w2=int(608*sc);h2=int(383*sc);rx=round(571/zoom)
  portrait=face.crop((1025-rx,388-round(rx*.63),1025+rx,388+round(rx*.63))).resize((w2,h2))
  m=Image.new('L',(w2,h2));ImageDraw.Draw(m).rounded_rectangle((0,0,w2-1,h2-1),37,255,184,4)
  x2=540-w2//2;y2=int(869+pipoff)
  ImageDraw.Draw(v).rounded_rectangle((x2-6,y2-6,x2+w2+6,y2+h2+6),44,'#163a61',C,3)
  v.paste(portrait,(x2,y2),m)
 else:
  v.paste(face.crop((588,0,1452,1080)).resize((1080,1350)),(0,0))
  v.paste((3,11,27),(0,954,1080,1350),fade)
  v.paste((3,11,27),(0,1350,1080,1920))
  ImageDraw.Draw(v).line((444,1516,636,1516),fill='#527aab',width=3)
  ImageDraw.Draw(v).text((540,1570),name,font=font(36,1),anchor='mm',fill='#8ab3d9')
 L=z.getbbox()
 if L:
  Z=z.crop(L);w3=min(922,int(Z.width*1.27));h3=round(Z.height*w3/Z.width)
  Z=Z.resize((w3,h3),Image.Resampling.LANCZOS)
  v.paste(Z,((1080-w3)//2,1395-h3//2+int(17*(1-p))),Z)
 return im,v
edges=np.minimum(np.arange(728),np.arange(727,-1,-1));blendmask=Image.fromarray(np.uint8(np.tile(np.minimum(255,edges*6)[:,None],(1,1080))))
vertical=bg.resize((1080,1920))
fade=Image.fromarray(np.uint8(np.tile(np.linspace(0,255,396)[:,None],(1,1080))))
if '--preview' in sys.argv:
 for idx,(l,r) in enumerate(spans):
  t=(l+r)/2
  raw=sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',p+'.mp4','-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-'])
  for j,frame in enumerate(render(t,Image.frombytes('RGB',(W,H),raw))):frame.save(f'{p}-preview-{idx}-{j}.jpg')
 sys.exit()
inp=sp.Popen(['ffmpeg','-v','error','-i',p+'.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=-1)
pipes=[sp.Popen(f'ffmpeg -v error -n -f rawvideo -pix_fmt rgb24 -s {sz} -r 25 -i - -i {p}mix.wav -c:v libx264 -threads 4 -crf 16 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart batch/out/{name}_{label}.mp4'.split(),stdin=-1) for sz,label in [('1920x1080','横版'),('1080x1920','竖版')]]
for i in range(N+14):
 if i<N:orig=Image.frombytes('RGB',(W,H),inp.stdout.read(W*H*3))
 for j,f in enumerate(render(i/25,orig)):
  if i>=N:f=Image.blend(f,Image.new('RGB',f.size),(i-N+1)/14)
  if i%50==25:f.resize([(384,216),(216,384)][j]).save(f'batch/{k}{i}_{j}.jpg')
  pipes[j].stdin.write(f.tobytes())
for h in pipes:h.stdin.close();assert h.wait()==0

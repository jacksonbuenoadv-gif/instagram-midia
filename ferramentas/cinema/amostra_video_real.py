import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/instagram-midia/'; S=R+'ferramentas/reels/stock/'
F='/home/claude/instagram-midia/ferramentas/node_modules/@fontsource/montserrat/files/montserrat-latin-%s-normal.woff'
W,H,FPS=1080,1920,30; CUT0,CUT1=6.15,7.85
def m(t): return t if t<=CUT0 else t-(CUT1-CUT0)
# inicio,fim(orig),clip,start,zoom0,zoom1,cx,cy
sh=[(0,1.30,'moto_retrovisor_rua',2.0,1.02,1.12,.5,.55),
(1.30,2.42,'scooter_vindo_frente',2.6,1.05,1.22,.5,.45),
(2.42,3.40,'homem_cabeca_nas_maos',1.0,1.45,1.55,.40,.38),
(3.40,4.62,'moto_por_do_sol_cidade',2.2,1.10,1.20,.5,.72),
(4.62,6.15,'moto_rua_entardecer',.6,1.25,1.12,.5,.55),
(7.85,9.32,'moto_entregador_rua_costas',3.0,1.10,1.25,.62,.55),
(9.32,10.42,'avenida_taxis_moto',5.0,1.10,1.25,.4,.5),
(10.42,11.68,'mao_enfaixada_homem',1.5,1.55,1.68,.72,.14),
(11.68,12.90,'assinatura_papel_close',2.0,1.05,1.12,.5,.45),
(12.90,14.10,'assinatura_papel_close',4.0,1.55,1.75,.45,.35),
(14.10,15.55,'homem_cabeca_nas_maos',4.5,1.12,1.26,.42,.42),
(15.55,17.6,'FOTO',0,1.04,1.14,.5,.30)]
END=m(17.6)
# textos: ini,fim,linhas,(tamanho),destaque
tx=[(0,2.42,['CAIU DE MOTO','INDO TRABALHAR?'],96,1),(2.42,3.40,['“FOI NA RUA”'],104,None),
(3.46,4.60,['ESCUTA'],84,None),(4.62,6.15,['ISSO É ACIDENTE','DE TRABALHO'],84,1),
(8.40,9.32,['CARLOS CAIU'],84,None),(9.42,10.42,['NO CAMINHO','DO SERVIÇO'],84,None),(10.45,11.68,['QUEBROU','O BRAÇO'],84,1),
(11.74,12.90,['O RH RESPONDEU:'],76,None),(12.94,14.10,['“FOI NA RUA.'],88,None),(14.10,15.55,['NÃO É ACIDENTE','DE TRABALHO.”'],84,None),(15.62,17.6,['ERRADO.'],150,0)]
def layer(l,sz,hi):
    from PIL import Image as _I
    while max(ImageFont.truetype(F%'800',sz).getlength(t) for t in l)>W-300: sz-=2
    f=ImageFont.truetype(F%'800',sz); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); lh=int(sz*1.14); y=1270-lh*len(l)//2
    from PIL import ImageFilter
    sd=Image.new('RGBA',(W,H),(0,0,0,0)); q=ImageDraw.Draw(sd)
    for i,t in enumerate(l):
        w=d.textlength(t,font=f); assert w<W-240,(t,w); x=(W-w)/2
        q.text((x,y+i*lh+5),t,font=f,fill=(0,0,0,230)); d.text((x,y+i*lh),t,font=f,fill=(240,190,80,255) if hi==i else (255,255,255,255))
    sd=sd.filter(ImageFilter.GaussianBlur(16)); sd.alpha_composite(im); a=np.asarray(sd).astype(np.float32); return a[...,2::-1],a[...,3:]/255
L=[layer(*x[2:]) for x in tx]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-0.42*np.clip((((xx-W/2)/(W*.78))**2+((yy-H*.45)/(H*.68))**2),0,1)
v*=1-0.38*np.clip((yy-980)/500,0,1)
v=v[...,None]
x=np.arange(256)/255.
s=1/(1+np.exp(-6.2*(x-.5))); s=(s-s[0])/(s[-1]-s[0]); base=.55*x+.45*s
lutB=np.clip(base*0.93+0.045*(1-x)**2,0,1); lutG=np.clip(base*0.965+0.012*(1-x)**2,0,1); lutR=np.clip(base*1.03,0,1)
lut=(np.stack([lutB,lutG,lutR],1)*255).astype(np.uint8)[None]
def grade(f):
    h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h[...,1]=cv2.convertScaleAbs(h[...,1],alpha=.74); f=cv2.cvtColor(h,cv2.COLOR_HSV2BGR); return cv2.LUT(f,lut)
gr=[np.random.default_rng(i).normal(0,2.6,(H//2,W//2,1)).astype(np.float32) for i in range(6)]; gr=[cv2.resize(g,(W,H))[...,None] for g in gr]
foto=cv2.imread(R+'fotos/jackson-gravata-olhar-camera_vertical.jpg')
def cover(f):
    h,w=f.shape[:2]; k=max(W/w,H/h); f=cv2.resize(f,(int(w*k+.5),int(h*k+.5)),interpolation=cv2.INTER_CUBIC); h,w=f.shape[:2]; return f[(h-H)//2:(h-H)//2+H,(w-W)//2:(w-W)//2+W]
out=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','25','-preset','medium','-pix_fmt','yuv420p','/tmp/v.mp4'],stdin=subprocess.PIPE)
cap=None;cur=-1
for n in range(int(END*FPS)):
    t=n/FPS; o=t if t<CUT0 else t+(CUT1-CUT0)
    k=[i for i,q in enumerate(sh) if q[0]<=o][-1]; a,b,cl,st,z0,z1,cx,cy=sh[k]
    if k!=cur:
        cur=k
        if cl!='FOTO': cap=cv2.VideoCapture(S+cl+'.mp4'); sf=cap.get(cv2.CAP_PROP_FPS); cap.set(cv2.CAP_PROP_POS_FRAMES,int(st*sf)); idx=0; fr=cap.read()[1]
    e=o-a
    if cl=='FOTO': f=cover(foto)
    else:
        while idx<int(e*sf):
            r,g=cap.read(); idx+=1
            if r: fr=g
        f=cover(fr)
    p=e/(b-a); z=z0+(z1-z0)*(1-(1-p)**1.6)
    if k in(2,11) and e<.30: z+=.10*(1-e/.30)
    sx=sy=0
    if k in(2,11) and e<.33: q=14*(1-e/.33); sx=q*np.sin(e*70); sy=q*np.cos(e*55)
    M=np.float32([[z,0,W/2-z*(cx*W)],[0,z,H/2-z*(cy*H)]]); M[0,2]=min(0,max(W-z*W,M[0,2]+sx)); M[1,2]=min(0,max(H-z*H,M[1,2]+sy))
    f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if cl=='moto_por_do_sol_cidade': f=cv2.convertScaleAbs(f,alpha=1.9,beta=8)
    f=grade(f).astype(np.float32)*v
    if k in(2,11) and e<.10: f=f*(1+1.3*(1-e/.10))
    f+=gr[n%6]
    for (i0,i1,*_),(rgb,al) in zip(tx,L):
        if i0<=o<i1:
            g=1 if i0==0 else min(1,(o-i0)/.10+.25); y=int(18*(1-g)); A=np.roll(al,y,0)*g if y else al*g; C=np.roll(rgb,y,0) if y else rgb; f=f*(1-A)+C*A
    out.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
out.stdin.close(); out.wait()
af=f"[0:a]atrim=0:{CUT0},asetpts=PTS-STARTPTS[a];[0:a]atrim={CUT1}:17.6,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.04:c1=tri:c2=tri,loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=out:st={END-.35:.2f}:d=0.35[o]"
subprocess.run(['ffmpeg','-y','-v','error','-i',R+'reels/2026-12-23/reel.mp4','-i','/tmp/v.mp4','-filter_complex',af,'-map','1:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart','/home/claude/av/Amostra Cinema - Caiu de moto.mp4'],check=True)

import cv2 as c,numpy as np, math, subprocess,wave,os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,D=720,1280,24,24
R=os.path.dirname(__file__); PW,PH=680,218; F=187
rng=np.random.default_rng(42)
def txt(im,xy,s,size,col=(240,240,240),bold=True,anchor='la'):
 p=Image.fromarray(c.cvtColor(im,c.COLOR_BGR2RGB));ImageDraw.Draw(p).text(xy,s,font=ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-'+('Heavy' if bold else 'Regular')+'.ttf',size),fill=col,anchor=anchor);im[:]=c.cvtColor(np.array(p),c.COLOR_RGB2BGR)
def pt(a):return tuple(np.round(a).astype(int))
def ln(im,a,b,col,w=1):c.line(im,pt(a),pt(b),col,w,c.LINE_AA)
def circ(im,a,r,col,w=-1):c.circle(im,pt(a),r,col,w,c.LINE_AA)
def poly(im,p,col):c.fillConvexPoly(im,np.array(p,np.int32),col,c.LINE_AA)
y,x=np.mgrid[:PH,:PW];b=np.zeros((PH,PW,3),float);b[:]=[25,20,17];b+=np.exp(-((x-80)**2/10000+(y-58)**2/4700))[...,None]*[12,24,43];b+=np.exp(-((x-583)**2/9800+(y-143)**2/7500))[...,None]*[9,16,23];b+=rng.normal(0,1.5,(PH,PW,1));b=np.uint8(np.clip(b,0,255))
for y in range(12,F,26):
 ln(b,(0,y),(PW,y),(37,32,28))
 for x in range(-40+(y//26%2)*43,PW,86):ln(b,(x,y),(x,y+26),(38,32,27))
poly(b,[(0,F),(PW,F),(PW,PH),(0,PH)],(28,27,29));ln(b,(0,F),(PW,F),(61,54,48),2)
for j in range(70):
 x=int(rng.integers(0,PW));y=int(rng.integers(F+3,PH));ln(b,(x,y),(x+int(rng.integers(3,30)),y),(35,34,35))
c.rectangle(b,(530,45),(650,F),(43,43,47),-1)
for y in range(53,F):
 q=(y-53)/(F-53);ln(b,(539,y),(642,y),tuple(int(v) for v in (np.array([47,64,87])*(1-q)+np.array([100,148,197])*q)))
for a,z,h in [(540,551,29),(551,572,44),(574,586,22),(588,608,38),(610,627,56)]:c.rectangle(b,(a,F-h),(z,F),(66,81,100),-1)
poly(b,[(540,F),(640,F),(671,PH),(463,PH)],(51,75,101));poly(b,[(641,54),(659,65),(659,179),(641,187)],(28,29,34))
for i in range(4):ln(b,(642+i*5,56+i*3),(642+i*5,185-i*2),(90,86,80))
ln(b,(534,49),(646,49),(105,98,83),2);ln(b,(533,49),(533,F),(87,80,67),2);c.rectangle(b,(70,37),(81,53),(46,49,55),-1);c.rectangle(b,(72,39),(79,51),(125,196,245),-1)
labels=['IMPULSE','FEAR','MOTIVATION','DISCIPLINE'];colors=[(95,92,247),(230,159,91),(231,117,192),(226,242,240)];backs=[]
for label,col in zip(labels,colors):
 im=b.copy();circ(im,(19,19),4,col);txt(im,(31,6),label,21,col[::-1]);backs.append(im)
heads=[]
for a,z,cap in [('SAME WEIGHT.','DIFFERENT RESPONSE.','Everyone starts in the same place.'),('DAY 10','THE FIRST SETBACK','Force is not the same as progress.'),('DAY 30','WHEN THE FEELING FADES','Some stop. Some begin again.'),('DAY 60','THE QUIET ADVANTAGE','Small steps can outlast big bursts.')]:
 im=np.full((H,W,3),(15,12,11),np.uint8);txt(im,(360,29),'THE PSYCHOLOGY OF RESISTANCE',20,(164,165,174),False,'ma');txt(im,(360,65),a,40,anchor='ma');txt(im,(360,111),z,38,(242,191,112),True,'ma');txt(im,(360,1167),cap,26,(225,223,220),False,'ma');txt(im,(360,1221),'A VISUAL METAPHOR / NOT A PSYCHOLOGICAL TEST',14,(133,136,145),False,'ma');heads.append(im)
paths=[[(0,153,0),(2.8,340,0),(5,357,.15),(7,329,.95),(12,325,.95),(14,352,.25),(16,375,.2),(18,350,1),(24,350,1)],[(0,153,0),(3,161,0),(6,153,.15),(9,175,0),(12,184,0),(15,169,.1),(20,180,0),(24,191,0)],[(0,153,0),(4,300,0),(7,313,.75),(10,307,.8),(13,370,0),(16,410,0),(19,412,.85),(24,414,.85)],[(0,153,0),(4,220,0),(8,283,0),(12,350,0),(16,419,0),(20,489,0),(23,592,0),(24,615,0)]]
def val(p,t,k):
 for a,b in zip(p,p[1:]):
  if t<=b[0]:
   u=max(0,min(1,(t-a[0])/(b[0]-a[0])));u=u*u*(3-2*u);return a[k]*(1-u)+b[k]*u
 return p[-1][k]
def ik(a,b,l1,l2,sign):
 v=b-a;d=max(.01,np.linalg.norm(v));u=v/d;d=min(d,l1+l2-.05);z=(l1*l1-l2*l2+d*d)/(2*d);return a+u*z+np.array([-u[1],u[0]])*math.sqrt(max(0,l1*l1-z*z))*sign
rain=rng.uniform([0,0,22,9],[PW,PH,58,19],(36,4))
def panel(i,t):
 im=backs[i].copy();p=paths[i];x=val(p,t,1);drop=val(p,t,2);speed=(val(p,t+.06,1)-val(p,t-.06,1))/.12;move=min(1,abs(speed)/16);phase=t*math.tau*(1.3 if i else 1.7);col=colors[i];floor=F-2
 for rx,ry,v,l in rain:
  px=(rx-t*v*.22+i*23)%PW;py=(ry+t*v)%F;ln(im,(px,py),(px-3,py+l),(49,48,47))
 weight=max(60,x-110);weight-=max(0,math.sin(phase))*3*move;poly(im,[(weight-25,floor),(weight-19,floor-22),(weight+24,floor-22),(weight+30,floor)],(46,49,54));ln(im,(weight-19,floor-22),(weight+24,floor-22),(112,108,100),2);ln(im,(weight+24,floor-22),(weight+30,floor),(82,80,76),2);circ(im,(weight+24,floor-13),5,(124,124,120),2)
 hip=np.array([x,135-abs(math.sin(phase))*2.4*move]);sh=hip+np.array([7+min(15,max(0,speed)*.4),-32]);head=sh+np.array([6,-15]);f1=np.array([x+16*math.sin(phase)*move-7,floor-max(0,math.cos(phase))*12*move]);f2=np.array([x-16*math.sin(phase)*move+7,floor-max(0,-math.cos(phase))*12*move]);k1=ik(hip,f1,26,26,-1);k2=ik(hip,f2,26,26,-1);h1=sh+np.array([-27,24+5*math.sin(phase)*move]);h2=sh+np.array([13,29-5*math.sin(phase)*move]);e1=ik(sh,h1,19,20,1);e2=ik(sh,h2,19,20,-1)
 stand=[hip,sh,head,f1,f2,k1,k2,h1,h2,e1,e2];prone=[(x-4,171),(x+27,167),(x+43,166),(x-54,184),(x-42,184),(x-30,153),(x-24,178),(x+51,184),(x+7,184),(x+43,179),(x+18,179)];hip,sh,head,f1,f2,k1,k2,h1,h2,e1,e2=[a*(1-drop)+np.array(b)*drop for a,b in zip(stand,prone)]
 c.ellipse(im,(int(x),floor+2),(42,4),0,0,360,(14,15,17),-1,c.LINE_AA)
 start=np.array([weight+25,floor-13]);end=hip+np.array([-5,4]);n=max(6,int(np.linalg.norm(end-start)/7));sag=7+10*(1-move)+drop*4
 for j in range(n+1):
  u=j/n;pp=start*(1-u)+end*u+np.array([0,sag*math.sin(math.pi*u)]);pp[1]=min(floor-2,pp[1]);angle=math.degrees(math.atan2(end[1]-start[1]+sag*math.pi*math.cos(math.pi*u),end[0]-start[0]));c.ellipse(im,pt(pp),(5,2+j%2),angle,0,360,(20,20,22),3,c.LINE_AA);c.ellipse(im,pt(pp),(5,2+j%2),angle,0,360,(135,130,126),1,c.LINE_AA)
 segs=[(hip,k2),(k2,f2),(sh,e2),(e2,h2),(hip,sh),(sh,e1),(e1,h1),(hip,k1),(k1,f1)];g=np.zeros_like(im)
 for a,b in segs:ln(g,a,b,col,10)
 circ(g,head,14,col);im=c.addWeighted(im,1,c.GaussianBlur(g,(0,0),4),.42,0)
 for a,b in segs:ln(im,a,b,(15,17,22),9);ln(im,a,b,col,5)
 for a in [f1,f2]:ln(im,a,a+np.array([8,0]),col,5)
 circ(im,head,12,(17,19,25));circ(im,head,10,col);circ(im,head+np.array([-3,-4]),3,tuple(min(255,k+24) for k in col));circ(im,hip+np.array([-5,4]),4,(177,175,170),1);c.rectangle(im,(0,0),(PW-1,PH-1),(68,64,65),1,c.LINE_AA);return im
c.setNumThreads(1)
out=R+'/silent.mp4';proc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-threads','2','-preset','ultrafast','-crf','21','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for f in range(FPS*D):
 t=f/FPS;im=heads[min(3,int(t//6))].copy()
 for i in range(4):
  y=202+i*230;im[y:y+PH,20:700]=panel(i,t)
 c.rectangle(im,(20,1129),(700,1132),(42,38,37),-1);c.rectangle(im,(20,1129),(20+int(680*t/D),1132),(111,191,242),-1)
 if f in [48,240,552]:c.imwrite(R+f'/preview_{f}.jpg',im)
 proc.stdin.write(im.tobytes())
proc.stdin.close();assert proc.wait()==0
sr=44100;tt=np.arange(sr*D)/sr;r=np.random.default_rng(15);s=r.normal(0,.012,len(tt))+.045*np.sin(2*np.pi*55*tt)*(.55+.45*np.sin(2*np.pi*.13*tt)**2)
for j,st in enumerate(np.arange(0,D,3)):
 q=tt-st;env=np.exp(-np.maximum(q,0)*.7)*(q>=0);freq=[110,130.81,146.83,98][j%4];s+=.035*env*(np.sin(2*np.pi*freq*q)+.3*np.sin(2*np.pi*freq*2*q))
for st in np.arange(.5,D,.73):
 q=tt-st;s+=.038*np.exp(-np.maximum(q,0)*17)*(q>=0)*np.sin(2*np.pi*(61*q-12*q*q))
s*=np.minimum(1,tt/.6)*np.minimum(1,(D-tt)/1.1)
with wave.open(R+'/score.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(s,-.95,.95)*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,'-i',R+'/score.wav','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart','/mnt/data/psychology_same_weight.mp4'],check=True)

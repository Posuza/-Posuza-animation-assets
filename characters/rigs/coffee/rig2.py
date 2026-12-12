import math
from PIL import Image
W,H=1080,1920
def load(folder, names): return {n:Image.open(f'{folder}/{n}.png').convert('RGBA') for n in names}
CFG={
 'alex':dict(folder='alex', s=0.9, head_names=['head_smile','head_laugh','head_worry','head_frown','head_forehead','head_close'],
   parts={'torso':'torso','hips':'shorts','uarm_l':'uarm_l','uarm_r':'uarm_r','farm_l':'farm_l','farm_r':'farm_r',
          'hand_l':'hand_l','hand_r':'hand_r','ulleg_l':'ulleg_l','ulleg_r':'ulleg_r','llleg_l':'llleg_l','llleg_r':'llleg_r','shoe_l':'shoe_l','shoe_r':'shoe_r'},
   piv=dict(head=(78,200),neck=(142,25),hip=(142,290),shL=(40,60),shR=(245,60),hips_top=(98,10),uarm_top=(55,15),uarm_bot=(55,145),
            farm_top=(40,8),farm_bot=(40,171),hand_top=(48,10),ul_top=(55,10),ul_bot=(55,167),ll_top=(42,10),ll_bot=(42,191),shoe_top=(65,20)),
   head_piv=(78,200), hipw_offset=-30, hip_drop=-30),
 'maya':dict(folder='maya', s=1.08, head_names=['head'],
   parts={'torso':'torso','hips':'hips','uarm_l':'uarm_l','uarm_r':'uarm_r','farm_l':'farm_l','farm_r':'farm_r',
          'hand_l':'hand_l','hand_r':'hand_r','ulleg_l':'ulleg_l','ulleg_r':'ulleg_r','llleg_l':'llleg_l','llleg_r':'llleg_r','shoe_l':'shoe_l','shoe_r':'shoe_r'},
   piv=dict(head=(100,215),neck=(108,22),hip=(108,262),shL=(30,55),shR=(187,55),hips_top=(93,12),uarm_top=(50,15),uarm_bot=(50,175),
            farm_top=(30,8),farm_bot=(30,150),hand_top=(40,8),ul_top=(42,10),ul_bot=(42,155),ll_top=(31,10),ll_bot=(31,140),shoe_top=(45,12)),
   head_piv=(100,215), hipw_offset=-28, hip_drop=-30),
}
class Figure:
    def __init__(self, key):
        c=CFG[key]; self.c=c; self.s=c['s']; self.P=c['piv']
        self.img=load(c['folder'], list(c['parts'].values())+c['head_names'])
        self.heads=c['head_names']
    def _place(self, cv, img, part_piv, world, ang, alpha=1.0):
        s=self.s; th=math.radians(ang); cs,sn=math.cos(th),math.sin(th)
        wx,wy=world; px,py=part_piv
        a=cs/s; b=sn/s; cc=(-cs*wx - sn*wy)/s + px
        d=-sn/s; e=cs/s; f=(sn*wx - cs*wy)/s + py
        out=img.transform((W,H), Image.AFFINE, (a,b,cc,d,e,f), resample=Image.BICUBIC)
        cv.alpha_composite(out)
    @staticmethod
    def rot(th,x,y):
        r=math.radians(th); return (x*math.cos(r)-y*math.sin(r), x*math.sin(r)+y*math.cos(r))
    def draw(self, cv, hip, pose, head=0):
        s=self.s; P=self.P; c=self.c; lean=pose.get('lean',0)
        def loc(px,py):  # local point (part-space offsets from hip pivot) -> world
            x,y=(px-P['hip'][0])*s,(py-P['hip'][1])*s
            dx,dy=self.rot(lean,x,y); return (hip[0]+dx, hip[1]+dy)
        # legs
        for side,off in (('l',c['hipw_offset']),('r',-c['hipw_offset'])):
            hipw=(hip[0]+off*s, hip[1]-c['hip_drop']*0)
            a1=pose.get('leg'+side,0); a2=pose.get('knee'+side,0)
            ul=(P['ul_bot'][1]-P['ul_top'][1])*s
            kx,ky=self.rot(a1,0,ul); knee=(hipw[0]+kx, hipw[1]+ky)
            ll=(P['ll_bot'][1]-P['ll_top'][1])*s
            ax,ay=self.rot(a1+a2,0,ll); ank=(knee[0]+ax, knee[1]+ay)
            self._place(cv,self.img[c['parts'][f'ulleg_{side}']],P['ul_top'],hipw,a1)
            self._place(cv,self.img[c['parts'][f'llleg_{side}']],P['ll_top'],knee,a1+a2)
            self._place(cv,self.img[c['parts'][f'shoe_{side}']],P['shoe_top'],ank,a1+a2)
        # hips + torso
        self._place(cv,self.img[c['parts']['hips']],P['hips_top'],(hip[0],hip[1]-30*s),lean)
        self._place(cv,self.img[c['parts']['torso']],P['hip'],hip,lean)
        neck=loc(*P['neck']); shL=loc(*P['shL']); shR=loc(*P['shR'])
        def arm(side,sh,key):
            a1=lean+pose.get('arm'+side,0); a2=pose.get('elb'+side,0); a3=pose.get('wr'+side,0)
            self._place(cv,self.img[c['parts'][f'uarm_{side}']],P['uarm_top'],sh,a1)
            ux,uy=self.rot(a1,0,(P['uarm_bot'][1]-P['uarm_top'][1])*s); el=(sh[0]+ux, sh[1]+uy)
            self._place(cv,self.img[c['parts'][f'farm_{side}']],P['farm_top'],el,a1+a2)
            fx,fy=self.rot(a1+a2,0,(P['farm_bot'][1]-P['farm_top'][1])*s); wr=(el[0]+fx, el[1]+fy)
            self._place(cv,self.img[c['parts'][f'hand_{side}']],P['hand_top'],wr,a1+a2+a3)
            return wr
        hl=arm('l',shL,'l'); hr=arm('r',shR,'r')
        self._place(cv,self.img[self.heads[head % len(self.heads)]],P['head'],neck,lean+pose.get('head',0))
        return dict(neck=neck,handL=hl,handR=hr)

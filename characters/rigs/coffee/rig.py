import math
from PIL import Image
W,H=1080,1920
P={k:Image.open(f'parts/{k}.png').convert('RGBA') for k in
   ['head_smile','head_laugh','head_worry','head_frown','head_forehead','head_close',
    'torso','shorts','uarm_l','uarm_r','farm_l','farm_r','hand_l','hand_r','ulleg_l','ulleg_r','llleg_l','llleg_r','shoe_l','shoe_r']}
# pivots in part pixel coords (estimated from previews, refined by test render)
PIV={'head':(78,200),'torso_neck':(142,25),'torso_hip':(142,290),'torso_shL':(40,60),'torso_shR':(245,60),
     'shorts_top':(98,10),'uarm_top':(55,15),'uarm_bot':(55,145),'farm_top':(40,8),'farm_bot':(40,171),
     'hand_top':(48,10),'ul_top':(55,10),'ul_bot':(55,167),'ll_top':(42,10),'ll_bot':(42,191),'shoe_top':(65,20)}
def R(th,x,y):
    c,s=math.cos(th),math.sin(th); return (x*c-y*s, x*s+y*c)
def place(cv, img, part_piv, world, ang, s=1.0, alpha=1.0):
    th=math.radians(ang); c,sn=math.cos(th),math.sin(th)
    wx,wy=world; px,py=part_piv
    # inverse affine: src = part_piv + R(-th)*(dst - world)/s
    a=c/s; b=sn/s; cc=(-c*wx - sn*wy)/s + px
    d=-sn/s; e=c/s; f=(sn*wx - c*wy)/s + py
    out=img.transform((W,H), Image.AFFINE, (a,b,cc,d,e,f), resample=Image.BICUBIC)
    if alpha<1:
        A=out.getchannel('A').point(lambda v:int(v*alpha)); out.putalpha(A)
    cv.alpha_composite(out)
def add(p,q): return (p[0]+q[0],p[1]+q[1])
def sub(p,q): return (p[0]-q[0],p[1]-q[1])
def rot_v(th,v):
    return R(math.radians(th),v[0],v[1])
def draw_alex(cv, hip, pose, head='head_smile', s=1.0):
    """pose: dict of angles in degrees. hip=(x,y) world point of hip, s=scale."""
    lean=pose.get('lean',0)
    def W_(local_from_hip): return add(hip, rot_v(lean, (local_from_hip[0]*s, local_from_hip[1]*s)))
    # legs (behind)
    for side,hipx,ang_key in (('l',-30,'legL'),('r',30,'legR')):
        hipw=add(hip,(hipx*s,0))
        a1=pose.get(ang_key,0); a2=pose.get(ang_key+'_k',0)
        kn_off=rot_v(a1,(0,(PIV['ul_bot'][1]-PIV['ul_top'][1])*s))
        knee=add(hipw,kn_off)
        place(cv,P[f'ulleg_{side}'],PIV['ul_top'],hipw,a1,s)
        place(cv,P[f'llleg_{side}'],PIV['ll_top'],knee,a1+a2,s)
        ank=add(knee, rot_v(a1+a2,(0,(PIV['ll_bot'][1]-PIV['ll_top'][1])*s)))
        place(cv,P[f'shoe_{side}'],PIV['shoe_top'],ank,a1+a2,s)
    # shorts + torso
    hipw=hip
    place(cv,P['shorts'],PIV['shorts_top'],add(hip,(0,-30*s)),lean,s)
    place(cv,P['torso'],PIV['torso_hip'],hip,lean,s)
    neck=W_((PIV['torso_neck'][0]-PIV['torso_hip'][0], PIV['torso_neck'][1]-PIV['torso_hip'][1]))
    shL=W_((PIV['torso_shL'][0]-PIV['torso_hip'][0], PIV['torso_shL'][1]-PIV['torso_hip'][1]))
    shR=W_((PIV['torso_shR'][0]-PIV['torso_hip'][0], PIV['torso_shR'][1]-PIV['torso_hip'][1]))
    def arm(side,sh,key):
        a1=lean+pose.get(key+'1',0); a2=pose.get(key+'2',0); a3=pose.get(key+'3',0)
        place(cv,P[f'uarm_{side}'],PIV['uarm_top'],sh,a1,s)
        el=add(sh, rot_v(a1,(0,(PIV['uarm_bot'][1]-PIV['uarm_top'][1])*s)))
        place(cv,P[f'farm_{side}'],PIV['farm_top'],el,a1+a2,s)
        wr=add(el, rot_v(a1+a2,(0,(PIV['farm_bot'][1]-PIV['farm_top'][1])*s)))
        place(cv,P[f'hand_{side}'],PIV['hand_top'],wr,a1+a2+a3,s)
        return wr
    armL_end=arm('l',shL,'armL')
    armR_end=arm('r',shR,'armR')
    # head
    place(cv,P[head],PIV['head'],neck,lean+pose.get('head',0),s)
    return dict(neck=neck,handL=armL_end,handR=armR_end)

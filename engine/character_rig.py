"""Original reusable Pillow vector-like 2D rig. No external assets.
Coordinates in design units. draw_character expects a Pillow ImageDraw context.
Pose angles are degrees from the downwards vertical; zero = straight down.
This is a prototype, not a full physics/IK engine; callers control foot contact.
"""
from dataclasses import dataclass, replace
from math import sin, cos, radians

@dataclass(frozen=True)
class Family:
    head: float
    torso_w: float
    torso_h: float
    upper_arm: float
    forearm: float
    thigh: float
    shin: float
    stroke: float
    shape: str = 'round'

FAMILIES = {
 'classic_stick': Family(10,4,36,16,16,21,21,4,'stick'),
 'tall_slim': Family(10,12,45,20,19,26,25,5),
 'short_round': Family(15,33,28,14,13,15,15,7),
 'broad_stocky': Family(13,39,36,19,17,20,18,9),
 'big_head': Family(24,14,25,14,13,17,16,5),
 'geometric': Family(15,25,32,17,15,20,19,6,'square'),
 'expressive_cartoon': Family(18,23,32,18,16,21,20,7),
 'minimal_silhouette': Family(11,18,39,18,17,23,22,6,'silhouette'),
 'humanlike': Family(12,27,40,19,18,23,22,8,'human'),
}
PALETTES = ['#2563EB','#EF4444','#16A34A','#9333EA','#0891B2','#F97316','#DB2777','#4F46E5']
@dataclass(frozen=True)
class Pose:
    lean: float=0
    head_tilt: float=0
    left_arm: float=25
    right_arm: float=-25
    left_elbow: float=12
    right_elbow: float=-12
    left_leg: float=8
    right_leg: float=-8
    left_knee: float=-8
    right_knee: float=8
    gaze: float=0
    blink: bool=False
    expression: str='neutral'

def draw_character(draw, x, y, family='classic_stick', color='#2563EB', scale=1.0, pose=None, outline='#172033', proportions=None):
    """x,y = hip anchor. Returns joint positions in canvas pixels. Use returned ankles to align feet."""
    f=FAMILIES[family]; f=replace(f,**(proportions or {})); p=pose or Pose()
    def v(a,b,ang):
        return (a[0]+sin(radians(ang))*b,a[1]+cos(radians(ang))*b)
    def xy(q): return (round(x+q[0]*scale),round(y+q[1]*scale))
    def line(a,b,w,c): draw.line([xy(a),xy(b)],fill=c,width=max(1,round(w*scale)))
    def disk(q,r,c,edge=None,ew=1):
        cx,cy=xy(q); rr=r*scale
        draw.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=c,outline=edge,width=max(1,round(ew*scale)))
    def limb(points,w):
        for col,th in [(outline,w+3),(color,w)]:
            for a,b in zip(points,points[1:]): line(a,b,th,col)
            for q in points: disk(q,th/2,col)
    hip=(0,0); shoulder=v(hip,f.torso_h,180+p.lean); head=v(shoulder,f.head+5,180+p.lean+p.head_tilt)
    joints={'hip':hip,'shoulder':shoulder,'head':head}
    for side,sign,ang,knee in [('left',-1,p.left_leg,p.left_knee),('right',1,p.right_leg,p.right_knee)]:
        h=(sign*max(2,f.torso_w*.23),0); k=v(h,f.thigh,ang); ankle=v(k,f.shin,ang+knee)
        limb([h,k,ankle],f.stroke); limb([ankle,(ankle[0]+sign*5,ankle[1])],f.stroke)
        joints[side+'_knee']=k; joints[side+'_ankle']=ankle
    # Capsule-like torso via polygon and shoulder/hip joints; rigid torso supports lean.
    dx=cos(radians(p.lean))*f.torso_w/2; dy=-sin(radians(p.lean))*f.torso_w/2
    if f.shape=='stick': limb([hip,shoulder],f.stroke)
    else:
        pts=[(shoulder[0]-dx,shoulder[1]-dy),(shoulder[0]+dx,shoulder[1]+dy),(hip[0]+dx*.75,hip[1]+dy*.75),(hip[0]-dx*.75,hip[1]-dy*.75)]
        if f.shape=='round':
            # Draw a broad rounded stroke along spine, with matching border.
            limb([hip,shoulder],f.torso_w*.80)
        else: draw.polygon([xy(q) for q in pts],fill=color,outline=outline,width=max(1,round(2*scale)))
    for side,sign,ang,bend in [('left',-1,p.left_arm,p.left_elbow),('right',1,p.right_arm,p.right_elbow)]:
        s=(shoulder[0]+sign*max(2,f.torso_w/2),shoulder[1]); e=v(s,f.upper_arm,ang); hand=v(e,f.forearm,ang+bend)
        limb([s,e,hand],f.stroke); joints[side+'_elbow']=e;joints[side+'_wrist']=hand
    if f.shape=='square':
        cx,cy=xy(head);r=f.head*scale;draw.rounded_rectangle((cx-r,cy-r,cx+r,cy+r),radius=4*scale,fill=color,outline=outline,width=max(1,round(2*scale)))
    else: disk(head,f.head,color,outline,2)
    if f.shape not in ('stick','silhouette'):
        for offset in [-.32,.32]:
            eye=(head[0]+f.head*(offset+p.gaze*.12),head[1]-f.head*.15)
            if p.blink: line((eye[0]-2,eye[1]),(eye[0]+2,eye[1]),1.5,'#FFFFFF')
            else: disk(eye,max(1.2,f.head*.095),'#FFFFFF')
        m=(head[0],head[1]+f.head*.36);w=f.head*.24
        if p.expression=='happy':
            line((m[0]-w,m[1]-1), (m[0],m[1]+2),1.5,'#FFFFFF');line((m[0],m[1]+2),(m[0]+w,m[1]-1),1.5,'#FFFFFF')
        elif p.expression=='worried':
            line((m[0]-w,m[1]+2),(m[0],m[1]-1),1.5,'#FFFFFF');line((m[0],m[1]-1),(m[0]+w,m[1]+2),1.5,'#FFFFFF')
        else: line((m[0]-w,m[1]),(m[0]+w,m[1]),1.5,'#FFFFFF')
    return {k:xy(q) for k,q in joints.items()}

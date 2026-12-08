import math, subprocess
STAR="M0,-100 L24.7,-34 L95.1,-30.9 L40,13 L58.8,80.9 L0,42 L-58.8,80.9 L-40,13 L-95.1,-30.9 L-24.7,-34Z"
LW=5  # outline half... outline width each side
def d(a): return (math.cos(math.radians(a)), math.sin(math.radians(a)))
def add(p,v,k=1): return (p[0]+v[0]*k, p[1]+v[1]*k)
def pts(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in ps)
class Ink:
    def __init__(s,c): s.c=c
    def tube(s,ps,w,fill,cap='round'):
        dd='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in ps)
        return (f'<path d="{dd}" fill="none" stroke="{s.c["ink"]}" stroke-width="{w+2*LW}" stroke-linecap="{cap}" stroke-linejoin="round"/>',
                f'<path d="{dd}" fill="none" stroke="{fill}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>')
    def blob(s,dd,fill):  # filled shape with outline
        return f'<path d="{dd}" fill="{fill}" stroke="{s.c["ink"]}" stroke-width="{LW}" stroke-linejoin="round"/>'
    def line(s,dd,w=LW):
        return f'<path d="{dd}" fill="none" stroke="{s.c["ink"]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def group(pairs, extra=''):
    # pairs: list of (outline, fill); outlines first then fills -> unified silhouette
    return ''.join(o for o,f in pairs)+''.join(f for o,f in pairs)+extra
def hand(K, wrist, ang, kind, s):
    """s=+1: thumb on the counter-clockwise side of the hand direction (viewer's perspective), -1 the other."""
    c=K.c; skin=c['skin']; u=d(ang); C=add(wrist,u,11)
    parts=[]; extra=''
    R=16 if kind=='open' else 15
    palm=(f'<circle cx="{C[0]:.1f}" cy="{C[1]:.1f}" r="{R+LW}" fill="{c["ink"]}"/>', f'<circle cx="{C[0]:.1f}" cy="{C[1]:.1f}" r="{R}" fill="{skin}"/>')
    parts.append(K.tube([wrist,C],22,skin))
    parts.append(palm)
    def finger(a,base,L,w=9.5):
        b=add(C,d(ang+a),base); t=add(b,d(ang+a*0.6),L)
        return K.tube([b,t],w,skin)
    thumb_side=-s
    if kind=='open':
        for a,L in ((-38,15),(-13,20),(12,20),(36,16)):
            b=add(C,d(ang+a),10); t=add(b,d(ang+a*0.9),L)
            parts.append(K.tube([b,t],9,skin))
        tb=add(C,d(ang+thumb_side*82),10); tt=add(tb,d(ang+thumb_side*55),14)
        parts.append(K.tube([tb,tt],10,skin))
    elif kind in ('point','fist'):
        ts=thumb_side
        if kind=='point':
            b=add(C,d(ang+ts*38),9); t=add(b,d(ang+ts*6),28)
            parts.append(K.tube([b,t],10,skin))
        # curled finger knuckles on the far side
        ks=[add(C,d(ang-ts*a),15) for a in (10,45,80)]
        kn=''.join(K.line(f"M{k[0]:.1f},{k[1]:.1f} m{-d(ang-ts*a)[0]*5:.1f},{-d(ang-ts*a)[1]*5:.1f} l{d(ang-ts*a)[0]*5:.1f},{d(ang-ts*a)[1]*5:.1f}",3) for k,a in zip(ks,(10,45,80)))
        # thumb lying across the front of the curled fingers
        t0=add(C,d(ang+ts*110),11); t1=add(C,d(ang-ts*20),5)
        th=group([K.tube([t0,t1],10.5,skin)])
        extra=th+kn
    return group(parts, extra)
def skin_tube(K, ps): return group([K.tube(ps,22,K.c['skin'])])
def mid(a,b,t): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
def head(K, eyes='up', mouth='wow', brows='up'):
    c=K.c; ink=c['ink']; o=[]
    o.append(K.blob("M178,312 V372 Q200,384 222,372 V312 Z",c['skin']))
    o.append(f'<circle cx="100" cy="222" r="22" fill="{c["skin"]}" stroke="{ink}" stroke-width="{LW}"/><circle cx="300" cy="222" r="22" fill="{c["skin"]}" stroke="{ink}" stroke-width="{LW}"/>')
    o.append(K.line("M95,213 Q107,222 98,233 M305,213 Q293,222 302,233",4))
    o.append(K.blob("M200,96 C268,96 304,146 304,208 C304,276 262,330 200,330 C138,330 96,276 96,208 C96,146 132,96 200,96 Z",c['skin']))
    # under-hair halftone shade on forehead
    o.append(f'<path d="M110,190 C130,160 170,156 196,164 C220,154 262,158 290,190 C270,174 240,168 220,172 C200,180 176,180 150,174 C132,176 118,182 110,190 Z" fill="url(#htInk)" opacity="0.55"/>')
    o.append(K.blob("M92,206 C84,154 104,112 146,94 L138,50 L176,82 L196,24 L222,80 L262,46 L256,98 C294,118 314,158 308,206 C296,172 272,152 242,148 C232,162 214,166 198,158 C184,170 162,170 148,158 C126,160 104,178 92,206 Z",c['hair']))
    o.append(K.line("M150,62 L168,84 M232,62 L226,90",3.2))  # hair strand marks
    # brows
    B={'up':"M136,174 Q156,158 178,168 M222,168 Q244,158 264,174",
       'think':"M136,166 Q156,150 178,160 M222,176 Q244,172 264,178",
       'soft':"M138,178 Q157,168 176,174 M224,174 Q243,168 262,178"}[brows]
    o.append(K.line(B,7))
    if eyes=='happy':
        o.append(K.line("M140,218 Q160,196 180,218 M220,218 Q240,196 260,218",7))
    else:
        o.append(f'<ellipse cx="160" cy="214" rx="23" ry="27" fill="{c["eye"]}" stroke="{ink}" stroke-width="{LW}"/><ellipse cx="240" cy="214" rx="23" ry="27" fill="{c["eye"]}" stroke="{ink}" stroke-width="{LW}"/>')
        off={'up':(8,-12),'front':(2,3),'side':(-9,-11),'down':(1,11)}[eyes]
        for ex in (160,240):
            px,py=ex+off[0],214+off[1]
            o.append(f'<circle cx="{px}" cy="{py}" r="11.5" fill="{ink}"/><circle cx="{px+4}" cy="{py-4}" r="3.6" fill="{c["eye"]}"/>')
        if eyes=='down':
            for ex in (160,240):
                o.append(f'<path d="M{ex-26},206 Q{ex},178 {ex+26},206 Q{ex},200 {ex-26},206 Z" fill="{c["skin"]}" stroke="{ink}" stroke-width="{LW}" stroke-linejoin="round"/>')
    # blush halftone + freckles
    o.append(f'<circle cx="130" cy="262" r="19" fill="url(#htBlush)"/><circle cx="270" cy="262" r="19" fill="url(#htBlush)"/>')
    o.append(''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{ink}"/>' for x,y in [(122,256),(132,266),(140,254),(262,254),(270,266),(280,256)]))
    o.append(K.line("M198,236 Q211,249 196,256",LW))
    M={'wow':("M178,282 C178,266 222,266 222,282 C222,306 210,316 200,316 C190,316 178,306 178,282 Z","M186,304 Q200,292 214,304 Q208,314 200,314 Q192,314 186,304 Z"),
       'smile':("M174,278 Q200,284 226,278 Q224,312 200,316 Q176,312 174,278 Z","M184,304 Q200,294 216,304 Q208,315 200,315 Q192,315 184,304 Z"),
       'big':("M166,274 Q200,282 234,274 Q232,322 200,326 Q168,322 166,274 Z","M180,312 Q200,298 220,312 Q210,325 200,325 Q190,325 180,312 Z"),
       'hmm':None,'grin':None}[mouth]
    if M:
        o.append(f'<path d="{M[0]}" fill="{c["mouth"]}" stroke="{ink}" stroke-width="{LW}" stroke-linejoin="round"/><path d="{M[1]}" fill="{c["tongue"]}"/>')
        if mouth in ('smile','big'):
            o.append(f'<path d="{M[0].split("Q")[0]}Q200,{284 if mouth=="smile" else 282} {226 if mouth=="smile" else 234},{278 if mouth=="smile" else 274} L{222 if mouth=="smile" else 230},{288 if mouth=="smile" else 286} Q200,{294 if mouth=="smile" else 292} {178 if mouth=="smile" else 170},{288 if mouth=="smile" else 286} Z" fill="#FFFFFF"/>')
    elif mouth=='hmm':
        o.append(K.line("M186,292 Q196,286 204,292 Q212,298 220,290",5.5))
    elif mouth=='grin':
        o.append(K.line("M180,284 Q200,304 220,284",5.5))
    return ''.join(o)
TORSO="M136,384 Q200,366 264,384 Q276,430 270,476 Q200,488 130,476 Q124,430 136,384 Z"
def shirt(K, arms):
    c=K.c
    pairs=[(f'<path d="{TORSO}" fill="{c["ink"]}" stroke="{c["ink"]}" stroke-width="{2*LW}" stroke-linejoin="round"/>', f'<path d="{TORSO}" fill="{c["shirt"]}"/>')]
    for a in arms:
        pairs.append(K.tube([a['sh'], mid(a['sh'],a['el'],0.55)],32,c['shirt']))
    o=group(pairs)
    o+=f'<path d="M136,400 Q128,440 134,470 Q146,472 150,470 Q142,440 148,402 Z" fill="url(#htInk)" opacity="0.45"/>'
    o+=K.line("M182,374 Q200,392 218,374",4.5)
    o+=f'<path d="{STAR}" transform="translate(200,430) scale(0.2) rotate(-8)" fill="{c["chest"]}" stroke="{c["ink"]}" stroke-width="22" stroke-linejoin="round"/>'
    return o
def shorts(K):
    return K.blob("M134,468 L266,468 L272,532 L210,534 L200,508 L190,534 L128,532 Z",K.c['shorts'])
def legs(K, pose='stand'):
    c=K.c
    L={'stand':([(168,528),(166,604)],[(232,528),(234,604)]),
       'jump':([(168,526),(150,566),(156,600)],[(232,526),(250,566),(244,600)])}[pose]
    out=group([K.tube(L[0],26,c['skin']),K.tube(L[1],26,c['skin'])])
    for leg,dirx in ((L[0],-1),(L[1],1)):
        ax,ay=leg[-1]
        X=lambda x: ax+dirx*(x-ax)
        out+=K.blob(f"M{X(ax-14)},{ay+16} L{X(ax-14)},{ay+2} Q{X(ax-14)},{ay-8} {X(ax-2)},{ay-8} L{X(ax+8)},{ay-8} Q{X(ax+30)},{ay-4} {X(ax+30)},{ay+10} Q{X(ax+30)},{ay+16} {X(ax+24)},{ay+16} Z",c['shoe'])
        out+=K.line(f"M{X(ax-14)},{ay+10} L{X(ax+29)},{ay+10}",3)
    return out
SH_L,SH_R=(146,394),(254,394)
POSES={
 'point':dict(arms=[dict(sh=SH_L,el=(124,442),wr=(128,488),kind='fist',ang=95,s=1,front=False),
                    dict(sh=SH_R,el=(300,352),wr=(326,302),kind='point',ang=-62,s=1,front=False)],
              legs='stand',face=('up','wow','up')),
 'ask':dict(arms=[dict(sh=SH_L,el=(124,442),wr=(128,488),kind='fist',ang=95,s=1,front=False),
                  dict(sh=SH_R,el=(304,346),wr=(326,276),kind='open',ang=-80,s=1,front=False)],
            legs='stand',face=('front','smile','up')),
 'think':dict(arms=[dict(sh=SH_R,el=(272,450),wr=(204,462),kind='fist',ang=184,s=1,front=True),
                    dict(sh=SH_L,el=(150,456),wr=(174,352),kind='fist',ang=-78,s=-1,front=True)],
              legs='stand',face=('side','hmm','think')),
 'cheer':dict(arms=[dict(sh=SH_L,el=(104,342),wr=(84,278),kind='open',ang=-106,s=-1,front=False),
                    dict(sh=SH_R,el=(296,342),wr=(316,278),kind='open',ang=-74,s=1,front=False)],
              legs='jump',face=('happy','big','soft')),
 'read':dict(arms=[dict(sh=SH_L,el=(120,450),wr=(132,470),kind='fist',ang=-15,s=-1,front=True),
                   dict(sh=SH_R,el=(280,450),wr=(268,470),kind='fist',ang=195,s=1,front=True)],
             legs='stand',face=('down','grin','soft')),
}
def kid(c, pose):
    K=Ink(c); P=POSES[pose]; o=[]
    o.append(legs(K,P['legs'])); o.append(shorts(K))
    for a in P['arms']:
        o.append(skin_tube(K,[a['sh'],a['el']] if a['front'] else [a['sh'],a['el'],a['wr']]))
    o.append(shirt(K,P['arms']))
    for a in P['arms']:
        if a['front']: o.append(skin_tube(K,[a['el'],a['wr']]))
    if pose=='read': o.append(book(K))
    o.append(head(K,*P['face']))
    for a in P['arms']:
        o.append(hand(K,a['wr'],a['ang'],a['kind'],a['s']))
    o.append(extras(K,pose))
    return ''.join(o)
def extras(K,pose):
    c=K.c
    if pose=='think':
        return (f'<circle cx="318" cy="150" r="7" fill="{c["eye"]}" stroke="{c["ink"]}" stroke-width="4"/><circle cx="334" cy="124" r="10" fill="{c["eye"]}" stroke="{c["ink"]}" stroke-width="4"/>'
                f'<path d="{STAR}" transform="translate(352,82) scale(0.3) rotate(10)" fill="{c["chest"]}" stroke="{c["ink"]}" stroke-width="16" stroke-linejoin="round"/>')
    if pose=='ask':
        return f'<text x="342" y="196" font-family="Noto Sans CJK SC, Noto Sans SC, sans-serif" font-weight="700" font-size="60" fill="{c["chest"]}" stroke="{c["ink"]}" stroke-width="2">?</text>'
    if pose=='cheer':
        return ''.join(f'<path d="{STAR}" transform="translate({x},{y}) scale({k}) rotate({r})" fill="{c["shirt"]}" stroke="{c["ink"]}" stroke-width="{4/k:.0f}" stroke-linejoin="round"/>' for x,y,k,r in ((60,180,0.14,-12),(342,178,0.16,14),(120,40,0.1,0)))
    return ''
def book(K):
    c=K.c; o=[]
    o.append(K.blob("M112,398 L200,412 L288,398 L292,486 L200,500 L108,486 Z",c['book']))
    o.append(K.blob("M120,404 Q160,400 200,414 L200,492 Q160,478 120,482 Z",c['eye']))
    o.append(K.blob("M280,404 Q240,400 200,414 L200,492 Q240,478 280,482 Z",c['eye']))
    for i,y in enumerate((424,438,452,466)):
        o.append(K.line(f"M132,{y} Q160,{y-3} 188,{y+5} M212,{y+5} Q240,{y-3} 268,{y}",2.6))
    o.append(f'<path d="M212,{446} Q240,{437} 270,{440} L270,{456} Q240,{453} 212,{462} Z" fill="{c["chest"]}" opacity="0.55"/>')
    return ''.join(o)
DEFS=lambda c: f'''<defs><pattern id="htInk" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.4" fill="{c["ink"]}"/></pattern>
<pattern id="htBlush" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.9" fill="{c["blush"]}"/></pattern></defs>'''
P1=dict(ink='#2A4A9C',skin='#FFC9B9',hair='#F15060',shirt='#FFE800',shorts='#3255A4',shoe='#F15060',chest='#F15060',eye='#FFFFFF',blush='#F15060',mouth='#7A1F3A',tongue='#FF7B8A',book='#3255A4',bg='#F3EEE1')
if __name__=='__main__':
    import sys
    c=P1; poses=['point','ask','think','cheer','read']
    tiles=[]
    for p in poses:
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 0 380 640" width="380" height="640"><rect x="0" y="0" width="400" height="700" fill="{c["bg"]}"/>{DEFS(c)}{kid(c,p)}</svg>'
        open(f'{p}.svg','w').write(svg); subprocess.run(['rsvg-convert',f'{p}.svg','-o',f'{p}.png'],check=True)
    subprocess.run(['convert']+[f'{p}.png' for p in poses]+['+append','sheet.png'],check=True)

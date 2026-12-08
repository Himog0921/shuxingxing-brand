# 小星 v4: richer costume, accessories, companion, crayon hatching. Builds on kid.py geometry.
from kid import Ink, group, hand, d, add, mid, STAR, LW, POSES, book
import kid as K1
def tex(dd, kind='path', w=None, color='url(#hatch)'):
    if kind=='path': return f'<path d="{dd}" fill="{color}"/>'
    return f'<path d="{dd}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def ttube(K, ps, w, fill, hatch=True):
    o,f=K.tube(ps,w,fill)
    dd='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in ps)
    return (o, f+(tex(dd,'stroke',w) if hatch else ''))
def pairblob(K, dd, fill, hatch=True):
    c=K.c
    return (f'<path d="{dd}" fill="{c["ink"]}" stroke="{c["ink"]}" stroke-width="{2*LW}" stroke-linejoin="round"/>',
            f'<path d="{dd}" fill="{fill}"/>'+(tex(dd) if hatch else ''))
# ---------------- head ----------------
def head(K, eyes='up', mouth='wow', brows='up', hat=None):
    c=K.c; ink=c['ink']; o=[]
    o.append(K.blob("M178,312 V372 Q200,384 222,372 V312 Z",c['skin']))
    o.append(f'<path d="M178,330 Q200,346 222,330 V318 H178 Z" fill="url(#htInk)" opacity="0.5"/>')
    o.append(f'<circle cx="100" cy="222" r="22" fill="{c["skin"]}" stroke="{ink}" stroke-width="{LW}"/>')
    o.append(K.line("M95,213 Q107,222 98,233",4))
    o.append(K.blob("M200,96 C268,96 304,146 304,208 C304,276 262,330 200,330 C138,330 96,276 96,208 C96,146 132,96 200,96 Z",c['skin']))
    o.append(f'<path d="M110,190 C130,160 170,156 196,164 C220,154 262,158 290,190 C270,174 240,168 220,172 C200,180 176,180 150,174 C132,176 118,182 110,190 Z" fill="url(#htInk)" opacity="0.55"/>')
    HAIR_CAP="M92,206 C84,154 104,112 146,94 C176,80 228,80 256,98 C294,118 314,158 308,206 C296,172 272,152 242,148 C232,162 214,166 198,158 C184,170 162,170 148,158 C126,160 104,178 92,206 Z"
    HAIR="M92,206 C84,154 104,112 146,94 L138,50 L176,82 L196,24 L222,80 L262,46 L256,98 C294,118 314,158 308,206 C296,172 272,152 242,148 C232,162 214,166 198,158 C184,170 162,170 148,158 C126,160 104,178 92,206 Z"
    covered = hat in ('beanie','cap','beret','paper')
    H = HAIR_CAP if covered else HAIR
    o.append(K.blob(H,c['hair'])); o.append(tex(H))
    o.append(f'<path d="M112,150 Q126,118 152,104 M268,108 Q292,128 300,160" fill="none" stroke="{c["hair2"]}" stroke-width="5" stroke-linecap="round"/>')
    if not covered:
        o.append(f'<path d="M176,92 Q186,70 194,50 M230,96 Q240,76 250,62" fill="none" stroke="{c["hair2"]}" stroke-width="5" stroke-linecap="round"/>')
        o.append(K.line("M150,62 L168,84 M232,62 L226,90",3.2))
    o.append(f'<path d="M124,170 Q134,140 158,124 M250,124 Q272,138 284,166" fill="none" stroke="{c["paper"]}" stroke-width="3" stroke-linecap="round" opacity="0.7"/>')
    if hat is None or hat=='lamp':
        o.append(f'<path d="{STAR}" transform="translate(126,150) scale(0.17) rotate(-14)" fill="{c["clip"]}" stroke="{ink}" stroke-width="24" stroke-linejoin="round"/>')
    if hat: o.append(hat_svg(K,hat))
    B={'up':"M138,172 Q156,160 176,168 M224,168 Q244,160 262,172",
       'think':"M138,164 Q156,150 176,160 M224,176 Q244,172 262,178",
       'soft':"M140,178 Q157,170 174,175 M226,175 Q243,170 260,178"}[brows]
    o.append(K.line(B,6))
    if eyes=='happy':
        o.append(K.line("M140,218 Q160,198 180,218 M220,218 Q240,198 260,218",6.5))
    else:
        for ex in (160,240):
            o.append(f'<circle cx="{ex}" cy="214" r="25" fill="{c["eye"]}" stroke="{ink}" stroke-width="{LW}"/>')
        off={'up':(6,-10),'front':(1,2),'side':(-8,-9),'down':(1,9)}[eyes]
        for ex in (160,240):
            px,py=ex+off[0],214+off[1]
            o.append(f'<circle cx="{px}" cy="{py}" r="9.5" fill="{ink}"/><circle cx="{px+3.5}" cy="{py-3.5}" r="3" fill="{c["eye"]}"/>')
        o.append(K.line("M136,200 Q140,192 146,190 M254,190 Q260,192 264,200",2.4) if eyes!='down' else '')
        if eyes=='down':
            for ex in (160,240):
                o.append(f'<path d="M{ex-28},210 Q{ex},176 {ex+28},210 Q{ex},202 {ex-28},210 Z" fill="{c["skin"]}" stroke="{ink}" stroke-width="{LW}" stroke-linejoin="round"/>')
                o.append(K.line(f"M{ex-14},{213} l-3,6 M{ex},{215} l0,7 M{ex+14},{213} l3,6",2.4))
    o.append(f'<circle cx="128" cy="264" r="20" fill="url(#htBlush)"/><circle cx="272" cy="264" r="20" fill="url(#htBlush)"/>')
    fr=[(118,250),(128,258),(138,250),(124,270),(142,264),(182,246),(218,246),(262,250),(272,258),(282,250),(258,264),(276,270)]
    o.append(''.join(f'<circle cx="{x}" cy="{y}" r="2.3" fill="{c["hair2"]}"/>' for x,y in fr))
    o.append(f'<path d="M199,232 Q214,250 207,259 Q200,265 191,259 Q186,250 199,232 Z" fill="{c["nose"]}" stroke="{ink}" stroke-width="4" stroke-linejoin="round"/><circle cx="196" cy="250" r="2.6" fill="{c["eye"]}" opacity="0.8"/>')
    M=K1.head.__code__  # placeholder to keep import alive
    mouths={'wow':("M182,284 C182,270 218,270 218,284 C218,304 208,312 200,312 C192,312 182,304 182,284 Z","M189,302 Q200,293 211,302 Q206,310 200,310 Q194,310 189,302 Z"),
       'smile':("M176,280 Q200,286 224,280 Q222,310 200,314 Q178,310 176,280 Z","M186,302 Q200,294 214,302 Q207,312 200,312 Q193,312 186,302 Z"),
       'big':("M168,276 Q200,284 232,276 Q230,320 200,324 Q170,320 168,276 Z","M182,310 Q200,298 218,310 Q209,322 200,322 Q191,322 182,310 Z")}
    if mouth in mouths:
        a,t=mouths[mouth]
        o.append(f'<path d="{a}" fill="{c["mouth"]}" stroke="{ink}" stroke-width="{LW}" stroke-linejoin="round"/><path d="{t}" fill="{c["tongue"]}"/>')
        if mouth=='smile': o.append(f'<path d="M180,283 Q200,288 220,283 L218,291 Q200,296 182,291 Z" fill="#FFFFFF"/>')
        if mouth=='big': o.append(f'<path d="M172,279 Q200,286 228,279 L225,289 Q200,296 175,289 Z" fill="#FFFFFF"/>')
    elif mouth=='hmm': o.append(K.line("M186,294 Q196,288 204,294 Q212,300 220,292",5))
    elif mouth=='grin': o.append(K.line("M182,286 Q200,304 218,286",5))
    o.append(f'<circle cx="300" cy="222" r="22" fill="{c["skin"]}" stroke="{ink}" stroke-width="{LW}"/>')
    o.append(K.line("M305,213 Q293,222 302,233",4))
    o.append(f'<circle cx="300" cy="238" r="5" fill="{c["clip"]}" stroke="{ink}" stroke-width="2.5"/>')
    return ''.join(o)
def hat_svg(K, hat):
    c=K.c; ink=c['ink']; o=''
    if hat=='beanie':
        D="M88,140 C84,84 136,40 200,40 C264,40 316,84 312,140 Z"
        o+=K.blob(D,c['jacket2'])+tex(D)
        o+=K.line("M130,64 Q124,100 122,132 M166,46 Q162,90 162,128 M234,46 Q238,90 238,128 M270,64 Q276,100 278,132",2.4)
        B="M82,128 Q200,102 318,128 L320,158 Q200,134 80,158 Z"
        o+=K.blob(B,c['jacket'])+tex(B)
        o+=''.join(K.line(f"M{x},{126-abs(x-200)*-0.0+ (abs(x-200)**2)/600:.0f} l0,{24}",2.2) for x in range(96,310,14))
        o+=f'<path d="{STAR}" transform="translate(200,34) scale(0.27) rotate(6)" fill="{c["jacket3"]}" stroke="{ink}" stroke-width="18" stroke-linejoin="round"/><path d="{STAR}" transform="translate(200,34) scale(0.27) rotate(6)" fill="url(#hatch)"/>'
    elif hat=='cap':
        D="M98,138 C96,76 146,50 200,50 C254,50 304,76 302,138 Z"
        o+=K.blob(D,c['jacket'])+tex(D)
        o+=K.line("M200,52 V136 M156,58 Q138,90 136,136 M244,58 Q262,90 264,136",2.6)
        o+=f'<circle cx="200" cy="52" r="8" fill="{c["jacket3"]}" stroke="{ink}" stroke-width="4"/>'
        o+=f'<circle cx="200" cy="100" r="20" fill="{c["paper"]}" stroke="{ink}" stroke-width="4"/><circle cx="200" cy="100" r="12" fill="none" stroke="{c["jacket2"]}" stroke-width="6"/><path d="{STAR}" transform="translate(200,100) scale(0.075)" fill="{c["jacket3"]}"/>'
        o+=f'<path d="M110,150 Q200,134 290,150 Q200,148 110,164 Z" fill="url(#htInk)" opacity="0.7"/>'
        o+=K.blob("M84,128 Q200,100 316,128 Q336,146 310,160 Q200,138 90,160 Q66,146 84,128 Z",c['jacket3'])
        o+=f'<path d="M100,140 Q200,118 300,140 Q200,130 100,150 Z" fill="url(#hatch)"/>'
        o+=K.line("M98,136 Q200,112 302,136",2.2)
    elif hat=='beret':
        o+=K.blob("M296,124 L326,84 L314,128 Z",c['hair'])
        D="M66,116 C64,70 146,44 214,48 C282,52 326,80 314,110 C306,130 252,136 200,134 C140,132 68,140 66,116 Z"
        o+=K.blob(D,c['pants'])+tex(D)
        o+=K.line("M92,128 Q200,144 300,124",2.6)
        o+=K.line("M212,50 Q214,34 228,32",5)
        o+=f'<path d="M104,92 Q150,66 210,64" fill="none" stroke="{c["paper"]}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>'
    elif hat=='paper':
        D="M90,134 L200,10 L310,134 Z"
        o+=K.blob(D,c['paper'])
        o+=''.join(K.line(f"M{200-w},{y} H{200+w-8}",2.2) for y,w in ((60,30),(76,44),(92,58),(108,72)))
        o+=K.line("M126,124 H170 M180,124 H214",2.2)
        o+=f'<path d="{STAR}" transform="translate(242,104) scale(0.12) rotate(12)" fill="{c["jacket3"]}" stroke="{ink}" stroke-width="30" stroke-linejoin="round"/>'
        B="M78,124 L322,124 L316,150 L84,150 Z"
        o+=K.blob(B,c['paper'])
        o+=f'<path d="M84,137 H316" stroke="{c["jacket"]}" stroke-width="3" stroke-dasharray="6 6"/>'
        o+=K.line("M200,10 L200,30",2)
    elif hat=='lamp':
        o+=f'<path d="M186,116 L40,-20 L150,-40 L214,110 Z" fill="{c["bag"]}" opacity="0.45"/>'
        o+=group([K.tube([(92,152),(140,128),(200,120),(260,128),(308,152)],12,c['strap'])])
        o+=K.blob("M176,104 H224 Q232,104 232,112 V132 Q232,140 224,140 H176 Q168,140 168,132 V112 Q168,104 176,104 Z",c['jacket'])
        o+=f'<circle cx="200" cy="122" r="12" fill="{c["bag"]}" stroke="{ink}" stroke-width="4"/><circle cx="196" cy="118" r="4" fill="{c["paper"]}"/>'
    return o
# ---------------- body ----------------
TEE="M138,386 Q200,368 262,386 Q274,430 268,480 Q200,492 132,480 Q126,430 138,386 Z"
PANEL_L="M138,384 Q160,374 184,372 Q190,420 180,486 Q156,488 130,482 Q124,430 138,384 Z"
PANEL_R="M262,384 Q240,374 216,372 Q210,420 220,486 Q244,488 270,482 Q276,430 262,384 Z"
def pants(K, pose):
    c=K.c
    L={'stand':([(170,500),(168,594)],[(230,500),(232,594)]),
       'jump':([(170,498),(150,548),(157,592)],[(230,498),(250,548),(243,592)])}[pose]
    out=group([pairblob(K,"M140,470 L260,470 L264,516 L136,516 Z",c['pants']), ttube(K,L[0],36,c['pants']), ttube(K,L[1],36,c['pants'])])
    out+=K.line("M200,480 V512",3)
    for leg,dirx in ((L[0],-1),(L[1],1)):
        a,b=leg[-2],leg[-1]
        cu0=mid(a,b,0.9)
        out+=group([K.tube([cu0,b],38,c['pants2'],cap='butt')])
        ax,ay=b
        out+=group([K.tube([(ax,ay+4),(ax,ay+14)],22,'url(#sock)',cap='butt')])
        sy=ay+20
        X=lambda x: ax+dirx*(x-ax)
        out+=K.blob(f"M{X(ax-15)},{sy+16} L{X(ax-15)},{sy+2} Q{X(ax-15)},{sy-8} {X(ax-2)},{sy-8} L{X(ax+8)},{sy-8} Q{X(ax+32)},{sy-4} {X(ax+32)},{sy+10} Q{X(ax+32)},{sy+16} {X(ax+26)},{sy+16} Z",c['shoe'])
        out+=f'<path d="M{X(ax-15)},{sy+10} L{X(ax+31)},{sy+10} L{X(ax+30)},{sy+16} L{X(ax-15)},{sy+16} Z" fill="{c["paper"]}"/>'
        out+=K.line(f"M{X(ax-15)},{sy+10} L{X(ax+31)},{sy+10} M{X(ax+2)},{sy-4} l{dirx*8},4 M{X(ax+8)},{sy-6} l{dirx*8},4",2.6)
    return out
def jacket(K, arms):
    c=K.c; o=''
    o+=K.blob(TEE,'url(#tee)')
    pairs=[pairblob(K,PANEL_L,c['jacket']),pairblob(K,PANEL_R,c['jacket'])]
    for a in arms: pairs.append(ttube(K,[a['sh'],mid(a['sh'],a['el'],0.55)],34,c['jacket']))
    o+=group(pairs)
    # lapels / collars
    o+=K.blob("M184,372 L162,380 Q160,398 178,430 Q182,404 186,380 Z",c['jacket2'])
    o+=K.blob("M216,372 L238,380 Q240,398 222,430 Q218,404 214,380 Z",c['jacket3'])
    # badge on left panel: the brand ☉
    o+=f'<circle cx="156" cy="446" r="13" fill="{c["paper"]}" stroke="{c["ink"]}" stroke-width="4"/><circle cx="156" cy="446" r="7" fill="none" stroke="{c["jacket3"]}" stroke-width="4"/><path d="{STAR}" transform="translate(156,446) scale(0.045)" fill="{c["jacket3"]}"/>'
    # pocket with flap on right panel
    o+=K.blob("M228,436 H262 Q264,462 258,470 H232 Q226,462 228,436 Z",c['jacket'])
    o+=(f'<g transform="translate(252,420) rotate(8)"><path d="M-6,-30 H6 V22 H-6 Z" fill="{c["pencil"]}" stroke="{c["ink"]}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="M-6,-30 V-38 Q0,-44 6,-38 V-30 Z" fill="{c["nose"]}" stroke="{c["ink"]}" stroke-width="4" stroke-linejoin="round"/><path d="M-6,-28 H6" stroke="{c["ink"]}" stroke-width="3"/><path d="M0,-24 V20" stroke="{c["ink"]}" stroke-width="1.6" opacity="0.5"/></g>')
    o+=K.blob("M226,432 H264 V446 Q245,452 226,446 Z",c['jacket2'])
    o+=f'<circle cx="245" cy="444" r="3" fill="{c["ink"]}"/>'
    # seam stitches
    o+=f'<path d="M140,474 Q156,478 178,478 M222,478 Q244,478 262,474" fill="none" stroke="{c["paper"]}" stroke-width="2" stroke-dasharray="4 5" opacity="0.8"/>'
    return o
def strap_bag(K):
    c=K.c; o=''
    o+=group([K.tube([(150,386),(258,492)],12,c['strap'])])
    o+=K.blob("M236,486 H296 Q300,522 290,536 H242 Q232,522 236,486 Z",c['bag']); o+=tex("M236,486 H296 Q300,522 290,536 H242 Q232,522 236,486 Z")
    o+=K.blob("M234,482 H298 V506 Q266,516 234,506 Z",c['jacket3'])
    o+=f'<path d="{STAR}" transform="translate(266,500) scale(0.09)" fill="{c["bag"]}" stroke="{c["ink"]}" stroke-width="30" stroke-linejoin="round"/>'
    # a book peeking out
    o+=K.blob("M246,478 L250,456 L276,460 L272,482 Z",c['book'])
    o+=K.line("M252,466 L270,469",2.4)
    return o
def sleeve_arm(K, pts):
    c=K.c
    out=group([ttube(K,pts,28,c['jacket'])])
    a,b=pts[-2],pts[-1]
    out+=group([K.tube([mid(a,b,0.74),mid(a,b,0.92)],32,c['jacket3'])])
    return out
def buddy(K, pose):
    c=K.c; x,y,r=(116,360,-12) if pose!='cheer' else (200,40,8)
    if pose=='read': x,y,r=(300,372,10)
    s=0.33
    o=f'<g transform="translate({x},{y}) rotate({r})">'
    o+=f'<path d="{STAR}" transform="scale({s})" fill="{c["buddy"]}" stroke="{c["ink"]}" stroke-width="{4.5/s:.1f}" stroke-linejoin="round"/>'
    o+=f'<path d="{STAR}" transform="scale({s})" fill="url(#hatch)"/>'
    o+=f'<path d="M-12,-2 q4,-5 8,0 M4,-2 q4,-5 8,0" fill="none" stroke="{c["ink"]}" stroke-width="2.8" stroke-linecap="round"/>'
    o+=f'<circle cx="-14" cy="7" r="4.5" fill="{c["blush"]}" opacity="0.7"/><circle cx="14" cy="7" r="4.5" fill="{c["blush"]}" opacity="0.7"/>'
    o+=f'<path d="M-4,8 q4,4 8,0" fill="none" stroke="{c["ink"]}" stroke-width="2.6" stroke-linecap="round"/>'
    o+='</g>'
    return o
def kid(c, pose, hat=None, face=None):
    K=Ink(c); P=POSES[pose]; o=[]
    o.append(pants(K,P['legs']))
    for a in P['arms']:
        if not a['front']: o.append(sleeve_arm(K,[a['sh'],a['el'],a['wr']]))
        else: o.append(group([ttube(K,[a['sh'],a['el']],28,c['jacket'])]))
    o.append(jacket(K,P['arms']))
    o.append(strap_bag(K))
    for a in P['arms']:
        if a['front']: o.append(sleeve_arm(K,[a['el'],a['wr']]))
    if pose=='read': o.append(book(K))
    o.append(head(K,*(face or P['face']),hat=hat))
    for a in P['arms']:
        o.append(hand(K,a['wr'],a['ang'],a['kind'],a['s']))
    o.append(buddy(K,pose))
    o.append(K1.extras(K,pose).replace('<text x="342" y="196"','<text x="362" y="204"').replace('cx="318" cy="150"','cx="340" cy="156"').replace('cx="334" cy="124"','cx="356" cy="128"').replace('translate(352,82)','translate(370,86)'))
    return ''.join(o)
# open the raised arms a little so hands clear the pencil behind the ear
POSES['ask']['arms'][1].update(el=(318,348),wr=(348,284),ang=-74)
POSES['cheer']['arms'][0].update(el=(96,344),wr=(70,284),ang=-114)
POSES['cheer']['arms'][1].update(el=(306,344),wr=(334,282),ang=-66)

POSES['bust']=dict(arms=[dict(sh=(146,394),el=(124,442),wr=(128,488),kind='fist',ang=95,s=1,front=False),
                         dict(sh=(254,394),el=(276,442),wr=(272,488),kind='fist',ang=85,s=-1,front=False)],
                   legs='stand',face=('front','smile','up'))
HATS=[(None,'不戴帽','front','smile','up'),('beanie','毛线帽 · 星星毛球','happy','big','soft'),('cap','鸭舌帽 · ☉ 徽标','front','grin','up'),
      ('beret','贝雷帽 · 小画家','side','hmm','think'),('paper','书页折纸帽','up','wow','up'),('lamp','夜读头灯','up','smile','up')]

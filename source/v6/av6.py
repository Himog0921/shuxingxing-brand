import sys, math, subprocess
sys.path.insert(0,'/home/claude/work/v5'); sys.path.insert(0,'/home/claude/work/m2'); sys.path.insert(0,'/home/claude/work')
import pal
# ---- high-saturation palette ----
V=dict(paper='#FFF8E6',ink='#0E1E6B',blue='#1E46E0',red='#FF2E4D',yellow='#FFD60A',orange='#FF8A1F',green='#14A05A',sky='#CFE0FF',night='#0E1E6B',cream='#FFF4D2')
pal.FINAL.update(V)
from pal import MASCOT
import kid3
from grid16 import fig16
from slogan import glyph, _hmtx, _cmap
from scenes import rough, ht, grain
C=dict(MASCOT)
C.update(paper=V['paper'],ink=V['ink'],skin='#FFC4B0',hair=V['red'],hair2='#C81E3C',chest=V['red'],blush=V['red'],book=V['blue'],shade=V['blue'],
  jacket=V['blue'],jacket2=V['yellow'],jacket3=V['red'],tee=V['paper'],tee2=V['red'],pants=V['orange'],pants2=V['yellow'],sock=V['blue'],shoe=V['red'],
  strap=V['ink'],bag=V['yellow'],pencil=V['yellow'],nose='#FF7A8A',clip=V['yellow'],buddy=V['yellow'],shirt=V['yellow'])
SPEC=[s for s in kid3.STYLES if s[0]=='找到啦'][0]
STAR="M0,-100 L24.7,-34 L95.1,-30.9 L40,13 L58.8,80.9 L0,42 L-58.8,80.9 L-40,13 L-95.1,-30.9 L-24.7,-34Z"
def arc_lettering(text, cx, cy, r, a_mid, size, uid, face, emph, emc, ink, shade, track=0.08, bottom=True):
    advs=[_hmtx[_cmap[ord(ch)]][0]*size/1000*(1+track) for ch in text]
    total=sum(advs)-size*track
    ang_total=total/r
    # bottom arc reads left->right with decreasing angle (SVG y-down: 90deg = bottom)
    a=math.radians(a_mid)+ang_total/2 if bottom else math.radians(a_mid)-ang_total/2
    plain=[]; em=[]
    for ch,adv in zip(text,advs):
        w=adv/(1+track) if adv else 0
        da=(adv/r)
        ac=a-da/2*(1 if bottom else -1)
        x=cx+r*math.cos(ac); y=cy+r*math.sin(ac)
        rot=math.degrees(ac)-90 if bottom else math.degrees(ac)+90
        d,_=glyph(ch,-w/2,size*0.36,size)
        p=f'<path d="{d}" transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})"/>'
        (em if ch in emph else plain).append(p)
        a=a-da if bottom else a+da
    o=size*0.075; dep=max(4,int(size*0.08))
    allg=''.join(plain+em)
    ex=''.join(f'<use href="#{uid}-g" x="{i}" y="{i}"/>' for i in range(1,dep+1))
    return (f'<defs><g id="{uid}-g">{allg}</g><pattern id="{uid}-ht" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.9" fill="{shade}"/></pattern>'
            f'{rough(uid+"-rf",3,4,(-3,2.3))}</defs>'
            f'<g filter="url(#{uid}-rf)"><g fill="url(#{uid}-ht)" stroke="url(#{uid}-ht)" stroke-width="{2*o:.1f}" stroke-linejoin="round">{ex}</g></g>'
            f'<use href="#{uid}-g" fill="{ink}" stroke="{ink}" stroke-width="{2*o:.1f}" stroke-linejoin="round"/>'
            f'<g fill="{face}">{"".join(plain)}</g><g fill="{emc}">{"".join(em)}</g>')
def avatar(variant='main'):
    W=1080; cx=cy=540
    if variant=='main':   sq,ring,disc,shadow=V['red'],V['blue'],V['yellow'],V['red']
    else:                 sq,ring,disc,shadow=V['blue'],V['red'],V['yellow'],V['blue']
    u='a'+variant
    b=f'<rect width="{W}" height="{W}" fill="{sq}"/>'
    b+=''.join(f'<path d="{STAR}" transform="translate({x},{y}) scale({k}) rotate({r})" fill="{V["paper"]}" stroke="{V["ink"]}" stroke-width="{5/k:.0f}" stroke-linejoin="round"/>' for x,y,k,r in ((70,90,0.16,-12),(1010,980,0.14,10),(80,1000,0.1,0),(1000,70,0.1,8)))
    b+=f'<defs>{rough(u+"r",10,3,(-3.6,3.1))}{ht(u+"h",V["ink"],2.3,7,75)}</defs>'
    b+=f'<g filter="url(#{u}r)"><circle cx="{cx+12}" cy="{cy+12}" r="520" fill="url(#{u}h)"/><circle cx="{cx}" cy="{cy}" r="520" fill="{ring}"/></g>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="414" fill="none" stroke="{V["paper"]}" stroke-width="7"/>'
    b+=f'<g filter="url(#{u}r)"><circle cx="{cx}" cy="{cy}" r="408" fill="{disc}"/></g>'
    b+=f'<clipPath id="{u}cp"><circle cx="{cx}" cy="{cy}" r="406"/><rect x="0" y="0" width="1080" height="520"/></clipPath>'
    # mascot: figure coords (-20..440, -60..680) ; scale s, head centred
    s=1.95; tx=540-200*s; ty=448-208*s
    fig=fig16(C,SPEC,u+'f')
    b+=f'<g clip-path="url(#{u}cp)"><svg x="{tx-20*s:.0f}" y="{ty-60*s:.0f}" width="{460*s:.0f}" height="{740*s:.0f}" viewBox="-20 -60 460 740" overflow="visible">{fig}</svg></g>'
    # slogan on bottom arc
    face=V['paper']; emc=V['yellow']
    b+=arc_lettering('让每个孩子，都找到进入文字的方式。',cx,cy,466,90,52,u+'s',face,'文字',emc,V['ink'],shadow)
    # little stars on the top of the ring
    b+=''.join(f'<path d="{STAR}" transform="translate({cx+466*math.cos(math.radians(a)):.0f},{cy+466*math.sin(math.radians(a)):.0f}) scale(0.11) rotate({a+90})" fill="{V["yellow"]}" stroke="{V["ink"]}" stroke-width="40" stroke-linejoin="round"/>' for a in (-150,-120,-60,-30))
    b+=grain(W,W,u+'g',0.2)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">{b}</svg>'
if __name__=='__main__':
    for v in ('main','alt'):
        open(f'/home/claude/work/v6/av_{v}.svg','w').write(avatar(v))
        subprocess.run(['rsvg-convert',f'/home/claude/work/v6/av_{v}.svg','-o',f'/home/claude/work/v6/av_{v}.png'],check=True)

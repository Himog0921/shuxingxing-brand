import re, subprocess
import riso, kid2
from riso import PAL
from scenes import rough, ht, grain, logo_svg
E='/home/claude/work/export/'
def bust(c,u,hat=None,face=None):
    body=kid2.kid(c,'bust',hat,face)
    for pid in ('htInk','htBlush','hatch','tee','sock'): body=body.replace(f'url(#{pid})',f'url(#{u}-{pid})')
    return (f'<defs>{riso.defs(c,u)}<g id="{u}-fig">{body}</g><mask id="{u}-mk" maskUnits="userSpaceOnUse" x="0" y="-60" width="420" height="720"><use href="#{u}-fig" filter="url(#{u}-wh)" transform="translate(9,8)"/></mask></defs>'
            f'<rect x="0" y="-60" width="420" height="720" fill="url(#{u}-htSh)" mask="url(#{u}-mk)"/><use href="#{u}-fig" filter="url(#{u}-pp)"/><g filter="url(#{u}-rk)"><use href="#{u}-fig"/></g>')
def stack_svg(c,u,x,y,w):
    s=open(E+'shuxingxing_stack_color.svg').read()
    vb=re.search(r'viewBox="([^"]+)"',s).group(1); vx,vy,vw,vh=map(float,vb.split())
    L=c['logo']
    def layer(n): return re.search(rf'<g id="{n}"><path d="([^"]+)"',s).group(1)
    st=s[s.index('<g id="星星-stars">'):s.index('</g>',s.index('<g id="星星-stars">'))+4].replace('#F15060',L['red'])
    h=w*vh/vw
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h:.0f}" viewBox="{vb}" overflow="visible"><defs><pattern id="{u}-lht" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.8" fill="{L["shade"]}"/></pattern>'
            f'<filter id="{u}-lrf" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="4" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 2.3" result="m"/><feComposite in="d" in2="m" operator="in"/></filter></defs>'
            f'<g filter="url(#{u}-lrf)"><path d="{layer("投影-extrude")}" fill="url(#{u}-lht)" fill-rule="evenodd"/><path d="{layer("描边-outline")}" fill="{L["ink"]}" fill-rule="evenodd"/></g><path d="{layer("字面-face")}" fill="{L["face"]}" fill-rule="evenodd"/>{st}</svg>')
def wrap(c,u,inner):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080"><defs>{rough(u+'r')}{ht(u+'h2',c['flood2'],2.2,7,75)}</defs>
<rect width="1080" height="1080" fill="{c['paper']}"/>{inner}{grain(1080,1080,u+'g',0.28)}</svg>'''
def arc_text(txt,cx,cy,r,a0,a1,size,fill,weight=700):
    import math
    n=len(txt); out=''
    for i,ch in enumerate(txt):
        a=math.radians(a0+(a1-a0)*(i+0.5)/n)
        x=cx+r*math.cos(a); y=cy+r*math.sin(a); rot=math.degrees(a)+90
        out+=f'<text x="{x:.1f}" y="{y:.1f}" transform="rotate({rot:.1f} {x:.1f} {y:.1f})" text-anchor="middle" dominant-baseline="central" font-family="Noto Sans CJK SC" font-weight="{weight}" font-size="{size}" fill="{fill}">{ch}</text>'
    return out
def optA(k):  # stamp: ring with slogan + mascot in disc + wordmark breaking the frame
    c=PAL[k]; u='A'+k
    inner=(f'<g filter="url(#{u}r)"><circle cx="540" cy="540" r="500" fill="{c["ink"]}"/></g>'
           f'<circle cx="540" cy="540" r="404" fill="{c["flood"]}" stroke="{c["paper"]}" stroke-width="8"/>'
           + arc_text('让每个孩子 都找到进入文字的方式',540,540,452,-168,-12,42,c['paper'])
           + ''.join(f'<path d="M0,-100 L24.7,-34 L95.1,-30.9 L40,13 L58.8,80.9 L0,42 L-58.8,80.9 L-40,13 L-95.1,-30.9 L-24.7,-34Z" transform="translate({x},{y}) scale(0.13)" fill="{c["flood"]}"/>' for x,y in ((110,620),(970,620)))
           + f'<clipPath id="{u}cp"><circle cx="540" cy="540" r="400"/></clipPath>'
           f'<g clip-path="url(#{u}cp)"><g transform="translate(300,130) scale(1.2)">{bust(c,u+"f")}</g></g>'
           + f'<path d="M140,672 H940 L974,744 L940,816 L974,896 H106 L140,816 L106,744 Z" fill="{c["paper"]}" stroke="{c["ink"]}" stroke-width="6" stroke-linejoin="round"/>'
           + logo_svg(c,u+'L',220,664,640))
    return wrap(c,u,inner)
def optB(k):  # plinth: mascot rising behind a big wordmark
    c=PAL[k]; u='B'+k
    inner=(f'<g filter="url(#{u}r)"><circle cx="556" cy="476" r="380" fill="url(#{u}h2)"/><circle cx="540" cy="460" r="380" fill="{c["flood"]}"/></g>'
           f'<g transform="translate(290,40) scale(1.25)">{bust(c,u+"f")}</g>'
           f'<rect x="0" y="690" width="1080" height="390" fill="{c["paper"]}"/>'
           + logo_svg(c,u+'L',150,640,800))
    return wrap(c,u,inner)
def optC(k):  # stacked wordmark + mascot leaning in
    c=PAL[k]; u='C'+k
    inner=(f'<g filter="url(#{u}r)"><circle cx="560" cy="560" r="420" fill="url(#{u}h2)"/><circle cx="540" cy="540" r="420" fill="{c["flood"]}"/></g>'
           f'<g transform="translate(400,40) scale(1.45)">{bust(c,u+"f",None,("side","smile","up"))}</g>'
           + stack_svg(c,u+'S',120,300,440))
    return wrap(c,u,inner)
if __name__=='__main__':
    for nm,fn in (('A',optA),('B',optB),('C',optC)):
        open(f'av{nm}.svg','w').write(fn('classic')); subprocess.run(['rsvg-convert',f'av{nm}.svg','-o',f'av{nm}.png'],check=True)
    subprocess.run('for n in A B C; do convert av$n.png \\( +clone -alpha extract -fill black -colorize 100 -fill white -draw "circle 540,540 540,0" \\) -alpha off -compose copy_opacity -composite -background "#D8D2C2" -flatten -resize 400x c$n.png; convert av$n.png -resize 48x48 -filter point -resize 160x160 s$n.png; done; convert cA.png cB.png cC.png +append row1.png; convert sA.png sB.png sC.png +append row2.png; convert row1.png row2.png -gravity center -append avopts.png',shell=True,check=True)

import subprocess, sys, re, math
sys.path.insert(0,'/home/claude/work/m2'); sys.path.insert(0,'/home/claude/work')
import kid3, riso
from grid16 import fig16
from pal import FINAL as F, MASCOT as C
from scenes import rough, ht, grain, logo_svg, buddy
from avatars import stack_svg, arc_text
from slogan import lettering
FONT='Noto Sans SC, Source Han Sans SC, Noto Sans CJK SC, PingFang SC, sans-serif'
S={s[0]:s for s in kid3.STYLES}
_n=[0]
def uid(p='u'):
    _n[0]+=1; return f'{p}{_n[0]}'
def put(name,x,y,h,flip=False):
    w=h*460/740; u=uid('f')
    inner=fig16(C,S[name] if isinstance(name,str) else name,u)
    if flip: inner=f'<g transform="translate(440,0) scale(-1,1)">{inner}</g>'
    return f'<svg x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" viewBox="-20 -60 460 740" overflow="visible">{inner}</svg>'
def T(x,y,txt,size,weight=400,fill=None,anchor='start',ls=0):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-weight="{weight}" font-size="{size}" fill="{fill or F["ink"]}" text-anchor="{anchor}" letter-spacing="{ls}">{txt}</text>'
def word(x,y,w): return logo_svg(C,uid('L'),x,y,w)
def stack(x,y,w): return stack_svg(C,uid('S'),x,y,w)
def slogan(x,y,size,lines=None,align='left'):
    g,w,h=lettering(lines or ['让每个孩子，都找到进入文字的方式。'],size,uid('sl'),x0=x,y0=y,align=align); return g
def chips(x,y,size=22,items=('ADHD','阅读障碍','读写障碍','家庭教育科普'),bg=None,fg=None):
    o=''; 
    for t in items:
        w=len(t)*size*(0.62 if t.isascii() else 1.0)+size*1.4
        o+=f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{size*1.9:.0f}" rx="{size*0.95:.0f}" fill="{bg or F["paper"]}" stroke="{fg or F["ink"]}" stroke-width="{max(2,size/10):.1f}"/>'
        o+=T(x+w/2,y+size*1.32,t,size,700,fg or F['ink'],'middle')
        x+=w+size*0.5
    return o
def flood(cx,cy,r,col=None,col2=None,dx=16,dy=16,drop=(-2.4,2.05)):
    u=uid('fl')
    return (f'<defs>{rough(u+"r",16,3,drop)}{ht(u+"h",col2 or F["blue"],2.2,7,75)}</defs>'
            f'<g filter="url(#{u}r)"><circle cx="{cx+dx}" cy="{cy+dy}" r="{r}" fill="url(#{u}h)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{col or F["yellow"]}"/></g>')
def rect_flood(x,y,w,h,col):
    u=uid('rf')
    return f'<defs>{rough(u,6,7,(-2.2,2.0))}</defs><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" filter="url(#{u})"/>'
def stars_count(pts,s=46):
    c=dict(C); c['shirt']=F['yellow']
    path='M'+' Q'.join([]) if False else ''
    o=''
    for i,(x,y,sz) in enumerate(pts): o+=buddy(x,y,sz,c,i+1)
    if len(pts)>1:
        d='M'+' L'.join(f'{x},{y}' for x,y,_ in pts)
        o=f'<path d="{d}" fill="none" stroke="{F["ink"]}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>'+o
    return o.replace("font-family=\"Noto Sans CJK SC\"",f'font-family="{FONT}"')
def doc(W,H,body,bg=None,gr=0.26):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg or F["paper"]}"/>{body}{grain(W,H,uid("g"),gr) if gr else ""}</svg>'
def render(svg,path,w=None,pdf=False):
    sp=path.rsplit('.',1)[0]+'.svg'
    open(sp,'w').write(svg)
    args=['rsvg-convert',sp,'-o',path]+(['-w',str(w)] if w else [])
    subprocess.run(args,check=True)
    if pdf: subprocess.run(['rsvg-convert','-f','pdf',sp,'-o',path.rsplit('.',1)[0]+'.pdf'],check=True)

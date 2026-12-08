import subprocess, sys
sys.path.insert(0,'/home/claude/work/m2')
import riso, kid3
from pal import MASCOT, FINAL as F
def fig16(c,spec,u):
    name,sub,pose,hat,face,outf,bud,extra=spec
    body=kid3.kid16(c,pose,hat,face,outf,bud,extra)
    for pid in ('htInk','htBlush','hatch','tee','sock','pj','scarf'): body=body.replace(f'url(#{pid})',f'url(#{u}-{pid})')
    return (f'<defs>{riso.defs(c,u)}<g id="{u}-fig">{body}</g><mask id="{u}-mk" maskUnits="userSpaceOnUse" x="-20" y="-60" width="460" height="740"><use href="#{u}-fig" filter="url(#{u}-wh)" transform="translate(9,8)"/></mask></defs>'
            f'<rect x="-20" y="-60" width="460" height="740" fill="url(#{u}-htSh)" mask="url(#{u}-mk)"/><use href="#{u}-fig" filter="url(#{u}-pp)"/><g filter="url(#{u}-rk)"><use href="#{u}-fig"/></g>')
def sheet(c, cols=4, cw=420, ch=700, title=True, out='grid16'):
    from scenes import grain
    rows=(len(kid3.STYLES)+cols-1)//cols
    W=cols*cw+80; top=170 if title else 40; H=top+rows*ch+40
    g=''
    for i,spec in enumerate(kid3.STYLES):
        x=40+(i%cols)*cw; y=top+(i//cols)*ch
        g+=f'<rect x="{x+10}" y="{y}" width="{cw-20}" height="{ch-20}" rx="28" fill="{F["cream"] if i%2==0 else F["sky"]}" opacity="0.55"/>'
        g+=f'<svg x="{x+30}" y="{y+10}" width="{cw-60}" height="{(cw-60)*740/460:.0f}" viewBox="-20 -60 460 740">{fig16(c,spec,"g"+str(i))}</svg>'
        g+=f'<text x="{x+cw/2}" y="{y+ch-72}" text-anchor="middle" font-family="Noto Sans CJK SC" font-weight="900" font-size="30" fill="{F["ink"]}">{i+1:02d} {spec[0]}</text>'
        g+=f'<text x="{x+cw/2}" y="{y+ch-40}" text-anchor="middle" font-family="Noto Sans CJK SC" font-size="20" fill="{F["ink"]}">{spec[1]}</text>'
    t=(f'<text x="40" y="92" font-family="Noto Sans CJK SC" font-weight="900" font-size="52" fill="{F["ink"]}">小星 · 16 款表情装扮</text>'
       f'<text x="40" y="138" font-family="Noto Sans CJK SC" font-size="24" fill="{F["ink"]}">5 种装扮 × 5 顶帽子 × 9 种表情 × 8 个动作，可组合出更多</text>') if title else ''
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{F["paper"]}"/>{t}{g}{grain(W,H,"gg",0.2)}</svg>'
    open(out+'.svg','w').write(svg); subprocess.run(['rsvg-convert',out+'.svg','-o',out+'.png'],check=True)
    return W,H
if __name__=='__main__':
    print(sheet(MASCOT))
    subprocess.run('convert grid16.png -resize 1400x grid_chk.png',shell=True,check=True)

import re, subprocess, sys
sys.path.insert(0,'/home/claude/work')
from riso import PAL, figure, STAR
from contrast import cr
E='/home/claude/work/export/'
def logo_svg(c,u,x,y,w):
    s=open(E+'shuxingxing_wordmark_color.svg').read()
    vb=re.search(r'viewBox="([^"]+)"',s).group(1); vx,vy,vw,vh=map(float,vb.split())
    def layer(name): return re.search(rf'<g id="{name}"><path d="([^"]+)"',s).group(1)
    ex,ol,fc=layer('投影-extrude'),layer('描边-outline'),layer('字面-face')
    stars=s[s.index('<g id="星星-stars">'):s.index('</g>',s.index('<g id="星星-stars">'))+4]
    L=c['logo']
    stars=stars.replace('#F15060',L['red']).replace('#3255A4',L['ink']).replace('#FFE800',L['star'])
    h=w*vh/vw
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h:.0f}" viewBox="{vb}" overflow="visible"><defs>'
            f'<pattern id="{u}-lht" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.8" fill="{L["shade"]}"/></pattern>'
            f'<filter id="{u}-lrf" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="4" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 2.3" result="m"/><feComposite in="d" in2="m" operator="in"/></filter></defs>'
            f'<g filter="url(#{u}-lrf)"><path d="{ex}" fill="url(#{u}-lht)" fill-rule="evenodd"/><path d="{ol}" fill="{L["ink"]}" fill-rule="evenodd"/></g>'
            f'<path d="{fc}" fill="{L["face"]}" fill-rule="evenodd"/>{stars}</svg>')
def rough(u,scale=16,seed=3,drop=(-2.4,2.05)):
    return f'<filter id="{u}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="{seed}" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="2" seed="{seed+9}" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 {drop[0]} 0 0 0 {drop[1]}" result="m"/><feComposite in="d" in2="m" operator="in"/></filter>'
def grain(w,h,u,op=0.5):
    return f'<filter id="{u}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="11" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 0.2 0 0 0 0 0.17 0 0 0 0 0.12 -2.2 0 0 0 1.25"/></filter><rect width="{w}" height="{h}" filter="url(#{u})" opacity="{op}" style="mix-blend-mode:multiply"/>'
def ht(u,color,r=2.4,size=6,rot=15):
    return f'<pattern id="{u}" width="{size}" height="{size}" patternUnits="userSpaceOnUse" patternTransform="rotate({rot})"><circle cx="{size/2}" cy="{size/2}" r="{r}" fill="{color}"/></pattern>'
def buddy(cx,cy,s,c,n):
    sc=s/100; ink=c['ink']
    return (f'<path d="{STAR}" transform="translate({cx},{cy}) scale({sc})" fill="{c["shirt"] if c["shirt"]!=c["paper"] else c["hair"]}" stroke="{ink}" stroke-width="{4/sc:.1f}" stroke-linejoin="round"/>'
            f'<circle cx="{cx-s*0.22:.1f}" cy="{cy-s*0.02:.1f}" r="{s*0.07:.1f}" fill="{ink}"/><circle cx="{cx+s*0.22:.1f}" cy="{cy-s*0.02:.1f}" r="{s*0.07:.1f}" fill="{ink}"/>'
            f'<path d="M{cx-s*0.18:.1f},{cy+s*0.18:.1f} Q{cx},{cy+s*0.34:.1f} {cx+s*0.18:.1f},{cy+s*0.18:.1f}" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<text x="{cx+s*0.9:.0f}" y="{cy-s*0.55:.0f}" font-family="Noto Sans CJK SC" font-weight="700" font-size="{max(18,int(s*0.5))}" fill="{ink}">{n}</text>')
def avatar(k):
    c=PAL[k]; u='a'+k
    fig=figure(c,'point',u+'f')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080"><defs>{rough(u+'r')}{ht(u+'h2',c['flood2'],2.2,7,75)}</defs>
<rect width="1080" height="1080" fill="{c['paper']}"/>
<g filter="url(#{u}r)"><circle cx="556" cy="572" r="440" fill="url(#{u}h2)"/><circle cx="540" cy="556" r="440" fill="{c['flood']}"/></g>
<g transform="translate(60,92) scale(2.4)">{fig}</g>
{grain(1080,1080,u+'g',0.3)}</svg>'''
def banner(k):
    c=PAL[k]; u='b'+k
    fig=figure(c,'point',u+'f')
    chips=''; x=246
    for t,w in (('ADHD',80),('阅读障碍',104),('读写障碍',104),('家庭教育科普',140)):
        chips+=f'<rect x="{x}" y="360" width="{w+8}" height="38" rx="19" fill="{c["paper"]}" stroke="{c["text"]}" stroke-width="2"/><text x="{x+(w+8)/2}" y="386" text-anchor="middle" font-family="Noto Sans CJK SC" font-weight="700" font-size="18" fill="{c["text"]}">{t}</text>'
        x+=w+18
    bud=buddy(1084,140,52,c,1)+buddy(986,74,44,c,2)+buddy(892,150,40,c,3)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 500" width="1500" height="500"><defs>{rough(u+'r',14,5)}{ht(u+'h2',c['flood2'],2.2,7,75)}</defs>
<rect width="1500" height="500" fill="{c['paper']}"/>
<g filter="url(#{u}r)"><circle cx="1302" cy="372" r="250" fill="url(#{u}h2)"/><circle cx="1280" cy="350" r="250" fill="{c['flood']}"/><circle cx="96" cy="470" r="120" fill="url(#{u}h2)"/></g>
<path d="M1172,196 Q1130,160 1084,140 Q1040,70 986,74 Q930,90 892,150" fill="none" stroke="{c['ink']}" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>
{bud}
<g transform="translate(1148,24) scale(-0.72,0.72) translate(-390,0)">{fig}</g>
{grain(1500,500,u+'g',0.3)}
{logo_svg(c,u+'L',84,56,600)}
<text x="246" y="334" font-family="Noto Sans CJK SC" font-weight="700" font-size="34" letter-spacing="1.4" fill="{c['text']}">让每个孩子，都找到进入文字的方式。</text>{chips}</svg>'''
if __name__=='__main__':
    for k in PAL:
        for nm,fn in (('av',avatar),('bn',banner)):
            open(f's_{nm}_{k}.svg','w').write(fn(k)); subprocess.run(['rsvg-convert',f's_{nm}_{k}.svg','-o',f's_{nm}_{k}.png'],check=True)
    subprocess.run('convert s_bn_classic.png s_bn_mint.png s_bn_sun.png -append -resize 1000x bn3.png; convert s_av_classic.png s_av_mint.png s_av_sun.png -resize 360x +append av3.png',shell=True,check=True)
    for k,c in PAL.items():
        print(k,'text',round(cr(c['text'],c['paper']),2),'text on flood',round(cr(c['text'],c['flood']),2))

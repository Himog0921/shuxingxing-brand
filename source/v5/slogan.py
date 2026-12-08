import subprocess
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from pal import FINAL as F
_f=TTCollection('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc').fonts[2]
_gs=_f.getGlyphSet(); _cmap=_f.getBestCmap(); _hmtx=_f['hmtx']
def glyph(ch, x, y, size):
    name=_cmap[ord(ch)]; s=size/1000
    pen=SVGPathPen(_gs); _gs[name].draw(TransformPen(pen,(s,0,0,-s,x,y)))
    return pen.getCommands(), _hmtx[name][0]*s
def lettering(lines, size, uid, emph='文字', face=F['paper'], emc=F['yellow'], ink=F['ink'], shade=F['blue'], track=0.06, lead=1.32, x0=0, y0=0, align='left'):
    """returns (svg_group, width, height). Same language as the wordmark: paper face, rounded ink outline, halftone 3D shadow, riso edges."""
    o=size*0.07; dep=max(4,int(size*0.075))
    plain=[]; em=[]; W=0
    widths=[]
    for li,line in enumerate(lines):
        w=sum(_hmtx[_cmap[ord(ch)]][0]*size/1000*(1+track) for ch in line)-size*track
        widths.append(w); W=max(W,w)
    for li,line in enumerate(lines):
        x=x0+(W-widths[li])/2 if align=='center' else x0
        y=y0+size*0.88+li*size*lead
        for ch in line:
            d,adv=glyph(ch,x,y,size)
            (em if ch in emph else plain).append(d)
            x+=adv*(1+track)
    allp=' '.join(plain+em)
    H=size*0.88+ (len(lines)-1)*size*lead + size*0.2 + dep
    ex=''.join(f'<use href="#{uid}-g" x="{i}" y="{i}"/>' for i in range(1,dep+1))
    svg=(f'<defs><path id="{uid}-g" d="{allp}"/>'
         f'<pattern id="{uid}-ht" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.8" fill="{shade}"/></pattern>'
         f'<filter id="{uid}-rf" x="-5%" y="-10%" width="110%" height="130%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="4" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="{max(2,size*0.03):.1f}" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -3 0 0 0 2.3" result="m"/><feComposite in="d" in2="m" operator="in"/></filter></defs>'
         f'<filter id="{uid}-wb" x="-5%" y="-10%" width="110%" height="130%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="4" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="{max(1.5,size*0.02):.1f}" xChannelSelector="R" yChannelSelector="G"/></filter>'
         f'<g filter="url(#{uid}-rf)"><g fill="url(#{uid}-ht)" stroke="url(#{uid}-ht)" stroke-width="{2*o:.1f}" stroke-linejoin="round">{ex}</g></g>'
         f'<g filter="url(#{uid}-wb)"><use href="#{uid}-g" fill="{ink}" stroke="{ink}" stroke-width="{2*o:.1f}" stroke-linejoin="round"/></g>'
         f'<g filter="url(#{uid}-wb)"><path d="{" ".join(plain)}" fill="{face}"/><path d="{" ".join(em)}" fill="{emc}"/></g>')
    return svg, W+2*o+dep, H+2*o
def standalone(lines,size,name,bg=None,**kw):
    g,w,h=lettering(lines,size,'s',x0=size*0.1,y0=size*0.1,**kw)
    W,H=w+size*0.3,h+size*0.3
    b=f'<rect width="{W:.0f}" height="{H:.0f}" fill="{bg}"/>' if bg else ''
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}">{b}{g}</svg>'
    open(name+'.svg','w').write(svg); return svg,W,H
if __name__=='__main__':
    standalone(['让每个孩子，都找到进入文字的方式。'],80,'slogan_1line',F['paper'])
    standalone(['让每个孩子，','都找到进入文字的方式。'],96,'slogan_2line',F['paper'],align='center')
    for n in ('slogan_1line','slogan_2line'): subprocess.run(['rsvg-convert',n+'.svg','-o',n+'.png'],check=True)
    subprocess.run('convert slogan_1line.png -resize 1200x s1.png; convert slogan_2line.png -resize 900x s2.png; convert s1.png s2.png -gravity center -background "#F4EEE0" -append slogan_chk.png',shell=True,check=True)

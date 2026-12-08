import subprocess, sys
sys.path.insert(0,'/home/claude/work')
from kid2 import kid, STAR
from contrast import cr
PAL={
 'classic':dict(name='孔版原色',paper='#F3EEE1',ink='#2B4A9E',skin='#FFC9B9',hair='#F15060',shirt='#FFE800',shorts='#3255A4',shoe='#F15060',chest='#F15060',eye='#FFFFFF',blush='#F15060',mouth='#7A1F3A',tongue='#FF7B8A',book='#3255A4',shade='#3255A4',
     flood='#FFE800',flood2='#3255A4',text='#2B4A9E',logo=dict(ink='#2B4A9E',shade='#3255A4',face='#F3EEE1',star='#FFE800',red='#F15060')),
 'mint':dict(name='薄荷橙',paper='#F5EFE3',ink='#1E5560',skin='#FFCBB0',hair='#FF6C2F',shirt='#FFB511',shorts='#00838A',shoe='#FF6C2F',chest='#FF6C2F',eye='#FFFFFF',blush='#FF6C2F',mouth='#6B2A1E',tongue='#FF8F7A',book='#00838A',shade='#00838A',
     flood='#82D8D5',flood2='#FF6C2F',text='#1E5560',logo=dict(ink='#1E5560',shade='#FF6C2F',face='#F5EFE3',star='#FFB511',red='#FF6C2F')),
 'sun':dict(name='向日葵',paper='#FFB511',ink='#2F3F75',skin='#FFD6C8',hair='#FF48B0',shirt='#F3EEE1',shorts='#3D5588',shoe='#FF48B0',chest='#FF48B0',eye='#FFFFFF',blush='#FF48B0',mouth='#7A1F4A',tongue='#FF8FB0',book='#3D5588',shade='#FF48B0',
     flood='#F3EEE1',flood2='#3D5588',text='#2F3F75',logo=dict(ink='#2F3F75',shade='#FF48B0',face='#F3EEE1',star='#F3EEE1',red='#FF48B0')),
}
PAL['classic'].update({'hair2': '#B8324A', 'jacket': '#3255A4', 'jacket2': '#FFE800', 'jacket3': '#F15060', 'tee': '#F3EEE1', 'tee2': '#F15060', 'pants': '#F7A13A', 'pants2': '#FFE800', 'sock': '#3255A4', 'shoe': '#F15060', 'strap': '#2B4A9E', 'bag': '#FFE800', 'pencil': '#FFE800', 'nose': '#FF8C8C', 'clip': '#FFE800', 'buddy': '#FFE800'})
PAL['mint'].update({'hair2': '#C24A1A', 'jacket': '#00838A', 'jacket2': '#FFB511', 'jacket3': '#FF6C2F', 'tee': '#F5EFE3', 'tee2': '#FF6C2F', 'pants': '#82D8D5', 'pants2': '#FFB511', 'sock': '#00838A', 'shoe': '#1E5560', 'strap': '#1E5560', 'bag': '#FFB511', 'pencil': '#FFB511', 'nose': '#FF9D80', 'clip': '#FFB511', 'buddy': '#FFB511'})
PAL['sun'].update({'hair2': '#B81F75', 'jacket': '#3D5588', 'jacket2': '#F3EEE1', 'jacket3': '#FF48B0', 'tee': '#F3EEE1', 'tee2': '#3D5588', 'pants': '#5EC8E5', 'pants2': '#F3EEE1', 'sock': '#FF48B0', 'shoe': '#3D5588', 'strap': '#2F3F75', 'bag': '#F3EEE1', 'pencil': '#FFE04A', 'nose': '#FF9DB8', 'clip': '#F3EEE1', 'buddy': '#FFE04A'})
def defs(c,u):
    return (f'<pattern id="{u}-htInk" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.4" fill="{c["ink"]}"/></pattern>'
            f'<pattern id="{u}-htBlush" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="2.5" cy="2.5" r="1.9" fill="{c["blush"]}"/></pattern>'
            f'<pattern id="{u}-htSh" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(15)"><circle cx="3" cy="3" r="2.1" fill="{c["shade"]}"/></pattern>'
            f'<pattern id="{u}-hatch" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><path d="M0,3 H11 M5,9 H18 M0,15 H7 M10,15 H16" stroke="{c["ink"]}" stroke-width="1.3" stroke-linecap="round" opacity="0.3"/></pattern>'
            f'<pattern id="{u}-tee" width="10" height="14" patternUnits="userSpaceOnUse"><rect width="10" height="14" fill="{c["tee"]}"/><rect y="7" width="10" height="6" fill="{c["tee2"]}"/></pattern>'
            f'<pattern id="{u}-sock" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="{c["paper"]}"/><rect y="5" width="10" height="5" fill="{c["sock"]}"/></pattern>'
            f'<pattern id="{u}-pj" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#1F2A55"/><path d="M6,4 l1.6,3.4 3.6,.4 -2.7,2.4 .8,3.6 -3.3,-1.8 -3.3,1.8 .8,-3.6 -2.7,-2.4 3.6,-.4Z" fill="#FFD43B"/><circle cx="19" cy="19" r="1.6" fill="#D9E4F6"/></pattern>'
            f'<pattern id="{u}-scarf" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="16" height="16" fill="#EC4A5A"/><rect width="8" height="16" fill="#FFD43B"/></pattern>'
            f'<filter id="{u}-wh"><feFlood flood-color="#fff"/><feComposite in2="SourceAlpha" operator="in"/></filter>'
            f'<filter id="{u}-pp"><feFlood flood-color="{c["paper"]}"/><feComposite in2="SourceAlpha" operator="in"/></filter>'
            f'<filter id="{u}-rk" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="7" result="w"/><feDisplacementMap in="SourceGraphic" in2="w" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="13" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -4 0 0 0 3.15" result="m"/><feComposite in="d" in2="m" operator="in"/></filter>')
def figure(c,pose,u,box=(0,0,400,660)):
    body=kid(c,pose)
    for pid in ('htInk','htBlush','hatch','tee','sock','pj','scarf'): body=body.replace(f'url(#{pid})',f'url(#{u}-{pid})')
    x,y,w,h=box
    return (f'<defs>{defs(c,u)}<g id="{u}-fig">{body}</g><mask id="{u}-mk" maskUnits="userSpaceOnUse" x="{x-20}" y="{y-20}" width="{w+40}" height="{h+40}"><use href="#{u}-fig" filter="url(#{u}-wh)" transform="translate(9,8)"/></mask></defs>'
            f'<rect x="{x-20}" y="{y-20}" width="{w+40}" height="{h+40}" fill="url(#{u}-htSh)" mask="url(#{u}-mk)"/>'
            f'<use href="#{u}-fig" filter="url(#{u}-pp)"/>'
            f'<g filter="url(#{u}-rk)"><use href="#{u}-fig"/></g>')
if __name__=='__main__':
    for k,c in PAL.items():
        print(k, 'text/paper', round(cr(c['text'],c['paper']),2), 'ink/paper', round(cr(c['ink'],c['paper']),2))
    tiles=[]
    for k,c in PAL.items():
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 0 380 650" width="380" height="650"><rect x="0" y="0" width="400" height="700" fill="{c["paper"]}"/>{figure(c,"point","f"+k)}</svg>'
        open(f'r_{k}.svg','w').write(svg); subprocess.run(['rsvg-convert',f'r_{k}.svg','-o',f'r_{k}.png'],check=True); tiles.append(f'r_{k}.png')
    subprocess.run(['convert']+tiles+['+append','riso3.png'],check=True)
